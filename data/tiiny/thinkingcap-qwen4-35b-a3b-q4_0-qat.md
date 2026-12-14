# Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT

## Resumen

ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT es un checkpoint derivado del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario Tiiny en Hugging Face. Combina dos linajes: por un lado, la variante ThinkingCap de BottleCap AI, orientada a razonamiento token-eficiente; por otro, un checkpoint propio entrenado con quantization-aware training (QAT) para alinear los pesos con cuantización pura Q4_0. El resultado se obtiene mediante task arithmetic sin reentrenamiento, transfiriendo únicamente los deltas de 310 tensores lineales no-expertos sobre el checkpoint QAT.

El modelo es un Mixture-of-Experts (MoE) de arquitectura Qwen4, con atención dispersa nativa (QSA), capas de atención lineal GDN y un encoder de visión multimodal, lo que lo sitúa en la categoría image-text-to-text. Su propuesta de valor es doble: preservar el modo de razonamiento conciso de ThinkingCap (menos tokens de salida) y, a la vez, mantener la geometría de error de cuantización Q4_0 pura sin recurrir a fallbacks de precisión mixta Q6_K/Q8_0 en ninguna capa lineal, experto MoE o lm_head.

Es relevante porque demuestra que es posible fusionar una mejora de comportamiento (eficiencia de tokens) con un esquema de cuantización agresivo de 4 bits sin degradar significativamente la precisión: en MMLU-Pro el checkpoint merged alcanza 82,36 % frente al 83,79 % en BF16, y elimina el 76,2 % del bloat de tokens que introduce la cuantización post-entrenamiento ingenua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Qwen Sparse Attention (QSA), atención lineal GDN y encoder de visión multimodal |
| Parametros totales | 55.964.637.075 (según metadatos del Hub); denominación comercial 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 pura (group_size=32, escala FP16, 4 bits con signo [-8, 7]); pesos distribuidos en BF16 safetensors para cuantizar posteriormente; GGUF Q4_0 preconvertido disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF Q4_0 en repositorio separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados, atención dispersa Qwen Sparse Attention (QSA) con submódulos indexer, capas de atención lineal GDN (gated delta network) y un encoder de visión multimodal conservado en BF16. ThinkingCap modifica 310 tensores lineales no-expertos (proyecciones q/k/v/o de QSA, in_proj_qkv/z/b/a/out_proj de GDN y gate/up/down del experto compartido) para inducir un razonamiento más conciso.

La construcción del checkpoint es un ejercicio de task arithmetic sin entrenamiento: se calcula el delta entre ThinkingCap y el modelo base Qwen4-35B-A3B en FP32, se suma (con alpha = 1.0) sobre el checkpoint QAT de Tiiny y se reconvierte a BF16. Los 1.125 tensores restantes (256 expertos enrutados, routers, shared_expert_gate, embed_tokens, lm_head, indexer de QSA, normas y encoder de visión) permanecen idénticos bit a bit al checkpoint QAT. El coseno entre los deltas de ThinkingCap y QAT es de 0,000677, prácticamente ortogonal, lo que explica que la geometría del error de cuantización Q4_0 se preserve hasta el sexto decimal (L2 relativa de 0,104650 en ambos casos). El checkpoint QAT subyacente fue entrenado con quantization-aware training para alinear los pesos con el esquema Q4_0 puro.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text gracias al encoder de visión preservado.
- Modo de razonamiento conciso (thinking token-eficiente) heredado de ThinkingCap, con reducción del número de tokens de salida frente al modelo base.
- Razonamiento multi-paso con esfuerzo de razonamiento configurable (reasoning_effort=high en las evaluaciones).
- Capacidades de código y matemáticas, evidenciadas por los resultados en las asignaturas de Computer Science y Math de MMLU-Pro (89 % y 95 % respectivamente en QAT merged).
- Cuantización nativa Q4_0 pura sin fallback de precisión mixta, lo que permite despliegue weight-only de 4 bits en todas las capas lineales.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de razonamiento en hardware limitado: al estar alineado con Q4_0 pura, el modelo puede servirse con pesos de 4 bits sin capas en Q6_K/Q8_0, reduciendo la huella de memoria aproximadamente a una cuarta parte respecto a BF16 y permitiendo ejecutar un MoE de 55,9B parámetros totales en GPUs de gama alta consumer con suficiente VRAM.
- Asistentes con razonamiento extenso y coste controlado: el modo token-eficiente de ThinkingCap reduce los tokens de salida (970 de media en MMLU-Pro frente a 1.161 en PTQ), lo que abarata pipelines de razonamiento largo en producción por facturación por token.
- Análisis de documentos e imágenes: el pipeline image-text-to-text con encoder de visión preservado permite tareas de comprensión de capturas, gráficos o documentos escaneados junto a razonamiento textual.
- Evaluación académica y benchmarks de razonamiento: sus resultados publicados en MMLU-Pro (14 asignaturas, 1.400 preguntas) lo hacen útil como referencia para estudiar el impacto de la cuantización QAT en modelos MoE.
- Investigación en técnicas de fusión de pesos: el método de task arithmetic con deltas casi ortogonales sirve como caso de estudio reproducible para combinar adaptaciones de comportamiento con checkpoints cuantizados.
- Generación de código asistida con presupuesto de tokens ajustado: el rendimiento en Computer Science (89 % en QAT merged) y el control de longitud de razonamiento lo hacen apto para autocompletado y revisión de código en entornos con latencia y coste acotados.
- Despliegue en llama.cpp/Ollama: la disponibilidad de un GGUF Q4_0 preconvertido facilita la integración en herramientas de inferencia local sin necesidad de recuantizar.

## Benchmarks y rendimiento

Evaluación en MMLU-Pro (1.400 preguntas, 14 asignaturas × 100, 0-shot, reasoning_effort=high, temperature=1.0, top_p=0.95, top_k=20, max_tokens=16384, seed=42):

| Modelo | Precision | MMLU-Pro Acc. | Delta vs BF16 | Tokens salida medios | Sobrecoste de tokens vs BF16 | Acuerdo pareado con BF16 |
|---|---|---:|---:|---:|---:|---:|
| ThinkingCap-Qwen4-35B-A3B | BF16 (referencia) | 83,79 % | — | 910,9 | — | 100,00 % |
| ThinkingCap-Qwen4-35B-A3B | PTQ Q4_0 pura | 82,00 % | -1,79 pp | 1.161,1 | +27,5 % (+250,2 tok) | 89,21 % |
| ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT | QAT merged Q4_0 pura | 82,36 % | -1,43 pp (+0,36 pp vs PTQ) | 970,4 | +6,5 % (76,2 % del bloat eliminado) | 89,64 % |

Desglose por asignatura (selección): Biology 91 %, Chemistry 88 %, Computer Science 89 %, Economics 91 %, Engineering 84 %, Health 80 %, History 71 %, Law 66 %, Math 95 %, Philosophy 74 %, Physics 91 %, Psychology 82 %. El checkpoint QAT merged recupera Health de 71 % a 80 % respecto a PTQ y mejora Computer Science en +5 pp frente a BF16.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_0 pura: aproximadamente 28-30 GB para los pesos del modelo de lenguaje (55,9B parámetros a ~4,5 bits efectivos), más overhead de contexto y del encoder de visión.
- En BF16, los pesos requieren del orden de 112 GB, lo que exige múltiples GPUs o nodos con memoria agregada.
- GPU recomendadas para Q4_0: una RTX 4090 (24 GB) queda justa y probablemente requiera offload parcial a CPU; una RTX 6000 Ada, L40S o A100 40 GB permiten alojar los pesos con margen; H100 80 GB ofrece holgura para contexto largo y visión.
- Cabe en GPU consumer de gama alta solo con cuantización Q4_0 y posible offload; no cabe en GPUs de 8-16 GB sin técnicas agresivas de offload.
- Opciones de despliegue: llama.cpp y Ollama mediante el GGUF Q4_0 preconvertido; vLLM y TGI para serving con pesos weight-only Q4_0 (sujeto a soporte del esquema puro en cada backend).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT | 55,9B totales / 3B activos | no disponible | 82,36 % (Q4_0 pura) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| ThinkingCap-Qwen4-35B-A3B (BF16) | 55,9B totales / 3B activos | no disponible | 83,79 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16) | 55,9B totales / 3B activos | no disponible | no disponible (1.303 tokens medios de salida en la evaluación) | Apache 2.0 | Hugging Face |
| Tiiny/Qwen4-35B-A3B-Q4_0-QAT | 55,9B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint se construye mediante task arithmetic sin reentrenamiento; no hay garantía formal de que el comportamiento ThinkingCap se preserve íntegramente tras la fusión, más allá de la evidencia empírica en MMLU-Pro.
- La evaluación publicada se limita a MMLU-Pro y a una medición de alineación de vocabulario completo; no hay benchmarks de HumanEval, GSM8K, visión ni agentes en la información disponible.
- La cuantización Q4_0 pura introduce una degradación de precisión de -1,43 pp frente a BF16 en MMLU-Pro, con caídas notables en Philosophy (-7 pp) y Other (-6 pp) respecto a BF16.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; se recomienda evaluar en el dominio de despliegue.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen4-35B-A3B, que conviene revisar.
- El despliegue con Q4_0 pura requiere backends que soporten el esquema sin fallback de precisión mixta; no todos los servidores lo garantizan.
- El tamaño del repositorio (111,9 GB) y los 55,9B parámetros totales implican requisitos de almacenamiento y memoria considerables incluso en 4 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT
- GGUF Q4_0 preconvertido: https://huggingface.co/Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Checkpoint QAT base: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT
- Modelo base ThinkingCap: https://huggingface.co/BottleCapAI/ThinkingCap-Qwen4-35B-A3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
