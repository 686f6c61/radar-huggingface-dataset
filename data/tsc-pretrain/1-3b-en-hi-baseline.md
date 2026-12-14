# TSC-pretrain/1.3B-en-hi-baseline

## Resumen

TSC-pretrain/1.3B-en-hi-baseline es un punto de control de la serie TSC-pretrain 1.3B, desarrollado por el grupo TSC-pretrain, que sirve como referencia (baseline) para el entrenamiento bilingüe inglés-hindi. Se trata de un modelo de lenguaje autorregresivo de tipo LlamaForCausalLM con 1.639.024.640 parámetros (incluyendo embeddings y cabeza de salida), 24 capas y una longitud de contexto de 2.048 tokens. La revisión principal corresponde al paso de entrenamiento 140.000.

El modelo emplea el tokenizador de Llama 3.2 con un vocabulario de 128.256 tokens, compartido entre las variantes Baseline, TSC y No Prepend para los pares de idiomas inglés-bengalí e inglés-hindi. El propósito de esta versión es proporcionar una línea base contra la que comparar técnicas de entrenamiento posteriores (TSC), por lo que su interés es principalmente experimental y de investigación.

Su relevancia radica en que permite aislar el efecto de las modificaciones de entrenamiento sobre el rendimiento bilingüe, con pesos publicados en BF16 SafeTensors y compatibilidad con text-generation-inference y endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 1.639.024.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |
| Capas | 24 |
| Tamano de vocabulario | 128.256 |
| Tokenizador | Llama 3.2 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM, un transformer decoder-only estándar con 24 capas y 1.639.024.640 parámetros contando embeddings y cabeza de salida. Utiliza el tokenizador de Llama 3.2, con un vocabulario de 128.256 tokens, lo que permite cubrir inglés e hindi con un espacio de vocabulario amplio. La longitud de contexto es de 2.048 tokens.

El punto de control corresponde al paso de entrenamiento 140.000 de la serie TSC-pretrain 1.3B. El repositorio expone etiquetas de revisión por paso, desde `iter_0010000` hasta `iter_0140000` en incrementos de 10.000, lo que facilita el análisis de la evolución del entrenamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia configuración de la línea base.

## Capacidades

- Generación de texto autorregresiva en inglés e hindi.
- Modelo base de continuación de texto; no se documenta ajuste por instrucciones ni modo de razonamiento explícito.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a inglés e hindi.
- Capacidades especiales (visión, audio, etiquetas think): no disponibles.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.

## Casos de uso

- Investigación sobre entrenamiento bilingüe: el modelo sirve como línea base para comparar el efecto de técnicas de entrenamiento (por ejemplo, la variante TSC) sobre el rendimiento en inglés e hindi, usando las etiquetas de revisión por paso para analizar la evolución.
- Evaluación de tokenizadores: al emplear el tokenizador de Llama 3.2 con 128.256 tokens, permite estudiar la eficiencia de tokenización en hindi frente a otros tokenizadores de la serie (Llama 2 con 32.000 tokens).
- Generación de texto en hindi e inglés: puede utilizarse para tareas de continuación de texto y generación libre en ambos idiomas dentro de la ventana de 2.048 tokens.
- Experimentos de ajuste fino (fine-tuning): sus pesos en BF16 SafeTensors y su tamaño de 1,3B lo hacen adecuado como punto de partida para ajustes específicos de dominio en inglés o hindi.
- Análisis de dinámica de entrenamiento: las revisiones intermedias (de 10.000 a 140.000 pasos) permiten estudiar la convergencia y el comportamiento del modelo a lo largo del entrenamiento.
- Prototipado de pipelines de generación: compatible con text-generation-inference y endpoints de Hugging Face, facilita la integración en pruebas de concepto de servicios de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,3 GB solo para pesos (1,639B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, se recomienda al menos 6-8 GB de VRAM para contexto completo de 2.048 tokens.
- En cuantización de 8 bits: aproximadamente 1,7 GB de pesos; en 4 bits: aproximadamente 0,9 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM, como RTX 3060/4060, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en BF16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints de Hugging Face. No se documenta soporte explícito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-hi-baseline | 1,639B | 2.048 | en, hi | no disponible | Hugging Face |
| Llama 3.2 1B | ~1,2B | 128.000 | multilingüe | Llama 3.2 Community License | Hugging Face / Meta |
| Qwen2.5 1.5B | ~1,5B | 32.768 | multilingüe | Apache 2.0 (según variante) | Hugging Face |
| Gemma 2 2B | ~2,6B | 8.192 | multilingüe | Gemma Terms of Use | Hugging Face |

Nota: los datos de los modelos comparables son orientativos y pueden variar según la fuente; la comparativa se basa en características generales conocidas de cada familia.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, por lo que el uso comercial queda sin garantías hasta que el autor la declare.
- Es un modelo base (baseline) sin ajuste por instrucciones: no está optimizado para seguir instrucciones ni para diálogo.
- Contexto limitado a 2.048 tokens, muy inferior al de modelos contemporáneos de tamaño similar.
- Solo cubre inglés e hindi; no hay soporte documentado para otros idiomas.
- Riesgo de alucinación inherente a un modelo de lenguaje de 1,3B sin ajuste alineado.
- Sesgos conocidos: no documentados por el autor; al ser un modelo base entrenado en datos no especificados, pueden existir sesgos de los corpus de entrenamiento.
- No se dispone de información sobre el dataset de entrenamiento, lo que dificulta evaluar riesgos de contaminación o sesgos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un artefacto de investigación sin validación comunitaria.
- El tamaño del repositorio es de 45,9 GB, lo que incluye múltiples revisiones por paso de entrenamiento; conviene seleccionar la revisión adecuada para evitar descargas innecesarias.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-hi-baseline
- Archivos y revisiones: https://huggingface.co/TSC-pretrain/1.3B-en-hi-baseline/tree/main
- Tokenizador Llama 3.2 (referencia): https://huggingface.co/meta-llama/Llama-3.2-3B
- Tokenizador Llama 2 (referencia): https://huggingface.co/meta-llama/Llama-2-7b-hf
