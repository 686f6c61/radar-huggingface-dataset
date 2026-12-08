# Shokou1/LOOPED-Qwen4-35B-A3B-3X-UD-Q3_K_XL

## Resumen

LOOPED-Qwen4-35B-A3B-3X-UD-Q3_K_XL es una distribución GGUF experimental del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Shokou1. No se trata de un modelo nuevo entrenado desde cero, sino de un parche de runtime para llama.cpp que hace ejecutar tres veces el bloque de capas intermedias 20–23 (indexadas desde cero) sobre los pesos originales congelados. El objetivo es medir si repetir ese bloque mejora la eficiencia de tokens en tareas de razonamiento y reparación de código sin reentrenar.

El paquete incluye los pesos de texto cuantizados en UD-Q3_K_XL (una cuantización de tipo K-quant con mezcla de precisión por tensor generada con imatrix), el parche de runtime, los scripts de arranque y las trazas de prueba. El grafo resultante ejecuta 48 pasos de capa aunque solo almacena los 40 conjuntos de parámetros originales; las pasadas adicionales mantienen cachés de atención QSA e indexador separadas, así que el coste de memoria crece aunque los pesos no.

Es relevante porque ejemplifica una línea de investigación poco explorada en modelos abiertos: el "looping" de capas como alternativa barata al escalado de parámetros. El autor reporta una mejora del 3,7 % en tokens de salida (8.557 frente a 8.888, incluyendo razonamiento) en un caso de reparación de código con los seis tests superados, aunque reconoce que no hay evaluación pareada de capacidad que demuestre una mejora de calidad significativa. La licencia Apache 2.0 y el soporte multimodal heredado del modelo base lo hacen atractivo para experimentación local en GPUs de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE), atención QSA y capas Gated DeltaNet; runtime con bucle 3x sobre capas 20–23 |
| Parametros totales | 56.376.690.560 (56,4 B) según safetensors del modelo base |
| Parametros activos | No disponible (el modelo base se denomina 35B-A3B, lo que sugiere ~3 B activos, pero no se confirma en la información) |
| Longitud de contexto | No disponible de forma oficial; las pruebas del autor usan 1.024 y 2.048 tokens |
| Tipos de cuantizacion | UD-Q3_K_XL (K-quant de 3 bits con mezcla de precisión e imatrix); existen variantes 2x-q4, 3x-q4 y 2x-q3 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el proyector de visión se distribuye aparte en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que combina atención QSA (con caché de claves/valores e indexador propios) y capas Gated DeltaNet con estado recurrente y convolucional. Sobre esa arquitectura, el parche de Shokou1 no entrena nada: congela los pesos y modifica el grafo de ejecución para que el bloque de cuatro capas en los índices 20–23 se recorra tres veces, dando 48 pasos de capa en total frente a los 40 originales. Cada pasada adicional mantiene su propia caché de atención y su propio estado recurrente, de modo que la memoria de estado crece de forma lineal con el número de pasadas.

No hay información sobre el dataset de entrenamiento del modelo base en la documentación proporcionada, ni sobre si se aplicó RLHF o DPO. El autor indica que el experimento se realizó con pesos congelados, inferencia solo de texto y decodificación especulativa MTP desactivada; el bloque MTP auxiliar incluido en el archivo Q3 se omite al cargar. La innovación técnica principal es precisamente el bucle de capas como mecanismo de aumento de cómputo en inferencia sin aumentar el número de parámetros almacenados.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) en el modelo base; el autor señala que esta versión Q3 aún no tiene evaluación pareada del conmutador de modo pensamiento.
- Reparación y generación de código; el caso de prueba reportado es una reparación de código MSW con seis tests.
- Entrada de imagen junto a texto (image-text-to-text): el runtime conserva la ruta multimodal del modelo base cargando el proyector de visión oficial de Qwen4.
- Reutilización de caché de prompt; las pruebas muestran coincidencia token a token en la reutilización de caché y tras una petición intermedia en chino.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Investigación sobre eficiencia de cómputo en inferencia: comparar el modelo con bucle 3x frente al de una pasada sobre el mismo caso de reparación de código para medir el ahorro de tokens de salida (3,7 % reportado) y el coste extra de estado.
- Reparación de código asistida en local: el modelo puede resolver tareas tipo SWE con tests automatizados, adecuado para entornos con GPU de 24 GB donde no cabe un modelo mayor en precisión superior.
- Experimentación con decodificación y caché: validar la reutilización de caché de prompt y el comportamiento del estado recurrente Gated DeltaNet con múltiples pasadas en pipelines de investigación.
- Procesamiento de documentos con imagen y texto: gracias al proyector de visión heredado, se puede preguntar sobre capturas o diagramas renderizados, aunque la precisión OCR en dígitos de baja resolución es limitada.
- Asistente conversacional bilingüe inglés-chino en despliegue local: útil para equipos que trabajan en ambos idiomas y quieren inferencia sin conexión.
- Prototipado de agentes con contexto corto: con ventanas de 1.024–2.048 tokens verificadas, sirve para flujos de razonamiento acotados y pruebas de integración con llama.cpp.
- Estudio de arquitecturas híbridas MoE + SSM: el modelo permite analizar cómo interactúan atención QSA y Gated DeltaNet bajo repetición de capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas internas de su experimento:

| Metrica | 1 pasada (referencia) | 3 pasadas (3x-q3) |
|---|---|---|
| Pasos de capa ejecutados | 40 | 48 |
| Caché QSA KV + indexador (MiB) | 25,00 | 30,00 |
| Estado GDN (MiB) | 63,09 | 75,66 |
| Tokens de prompt en caché | 43 / 47 | 43 / 47 |
| Tokens de salida en reparación de código (variante Q4) | 8.888 | 8.557 (-3,7 %) |
| Tests superados (variante Q4) | 6/6 | 6/6 |

Las pruebas de humo se ejecutaron en una RTX 5090 Laptop de 24 GB con CUDA 12.8, lote 1 y contexto 1.024. El autor advierte que estos datos solo verifican corrección de ejecución y reutilización de caché, no calidad ni rendimiento a contexto largo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 30,9 GB, pero el autor etiqueta el modelo como apto para 24 GB de VRAM en su cuantización UD-Q3_K_XL; el estado adicional del bucle añade unos 17 MiB en caché QSA y 12,6 MiB en estado GDN respecto a una pasada.
- GPU probada: RTX 5090 Laptop (24 GB) con CUDA 12.8.
- GPU recomendadas: cualquier GPU consumer con 24 GB o más (RTX 3090, 4090, 5090); para mayor margen de contexto, A100 o H100.
- Cabe en GPU consumer de 24 GB según el autor; por debajo de 24 GB no hay datos.
- Despliegue: llama.cpp con el parche incluido y el script serve.py; opción --mmproj para el proyector de visión y --mmproj-cpu para mantenerlo en CPU si la GPU está llena.
- Latencia y throughput: no disponibles; solo se documenta una prueba de humo con lote 1 y contexto 1.024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LOOPED-Qwen4-35B-A3B-3X-UD-Q3_K_XL | 56,4 B totales (activos no disponibles) | No disponible (probado a 1.024–2.048) | Apache 2.0 | Runtime con bucle 3x, GGUF Q3, multimodal |
| Qwen4-35B-A3B (base) | 56,4 B totales | No disponible | Apache 2.0 | Modelo original sin bucle; referencia del experimento |
| Variantes Looped 2x-q4, 3x-q4, 2x-q3 | Mismo base | No disponible | Apache 2.0 | Mismo parche con distinto número de pasadas y cuantización |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría; la comparación disponible es únicamente estructural y de licencia.

## Limitaciones y advertencias

- No hay evaluación pareada de capacidad que demuestre que el bucle mejora la calidad; el autor lo reconoce explícitamente.
- La mejora de eficiencia reportada (3,7 % menos tokens) procede de un único caso de reparación de código con la variante Q4, no de esta Q3.
- El modo de pensamiento (etiquetas think) no está evaluado en esta versión Q3.
- La decodificación especulativa MTP está desactivada y el bloque MTP incluido en el archivo se ignora al cargar, por lo que no se aprovecha esa aceleración.
- Solo se soportan inglés y chino; no hay cobertura documentada de otros idiomas.
- La precisión OCR es limitada: dígitos de siete segmentos en baja resolución se leyeron incorrectamente (por ejemplo, "31" en lugar del valor real) en todas las variantes probadas.
- El contexto verificado es corto (1.024–2.048 tokens); el comportamiento a contexto largo requiere evaluación separada.
- Requiere el parche de llama.cpp incluido; no funciona con una build estándar sin modificaciones.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- Aunque la licencia es Apache 2.0, el uso comercial del parche y del runtime debería validarse contra los términos del proyecto y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/LOOPED-Qwen4-35B-A3B-3X-UD-Q3_K_XL
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original UD-Q3_K_XL (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección Looped Qwen4-35B-A3B: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Proyector de visión Qwen4 (BF16): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
