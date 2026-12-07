# Vishva007/Qwen3.5-2B-NVFP4

## Resumen

Qwen3.5-2B-NVFP4 es una version cuantizada del modelo multimodal Qwen/Qwen3.5-2B, publicado por el usuario Vishva007 (la model card lo atribuye a OpenTensorLab) bajo licencia Apache 2.0. Se trata de una cuantizacion NVFP4 en esquema W4A16 —pesos en FP4 de 4 bits con escalado por microgrupos y activaciones en 16 bits— generada con AutoRound, el metodo de cuantizacion basado en descenso de gradiente con signo desarrollado por Intel, y exportada mediante `compressed-tensors` en formato `llm_compressor`.

El modelo base Qwen3.5-2B es un transformer multimodal de 2.213.241.664 parametros (segun los pesos safetensors del repo) que procesa texto e imagen, con capacidades de razonamiento y conversacion. Esta version cuantizada conserva en BF16 la torre de vision, las capas de atencion lineal (`linear_attn`) y los modulos de prediccion multi-token (`mtp` y `mtp.fc`), de modo que las partes sensibles a la precision numerica no sufren degradacion por la cuantizacion.

La relevancia practica del modelo esta en que reduce el peso de los pesos a 4 bits manteniendo activaciones en 16 bits, lo que permite desplegar un modelo multimodal de 2B en GPUs con poca VRAM y, ademas, soporta decodificacion especulativa nativa mediante MTP. El repo ocupa 3,1 GB y esta pensado para servirse con vLLM. Es una opcion interesante para prototipado de asistentes multimodales en hardware modesto, aunque conviene tener en cuenta que se trata de una publicacion de terceros con muy poca traccion (71 descargas, 1 like) y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con atencion lineal y modulo MTP; familia Qwen3.5 |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio de vLLM usa `--max-model-len 18000` y `max_length 65536` para el procesador multimodal |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos FP4, activaciones 16 bits), grupo de 16, simetrico; vision tower, `linear_attn` y `mtp`/`mtp.fc` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (formato `llm_compressor`) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 con 2,2 mil millones de parametros. La arquitectura incorpora componentes de atencion lineal (`linear_attn`), una torre de vision para entrada image-text-to-text y un modulo de prediccion multi-token (MTP) que actua como cabezal de borrador para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos no aparecen en la informacion proporcionada.

La innovacion tecnica de esta version concreta es la cuantizacion: AutoRound con esquema NVFP4, 1000 iteraciones, 512 muestras de calibracion, tamano de lote 4 y longitud de secuencia 2048, con `torch.compile` desactivado. La exportacion a `compressed-tensors` preserva explicitamente en bfloat16 la torre visual (`quant_nontext_module`), las capas de atencion lineal y los modulos MTP, de forma que la decodificacion especulativa y los mecanismos de atencion mantienen su comportamiento nativo. El resultado es un checkpoint de 3,1 GB que combina pesos de 4 bits con componentes criticos en 16 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento: el modelo soporta modo thinking, controlable mediante la plantilla de chat (`enable_thinking`).
- Entrada multimodal image-text-to-text: procesa imagenes junto con texto, con soporte de hasta 50 imagenes por prompt segun el ejemplo de servicio.
- Tool calling / function calling: el ejemplo de vLLM activa `--enable-auto-tool-choice` con el parser `qwen3_coder`.
- Razonamiento multi-paso y uso como agente, apoyado por el parser de herramientas y el modo thinking.
- Decodificacion especulativa nativa mediante MTP, con 1 a 3 tokens especulativos configurables.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia multimodal en prototipos: un asistente que recibe capturas de pantalla o fotos y responde en texto, aprovechando la torre de vision conservada en BF16 para mantener precision en OCR y razonamiento visual.
- Extraccion de datos de documentos escaneados: el modelo puede procesar imagenes de facturas o formularios y devolver campos estructurados mediante tool calling, con el parser `qwen3_coder` de vLLM.
- Agentes con acceso a herramientas: integrado en un bucle de agente que llama a APIs externas (busqueda, calculo, bases de datos) gracias al soporte nativo de function calling y razonamiento multi-paso.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 18.000 tokens en la configuracion de ejemplo, suficiente para hilos largos con historial e imagenes adjuntas.
- Despliegue en GPU de consumo: al ocupar 3,1 GB en disco y usar pesos de 4 bits, cabe en tarjetas con 8-12 GB de VRAM, lo que permite montar un servicio de inferencia local para pruebas y demos.
- Generacion aumentada por recuperacion (RAG) con imagenes: indexar documentos y figuras y pasar las paginas relevantes como imagenes al modelo, que las interpreta directamente sin necesidad de un OCR separado.
- Servicio de alto throughput con decodificacion especulativa: activando MTP con 3 tokens especulativos en vLLM se reduce la latencia por token en cargas de generacion larga, util para pipelines de resumen por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan aproximadamente 1,1 GB (2,2B parametros a 4 bits), mas los modulos en BF16 (vision tower, atencion lineal y MTP), lo que deja el checkpoint en 3,1 GB en disco. Con cache KV en FP8 y contexto de 18.000 tokens, una estimacion razonable es 6-10 GB de VRAM, aunque no hay mediciones publicadas.
- GPU recomendadas: cualquier GPU con soporte de FP4 y kernels de `compressed-tensors` en vLLM; para produccion, A100, H100 o L40S. El ejemplo oficial de despliegue usa RunPod con imagenes CUDA 12.6 a 13.4 y PyTorch 2.12 a 2.15.
- GPU de consumo: si cabe en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) siempre que el backend soporte el esquema NVFP4; conviene verificar la compatibilidad de kernels antes de comprar hardware.
- Opciones de despliegue: vLLM es el backend documentado, con flags para prefix caching, chunked prefill, cache KV en FP8, tool calling y MTP especulativo. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor afirma que MTP acelera el throughput pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-NVFP4 (este) | 2,2B | no disponible (ejemplo a 18k) | Texto + imagen | Apache 2.0 | safetensors / compressed-tensors | Cuantizado W4A16, MTP, requiere vLLM |
| Qwen/Qwen3.5-2B (base) | 2,2B | no disponible | Texto + imagen | Apache 2.0 | safetensors BF16 | Referencia de precision completa |
| Otros Qwen3.5-2B cuantizados (GGUF, AWQ, GPTQ) | 2,2B | segun backend | Texto + imagen | Apache 2.0 | GGUF, safetensors | Compatibles con llama.cpp/Ollama; no disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados: no se puede verificar la perdida de precision frente al modelo base en tareas de razonamiento, codigo o vision.
- Publicacion de terceros: el repo pertenece a Vishva007, no a Alibaba/Qwen; la trazabilidad del proceso de cuantizacion depende de la model card y no de un pipeline oficial.
- Traccion minima: 71 descargas y 1 like en el momento de la consulta, lo que reduce la probabilidad de que los problemas de compatibilidad esten documentados por la comunidad.
- Dependencia de backend: el formato `compressed-tensors` con NVFP4 esta pensado para vLLM; otros motores (llama.cpp, Ollama, TGI) no estan documentados y pueden no cargar el checkpoint.
- Riesgo de alucinacion: inherente a los modelos de 2B, especialmente en tareas de razonamiento largo y en interpretacion de imagenes densas en texto.
- Idiomas: no se especifican los idiomas soportados; el rendimiento en castellano no esta verificado.
- Contexto: la model card no declara la ventana nativa; el valor de 18.000 tokens del ejemplo de vLLM es una configuracion de servicio, no necesariamente el maximo del modelo.
- Licencia Apache 2.0: permite uso comercial, pero al ser una obra derivada conviene conservar los avisos de atribucion del modelo base y revisar los terminos de Qwen.
- El ejemplo de servicio usa `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; conviene auditar el contenido antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishva007/Qwen3.5-2B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- AutoRound (Intel): https://github.com/intel/auto-round
- Repositorio `compressed-tensors`: no disponible en la informacion proporcionada
- Documentacion de vLLM: no disponible en la informacion proporcionada
- RunPod (plataforma de despliegue citada en la model card): https://runpod.io
- Paper o blog del modelo: no disponible en la informacion proporcionada
