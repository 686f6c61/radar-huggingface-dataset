# NiCr42/joey-1-decision-GGUF

## Resumen

joey-1-decision-GGUF es una conversion no oficial a formato GGUF del modelo baselabs/joey-1, un modelo de decision de 2.390.384.448 parametros (aproximadamente 2,4 mil millones) desarrollado por Base Labs (Baseten) y afinado a partir de Qwen3.5-2B. Su proposito no es la generacion de texto libre, sino responder preguntas de clasificacion y decision binaria o multietiqueta sobre un estado dado (por ejemplo, "¿el cliente esta pidiendo un reembolso?"), exponiendo una interfaz tipo `POST /v1/systemone` en llama.cpp.

La relevancia de esta conversion radica en que permite ejecutar el modelo en local con llama.cpp en multiples niveles de cuantizacion (desde BF16 de 4,79 GB hasta IQ4_XS de 1,48 GB), incluyendo soporte de vision mediante un tower multimodal separado (`mmproj-joey-1-Q8_0.gguf`). El modelo emplea una arquitectura de atencion no causal (bidireccional por bloques en el modelo original) y una plantilla de prompt especifica para modo "system one", lo que lo aleja del uso conversacional convencional y lo orienta a tareas de decision estructurada.

La ficha se basa en la informacion publicada en la model card del repositorio de Hugging Face; los datos no disponibles se indican explicitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B, con atencion no causal (bidireccional por bloques en el modelo original; bidireccional completa en llama.cpp) |
| Parametros totales | 2.390.384.448 (aproximadamente 2,4 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea `--ctx-size 16384` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q4_K_S, IQ4_XS; el tower de vision en Q8_0 |
| Idiomas soportados | Ingles (segun metadatos); las pruebas de la model card mencionan preguntas en frances e ingles |
| Licencia | MIT y Apache 2.0 (MIT para las modificaciones de la conversion; Apache 2.0 para el modelo base Qwen3.5-2B) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base baselabs/joey-1 esta afinado a partir de Qwen3.5-2B (Copyright 2026 Alibaba Cloud, Apache License 2.0). La model card de esta conversion indica que el checkpoint original no contiene tensores MTP aunque su configuracion anuncia una capa, y que la atencion del modelo original es de tipo *block-bidirectional*: el estado nunca atiende a la pregunta. En la conversion a GGUF mediante `convert_hf_to_gguf.py --no-nextn --outtype bf16` (llama.cpp v1.0.0) se anaden metadatos especificos: `qwen35.decision.type = openjev`, `qwen35.attention.causal = false`, temperaturas de 1.0 (el modelo fuente no incluye `calibration.json`) y una plantilla de prompt `systemone` tomada de `waseigo/elephant-1-decision-GGUF`, con el bloque think cerrado tal como lo renderiza el motor de referencia (`enable_thinking=False`).

La cuantizacion se realizo con `llama-quantize` sin matriz de importancia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta conversion es la exposicion de una interfaz de decision estructurada (`/v1/systemone`) en llama.cpp, con soporte multimodal mediante un tower de vision independiente y metadatos que permiten evaluar el estado y las preguntas de forma separada.

## Capacidades

- Clasificacion y decision sobre un estado textual: responde preguntas del tipo "¿el cliente pide un reembolso?" con probabilidades y etiquetas (hasta 26 opciones con etiquetas A-Z en llama.cpp).
- Modo "system one": evaluacion rapida y estructurada de preguntas cerradas sobre un contexto dado, con plantilla de prompt dedicada.
- Soporte de vision: el tower `mmproj-joey-1-Q8_0.gguf` permite cargar imagenes y responder preguntas sobre ellas (la model card indica que las imagenes se cargan y responden, aunque no se compararon con el motor de referencia).
- Capacidades multilingues: el modelo esta etiquetado como ingles, pero las pruebas de la conversion incluyen preguntas en frances e ingles.
- Integracion con llama.cpp mediante `llama-server` y endpoint compatible con la API de llama.cpp (`/v1/systemone`).
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se menciona generacion de texto libre, codigo o matematicas como capacidades del modelo.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: el modelo evalua un estado (por ejemplo, "me cobraron dos veces este mes, por favor devuelvan uno") y responde a preguntas binarias como "¿el cliente pide un reembolso?". Es adecuado porque su diseno de decision estructurada evita respuestas generativas ambiguas y devuelve probabilidades calibradas.
- Enrutamiento de tickets y soporte: con un estado textual y varias preguntas (hasta 26 opciones con etiquetas A-Z), se puede decidir a que departamento o cola enviar una solicitud, usando el endpoint `/v1/systemone` en un servidor llama.cpp local.
- Moderacion y filtrado de contenido: clasificar mensajes o imagenes (via `mmproj`) segun criterios definidos como preguntas cerradas, aprovechando el bajo coste de un modelo de 2,4 mil millones de parametros cuantizado a 4 bits (1,48-1,57 GB).
- Analisis de imagenes con preguntas cerradas: cargar una imagen junto con un estado y formular preguntas de decision (por ejemplo, "¿aparece un documento en la imagen?"), aunque la model card advierte que la calidad con imagenes no se comparo con el motor de referencia.
- Automatizacion de decisiones en pipelines internos: integrar el modelo en un servicio llama.cpp para evaluar condiciones sobre registros o descripciones textuales, con la ventaja de que `--parallel 1` garantiza respuestas independientes del orden de las preguntas.
- Prototipado de sistemas de decision en local: al disponer de cuantizaciones desde 1,48 GB hasta 4,79 GB, es viable experimentar en CPU o GPU consumer antes de desplegar el modelo base en safetensors con el motor de referencia.
- Evaluacion comparativa de cuantizaciones: la model card incluye datos de fidelidad de cada cuantizacion frente a BF16, lo que permite elegir el compromiso entre tamano y precision (Q8_0 con 119/120 respuestas identicas a BF16; Q4_K_M con 112-115/120).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye datos de fidelidad de cuantizacion frente al modelo BF16 en llama.cpp (120 preguntas en frances e ingles; cada celda muestra CPU / GPU / GPU con Vulkan):

| Archivo | Diferencia media | Diferencia maxima | Misma respuesta (de 120) |
|---|---|---|---|
| BF16 | referencia / 0,001 / 0,001 | referencia / 0,004 / 0,004 | referencia / 120 / 120 |
| Q8_0 | 0,006 / 0,005 / 0,005 | 0,025 / 0,027 / 0,034 | 119 / 119 / 119 |
| Q6_K | 0,014 / 0,010 / 0,010 | 0,049 / 0,063 / 0,054 | 116 / 119 / 119 |
| Q4_K_M | 0,038 / 0,038 / 0,038 | 0,154 / 0,138 / 0,146 | 112 / 115 / 114 |
| Q4_K_S | 0,038 / 0,038 / 0,039 | 0,186 / 0,163 / 0,176 | 116 / 115 / 115 |
| IQ4_XS | 0,037 / 0,037 / 0,037 | 0,143 / 0,139 / 0,137 | 115 / 115 / 115 |

Ademas, el archivo Q8_0 se comparo en CPU con el motor de referencia (OneJev `81ce62f` + `serve.patch`, BF16) sobre 32 preguntas de texto en frances e ingles: misma respuesta en 29 de 32, diferencia media de probabilidad por tarea entre 0,02 y 0,05, maxima de 0,20. Segun la model card, todas las respuestas que cambiaron eran casos ajustados en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,8 GB para BF16; 2,6 GB para Q8_0; 2,0 GB para Q6_K; 1,5-1,6 GB para las cuantizaciones de 4 bits (Q4_K_M, Q4_K_S, IQ4_XS), mas 0,36 GB adicionales si se usa el tower de vision `mmproj-joey-1-Q8_0.gguf`.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; las pruebas de la model card se realizaron en CPU, GPU y GPU con Vulkan.
- Cabe en GPU consumer: si, con las cuantizaciones de 4 bits y Q8_0 en tarjetas con 4 GB o mas de VRAM; BF16 requiere al menos 6 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--mmproj` para vision. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El ejemplo de uso recomienda `--ctx-size 16384 --batch-size 8192 --ubatch-size 8192` y advierte que el prompt debe caber en un unico `--ubatch-size` debido a la atencion no causal.
- Nota de rendimiento: con `--parallel 1` las respuestas son independientes del orden de las preguntas; con el valor por defecto (4) la primera pregunta de cada grupo puede variar hasta 0,02 en BF16/Q8_0 y 0,05 en el resto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia mencionada es el modelo base baselabs/joey-1 (en safetensors, con motor de referencia OneJev) y la conversion `waseigo/elephant-1-decision-GGUF`, de la que se toma la plantilla de prompt y el enfoque de metadatos. No se han encontrado comparativas publicadas con otros modelos de decision de tamano similar.

## Limitaciones y advertencias

- Mascara de atencion: el modelo original usa una mascara *block-bidirectional* (el estado nunca atiende a la pregunta); llama.cpp ejecuta todo el prompt como un unico bloque bidireccional, por lo que las probabilidades difieren ligeramente del motor de referencia.
- Orden de las preguntas: con varias preguntas en una peticion, llama.cpp v1.0.0 evalua el estado por separado solo para la primera pregunta de cada grupo de `--parallel` (4 por defecto); la misma pregunta puede obtener una probabilidad ligeramente distinta en primera posicion (hasta 0,02 en BF16/Q8_0 y 0,05 en el resto). Usar `--parallel 1` para independencia del orden.
- Numero de opciones: hasta 26 opciones las etiquetas coinciden con el motor de referencia (A-Z); entre 27 y 52 llama.cpp usa a-z donde la referencia usa AA, AB..., y la calidad no se verifico; por encima de 52 llama.cpp devuelve HTTP 400 (la referencia acepta 256).
- Cuantizacion: con archivos de 4 bits la respuesta puede cambiar cuando dos opciones estan cercanas (ver tabla de checks).
- Vision: las imagenes se cargan y responden, pero no se compararon con el motor de referencia.
- Idioma: el modelo esta etiquetado como ingles; aunque las pruebas incluyen frances, no hay datos de soporte de otros idiomas.
- Licencia: MIT para las modificaciones de la conversion y Apache 2.0 para el modelo base Qwen3.5-2B; es una conversion no oficial no afiliada a Baseten, Alibaba Cloud ni Qwen. Revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Es un modelo de decision, no de generacion de texto libre; no se mencionan capacidades de tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NiCr42/joey-1-decision-GGUF
- Modelo base: https://huggingface.co/baselabs/joey-1
- Conversion de referencia para plantilla y metadatos: https://huggingface.co/waseigo/elephant-1-decision-GGUF
- Licencia: https://huggingface.co/NiCr42/joey-1-decision-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/NiCr42/joey-1-decision-GGUF/blob/main/NOTICE
