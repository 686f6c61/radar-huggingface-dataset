# yoshitomo-matsubara/matt-repro-gemma-3-4b-de

## Resumen

Este repositorio contiene los artefactos finales de una reproducción independiente del método MATT (transferencia de tokenizador con destilación) aplicado a Gemma 3 4B PT para adaptarlo al alemán. Lo desarrolla yoshitomo-matsubara como artefacto abierto asociado a un artículo (arXiv:2510.21954) presentado en NeurIPS 2026, y su interés radica en que documenta de forma verificable cómo transferir un tokenizador alemán sobre un transformer congelado y producir checkpoints funcionales sin reentrenar el modelo base.

El transformer original permanece congelado: los archivos publicados preservan el tokenizador objetivo, las configuraciones y todos los bytes necesarios para reconstruir los shards finales del modelo a partir de los tensores fuente fijados por revisión. Se trata de un formato de archivo que ahorra espacio, no de una cuantización, y los hashes de los shards restaurados se comprueban contra las exportaciones originales.

El repositorio incluye tres variantes: FOCUS (inicialización), MATT (entrenamiento AIM, 60,01 minutos en H100) y Token Distillation (56,11 minutos en H100). Son exportaciones finales de una reconstrucción escalada, no los checkpoints oficiales del artículo, y el tokenizador alemán reconstruido tiene 330.803 entradas frente a las 325.863 del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-4b-pt), con tokenizador alemán transferido |
| Parametros totales | 4B (heredados del modelo base Gemma 3 4B PT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los archivos son un formato portable que ahorra espacio, no cuantización) |
| Idiomas soportados | de, en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors restaurados desde archivos tar.gz portables; script portable_weights.py para la reconstrucción |
| Tamano del repo | 0,9 GB |
| Modelo base | google/gemma-3-4b-pt |
| Vocabulario del tokenizador | 330.803 entradas (reconstruido; el paper reporta 325.863) |
| Revision del mirror base | unsloth/gemma-3-4b-pt, revision 52aba93981c6ad7712b030eb6dd496ece1d279d6 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 4B PT, un transformer decoder-only de 4.000 millones de parámetros cuyo transformer se mantiene congelado durante toda la reproducción. La innovación del trabajo no está en la arquitectura sino en el procedimiento: se transfiere un tokenizador alemán y se ajustan únicamente las filas de embedding de entrada y salida añadidas, junto con los componentes necesarios para que el modelo opere con el nuevo vocabulario. El repositorio documenta el alias de ID del tokenizador observado y las limitaciones exactas del protocolo.

Se publican tres checkpoints con presupuestos de entrenamiento distintos en H100: FOCUS (inicialización), MATT con entrenamiento AIM (60,01 minutos) y Token Distillation (56,11 minutos). Los archivos contienen pesos finales del modelo, no estados del optimizador, por lo que sirven para inferencia e inicialización desde cero, pero no para reanudar el entrenamiento de forma exacta. La restauración descarga los tensores congelados del mirror fijado de Gemma 3 4B PT y reconstruye los shards, verificando sus hashes; se necesitan aproximadamente 16 GB libres si se descarga la base y se restaura un modelo.

## Capacidades

- Generación de texto en alemán e inglés sobre la base de Gemma 3 4B PT.
- Traducción bidireccional en→de y de→en (evaluada con BLEU sobre muestras).
- Razonamiento de opción múltiple en alemán (precisión media reportada por checkpoint).
- Capacidades heredadas del modelo base Gemma 3 4B PT (no documentadas de forma específica en esta model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en transferencia de tokenizadores: reproducir el experimento MATT sobre Gemma 3 4B PT para validar los resultados del artículo con los presupuestos y protocolos documentados, usando los archivos portables y el script de restauración.
- Evaluación comparativa de métodos de adaptación lingüística: contrastar FOCUS, MATT y Token Distillation con las métricas publicadas (precisión de opción múltiple y BLEU en→de / de→en) para decidir qué enfoque conviene en un pipeline propio.
- Traducción automática de bajo coste computacional: el checkpoint de Token Distillation alcanza 22,98 BLEU en de→en con solo 56,11 minutos de entrenamiento en H100, adecuado para prototipos de traducción en dominios acotados.
- Generación de texto en alemán con recursos limitados: al partir de un modelo de 4B parámetros, puede desplegarse en una sola GPU para tareas de redacción, resumen o clasificación en alemán.
- Auditoría de artefactos científicos: verificar hashes SHA-256 y la reconstrucción de shards para comprobar la integridad de una reproducción publicada, útil en revisión por pares y en trabajos de replicabilidad.
- Base para ajuste fino posterior en alemán: los pesos restaurados sirven como inicialización para un fine-tuning específico de dominio, dado que el repositorio incluye pesos finales y no estados del optimizador.
- Docencia sobre tokenización multilingüe: ilustrar cómo cambia el vocabulario y qué filas de embedding se modifican al transferir un tokenizador, con un caso real y reproducible.

## Benchmarks y rendimiento

| Checkpoint | Entrenamiento | Precisión media en opción múltiple | BLEU en→de (muestreado) | BLEU de→en (muestreado) |
|---|---|---:|---:|---:|
| focus-portable-weights.tar.gz | Inicialización FOCUS | 51,06% | 6,84 | 21,66 |
| matt-portable-weights.tar.gz | AIM, 60,01 min en H100 | 58,86% | 9,01 | 21,11 |
| td-portable-weights.tar.gz | Token Distillation, 56,11 min en H100 | 60,97% | 6,25 | 22,98 |

Estos resultados corresponden a la reconstrucción escalada, no a los checkpoints oficiales del paper; los conjuntos de evaluación y los presupuestos difieren, y el tokenizador reconstruido tiene 330.803 entradas frente a 325.863 en el artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 4B parámetros en precisión de 16 bits se requiere del orden de 8-10 GB, y menos con cuantización, pero el repositorio no publica cifras.
- GPU recomendadas: H100 para el entrenamiento reportado (60,01 y 56,11 minutos por checkpoint); para inferencia no se especifican modelos concretos.
- GPU de consumo: no se confirma compatibilidad; un modelo de 4B puede caber en GPUs de consumo con suficiente VRAM, pero no hay datos publicados en la información disponible.
- Espacio en disco: aproximadamente 16 GB libres si se descarga la base y se restaura un modelo.
- Opciones de despliegue: carga mediante `AutoModelForCausalLM.from_pretrained` y `AutoTokenizer.from_pretrained` sobre el directorio restaurado (no sobre la raíz del repositorio); vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| matt-repro-gemma-3-4b-de (MATT) | 4B | no disponible | de, en | gemma | Hugging Face, requiere restauración |
| google/gemma-3-4b-pt | 4B | no disponible | multilingüe (según modelo base) | gemma | Hugging Face |
| Modelos alemanes específicos de tamaño similar | no disponible | no disponible | de | no disponible | no disponible |

La comparación con alternativas alemanas de tamaño comparable no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el tokenizador alemán transferido y los ajustes de embedding, con métricas de opción múltiple y BLEU publicadas para los tres checkpoints.

## Limitaciones y advertencias

- Los checkpoints son exportaciones de una reconstrucción escalada, no los checkpoints oficiales del paper; los resultados no son directamente comparables con los del artículo.
- El tokenizador reconstruido tiene 330.803 entradas frente a 325.863 en el paper, y los conjuntos de evaluación y presupuestos difieren.
- El checkpoint de seguimiento de Token Distillation no se recuperó y no está incluido.
- Los archivos contienen pesos finales, no estados del optimizador: no permiten reanudar el entrenamiento de forma exacta.
- La restauración requiere descargar tensores de un mirror fijado de Gemma 3 4B PT y verificar hashes; se necesitan unos 16 GB libres.
- El transformer original está congelado, por lo que la adaptación al alemán se limita al tokenizador y a las filas de embedding modificadas.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, aunque son inherentes a un modelo de 4B parámetros.
- Uso comercial sujeto a los Gemma Terms of Use; la sección 3.2 impone restricciones a los artefactos modificados. El vocabulario del tokenizador y las filas de embedding añadidas fueron modificados para esta reproducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/matt-repro-gemma-3-4b-de
- Space de resultados y explicación: https://huggingface.co/spaces/yoshitomo-matsubara/matt-repro-2510.21954
- Traza del agente: https://huggingface.co/datasets/yoshitomo-matsubara/matt-repro-agent-trace
- Artículo: https://arxiv.org/abs/2510.21954
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Mirror fijado del modelo base: https://huggingface.co/unsloth/gemma-3-4b-pt
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
