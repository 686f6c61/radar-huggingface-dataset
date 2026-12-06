# Vishva007/MiMo-V2.6-Distill-Qwen-9B-W4A16-AutoRound

## Resumen

MiMo-V2.6-Distill-Qwen-9B-W4A16-AutoRound es una cuantizacion de 4 bits del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario Vishva007. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: aplica AutoRound/SignRound sobre los pesos del modelo base de Xiaomi para reducir el coste de memoria en inferencia manteniendo las capacidades agenticas, de codigo y de tool calling del original. La arquitectura declarada es qwen3_5, con pipeline image-text-to-text, lo que indica que el modelo base es multimodal.

El interes de esta publicacion es practico: el esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) con group_size 32 reduce el peso en VRAM respecto al modelo en bfloat16, mientras que los modulos visuales y las capas de Multi-Token Prediction (MTP) se conservan sin cuantizar para preservar la fidelidad multimodal y la decodificacion especulativa. Esta pensado para servir con vLLM con tool calling y decodificacion especulativa activadas.

Conviene senalar una discrepancia importante: la model card describe un modelo de 9B, pero los safetensors del repositorio suman 2.491.309.296 parametros, es decir, aproximadamente 2,5B. El tamano del repo (9,0 GB) es coherente con pesos de 4 bits de un modelo de ese orden, no de 9B en bfloat16. Esta ficha recoge ambos datos y advierte de la inconsistencia, ya que afecta directamente a las estimaciones de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal con capas MTP), segun tags del repositorio |
| Parametros totales | 2.491.309.296 segun safetensors; la model card y el nombre indican 9B (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada (max-model-len) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), group_size 32, simetrica; modulos visual y MTP en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, que segun los tags corresponde a la familia qwen3_5 y conserva modulos multimodales (image-text-to-text) y capas de Multi-Token Prediction. La cuantizacion se realizo con AutoRound/SignRound con 1000 iteraciones, simetria activada y group_size 32, calibrada con 512 muestras de longitud 2048 (batch_size 2, gradient_accumulate_steps 4). Los modulos mtp, mtp.fc y visual se mantienen en bfloat16 sin cuantizar, lo que permite mantener la decodificacion especulativa y el procesamiento de imagen con precision nativa.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni detalles de la destilacion que sugiere el nombre. La model card del checkpoint cuantizado no los incluye y no se han proporcionado fuentes adicionales. La innovacion tecnica documentada es la propia cuantizacion AutoRound con preservacion selectiva de modulos sensibles (vision y MTP) y el soporte de decodificacion especulativa mediante MTP en vLLM.

## Capacidades

- Generacion de texto y razonamiento conversacional, con modo thinking configurable mediante etiquetas think y el parametro enable_thinking del chat template.
- Generacion de codigo, segun los tags code y el parser qwen3_coder configurado para tool calling.
- Tool calling y function calling nativo en vLLM mediante --enable-auto-tool-choice y --tool-call-parser qwen3_coder.
- Razonamiento agentico multi-paso, indicado por el tag agentic y el uso previsto en el modelo base.
- Capacidades multimodales de imagen a texto: el pipeline es image-text-to-text y el encoder visual se conserva en bfloat16.
- Consultas estructuradas de decision sobre imagenes mediante el endpoint /v1/systemone documentado en la model card (estado, imagenes y preguntas con criterios de eleccion).
- Decodificacion especulativa con Multi-Token Prediction (metodo mtp, 1 token especulativo), que acelera la generacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en produccion: el modelo soporta tool calling con parser qwen3_coder y puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas (ejecutar tests, consultar repositorios) en varios pasos.
- Analisis y clasificacion de imagenes con salida estructurada: mediante el endpoint /v1/systemone se pueden enviar imagenes junto con preguntas de eleccion y criterios, util para moderacion de contenido, inspeccion de calidad o verificacion documental con respuestas JSON.
- Atencion al cliente multimodal: con 32.768 tokens de contexto puede gestionar conversaciones multi-turno y adjuntos de imagen, manteniendo el historial y llamando a APIs internas de pedidos o incidencias.
- Asistente de soporte tecnico con acceso a herramientas: el modo agente y el tool calling permiten consultar bases de conocimiento, abrir tickets o ejecutar diagnosticos de forma encadenada.
- Automatizacion de tareas de back office: extraccion de datos de capturas o documentos y generacion de respuestas estructuradas, aprovechando la preservacion del encoder visual en bfloat16.
- Prototipado e investigacion en GPU de consumo: al ser una cuantizacion W4A16 de un modelo de aproximadamente 2,5B parametros segun safetensors, es viable en tarjetas consumer para experimentacion con vLLM y decodificacion especulativa.
- Servicio de alto rendimiento con vLLM: la configuracion recomendada (prefix caching, chunked prefill, kv-cache fp8, max-num-seqs 128) apunta a despliegues con concurrencia moderada y baja latencia por token gracias al MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos de 4 bits y ~2,5B parametros (dato de safetensors), los pesos ocupan aproximadamente 1,3-1,5 GB, mas activaciones, cache KV y modulos visual/MTP en bfloat16; el repo completo pesa 9,0 GB, por lo que conviene reservar margen. Si el modelo real fuese de 9B, los pesos en 4 bits rondarian los 4,5-5 GB y la VRAM total seria considerablemente mayor.
- GPU recomendadas: para servicio con vLLM y la configuracion documentada (contexto 32K, kv-cache fp8, 128 secuencias), se recomiendan A100 40/80 GB, H100 o L40S. Para una sola GPU consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberia ser suficiente si se confirma el tamano de ~2,5B; con 9B reales tambien cabria en 24 GB con contexto reducido.
- GPU consumer: si, previsiblemente en RTX 4090, 3090, 4080 o 4070 Ti Super, siempre verificando primero el numero real de parametros del checkpoint.
- Opciones de despliegue: vLLM es la via documentada y recomendada (con --trust-remote-code, tool parser qwen3_coder, reasoning parser qwen3 y speculative-config mtp). Transformers queda soportado por la libreria declarada. No se documenta soporte de llama.cpp, Ollama ni TGI para este checkpoint cuantizado con AutoRound.
- Latencia y throughput: no disponible. La model card no aporta cifras; la decodificacion especulativa con 1 token MTP deberia mejorar el throughput frente a decodificacion estandar, pero sin numeros publicados no se puede cuantificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-W4A16-AutoRound (este) | 2,49B segun safetensors; 9B segun model card | 32.768 tokens (config. vLLM) | W4A16 AutoRound | MIT | Hugging Face, 81 descargas |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (base) | 9B segun nombre | no disponible | bfloat16 nativo | no disponible en la informacion | Hugging Face |
| Qwen3 de tamano equivalente | no disponible | no disponible | multiples | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de tamano: los safetensors indican 2,49B parametros frente a los 9B del nombre y la model card. Verificar antes de dimensionar infraestructura o comparar con el modelo base.
- Es un checkpoint cuantizado de terceros (usuario Vishva007), no una publicacion oficial de Xiaomi; la calidad de la cuantizacion no esta validada con benchmarks publicos.
- La cuantizacion W4A16 puede degradar ligeramente el razonamiento y la fidelidad en tareas sensibles, aunque se preserven vision y MTP en bfloat16.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de fiabilidad.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- La model card incluye enlaces de afiliado a RunPod y plantillas de despliegue del autor; no son parte del modelo y deben tratarse con cautela.
- El endpoint /v1/systemone requiere versiones nightly de vLLM (> v0.32.0 segun la model card); en versiones estables puede no estar disponible.
- El uso comercial esta permitido por la licencia MIT, pero la licencia del modelo base deberia confirmarse de forma independiente antes de un despliegue en produccion.
- El repositorio tiene muy poca traccion (81 descargas, 1 like) y no hay garantia de mantenimiento.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Vishva007/MiMo-V2.6-Distill-Qwen-9B-W4A16-AutoRound
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- RunPod (enlace de afiliado incluido en la model card): https://runpod.io?ref=iabrlp7z
- Plantillas de despliegue RunPod del autor: https://runpod.io/console/deploy?template=0rsw686010&ref=iabrlp7z (y variantes listadas en la model card)
- Paper o blog de AutoRound/SignRound: no disponible en la informacion proporcionada
- Repositorio de vLLM: no disponible en la informacion proporcionada
