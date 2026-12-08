# Vishva007/NuExtract3-W4A16-AutoRound-GPTQ

## Resumen

NuExtract3-W4A16-AutoRound-GPTQ es una version cuantizada a 4 bits del modelo multimodal numind/NuExtract3, especializado en comprension de documentos, OCR y extraccion estructurada de informacion a partir de imagenes. La cuantizacion la ha realizado el usuario Vishva007 (bajo la organizacion OpenTensorLab) aplicando el algoritmo AutoRound de Intel sobre el checkpoint original en precision completa, con el objetivo de reducir drasticamente los requisitos de memoria sin degradar la calidad de extraccion sobre documentos visuales.

El modelo base NuExtract3 es un VLM de aproximadamente 4.540 millones de parametros construido sobre la familia Qwen3.5 (tag `qwen3_5` en el repositorio), con pipeline `image-text-to-text`. La version cuantizada emplea un esquema W4A16: pesos enteros de 4 bits con activaciones en 16 bits, agrupados en bloques de 32 y simetricos. La torre de vision y los modulos de prediccion multi-token se mantienen en bfloat16 para preservar la fidelidad del parseo visual.

La relevancia practica de esta ficha es doble: por un lado, demuestra como una tecnica de cuantizacion post-entrenamiento bien calibrada permite ejecutar un VLM de extraccion documental en GPUs de consumo de 4-6 GB de VRAM, cuando el modelo original en BF16 requiere entre 9 y 11 GB; por otro, ilustra el ecosistema actual de formatos de cuantizacion (AutoRound, GPTQ, compressed-tensors) que facilitan el despliegue con vLLM mediante plantillas de chat compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5, con torre de vision y modulos de prediccion multi-token (MTP) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en vLLM con `--max-model-len 16384`) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), grupo 32, simetrica; torre de vision y MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato GPTQ / compressed-tensors (4-bit) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo numind/NuExtract3: un transformer multimodal que combina un codificador de vision con un modelo de lenguaje de la familia Qwen3.5, disenado especificamente para tareas de extraccion estructurada y OCR sobre documentos. El checkpoint incorpora modulos de prediccion multi-token (MTP), una tecnica habitual en modelos recientes para acelerar la decodificacion especulativa. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron fases de RLHF o DPO en el modelo base.

El proceso de cuantizacion aplicado en esta ficha utiliza AutoRound v0.14.2 de Intel, con 512 muestras de calibracion, longitud de secuencia 4096 y 1000 iteraciones de ajuste. La decision tecnica mas relevante es mantener la torre de vision (`quant_nontext_module`) y los modulos MTP en bfloat16, lo que evita la perdida de precision en el parseo visual y el reconocimiento optico de caracteres, que son precisamente las partes mas sensibles del pipeline. El resultado es un checkpoint compatible con el formato GPTQ y con compressed-tensors, lo que permite su carga directa en vLLM.

## Capacidades

- Generacion de texto y razonamiento sobre contenido visual y textual combinado.
- Extraccion estructurada de informacion: genera JSON con plantillas definidas por el usuario (facturas, formularios, tablas).
- OCR y conversion de documentos a Markdown.
- Comprension de imagenes de documentos: facturas, recibos, formularios, tablas y capturas.
- Procesamiento de multiples imagenes por prompt (hasta 10 imagenes configuradas en vLLM).
- Modo conversacional con plantilla de chat compatible con la API de OpenAI.
- Soporte de modo thinking desactivable mediante `enable_thinking` en `chat_template_kwargs`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo recibe la imagen del documento y devuelve un JSON con campos como numero de factura, fecha, total y lineas de detalle, usando la plantilla definida en el prompt. La cuantizacion a 4 bits permite desplegarlo en servidores modestos o incluso en estaciones de trabajo con GPU de 6 GB.
- Extraccion de datos de formularios administrativos: con una plantilla JSON adaptada al formulario, el modelo rellena los campos a partir de la imagen escaneada, reduciendo el trabajo manual en procesos de back office.
- Conversion de documentos a Markdown para RAG: activando el modo `markdown` en la plantilla de chat, el modelo transcribe el contenido del documento a texto estructurado que puede indexarse en un pipeline de recuperacion aumentada.
- Procesamiento por lotes de documentos en vLLM: el servidor configurado con `--limit-mm-per-prompt '{"image": 10, "video": 0}'` permite enviar varias imagenes por peticion y procesar lotes de documentos con la API compatible con OpenAI.
- Automatizacion de la contabilidad: extraccion de importes, fechas y conceptos de tickets y facturas para alimentar un ERP o un sistema de conciliacion bancaria.
- Despliegue en el borde o en hardware de consumo: con un consumo de VRAM estimado de 2,8-3,5 GB, el modelo puede ejecutarse en GPUs de 4-6 GB para tareas de digitalizacion en local, sin depender de servicios en la nube.
- Prototipado rapido de pipelines de extraccion: la licencia Apache 2.0 y la compatibilidad con vLLM permiten integrar el modelo en pruebas de concepto sin costes de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta el ahorro de VRAM: aproximadamente 9-11 GB en BF16 frente a 2,8-3,5 GB en la version cuantizada W4A16 con grupo 32.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,8-3,5 GB con la cuantizacion W4A16 G32; 9-11 GB para el modelo base en BF16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la version cuantizada; A100, H100 o L40S para despliegues de produccion con alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB y 6 GB (por ejemplo, GTX 1650, RTX 3050, RTX 4060). La model card indica que funciona comodamente en GPUs de consumo de 4 GB y 6 GB.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--dtype bfloat16`, `--max-model-len 16384` y `--gpu-memory-utilization 0.90`. El repositorio incluye variantes para AutoRound nativo, AutoGPTQ y LLM-Compressor (vLLM nativo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NuExtract3-W4A16-AutoRound-GPTQ (esta ficha) | 4.539 M | 16.384 | W4A16, grupo 32 | Apache 2.0 | Hugging Face |
| numind/NuExtract3 (base) | 4.539 M | no disponible | BF16 | Apache 2.0 | Hugging Face |
| OpenTensorLab/NuExtract3-W4A16-AutoRound | 4.539 M | no disponible | W4A16 AutoRound nativo | Apache 2.0 | Hugging Face |
| OpenTensorLab/NuExtract3-W4A16-AutoRound-LLM-Compressor | 4.539 M | no disponible | W4A16 compressed-tensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal entre ellas es el formato de serializacion y el runtime de carga: GPTQ para AutoGPTQ, AutoRound nativo y compressed-tensors para vLLM.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede introducir degradacion en tareas de extraccion muy sensibles, aunque la torre de vision se mantiene en BF16 para mitigarlo. No se han publicado evaluaciones comparativas que cuantifiquen esta perdida.
- El modelo es una cuantizacion no oficial del modelo base, publicada por un tercero (Vishva007 / OpenTensorLab); la responsabilidad sobre la calidad del checkpoint recae en el autor de la cuantizacion.
- Riesgo de alucinacion en campos no presentes en el documento: al ser un modelo generativo, puede inventar valores si la plantilla JSON solicita campos que no existen en la imagen.
- Los idiomas soportados no estan documentados; se desconoce el comportamiento en castellano y en otras lenguas distintas del ingles.
- La longitud de contexto efectiva en produccion depende de la configuracion de vLLM; la model card recomienda 16.384 tokens, pero no se especifica el maximo nativo del modelo base.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio; conviene auditar el contenido antes de desplegarlo en entornos sensibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias (Qwen3.5) deben verificarse por si imponen condiciones adicionales.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo base.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Vishva007/NuExtract3-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/numind/NuExtract3
- Variante AutoRound nativa: https://huggingface.co/OpenTensorLab/NuExtract3-W4A16-AutoRound
- Variante AutoGPTQ: https://huggingface.co/OpenTensorLab/NuExtract3-W4A16-AutoRound-GPTQ
- Variante LLM-Compressor (vLLM nativo): https://huggingface.co/OpenTensorLab/NuExtract3-W4A16-AutoRound-LLM-Compressor
- Repositorio de Intel AutoRound: https://github.com/intel/auto-round
