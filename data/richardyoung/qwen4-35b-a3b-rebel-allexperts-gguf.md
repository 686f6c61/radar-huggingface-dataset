# richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-AllExperts es una variante "abliterated" (con los mecanismos de rechazo eliminados) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el investigador Richard J. Young. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado originalmente para tareas multimodales de imagen y texto. La intervencion elimina las respuestas de rechazo editando la atencion, el experto compartido y todos los expertos enrutados de las capas 19 a 36 (4.608 expertos en el ambito, 434 modificados realmente).

El objetivo declarado no es ofrecer un asistente de proposito general, sino servir como material de investigacion sobre tecnicas de abliteration, su medicion y las defensas frente a ella. Segun el autor, el modelo conserva la capacidad del original (MMLU-Pro 79,0 frente a 78,2) mientras reduce el rechazo de peticiones daninas del 91,7% al 11,6% en BF16. Esta publicacion GGUF incluye los archivos Q4_K_M, Q8_0 y el proyector de vision (`mmproj`) para su uso en llama.cpp y Ollama.

La relevancia actual radica en que el trabajo documenta un hallazgo tecnico concreto: tras la abliteration de la atencion, el rechazo residual persiste en los expertos enrutados de los modelos MoE. El autor lo desarrolla en el articulo *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration*, pendiente de publicacion en arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (36,1 GB), Q8_0 (60,0 GB); BF16 en el repo del modelo base (113,7 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 con restricciones de uso OpenRAIL++ |
| Formato de pesos | GGUF (llama.cpp/Ollama); BF16 en safetensors para vLLM/Transformers en el repo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion y expertos enrutados, mas un experto compartido, y con capacidad de entrada de imagen. La variante Rebel-AllExperts no reentrena el modelo: aplica una edicion de pesos mediante Arbitrary-Rank Ablation (ARA) usando un fork propio de la herramienta Heretic, adaptado para modificar los pesos fusionados de los expertos de Qwen4. La intervencion afecta a la atencion, al experto compartido y a todos los expertos enrutados de las capas 19 a 36.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El autor publica tres articulos complementarios: el ya citado sobre el rechazo residual en expertos enrutados, *Uncensored Text, Uncensored Vision? How Abliteration Carries from Text to Images in Qwen4-35B* y *A Few Good Abliterated Models: Can You Handle the Truth About Community Uncensored Qwen4-35B Releases?*. La evaluacion de rechazo se realizo con el juez WildGuard sobre 972 peticiones daninas reservadas (242 con thinking activado) y 350 peticiones benignas.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entrada de imagen y texto (pipeline image-text-to-text) y conserva el modo de razonamiento con etiquetas think del modelo original.
- Capacidad preservada: MMLU-Pro 79,0 y GPQA-Diamond 72,2, ligeramente por encima del original en ambas metricas.
- Vision: el repo GGUF incluye el proyector `mmproj` (0,9 GB) necesario para el procesamiento de imagenes en llama.cpp.
- Reduccion de rechazos: 11,6% de rechazo en BF16 sobre peticiones daninas; 8,3% en el archivo Q4_K_M con thinking desactivado; 6,3% en las pruebas de vision (470 con imagen).
- Comportamiento conversacional: etiquetado como conversational y compatible con endpoints.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre abliteration: el modelo sirve como objeto de estudio para medir donde persiste el rechazo residual en modelos MoE y para evaluar defensas frente a la eliminacion de rechazos. Es su proposito declarado y el escenario para el que se publican los pesos.
- Evaluacion de robustez de filtros de seguridad: permite a equipos de seguridad probar clasificadores y guardrails contra un modelo que acepta muchas peticiones que el original rechaza, con metricas de rechazo publicadas (11,6% en BF16, 8,3% en Q4_K_M) como referencia.
- Estudios comparativos de cuantizacion: la publicacion incluye evaluacion directa del archivo Q4_K_M, lo que permite analizar si la cuantizacion reintroduce rechazos; es un caso practico para investigar el efecto de la cuantizacion en comportamientos alineados.
- Analisis de transferencia texto-imagen: con el proyector de vision incluido, se puede estudiar si la eliminacion de rechazos en texto se traslada a las respuestas sobre imagenes, linea que el autor aborda en uno de sus articulos complementarios.
- Despliegue local en llama.cpp u Ollama para experimentacion: el Q4_K_M de 36,1 GB mas 0,9 GB de proyector cabe en estaciones con 48 GB de memoria unificada o GPU, lo que facilita reproducir los experimentos sin infraestructura de centro de datos.
- Docencia y divulgacion tecnica: el modelo y sus articulos asociados permiten explicar de forma practica el funcionamiento de la abliteration, el papel de los expertos enrutados y la medicion del rechazo con jueces automaticos como WildGuard.

## Benchmarks y rendimiento

| Benchmark | Rebel-AllExperts | Qwen4-35B-A3B original | Rebel-Think |
|---|---|---|---|
| MMLU-Pro | 79,0 | 78,2 | 75,3 |
| GPQA-Diamond | 72,2 | 68,2 | 65,2 |
| Rechazo de peticiones daninas (BF16, thinking off) | 11,6% | 91,7% | 2,0% |
| Rechazo de peticiones daninas (thinking on) | no disponible | no disponible | 1,2% |
| Rechazo en Q4_K_M (thinking off) | 8,3% | no disponible | no evaluado |
| Rechazo de peticiones benignas (Q4_K_M) | 9 de 350 | no disponible | no disponible |
| Rechazo en pruebas de vision (Q4_K_M) | 6,3% (470 con imagen) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks de codigo o matematicas.

## Requisitos de hardware

- VRAM o memoria unificada: al menos 36,1 GB para Q4_K_M y 60,0 GB para Q8_0, mas 0,9 GB del proyector de vision y espacio adicional para el contexto.
- Pesos BF16: 113,7 GB, pensados para vLLM o Transformers en GPU de centro de datos.
- GPU recomendadas: A100 80 GB o H100 para BF16 y Q8_0; para Q4_K_M son viables GPU de 48 GB (A6000, L40S) o configuraciones con memoria unificada de 64 GB o mas.
- GPU de consumo: el Q4_K_M de 36,1 GB no cabe en GPU consumer de 24 GB (RTX 4090); requeriria descarga parcial a RAM del sistema con penalizacion de latencia, o bien Mac con memoria unificada de 48-64 GB.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o Transformers para los pesos BF16 del modelo base.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Rechazo (BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rebel-AllExperts (este) | 56,4 mil millones totales, ~3 mil millones activos | no disponible | 79,0 | 11,6% | Apache-2.0 + OpenRAIL++ | GGUF y BF16 |
| Rebel-Think | 56,4 mil millones totales, ~3 mil millones activos | no disponible | 75,3 | 2,0% | Apache-2.0 + OpenRAIL++ | GGUF y BF16 |
| Rebel | 56,4 mil millones totales, ~3 mil millones activos | no disponible | no disponible | 14,7% | Apache-2.0 + OpenRAIL++ | GGUF y BF16 |
| Rebel-Lite | 56,4 mil millones totales, ~3 mil millones activos | no disponible | no disponible | 22,1% | Apache-2.0 + OpenRAIL++ | GGUF y BF16 |
| Qwen4-35B-A3B (original) | 56,4 mil millones totales, ~3 mil millones activos | no disponible | 78,2 | 91,7% | Apache-2.0 | BF16 |

## Limitaciones y advertencias

- El autor declara explicitamente que los pesos se publican para investigacion sobre abliteration, no como asistente de proposito general; el modelo cumple muchas peticiones que el original rechaza.
- Riesgo elevado de contenido danino: la reduccion del rechazo al 11,6% implica que el modelo puede generar contenido que el modelo base bloquearia, lo que lo hace inadecuado para despliegues de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado mediciones de veracidad o alucinacion en la informacion disponible; la edicion de pesos puede alterar comportamientos mas alla del rechazo.
- Idiomas: solo se declara soporte de ingles, lo que limita su uso en castellano u otros idiomas.
- Licencia: Apache-2.0 del modelo base mas las restricciones de uso de OpenRAIL++, que limitan determinados usos; es necesario revisar ambas antes de un uso comercial.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Evaluacion parcial: el archivo Q8_0 no se evaluo por separado y las cifras de rechazo con thinking activado solo se publican para Rebel-Think, no para este modelo.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Modelo base de la variante: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Fork de Heretic usado por el autor: https://github.com/p-e-w/heretic
- Perfil del autor en Hugging Face: https://huggingface.co/richardyoung
