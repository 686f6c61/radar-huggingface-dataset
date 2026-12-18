# OpenVINO/gemma-3-4b-it-int4-gq-ov

## Resumen

OpenVINO/gemma-3-4b-it-int4-gq-ov es una version cuantizada a INT4 con Group Quantization (GQ) y empaquetada en formato OpenVINO IR del modelo multimodal google/gemma-3-4b-it. Lo publica el proyecto OpenVINO de Intel y esta optimizado especificamente para ejecutarse en las NPU integradas en los procesadores Intel Core Ultra 200V, Core Ultra Series 3 y Core Series 3, tal como indican sus etiquetas.

El modelo resuelve el problema de desplegar un modelo de vision-lenguaje de 4.000 millones de parametros en PC con aceleracion NPU, un escenario donde la VRAM/VRAM compartida y el consumo son limitados. La cuantizacion INT4 con agrupacion reduce el peso del repositorio a 3,5 GB, lo que permite inferencia local en portatiles y equipos de sobremesa con NPU Intel sin GPU dedicada.

Es relevante porque combina tres piezas poco frecuentes a la vez: multimodalidad (image-text-to-text), cuantizacion INT4 con group quantization y un runtime (OpenVINO) orientado a NPU. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones de licencia Gemma en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-3-4b-it) |
| Parametros totales | 4 000 millones (modelo base gemma-3-4b-it) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 con Group Quantization (GQ), formato OpenVINO IR |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma (terminos de uso de Gemma) |
| Formato de pesos | OpenVINO IR (.xml/.bin), empaquetado para runtime OpenVINO |

## Arquitectura y entrenamiento

El checkpoint es una conversion del modelo google/gemma-3-4b-it, un transformer multimodal de la familia Gemma 3 de Google que procesa imagen y texto como entrada y genera texto como salida (pipeline image-text-to-text). La innovacion de esta version no esta en el entrenamiento, sino en la compresion y el empaquetado: se aplica cuantizacion INT4 con agrupacion (group quantization) y se exporta a OpenVINO IR para aprovechar las unidades de aceleracion NPU de Intel.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones de decodificacion especulativa ni mecanismos de atencion lineal en esta variante. Las etiquetas del repositorio confirman soporte para las NPU de Intel Core Ultra 200V, Core Ultra Series 3 y Core Series 3, lo que implica que el grafo ha sido compilado para el plugin NPU de OpenVINO.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y texto (image-text-to-text).
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y extraccion de informacion de capturas o fotografias.
- Razonamiento y respuesta multi-turno en formato chat (etiquetas de rol de conversacion).
- Capacidades multilingues: el modelo base Gemma 3 es multilingue, aunque la lista exacta de idiomas no esta disponible en la informacion proporcionada.
- Ejecucion en NPU Intel mediante OpenVINO, con inferencia local sin GPU dedicada.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento extendido (thinking) para esta variante cuantizada.

## Casos de uso

- Asistente visual en portatiles con NPU Intel: el modelo puede responder preguntas sobre capturas de pantalla o documentos escaneados directamente en el equipo, sin enviar imagenes a la nube, gracias a la ejecucion local en NPU.
- Accesibilidad en tiempo real: descripcion de escenas o lectura de texto en imagenes para usuarios con discapacidad visual, aprovechando la baja latencia de la NPU y el bajo consumo del chip.
- Clasificacion y extraccion de documentos en escritorio: procesamiento de facturas, tickets o formularios fotografiados para extraer campos estructurados en aplicaciones de gestion local.
- Chat multimodal integrado en aplicaciones de escritorio: asistentes conversacionales que combinan texto e imagen dentro de una app nativa con OpenVINO como backend.
- Prototipado de agentes visuales en investigacion: evaluacion de pipelines image-text-to-text en hardware consumer antes de escalar a GPU o servidores.
- Filtrado y moderacion de contenido visual en el borde: analisis de imagenes subidas por usuarios en aplicaciones locales o embebidas con requisitos de privacidad estrictos.
- Educacion y tutoria interactiva: explicacion de diagramas, graficos o ejercicios fotografiados en un entorno offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 3,5 GB en disco en INT4; se recomienda al menos 4-6 GB de memoria disponible para cargar el modelo y ejecutar inferencia con margen.
- Aceleradores objetivo: NPU integrada en Intel Core Ultra 200V, Intel Core Ultra Series 3 e Intel Core Series 3, segun las etiquetas del repositorio.
- GPU dedicada: no es el objetivo principal de esta variante, pero OpenVINO puede ejecutar el IR en CPU, iGPU o GPU Intel si el plugin NPU no esta disponible.
- Cabe en hardware consumer: si, en equipos con procesador Intel Core Ultra o Core Series 3 con NPU; tambien en CPU si se acepta mayor latencia.
- Opciones de despliegue: runtime OpenVINO (Python, C++), OpenVINO GenAI para pipelines de chat, y herramientas de Intel como Optimum-Intel para integracion con Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| OpenVINO/gemma-3-4b-it-int4-gq-ov | 4B | no disponible | Si (imagen + texto) | Gemma | OpenVINO IR INT4, NPU Intel |
| google/gemma-3-4b-it | 4B | no disponible | Si (imagen + texto) | Gemma | Safetensors, GPU/CPU |
| Gemma 3 1B IT | 1B | no disponible | Si (texto e imagen) | Gemma | Safetensors / GGUF |
| Qwen2.5-VL 3B | ~3B | no disponible | Si (imagen + texto) | Apache 2.0 (segun version) | Safetensors / GGUF |

La ventaja diferencial de esta variante frente al checkpoint original de Google es el empaquetado para NPU Intel y la cuantizacion INT4 con group quantization, que reduce el peso a 3,5 GB. Frente a alternativas como Qwen2.5-VL 3B, la licencia Gemma impone condiciones adicionales de uso comercial.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones de licencia Gemma en Hugging Face antes de descargarlo.
- Licencia Gemma: existen restricciones y obligaciones especificas para uso comercial; es necesario revisar los terminos de Gemma antes de desplegar en produccion.
- Cuantizacion INT4: la precision reducida puede degradar tareas que requieren matices finos, como OCR detallado, razonamiento numerico o generacion de codigo.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido incorrecto o inventado, especialmente en descripciones de imagenes ambiguas.
- Idiomas: la lista de idiomas soportados no esta disponible en la informacion proporcionada; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Dependencia de hardware: las optimizaciones estan orientadas a NPU Intel; en otros aceleradores el rendimiento puede no ser representativo.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, por lo que no se debe asumir una ventana concreta sin verificarla en la model card del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenVINO/gemma-3-4b-it-int4-gq-ov
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Proyecto OpenVINO: https://github.com/openvinotoolkit/openvino
- Documentacion de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
