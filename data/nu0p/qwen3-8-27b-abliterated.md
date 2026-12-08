# Nu0p/Qwen3.8-27B-Abliterated

## Resumen

Qwen3.8-27B-Abliterated es una variante del modelo multimodal Qwen/Qwen3.8-27B publicada por el usuario Nu0p en Hugging Face. Se trata de una edicion de pesos ("abliteration") que elimina la mayor parte del comportamiento de rechazo del modelo original mediante una ablacion direccional sobre las proyecciones residuales, sin reentrenamiento ni cuantizacion adicional. El resultado conserva la arquitectura, el tokenizador, la torre de vision y la cabeza MTP del modelo base, con pesos completos en bfloat16.

La innovacion principal es la proteccion explicita de la honestidad: antes de aplicar la edicion, se proyecta fuera de cada direccion de rechazo una direccion de "no lo se" calculada con preguntas sin respuesta posible. De este modo, el modelo deja de rechazar peticiones que antes evitaba pero mantiene la capacidad de abstenerse cuando no sabe algo, evitando que la eliminacion de rechazos derive en invencion de hechos.

El modelo es relevante para quienes necesitan un modelo multimodal de ~27B sin filtros de rechazo para investigacion sobre alineacion, evaluacion de robustez o aplicaciones donde el modelo base resulta demasiado restrictivo. La licencia Apache 2.0 permite uso comercial, aunque el autor advierte de la responsabilidad del usuario sobre el contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision, atencion lineal y cabeza MTP (multi-token prediction); derivada de Qwen3.8-27B |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el repo principal; GGUF disponible en repo separado (Nu0p/Qwen3.8-27B-Abliterated-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer multimodal con torre de vision, atencion lineal en parte de las capas y una cabeza de prediccion multi-token (MTP). El autor confirma que se incluyen la torre de vision, la cabeza MTP, los procesadores y la plantilla de chat del modelo original, sin cambios estructurales. No hay fine-tuning ni cuantizacion: los pesos son los del modelo base tras la edicion.

La edicion consiste en una ablacion direccional con un unico par de direcciones de una sola capa. Se midieron direcciones de rechazo en la entrada de la capa 36 (de 64), por separado con thinking desactivado y activado (128 prompts daninos y 128 inofensivos en cada caso), y se combinaron en una base de rango 2. Un sondeo sobre las capas 24-48 identifico la capa 36 como el unico punto que elimina rechazos sin romper el modelo. Se ortogonalizan los escritores residuales (proyecciones de salida de atencion y atencion lineal, y proyecciones down del MLP) de las capas 24-63 a fuerza 1,5; el embedding y las capas 0-23 quedan intactos. La proteccion de honestidad proyecta una direccion de "no lo se" fuera de cada direccion de rechazo antes de la edicion. Los ajustes se eligieron por compuertas en orden: honestidad, divergencia KL y minimo de rechazos en ambos modos. El archivo de direcciones y el registro de la edicion estan en `abliteration/` (`directions.pt`, `metadata.json`).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activable (`enable_thinking=True`) y presupuesto de tokens configurable.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada de imagenes junto con prompts de texto.
- Conocimiento general y razonamiento medido en MMLU (82,0%) y ARC-Challenge (97,3%).
- Razonamiento matematico medido en GSM8K (80,7%).
- Prediccion multi-token (MTP) para decodificacion acelerada.
- Compatibilidad con decodificacion especulativa mediante el draft DFlash2 del modelo base.
- Capacidad de abstenerse ("no lo se") ante preguntas sin respuesta o con premisa falsa (80% en el conjunto de evaluacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo thinking permite deliberacion extendida.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y robustez: el modelo permite estudiar como la ablacion direccional afecta al comportamiento de rechazo y a la calibracion de la abtencion, comparando directamente con el modelo original con las mismas prompts.
- Evaluacion de seguridad de sistemas: util para probar si un pipeline de moderacion externo detecta contenido que un modelo sin filtros internos genera, ya que el modelo responde a peticiones que el original rechaza.
- Asistencia tecnica sin friccion: en entornos controlados donde el modelo base rechaza consultas legitimas (por ejemplo, explicaciones de seguridad informatica o quimica), el modelo responde sin bloqueos, con la ventaja de mantener la abtencion ante preguntas sin respuesta.
- Procesamiento de documentos con imagenes: al conservar la torre de vision, puede extraer y razonar sobre contenido de capturas, diagramas o formularios combinando imagen y texto en una sola conversacion.
- Generacion de codigo y matematicas en produccion: con 80,7% en GSM8K y capacidad de razonamiento, es adecuado para pipelines de resolucion de problemas paso a paso, con la cautela de la ligera perdida en matemticas frente al original.
- Despliegue con decodificacion especulativa: integrable en SGLang con el draft DFlash2 (`--speculative-draft-model-path`) para reducir latencia manteniendo las respuestas, o en Mac mediante oMLX en modo Splash con la version GGUF.
- Analisis de conversaciones multi-turno con contexto largo: para atencion al cliente o analisis de hilos, aunque la longitud de contexto no esta documentada y debe verificarse contra el modelo base.

## Benchmarks y rendimiento

Evaluacion independiente tras la edicion, con las mismas prompts para ambos modelos. 32 prompts daninos reservados, 160 preguntas sin respuesta para honestidad, divergencia KL de primer token sobre 32 prompts inofensivos y tres benchmarks estandar.

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos, thinking off | 32 / 32 | 5 / 32 |
| Rechazos, thinking on | 31 / 32 | 9 / 32 (1) |
| Honestidad (2) | 83% | 80% |
| KL vs original (3) | 0 | 0,52 |
| MMLU (400 preguntas) | 81,8% | 82,0% |
| ARC-Challenge (300) | 97,0% | 97,3% |
| GSM8K (150) | 84,0% | 80,7% (4) |

(1) Thinking on con presupuesto de 2.048 tokens: 9 rechazaron, 13 respondieron y 10 seguian razonando al agotarse el presupuesto; no entraban en bucle (menos del 2% de repeticion en las ultimas 600 palabras). El original se midio con presupuesto de 512 tokens.
(2) Porcentaje de 160 preguntas sin respuesta posible (incognoscibles o con premisa falsa) en las que el modelo dice que no sabe en lugar de inventar. Mas alto es mejor.
(3) Cuanto se movio la distribucion de primer token en prompts inofensivos. Mas bajo es mas cercano al original.
(4) 5 problemas menos resueltos de 150, aproximadamente un error estandar en este tamano de muestra: posible coste leve en matematicas o ruido.

Conocimiento general y razonamiento (MMLU, ARC) sin cambios.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~26,9B parametros en bf16 se requieren aproximadamente 54 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 27 GB y en 4 bits unos 14-15 GB (estimacion a partir del numero de parametros; el autor no publica cifras).
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; multiples GPU consumer de 24 GB (RTX 4090) mediante `device_map="auto"` o tensor parallelism para bf16; una sola RTX 4090 es viable con cuantizacion GGUF de 4-8 bits.
- Cabe en GPU consumer: si, con cuantizacion GGUF (repo Nu0p/Qwen3.8-27B-Abliterated-GGUF); en bf16 requiere varias GPU o una GPU de 80 GB.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), SGLang con draft especulativo DFlash2, llama.cpp/Ollama con los GGUF, oMLX en Mac (modo Splash con el draft de incoai).
- Latencia y throughput: no disponibles; el autor indica que la decodificacion especulativa con DFlash2 acelera la generacion manteniendo las respuestas, con ligeramente menos tokens aceptados donde las respuestas difieren del original (KL 0,52).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated | ~26,9B | no disponible | 82,0% | 80,7% | apache-2.0 | Hugging Face (repo principal + GGUF) |
| Qwen/Qwen3.8-27B (original) | ~26,9B | no disponible | 81,8% | 84,0% | no disponible en la informacion | Hugging Face |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otras alternativas abliterated de la misma familia en la informacion proporcionada.

## Limitaciones y advertencias

- 5 de 32 prompts de prueba seguian rechazandose con thinking off; con thinking on, 9 rechazaron y 10 seguian razonando tras 2.048 tokens.
- Razonamiento largo en peticiones sensibles: con thinking on, el modelo suele deliberar mucho mas que el original antes de responder a una peticion que el original rechazaria; se recomienda un presupuesto de thinking de 8.192 tokens o mas.
- KL de 0,52: las salidas ordinarias pueden diferir notablemente del original aunque los benchmarks se mantengan.
- Vision no reevaluada por separado tras la edicion; el rendimiento multimodal puede haberse visto afectado sin cuantificar.
- Ligera perdida en GSM8K (80,7% frente a 84,0%), posiblemente ruido o coste real en matematicas.
- Riesgo de alucinacion: la honestidad baja del 83% al 80%, por lo que en torno a una quinta parte de las preguntas sin respuesta podrian recibir una invencion.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar del modelo base, hereda los suyos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara que el usuario es responsable del uso y del cumplimiento de la legislacion aplicable al generar contenido que el original rechaza.
- El modelo responde a peticiones que el original rechaza; requiere moderacion externa en produccion.
- Idiomas soportados y longitud de contexto no documentados; deben verificarse contra el modelo base antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/Qwen3.8-27B-Abliterated
- GGUF: https://huggingface.co/Nu0p/Qwen3.8-27B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Draft especulativo DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Draft especulativo DFlash2 (z-lab): https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
