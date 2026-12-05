# solfird/Olala-v1.0-mini-7A1B-NVFP4-experts

## Resumen

Olala-v1.0-mini-7A1B-NVFP4-experts es una cuantización del modelo Olala-v1.0-mini-7A1B de OVHcloud, publicada por solfird. Se trata de un modelo de lenguaje de arquitectura híbrida (mixture-of-experts con componentes tipo Mamba) en el que únicamente los expertos enrutados se almacenan en NVFP4, un formato de coma flotante de 4 bits, mientras que el resto de tensores permanecen en bf16. El resultado es un checkpoint de 5,77 GB frente a los 13,58 GB del original, con un promedio de 6,8 bits por peso.

La relevancia de esta ficha radica en que OVHcloud no publica ningún fichero oficial de 4 bits: su tarjeta GGUF documenta que retiraron un Q4_K_M por pérdida de calidad y recomiendan Q5_K_M. Este trabajo de solfird explora si una cuantización selectiva de los expertos puede reducir el tamaño sin incurrir en la degradación observada en las recetas de 4 bits convencionales, y lo contrasta con bf16, FP8 y el Q5_K_M oficial.

El modelo conserva la licencia Apache 2.0 del original y está pensado para servir en vLLM mediante el fork de OVHcloud y un parche de cargador incluido en el repositorio. La información disponible sobre idiomas, datos de entrenamiento y benchmarks del modelo base es limitada; los datos de rendimiento que se ofrecen corresponden a la comparación de cuantizaciones realizada por el autor de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mixture-of-experts y componentes Mamba (según tags del repositorio) |
| Parametros totales | 6.773.124.144 (6,77 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; resto en bf16; promedio de 6,8 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), dos shards; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Olala-v1.0-mini-7A1B emplea una arquitectura híbrida que combina bloques de mezcla de expertos con capas de tipo Mamba, según los tags del repositorio (`mixture-of-experts`, `mamba`, `hybrid`). La cuantización aquí descrita no altera la arquitectura: solo modifica el formato de almacenamiento de los expertos enrutados, que pasan a NVFP4, mientras que el router, las capas de atención, las capas Mamba y el resto de tensores se mantienen en bf16. El checkpoint resultante ocupa 5,77 GB y promedia 6,8 bits por peso contando todos los tensores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. El autor de la cuantización documenta el proceso de compresión en un informe técnico (Solfird AI Technical Report 2026-04) con datos, logs y código públicos, pero no detalla el entrenamiento original de OVHcloud. La innovación técnica destacable es precisamente la estrategia de cuantización selectiva: mantener en bf16 los tensores sensibles y comprimir solo los expertos, lo que según el autor evita la degradación que OVHcloud observó en su Q4_K_M retirado.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y matemáticas: el informe reporta resultados en AIME 2025, lo que indica capacidad de resolución de problemas matemáticos competitivos.
- Seguimiento de instrucciones: se evalúa con IFEval, con una ventaja de 2,8 puntos frente al Q5_K_M de OVHcloud.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (visión, audio, modo thinking): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en producción con vLLM bajo carga concurrente: el modelo sirve entre 1,21 y 1,42 veces los tokens por segundo de bf16 cuando hay 16 o más peticiones simultáneas, por lo que es adecuado para servicios de generación de texto con tráfico agregado en una sola GPU de 32 GB.
- Servicio de chat y atención al cliente: al ser un modelo conversacional con licencia Apache 2.0, puede integrarse en backends de diálogo multi-turno; la ventana de contexto concreta no está documentada y debe verificarse antes de fijar la política de truncado.
- Evaluación de matemáticas y razonamiento: sus resultados en AIME 2025 lo hacen utilizable en pipelines de verificación de soluciones y generación de explicaciones paso a paso, aunque conviene validar la precisión con el conjunto de evaluación propio.
- Sustitución de despliegues bf16 con restricciones de VRAM: al ocupar 5,77 GB frente a 13,58 GB, permite ejecutar el modelo en tarjetas consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) o en GPUs profesionales de 32 GB con margen para el KV cache.
- Generación de código e instrucciones estructuradas: el rendimiento en IFEval sugiere utilidad en tareas de formato estricto, como extracción de campos o generación de JSON, aunque no hay datos específicos de HumanEval en la información disponible.
- Investigación sobre cuantización: el checkpoint y el repositorio público de datos y logs sirven como referencia reproducible para estudiar el impacto de NVFP4 en expertos enrutados frente a FP8 y GGUF Q5_K_M.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la comparación de cuantizaciones del autor (media de cinco tareas, en porcentaje de precisión):

| Build | Tamano (GB) | Bits por peso | Precision media (%) | Diferencia vs esta build (pp, IC 95%) | Throughput vs bf16 (vLLM) |
|---|---|---|---|---|---|
| bf16 (referencia) | 13,58 | 16,0 | 73,5 | -1,6 (-3,3 a -0,0) | 1,00 |
| FP8 online (vLLM) | 13,58 | 16,0 | 73,3 | -1,5 (-3,5 a +0,3) | 1,15 a 1,24 |
| FP8 offline (vLLM) | 8,38 | 9,9 | 72,5 | -0,7 (-2,7 a +1,3) | 1,13 a 1,23 |
| Esta build (NVFP4 experts) | 5,77 | 6,8 | 71,8 | referencia | 1,21 a 1,42 |
| OVH Q5_K_M (llama.cpp) | 5,99 | 7,1 | 72,2 | -0,4 (-2,5 a +1,7) | otro motor |
| Q4_K_M stand-in (llama.cpp) | 5,69 | 6,7 | 69,3 | +2,5 (+0,2 a +4,8) | otro motor |

Resultados por tarea destacados en el informe: ventaja de 10,0 puntos en AIME 2025 (+1,3 a +19,3) frente al Q4_K_M stand-in, y de 2,8 puntos en IFEval (+0,2 a +5,4) frente al Q5_K_M de OVHcloud. Con una sola petición simultánea, esta build rinde a 0,94 veces la velocidad de bf16. No se han publicado resultados de benchmarks del modelo base frente a otros modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 5,77 GB; con overhead de runtime y KV cache, un despliegue en vLLM requiere aproximadamente 8-12 GB según longitud de contexto y número de peticiones concurrentes (estimación, no dato del autor).
- GPU probada: una RTX PRO 4500 Blackwell con 32 GB, único hardware validado por el autor.
- GPU recomendadas: RTX PRO 4500 Blackwell (validada); por tamaño, cabría en RTX 4090 (24 GB), L40S (48 GB), A100 (40/80 GB) y H100 (80 GB), aunque el autor no las ha probado.
- Cabe en GPU consumer: sí, previsiblemente en RTX 4090 y RTX 3090 de 24 GB, siempre que el stack de inferencia soporte NVFP4; no verificado.
- Opciones de despliegue: vLLM mediante el fork de OVHcloud (imagen `ovhaillm/olala-vllm:ebbadef53`) con el parche `olala-quant-loader.patch` incluido en el repositorio. Otros stacks (llama.cpp, Ollama, TGI) no están soportados ni probados para este checkpoint.
- Latencia y throughput: 1,21-1,42x tokens/s frente a bf16 con 16 o más peticiones concurrentes; 0,94x con una sola petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (5 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (NVFP4 experts) | 6,77 B | no disponible | 71,8 % | Apache 2.0 | Hugging Face, vLLM con parche |
| Olala-v1.0-mini-7A1B bf16 (OVHcloud) | 6,77 B | no disponible | 73,5 % | Apache 2.0 | Hugging Face |
| Olala-v1.0-mini-7A1B Q5_K_M (OVHcloud) | 6,77 B | no disponible | 72,2 % | Apache 2.0 | Hugging Face, llama.cpp |
| Olala-v1.0-mini-7A1B FP8 offline | 6,77 B | no disponible | 72,5 % | Apache 2.0 | Generado por el autor con vLLM |

No se dispone de comparación con modelos de otros desarrolladores de tamaño o tarea equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Precisión inferior a bf16: 1,6 puntos por debajo de media en cinco tareas, con un intervalo de confianza que no cruza cero.
- FP8 ofrece mejor fidelidad: las builds FP8 quedan a 0,1 y 0,9 puntos de bf16, frente a 1,6 de esta build, aunque el test no las separa estadísticamente.
- No es un fichero de 4 bits global: los expertos son de 4 bits pero el resto es bf16, con un promedio de 6,8 bits por peso; la reducción real de tamaño es del 58 % frente a bf16, no del 75 %.
- Rendimiento inferior con una sola petición: 0,94x frente a bf16, por lo que no es adecuada para cargas de baja concurrencia.
- Dependencia de un stack específico: requiere el fork de vLLM de OVHcloud y un parche de cargador; no funciona en llama.cpp, Ollama ni TGI según la información disponible.
- Comparaciones entre motores: las cifras frente a Q5_K_M y Q4_K_M cruzan motores de inferencia (vLLM frente a llama.cpp) y el Q4_K_M es una reconstrucción del autor, no el fichero oficial retirado por OVHcloud.
- Sin corrección por comparaciones múltiples: la ventaja en IFEval es una de diez comparaciones por tarea y no se corrigió por ello.
- Idiomas y sesgos: no se declaran idiomas soportados ni se documentan sesgos conocidos; riesgo de alucinación no cuantificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el fork de vLLM deben verificarse por separado en cuanto a sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solfird/Olala-v1.0-mini-7A1B-NVFP4-experts
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24443547
- Repositorio de datos, logs y código: https://github.com/solfird/olala-quantization
