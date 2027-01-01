# SLM-Records/Heronetic__heron1i-flash-lite

## Resumen

heron1i-flash-lite es un modelo de lenguaje base en inglés y código de 9,9 millones de parámetros entrenado desde cero por Heronetic LLC. Se trata de un transformer decoder-only con arquitectura propia, distribuido a través de Hugging Face con código personalizado que requiere `trust_remote_code=True` para su carga. Su objetivo es servir como modelo compacto de investigación y experimentación en la franja de los modelos de menos de 10 millones de parámetros, entrenado íntegramente con datos públicos.

El modelo destaca por combinar varias innovaciones técnicas poco frecuentes en esta escala: atención con grouped-query (6 cabezas de consulta y 3 de clave-valor), atención híbrida con contexto parcial (solo 4 de las 14 capas atienden los 1.024 tokens completos, el resto solo los 256 previos), RoPE semi-truncado, convolución causal de 3 taps sobre Q/K/V, puertas sigmoideas por cabeza y atención exclusiva (XSA). Se entrenó sobre 24.000 millones de tokens de fuentes públicas como Ultra-FineWeb, DCLM-Edu, Cosmopedia v2, FineMath y OpenMathInstruct-2.

Es relevante ahora porque demuestra que es posible entrenar desde cero un modelo muy pequeño con arquitectura no estándar y obtener resultados medibles en benchmarks estándar (HellaSwag 28,36; PIQA 58,54; ARC-Easy 36,20), lo que lo convierte en una referencia útil para quienes investigan arquitecturas eficientes o despliegue en CPU. No obstante, al ser un modelo base sin instrucciones, sus aplicaciones prácticas son limitadas en comparación con modelos ajustados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida (GQA, XSA), RoPE semi-truncado, convolución causal 3-taps en Q/K/V, SwiGLU |
| Parámetros totales | 9.924.188 (embedding atado a la cabeza de salida) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (capas 3, 7, 11 y 13 atienden contexto completo; el resto, 256 tokens previos) |
| Tipos de cuantización | no disponible; el modelo se distribuye en `safetensors` y se ejecuta en `float32` según la guía de inicio rápido |
| Idiomas soportados | inglés (el nombre del modelo incluye "english / code base") |
| Licencia | other (licencia personalizada; consultar el repositorio) |
| Formato de pesos | safetensors (carga con `transformers` y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 14 capas y ancho 240, con embedding atado a la cabeza de salida (9.924.188 parámetros totales). La atención usa grouped-query attention con 6 cabezas de consulta y 3 de clave-valor de 40 dimensiones, con QK-norm. La atención es híbrida: las capas 3, 7, 11 y 13 atienden los 1.024 tokens de contexto completo, mientras que el resto solo atiende los 256 tokens previos. Las posiciones se codifican con RoPE semi-truncado (la mitad de las dimensiones de cada cabeza rotan con frecuencias de 1 a 1/1024 por token; la otra mitad no lleva posición).

Sobre las proyecciones Q, K y V se aplica una convolución causal residual de 3 taps, de modo que cada posición mezcla los dos tokens anteriores. La salida de atención pasa por una puerta sigmoidea por cabeza y por atención exclusiva (XSA: se elimina la dirección de valor propia de cada cabeza). El MLP es SwiGLU de ancho 640. El flujo residual usa RMSNorm más una mezcla aprendida entre la entrada de cada bloque y el embedding del token. Los logits aplican un soft cap con tanh a 15. El tokenizador es TokenMonster `englishcode-4096`, con todos los números divididos en dígitos individuales y BOS/EOS/PAD añadidos (vocabulario rellenado a 4.160).

El entrenamiento se realizó desde cero, sin pesos preentrenados de terceros, sobre 24.000 millones de tokens de datos públicos: 19.200 millones con tasa de aprendizaje constante y 2.400 millones adicionales con decaimiento sobre una mezcla desplazada hacia matemáticas y libros de texto. Las fuentes incluyen Ultra-FineWeb (41,7% en fase estable), DCLM-Edu (30,3%), Cosmopedia v2 (16%), FineMath-3+ (5%), OpenMathInstruct-2 (3%), InfiWebMath-3+ (2%) y SmolTalk (2%). No se menciona RLHF ni DPO. El modelo añade un token BOS al inicio de cualquier entrada que no lo tenga, y maneja el padding de forma exacta para que las puntuaciones por lotes y por fila individual coincidan.

## Capacidades

- Generación de texto en inglés: continuación de texto libre, sin ajuste de instrucciones.
- Generación de código: el tokenizador está diseñado para inglés y código (`englishcode-4096`).
- Razonamiento aritmético y matemático básico: entrenado con FineMath, OpenMathInstruct-2 e InfiWebMath.
- Conocimiento educativo y de libros de texto: DCLM-Edu y Cosmopedia v2 en el dataset.
- Conversación: SmolTalk aporta un 2-5% de datos conversacionales, aunque el modelo no está ajustado para seguir instrucciones.
- Procesamiento de números dígito a dígito: útil para tareas de aritmética y comparación numérica.
- No se mencionan tool calling, function calling, soporte de agentes, visión, audio ni modo de razonamiento (think).

## Casos de uso

- Investigación de arquitecturas eficientes: el modelo sirve como banco de pruebas para estudiar el efecto de GQA, XSA, RoPE semi-truncado y atención híbrida en modelos de menos de 10 millones de parámetros, con una implementación de referencia pura en PyTorch.
- Experimentos de destilación y ajuste fino: al ser un modelo base pequeño y entrenado desde cero, es un candidato para probar técnicas de instrucción (SFT, DPO) sobre un transformer de 9,9 millones de parámetros sin partir de pesos de terceros.
- Evaluación de tokenizadores: el tokenizador TokenMonster con separación dígito a dígito permite comparar el impacto de decisiones de tokenización en tareas aritméticas y de código.
- Despliegue en entornos con CPU: con 9,9 millones de parámetros cabe en memoria y se ejecuta en CPU según la propia guía del autor, lo que lo hace útil para demos educativas y entornos sin GPU.
- Generación de texto de continuación en pipelines de investigación: para tareas de autocompletado o perplejidad en inglés, con la advertencia de que no sigue instrucciones.
- Estudio de eficiencia de la atención: la atención híbrida (4 capas de contexto completo y 10 de contexto reducido) permite medir el impacto en calidad y coste computacional frente a atención completa.

## Benchmarks y rendimiento

Resultados zero-shot con `acc_norm` en `lm-evaluation-harness` y script oficial de ArithMark-3, según la model card:

| Benchmark | Puntuación |
|---|---:|
| HellaSwag | 28,36 |
| ARC-Easy | 36,20 |
| ARC-Challenge | 24,15 |
| PIQA | 58,54 |
| ArithMark-3 | 35,60 |
| Intelligence Index | 10,31 |

No se han publicado comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 9,9 millones de parámetros, los pesos ocupan aproximadamente 40 MB en `float32` (el modelo se publica y se ejecuta en `float32` según la guía).
- GPU recomendadas: cualquiera con soporte CUDA; la guía indica añadir `.to("cuda")` al modelo y a las entradas, sin especificar modelo concreto.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en CPU, según el propio autor ("runs fine on CPU").
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y PyTorch (únicas dependencias indicadas). No se mencionan vLLM, llama.cpp, Ollama ni TGI; no hay formato GGUF disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| heron1i-flash-lite | 9,9 M | 1.024 | inglés | other | Hugging Face, código personalizado (`trust_remote_code`) |
| no disponible | — | — | — | — | — |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no sigue instrucciones. No debe usarse directamente como asistente conversacional.
- Ventana de contexto muy corta: 1.024 tokens en el mejor caso, y solo 4 de las 14 capas atienden el contexto completo; el resto se limita a 256 tokens previos.
- Idioma: entrenado únicamente en inglés (y código); no hay soporte multilingüe declarado.
- Riesgo de alucinación: como cualquier modelo base pequeño, no tiene mecanismos de verificación factual y sus puntuaciones en benchmarks de razonamiento son bajas (ARC-Challenge 24,15; HellaSwag 28,36).
- Sesgos: no se documentan análisis de sesgos en la información disponible; los datos incluyen web en inglés, por lo que puede heredar sesgos de esas fuentes.
- Licencia "other": hay que revisar los términos concretos del repositorio antes de cualquier uso comercial; no se especifican restricciones en la información disponible.
- Requiere `trust_remote_code=True`: la arquitectura y el tokenizador son personalizados, lo que implica ejecutar código del autor y auditar su seguridad antes de usarlo en producción.
- Tamaño del repositorio: 0,0 GB según metadatos; los pesos son muy ligeros, pero la documentación de cuantización es inexistente.
- Uso en producción: no recomendado para tareas críticas dadas las puntuaciones de benchmark y la ausencia de ajuste de instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Heronetic__heron1i-flash-lite
- Repositorio del autor en Hugging Face: https://huggingface.co/Heronetic (referenciado en la guía de inicio rápido como `Heronetic/heron1i-flash-lite`)
- Conjuntos de datos citados: https://huggingface.co/datasets/openbmb/Ultra-FineWeb , https://huggingface.co/datasets/HuggingFaceTB/dclm-edu , https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus , https://huggingface.co/datasets/HuggingFaceTB/finemath , https://huggingface.co/datasets/nvidia/OpenMathInstruct-2 , https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- No se han encontrado papers, blogs, repos ni demos adicionales en la información disponible.
