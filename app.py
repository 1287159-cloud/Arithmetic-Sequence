import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: The arithmetic sequence as a list of numbers
    """
    sequence = []
    for i in range(num_terms):
        term = first_term + (i * common_difference)
        sequence.append(term)
    return sequence

def format_sequence_display(sequence, first_term, common_difference):
    """
    Format the sequence for display with mathematical notation.
    
    Args:
        sequence (list): The arithmetic sequence
        first_term (float): The first term
        common_difference (float): The common difference
    
    Returns:
        str: Formatted string representation of the sequence
    """
    if not sequence:
        return ""
    
    # Create a formatted string showing the sequence
    sequence_str = ", ".join([str(term) for term in sequence])
    
    # Add mathematical formula information
    formula_info = f"**Formula:** a_n = {first_term} + (n-1) × {common_difference}"
    
    return sequence_str, formula_info

def main():
    # Set page configuration
    st.set_page_config(
        page_title="Arithmetic Sequence Generator",
        page_icon="🔢",
        layout="centered"
    )
    
    # Main title and description
    st.title("🔢 Arithmetic Sequence Generator")
    st.markdown("""
    Generate arithmetic sequences by providing the first term, common difference, and number of terms.
    
    **What is an Arithmetic Sequence?**
    An arithmetic sequence is a sequence of numbers where each term after the first is obtained by adding a constant value (common difference) to the previous term.
    """)
    
    # Input section
    st.header("📊 Input Parameters")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        first_term = st.number_input(
            "First Term (a₁)",
            value=1.0,
            step=1.0,
            help="The first number in the sequence"
        )
    
    with col2:
        common_difference = st.number_input(
            "Common Difference (d)",
            value=1.0,
            step=1.0,
            help="The constant value added to each term to get the next term"
        )
    
    with col3:
        num_terms = st.number_input(
            "Number of Terms (n)",
            min_value=1,
            max_value=1000,
            value=10,
            step=1,
            help="How many terms to generate (max 1000)"
        )
    
    # Validation and error handling
    if num_terms <= 0:
        st.error("Number of terms must be a positive integer.")
        return
    
    if num_terms > 1000:
        st.error("Number of terms cannot exceed 1000 for performance reasons.")
        return
    
    # Generate sequence button
    if st.button("🚀 Generate Sequence", type="primary"):
        try:
            # Generate the arithmetic sequence
            sequence = generate_arithmetic_sequence(first_term, common_difference, int(num_terms))
            
            # Display results
            st.header("📋 Results")
            
            # Show the mathematical formula
            st.subheader("Formula")
            st.latex(f"a_n = {first_term} + (n-1) \\times {common_difference}")
            
            # Display sequence information
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("First Term", first_term)
            with col2:
                st.metric("Common Difference", common_difference)
            with col3:
                st.metric("Number of Terms", int(num_terms))
            
            # Display the sequence
            st.subheader("Generated Sequence")
            
            # Show as a formatted list
            sequence_str = ", ".join([str(term) for term in sequence])
            st.code(sequence_str, language=None)
            
            # Show in a more detailed table format for better readability
            if num_terms <= 50:  # Only show table for reasonable number of terms
                st.subheader("Detailed View")
                import pandas as pd
                
                df_data = []
                for i, term in enumerate(sequence, 1):
                    calculation = f"{first_term} + ({i-1}) × {common_difference} = {term}"
                    df_data.append({
                        "Position (n)": i,
                        "Term Value": term,
                        "Calculation": calculation
                    })
                
                df = pd.DataFrame(df_data)
                st.dataframe(df, use_container_width=True)
            else:
                st.info(f"Showing first 10 and last 10 terms (total: {num_terms} terms)")
                # Show first and last few terms for large sequences
                display_sequence = sequence[:10] + ["..."] + sequence[-10:]
                display_str = ", ".join([str(term) for term in display_sequence])
                st.code(display_str, language=None)
            
            # Summary statistics
            st.subheader("📈 Sequence Statistics")
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("First Term", sequence[0])
            with col2:
                st.metric("Last Term", sequence[-1])
            with col3:
                st.metric("Sum of Terms", sum(sequence))
            with col4:
                st.metric("Range", sequence[-1] - sequence[0])
                
        except Exception as e:
            st.error(f"An error occurred while generating the sequence: {str(e)}")
    
    # Examples section
    st.header("💡 Examples")
    
    with st.expander("Click to see example sequences"):
        st.markdown("""
        **Example 1: Basic counting**
        - First term: 1, Common difference: 1, Number of terms: 5
        - Result: 1, 2, 3, 4, 5
        
        **Example 2: Even numbers**
        - First term: 2, Common difference: 2, Number of terms: 5
        - Result: 2, 4, 6, 8, 10
        
        **Example 3: Decreasing sequence**
        - First term: 10, Common difference: -2, Number of terms: 5
        - Result: 10, 8, 6, 4, 2
        
        **Example 4: Decimal sequences**
        - First term: 0.5, Common difference: 0.5, Number of terms: 5
        - Result: 0.5, 1.0, 1.5, 2.0, 2.5
        """)
    
    # Footer with additional information
    st.markdown("---")
    st.markdown("""
    **About Arithmetic Sequences:**
    - The general formula is: aₙ = a₁ + (n-1)d
    - Where a₁ is the first term, d is the common difference, and n is the term position
    - The sum of n terms is: Sₙ = n/2 × (2a₁ + (n-1)d)
    """)

if __name__ == "__main__":
    main()
