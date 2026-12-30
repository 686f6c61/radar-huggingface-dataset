# VixoStudio/WinLLM-Spark-2.0-GGUF

## Resumen

WinLLM Spark 2.0 es un modelo de lenguaje de 1.700 millones de parametros en formato GGUF, publicado por VixoStudio. Deriva de la base `huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2`, perteneciente a la familia Qwen3, sobre la que se ha aplicado un pipeline de ajuste QLoRA, fusion de pesos y cuantizacion a GGUF. Su proposito es funcionar como asistente conversacional local y privado, con respuestas en el idioma del usuario y sin rechazos plantillados.

El modelo ocupa el sello `spark` de la linea WinLLM y se distribuye en una unica cuantizacion Q4_K_M de 1,03 GiB, pensada para ejecutarse en llama.cpp o en cualquier runtime compatible con GGUF. Su ventana de contexto es reducida: 2.048 tokens por defecto y 4.096 como maximo. Esto lo situa como una opcion ligera para integrarse en aplicaciones de escritorio o entornos con menos de 4 GB de RAM.

La relevancia del modelo es mas bien especifica: se trata de un ajuste pequeno y orientado a un caso de uso concreto, no de un modelo de proposito general competitivo. La model card destaca avances en seguimiento de instrucciones y en resolucion de problemas paso a paso, asi como un mejor comportamiento en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (derivada; detalles no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens por defecto; 4.096 maximo |
| Tipos de cuantizacion | Q4_K_M (unica en el repositorio) |
| Idiomas soportados | ruso, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Otros datos relevantes:

| Dato | Valor |
|---|---|
| Modelo base | `huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2` |
| Formato de prompt | ChatML |
| Tamano del archivo principal | 1,03 GiB (1.107.410.720 bytes) |
| Tamano del repositorio | 1,1 GB |
| RAM recomendada | 4 GB |
| SHA-256 del archivo principal | `f4d2d86fde2b94a098bcd7082ec8f64fa7dd5f9e351d012cf1ff72fbae46f6a5` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3 en su variante de 1.7B parametros. No se proporcionan en la model card detalles especificos sobre numero de capas, dimensiones ocultas o mecanismo de atencion.

El ajuste propio de VixoStudio se realizo mediante QLoRA sobre una mezcla de datos WinLLM de 5.474 ejemplos, con 429 pasos, 1,25 epocas y un `eval_loss` final de 0,9002. Tras el ajuste se fusionaron los pesos y se genero el archivo GGUF en cuantizacion Q4_K_M. La base a su vez es una version "abliterated" de Qwen3-1.7B, es decir, un modelo sobre el que se ha intervenido para reducir los comportamientos de rechazo del ajuste de alineacion original.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Resolucion paso a paso de tareas de matematicas, fisica, quimica e historia, segun la model card.
- Programacion y preguntas de caracter general.
- Respuesta en el idioma del usuario, con soporte destacado para ruso.
- Seguimiento de instrucciones mejorado respecto a la base tras el ajuste QLoRA.
- Compatibilidad con plantillas ChatML y con el variante sin bloque de razonamiento de Qwen3 (`qwen3_nothink`) cuando esta disponible en el template.
- Compatibilidad con endpoints OpenAI mediante `llama-server`.

## Casos de uso

- Asistente local de escritorio: la cuantizacion Q4_K_M de 1,03 GiB y los 4 GB de RAM recomendados permiten ejecutarlo en portatiles modestos mediante llama.cpp, sin salida a internet.
- Chat integrado en aplicaciones con `llama-server`: la API HTTP compatible con OpenAI facilita la integracion en backends de aplicaciones existentes sin adaptar el codigo cliente.
- Soporte en ruso para tareas de conversacion: es uno de los pocos modelos de 1.7B cuantizados con entrenamiento y evaluacion explicitamente orientados al ruso.
- Asistencia en tareas educativas de ciencias basicas: la model card enfatiza el razonamiento paso a paso en matematicas, fisica y quimica, adecuado para responder preguntas puntuales en una interfaz de tutoria.
- Prototipado de flujos conversacionales: permite validar pipelines de chat con plantilla ChatML antes de migrar a modelos mayores, gracias a su bajo coste de ejecucion.
- Generacion de fragmentos de codigo en entornos aislados: su tamano permite ejecutarlo en una maquina de desarrollo sin GPU dedicada, si bien la calidad sera limitada frente a modelos mayores.
- Filtrado o redaccion de respuestas sin rechazos plantillados: la base abliterated reduce las negativas tipicas, algo util en aplicaciones de generacion creativa donde se requiere seguir la instruccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 1,2-1,5 GB para el archivo Q4_K_M en memoria; el autor recomienda 4 GB de RAM total del sistema.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM puede alojar el modelo. No se especifican modelos concretos en la informacion disponible.
- GPU de consumo: cabe en casi cualquier RTX o GTX moderna e incluso puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad GGUF, otros runtimes compatibles con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WinLLM Spark 2.0 (este modelo) | 1,7B | 2.048 (max. 4.096) | Apache 2.0 | GGUF | Ajuste QLoRA sobre Qwen3-1.7B abliterated |
| huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2 | 1,7B | no disponible | no disponible | no disponible | Modelo base del anterior |
| Qwen3-1.7B | 1,7B | no disponible | no disponible | no disponible | Modelo original de la familia Qwen3 |

No hay datos de benchmarks que permitan comparar rendimiento cuantitativo con otras alternativas.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte de que el modelo puede inventar hechos y citas.
- Limitaciones tipicas de modelos pequenos: repeticiones, perdida de precision en cadenas de razonamiento largas e inestabilidad en idiomas o temas poco frecuentes.
- Contexto muy limitado (2.048 tokens por defecto), lo que restringe su uso en conversaciones largas o tareas que requieran mantener mucho historial.
- Solo se ha publicado la cuantizacion Q4_K_M; no hay variantes de mayor precision en el repositorio.
- La base abliterated no garantiza la ausencia de contenido indeseado: la responsabilidad de filtrar las respuestas recae sobre el usuario.
- No es una fuente valida para asesoramiento legal, medico o financiero.
- La model card menciona condiciones de Gemma Terms of Use en una clausula general sobre licencias, aunque el modelo declara Apache 2.0; conviene verificar la licencia de la base original antes de un uso comercial extendido.
- El modelo se distribuye "tal cual", sin garantias de idoneidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Spark-2.0-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2
- llama.cpp: https://github.com/ggml-org/llama.cpp
