# semihbceylan/SBC-Bilge-9B-Instruct-MLX-3bit

## Resumen

SBC-Bilge-9B-Instruct-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo de chat en turco SBC-Bilge-9B-Instruct, publicado por el usuario semihbceylan en Hugging Face. El modelo base procede a su vez de Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM, y esta variante está pensada para ejecutarse en dispositivos Apple con poca memoria unificada (Mac y, potencialmente, iPhone).

El repositorio ocupa 4,2 GB y emplea una mezcla de precisión `mixed_3_4` (3 bits para la mayoría de pesos y 4 bits para algunas capas sensibles y la capa de salida, con tamaño de grupo 64 y una media de 3,69 bits), en la que el redondeo se ha ponderado con una imatrix calculada sobre texto de la Wikipedia en turco. Según el autor, esto rebaja la perplexity en Wikipedia turca de 21,35 a 17,76 respecto a una conversión MLX estándar del mismo tamaño.

Su relevancia es acotada: es una build comunitaria, sin vínculo ni aval de TÜBİTAK BİLGEM, con cero descargas y cero likes en el momento de la consulta, y el propio autor advierte de una pérdida de calidad perceptible frente a la versión GGUF Q4_K_M. Resulta útil únicamente como opción de mínimos recursos para inferencia local de un modelo conversacional en turco en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `qwen3` en los tags del repositorio) |
| Parametros totales | no disponible (el nombre indica 9B; el dato de recuento de parámetros no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits con mezcla `mixed_3_4` (algunas capas sensibles y la capa de salida en 4 bits), grupo 64, media de 3,69 bits, redondeo ponderado con imatrix de Wikipedia turca |
| Idiomas soportados | turco (`tr`) |
| Licencia | otra: Bilge Community License 1.0 (`bilge-community-1.0`) más Acceptable Use Policy |
| Formato de pesos | MLX (safetensors), librería `mlx` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. Los tags del repositorio incluyen `qwen3`, lo que sugiere una arquitectura de la familia Qwen 3, pero no hay confirmación explícita en la model card. El tamaño declarado en el nombre es 9B y el modelo no se presenta como mezcla de expertos.

Lo que sí documenta el autor es el proceso de cuantización posterior: los pesos se almacenan en 3 bits salvo un subconjunto de capas sensibles y la capa de salida, que se mantienen en 4 bits, con tamaño de grupo 64 y una media resultante de 3,69 bits. El redondeo se ponderó mediante una imatrix calculada sobre texto de la Wikipedia en turco, lo que redujo la perplexity de 21,35 a 17,76 frente a una conversión MLX estándar equivalente. El formato de archivo es el estándar de MLX. No hay datos sobre el entrenamiento del base (número de tokens, composición del dataset, RLHF/DPO) ni sobre el ajuste de instrucciones del modelo SBC-Bilge-9B-Instruct.

## Capacidades

- Generación de texto y chat conversacional en turco, orientado a instrucciones.
- Conversaciones multiturno mediante una interfaz de chat (`mlx_lm.chat`).
- Inferencia local en Apple Silicon a través de la librería `mlx-lm`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara turco; el resto de idiomas no está soportado de forma documentada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en un Mac con poca memoria: el modelo cabe en 4,2 GB de disco y consume como máximo unos 4,8 GB de memoria en conversaciones cortas según el autor, lo que permite chats en turco sin conexión en equipos Apple Silicon básicos.
- Prototipado rápido de aplicaciones de chat en turco en escritorio: con `mlx_lm.chat` se obtiene una interfaz conversacional funcional en pocos minutos, sin infraestructura de GPU dedicada.
- Pruebas de evaluación y comparación de cuantizaciones: sirve como referencia de 3 bits frente a la versión GGUF Q4_K_M y frente a la conversión MLX estándar, con la perplexity en Wikipedia turca como métrica objetiva.
- Generación de texto offline en entornos sin conectividad: el formato MLX local permite ejecutar el modelo en una máquina personal sin depender de APIs en la nube.
- Filtrado o resumen preliminar de textos en turco donde la latencia baja importa más que la fidelidad máxima: aproximadamente 25 token/s en un M4, adecuado para tareas de bajo coste computacional.
- Experimentación educativa sobre cuantización y formatos MLX: el repositorio documenta número de bits, tamaño de grupo y uso de imatrix, lo que lo convierte en un ejemplo reproducible de flujo de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato cuantitativo reportado es la perplexity en texto de la Wikipedia en turco: 17,76 frente a 21,35 de una conversión MLX estándar del mismo tamaño.

## Requisitos de hardware

- Memoria: el repositorio ocupa 4,2 GB y el autor reporta un uso máximo de aproximadamente 4,8 GB de memoria en conversaciones cortas en un Mac.
- GPU Apple Silicon: entorno objetivo; el autor cita aproximadamente 25 token/s en un M4.
- iPhone: no probado según la model card; en dispositivos con 8 GB de RAM la memoria queda en el límite.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable, el formato MLX está orientado a Apple Silicon.
- Despliegue: `mlx-lm` (`pip install mlx-lm`, `mlx_lm.chat --model semihbceylan/SBC-Bilge-9B-Instruct-MLX-3bit`). vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados para este formato.
- Latencia y throughput: único dato disponible, aproximadamente 25 token/s en Apple M4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SBC-Bilge-9B-Instruct-MLX-3bit | 9B (según nombre; no verificado) | no disponible | 3 bits MLX, media 3,69 bits | Bilge Community License 1.0 | Hugging Face, 0 descargas |
| SBC-Bilge-9B-Instruct-GGUF (Q4_K_M) | 9B (según nombre) | no disponible | 4 bits GGUF | Bilge Community License 1.0 | Hugging Face |
| SBC-Bilge-9B-Instruct | 9B (según nombre) | no disponible | pesos sin cuantizar | Bilge Community License 1.0 | Hugging Face |
| Bilge-9B-Base (TÜBİTAK BİLGEM) | no disponible | no disponible | no disponible | licencia de BİLGEM | Hugging Face |

Comparación de rendimiento: no disponible salvo la perplexity en Wikipedia turca de esta variante (17,76) frente a una conversión MLX estándar de 3 bits (21,35).

## Limitaciones y advertencias

- Pérdida de calidad notablemente superior a la de una cuantización de 4 bits; el propio autor recomienda la versión GGUF Q4_K_M si la memoria lo permite.
- No probado en iPhone; en dispositivos con 8 GB de RAM el consumo de memoria queda en el borde.
- Modelo monolingüe declarado en turco; no hay garantía de funcionamiento en castellano ni en otros idiomas.
- Licencia de tipo `other` (Bilge Community License 1.0) con Acceptable Use Policy: es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial o redistribución.
- Es una build comunitaria independiente, sin vínculo ni aprobación de TÜBİTAK BİLGEM, lo que implica ausencia de soporte oficial.
- Sin datos sobre la ventana de contexto, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Riesgo de alucinación no evaluado en la documentación; al tratarse de un modelo de 9B en 3 bits y de un dominio lingüístico minoritario, la fiabilidad factual debe verificarse en producción.
- Repositorio sin descargas ni likes registrados en el momento de la consulta, lo que limita la evidencia externa sobre su comportamiento real.
- Formato MLX restringe el despliegue a Apple Silicon; no es directamente utilizable en entornos con GPUs NVIDIA o AMD sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-MLX-3bit
- Modelo del que deriva: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct
- Versión GGUF Q4_K_M: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
