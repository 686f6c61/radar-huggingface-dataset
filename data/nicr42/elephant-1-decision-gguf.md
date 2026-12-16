# NiCr42/elephant-1-decision-GGUF

## Resumen
`NiCr42/elephant-1-decision-GGUF` es una conversion no oficial a formato GGUF de `baselabs/elephant-1`, un modelo de decision de 9B parametros desarrollado por Base Labs (Baseten) y afinado a partir de Qwen3.5-9B. El modelo resuelve un problema concreto: evaluar preguntas estructuradas sobre un estado textual dado (por ejemplo, si un mensaje de cliente solicita un reembolso) y devolver probabilidades calibradas para cada opcion, en lugar de generar texto libre. Se expone mediante el endpoint `POST /v1/systemone` en llama.cpp.

La relevancia de esta publicacion radica en que permite ejecutar el modelo en local con llama.cpp, incluyendo cuantizaciones de 4 bits que reducen el peso a unos 5,3-5,7 GB y lo hacen viable en GPU de consumo. El repositorio anade metadatos de decision (`qwen35.decision.type = openjev`, atencion no causal) y una plantilla de prompt corregida que cierra el bloque de razonamiento, lo que segun el autor mejora de forma notable la precision en la seleccion de opciones.

La ficha se centra en esta conversion GGUF; los datos del modelo base (entrenamiento, benchmarks originales) no estan incluidos en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B, con atencion no causal (`qwen35.attention.causal = false`) y mascara bidireccional por bloques en el modelo original |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `--ctx-size 16384` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q4_K_S, IQ4_XS; torre de vision en Q8_0 |
| Idiomas soportados | ingles (la model card menciona pruebas con prompts en frances e ingles) |
| Licencia | MIT y Apache 2.0 (modificaciones MIT; modelo base Qwen3.5-9B bajo Apache 2.0) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 9B parametros derivado de Qwen3.5-9B mediante fine-tuning por parte de Base Labs (Baseten). La innovacion principal es su naturaleza de "decision model" o "system-one": en lugar de generar texto, evalua un estado textual frente a un conjunto de preguntas con opciones y devuelve probabilidades por opcion. El modelo original emplea una mascara de atencion bidireccional por bloques en la que el estado nunca atiende a la pregunta.

Esta conversion GGUF se genero con `convert_hf_to_gguf.py --no-nextn --outtype bf16` (llama.cpp v1.0.0), se cuantizo con `llama-quantize` usando una matriz de importancia calculada a partir de 200 prompts de decision en frances e ingles para los tres ficheros de 4 bits, y se le anadieron metadatos de decision y una plantilla `systemone`. La plantilla cierra el bloque de razonamiento (etiquetas think) que la version de referencia deja abierto con `enable_thinking=False`, correccion que segun el autor eleva la tasa de acierto en seleccion de palabra de 65/144 a 100/144 y en clasificacion de 18 vias de 78/98 a 83/98.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades
- Clasificacion de texto y evaluacion de preguntas estructuradas sobre un estado textual, devolviendo probabilidades calibradas por opcion.
- Soporte de preguntas de tipo si/no, seleccion de palabra y clasificacion multi-opcion (hasta 26 opciones con etiquetas A-Z identicas al motor de referencia; de 27 a 52 usa a-z; por encima de 52 devuelve HTTP 400).
- Capacidad de vision mediante la torre multimodal `mmproj-elephant-1-Q8_0.gguf`, que permite evaluar preguntas sobre imagenes o paginas.
- Modo de razonamiento con etiquetas think, cerrado por la plantilla corregida.
- Multilingue en la practica: aunque la model card declara solo ingles, las pruebas de cuantizacion y plantilla se realizaron con prompts en frances e ingles.
- No se menciona soporte de tool calling, function calling ni comportamiento de agente multi-paso.

## Casos de uso
- Enrutamiento de tickets de atencion al cliente: el modelo evalua si un mensaje solicita reembolso, cancelacion o cambio y devuelve una probabilidad por categoria, lo que permite automatizar la triage con umbrales de confianza.
- Moderacion y clasificacion de contenido: con hasta 26 opciones etiquetadas A-Z, puede asignar un texto a una taxonomia cerrada y devolver la probabilidad de cada etiqueta para decidir si requiere revision humana.
- Extraccion de decisiones sobre documentos con vision: usando la torre `mmproj`, puede responder preguntas si/no sobre paginas escaneadas (la model card reporta AUC de 0,949 y 0,818 en dos tareas de este tipo).
- Validacion en pipelines de datos: clasificar registros en categorias predefinidas dentro de un proceso ETL, aprovechando la salida probabilistica para marcar casos ambiguos.
- Sistemas de decision en tiempo real en local: al ejecutarse con llama.cpp en una unica GPU de consumo con cuantizacion Q4_K_M (5,68 GB), es adecuado para entornos con requisitos de privacidad donde los datos no pueden salir del equipo.
- Filtrado previo en agentes o RAG: usar el modelo como "system-one" para decidir rapidamente si una consulta pertenece a una de varias rutas antes de invocar un modelo generativo mayor.
- Evaluacion de formularios o encuestas: responder preguntas booleanas y multi-opcion sobre texto libre de usuarios con probabilidades calibradas para analisis posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye unicamente comparativas internas de cuantizacion frente al modelo BF16 en llama.cpp, sobre 120 preguntas en frances e ingles (diferencias de probabilidad media / maxima y respuestas identicas de 120):

| Fichero | Diferencia media (CPU / GPU / Vulkan) | Maxima (CPU / GPU / Vulkan) | Mismas respuestas de 120 |
|---|---|---|---|
| Q8_0 | 0,008 / 0,007 / 0,008 | 0,051 / 0,040 / 0,051 | 119 / 119 / 119 |
| Q6_K | 0,020 / 0,014 / 0,014 | 0,122 / 0,076 / 0,082 | 118 / 119 / 119 |
| Q4_K_M | 0,032 / 0,028 / 0,029 | 0,288 / 0,230 / 0,204 | 115 / 116 / 115 |
| Q4_K_S | 0,034 / 0,029 / 0,028 | 0,311 / 0,201 / 0,204 | 114 / 116 / 115 |
| IQ4_XS | 0,033 / 0,030 / 0,030 | 0,135 / 0,143 / 0,159 | 117 / 117 / 117 |
| Primer Q4_K_M publicado | 0,043 / 0,044 / 0,043 | 0,405 / 0,369 / 0,370 | 113 / 113 / 114 |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 18 GB para BF16, 9,5 GB para Q8_0, 7,4 GB para Q6_K, 5,3-5,7 GB para las cuantizaciones de 4 bits, mas 0,62 GB para la torre de vision Q8_0.
- GPU recomendadas: A100 o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 o Q8_0 con holgura; GPUs de 8-12 GB para Q4_K_M o Q6_K.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion de 4 bits; IQ4_XS es el fichero mas pequeno (5,26 GB) pero mas lento en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` para vision), compatible con el formato GGUF; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card advierte que el prompt debe caber en un unico `--ubatch-size` (ejemplo con 8192) debido a la atencion no causal, y que `--parallel 1` elimina la dependencia del orden de las preguntas.

## Comparativa con modelos similares
No se dispone de comparativas con otros modelos de decision de la misma categoria en la informacion proporcionada. Como referencia de la misma familia, el propio autor menciona dos conversiones GGUF alternativas del mismo modelo base:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NiCr42/elephant-1-decision-GGUF | 8,95B | no disponible | MIT y Apache 2.0 | Incluye metadatos de decision, plantilla corregida y torre de vision |
| mradermacher/elephant-1-GGUF | 8,95B | no disponible | no disponible | Version Q4_K_M usada inicialmente en este repositorio |
| waseigo/elephant-1-decision-GGUF | 8,95B | no disponible | no disponible | Origen de la plantilla y del enfoque de metadatos |

## Limitaciones y advertencias
- Mascara de atencion: el modelo original usa una mascara bidireccional por bloques en la que el estado no atiende a la pregunta; llama.cpp procesa todo el prompt como un unico bloque bidireccional, por lo que las probabilidades difieren ligeramente del motor de referencia.
- Orden de las preguntas: con varias preguntas en una peticion, llama.cpp v1.0.0 evalua el estado por separado solo para la primera de cada grupo de `--parallel` preguntas (4 por defecto); la misma pregunta puede obtener una probabilidad distinta de hasta 0,08 con IQ4_XS y 0,05 con el resto. Usar `--parallel 1` para independencia del orden.
- Numero de opciones: por encima de 26 opciones las etiquetas no coinciden con el motor de referencia (llama.cpp usa a-z donde la referencia usa AA, AB...), la calidad no fue verificada, y por encima de 52 devuelve HTTP 400 (la referencia acepta hasta 256).
- Cuantizacion: con ficheros de 4 bits cambian algunas respuestas, no solo cuando dos opciones estan cerca; Q8_0 es la opcion por defecto recomendada.
- Los ficheros no se compararon con el motor de referencia.
- El modelo declara solo ingles como idioma, aunque se probo con frances; el rendimiento en otros idiomas no esta verificado.
- Es una conversion no oficial, no afiliada a Baseten, Alibaba Cloud ni Qwen.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo de clasificacion probabilistica, el riesgo se traslada a la calibracion de umbrales en produccion.
- Restricciones de licencia: modificaciones bajo MIT; modelo base Qwen3.5-9B bajo Apache 2.0. Revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial.

## Enlaces
- Repositorio GGUF: https://huggingface.co/NiCr42/elephant-1-decision-GGUF
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Conversion alternativa: https://huggingface.co/mradermacher/elephant-1-GGUF
- Conversion con plantilla y metadatos de referencia: https://huggingface.co/waseigo/elephant-1-decision-GGUF
