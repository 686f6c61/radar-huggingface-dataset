# ThakiCloud/Thaki-BanCode-KoEn-v2-onnx

## Resumen

Thaki-BanCode-KoEn-v2 (ONNX) es la exportación precompilada a ONNX del modelo ThakiCloud/Thaki-BanCode-KoEn-v2, un clasificador de bloques de código en coreano e inglés diseñado como componente de un guardrail para LLM (escáner estilo BanCode). Lo desarrolla ThakiCloud y se distribuye como un único `model.onnx` autocontenido para consumidores de ONNX Runtime, en concreto el motor de escaneo TASC de la propia empresa.

El modelo es un fine-tune de `jhu-clsp/mmBERT-small`, un encoder multilingüe de la familia ModernBERT, y resuelve una tarea binaria de clasificación de texto: determinar si un fragmento de texto contiene código (`code`) o no (`no_code`). Su relevancia práctica radica en que permite filtrar y detectar bloques de código en prompts y respuestas de LLM dentro de pipelines de seguridad, con una huella muy reducida y ejecución en CPU.

La exportación es FP32, opset 17, sin cuantización, con los 138 inicializadores de pesos embebidos en el propio grafo. La paridad con el modelo PyTorch original es prácticamente exacta (diferencia máxima de logits de 1,9e-5 y 250/250 coincidencias de etiqueta). El repositorio no incluye tokenizer ni datos de entrenamiento o evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base `jhu-clsp/mmBERT-small`) |
| Parametros totales | No disponible (el repo ocupa 0,6 GB, pero no se indica el recuento exacto en la informacion proporcionada) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (`max_length = 256`, truncacion descartando tokens posteriores) |
| Tipos de cuantizacion | Solo FP32 (sin cuantizacion en esta exportacion) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos y `config.json`); modelo base MIT |
| Formato de pesos | ONNX (`model.onnx`, grafo autocontenido, sin fichero sidecar) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT desarrollado por el CLSP de la Universidad Johns Hopkins, y se ha afinado como clasificador binario con dos etiquetas: `0 = code` y `1 = no_code`. La exportación a ONNX se realizó con `torch.onnx.export` en la ruta legacy (`dynamo=False`), opset 17 y precisión FP32, sin modificar los pesos. El grafo tiene dos entradas (`input_ids` y `attention_mask`, ambas int64 de forma `[batch, seq]`, sin `token_type_ids`) y una salida `logits` de forma `[batch, 2]`.

El perfil operativo congelado del modelo es de una sola pasada: truncado a 256 tokens, softmax sobre los dos logits y umbral de detección `P(code) > 0.5` sin redondeo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card indica explícitamente que los datos de entrenamiento y selección se acreditan en el `NOTICE.md` del repositorio fuente y no se redistribuyen aquí. La verificación de paridad frente al modelo PyTorch original reporta una diferencia máxima de logits de 1,9e-5, coincidencia de etiqueta en 250/250 casos y decisiones de umbral idénticas.

## Capacidades

- Clasificación binaria de texto: detecta si un fragmento contiene código (`code`) o no (`no_code`).
- Detección de bloques de código en coreano e inglés, orientada a guardrails de LLM.
- Ejecución en ONNX Runtime con `CPUExecutionProvider`, sin necesidad de GPU.
- Inferencia por lotes (`batch`) con padding y truncado a 256 tokens.
- Integración como componente de escáner de seguridad (motor TASC de ThakiCloud).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtrado de prompts en guardrails de LLM: el modelo clasifica cada mensaje de entrada y, si `P(code) > 0.5`, el pipeline puede aplicar políticas específicas (por ejemplo, bloquear o registrar) antes de enviar el prompt al modelo generativo. Es adecuado por su baja latencia en CPU y su umbral operativo ya fijado.
- Detección de código en respuestas de LLM: permite etiquetar automáticamente salidas que contienen bloques de código para enrutarlas a revisión, sandboxing o renderizado seguro, con truncado a 256 tokens suficiente para cabeceras y fragmentos representativos.
- Moderación de contenido en plataformas coreanas e inglesas: clasificación de publicaciones o comentarios para identificar intentos de inyección de código o payloads, aprovechando el soporte bilingüe ko/en.
- Enrutamiento de consultas en asistentes de programación: distinguir consultas que incluyen código de las que son puramente conversacionales para dirigirlas a un modelo de código o a un modelo general, reduciendo coste computacional.
- Auditoría de logs y telemetría: procesamiento por lotes en ONNX Runtime CPU de grandes volúmenes de texto para marcar registros que contienen código, sin requerir infraestructura GPU.
- Preprocesado en pipelines de CI/CD de seguridad: integración del `model.onnx` en un job que escanea artefactos textuales (issues, PRs, documentación) y bloquea aquellos con código no autorizado, gracias a que el grafo es autocontenido y no depende de ficheros externos.
- Clasificación en entornos con recursos limitados: despliegue en contenedores sin GPU o en el borde, ya que el modelo es un encoder pequeño exportado en FP32 y ejecutable con ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de rendimiento reportada es la paridad de la exportación ONNX frente al modelo PyTorch original: diferencia máxima de logits de 1,9e-5, coincidencia de etiqueta en 250/250 casos y decisiones de umbral idénticas. No se proporcionan cifras de precisión, recall, F1 ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el repo ocupa 0,6 GB en FP32, por lo que la huella de memoria es inferior a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el modelo está pensado para `CPUExecutionProvider` de ONNX Runtime.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) y también en CPU sin aceleración.
- Opciones de despliegue: ONNX Runtime (proveedor CPU documentado), con posibilidad de proveedores CUDA/TensorRT de ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que es un clasificador y no un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-BanCode-KoEn-v2 (ONNX) | No disponible (base mmBERT-small) | 256 tokens | Clasificacion binaria code/no_code (ko/en) | CC BY-SA 4.0 (base MIT) | Hugging Face, ONNX |
| ThakiCloud/Thaki-BanCode-KoEn-v2 (PyTorch) | No disponible (base mmBERT-small) | 256 tokens | Clasificacion binaria code/no_code (ko/en) | CC BY-SA 4.0 (base MIT) | Hugging Face |
| jhu-clsp/mmBERT-small | No disponible | No disponible | Encoder multilingue base (no clasificador especifico) | MIT | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El tokenizer no está incluido en el repositorio: debe cargarse desde `jhu-clsp/mmBERT-small` en la revisión fijada `abc32620dd4f6ab06f5fbe905dc25f310618e09f`, y los términos de esos ficheros (incluidos, si aplican, los Gemma Terms of Use por el tokenizer de Gemma 2) no están cubiertos por la licencia del repositorio.
- El truncado a 256 tokens descarta los tokens posteriores, por lo que fragmentos de código largos pueden clasificarse solo por su cabecera.
- El umbral operativo está congelado en `P(code) > 0.5` sin redondeo; desviarse de él requiere recalibrar sobre datos propios.
- Solo cubre coreano e inglés; el rendimiento en otros idiomas no está documentado.
- Es un clasificador binario: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de sesgo y de alucinación no evaluado en la información disponible; al ser un clasificador, el riesgo principal es de falsos positivos y falsos negativos en la detección de código.
- La licencia CC BY-SA 4.0 de los pesos implica obligaciones de atribución y de compartir bajo la misma licencia las obras derivadas; revisar `LICENSE.md` y `NOTICE.md` antes de uso comercial.
- El repositorio no contiene datos de entrenamiento ni de evaluación, lo que limita la reproducibilidad y la auditoría del modelo.
- El modelo se distribuye con 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Repositorio ONNX: https://huggingface.co/ThakiCloud/Thaki-BanCode-KoEn-v2-onnx
- Repositorio fuente (PyTorch): https://huggingface.co/ThakiCloud/Thaki-BanCode-KoEn-v2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Revisión fijada del tokenizer: https://huggingface.co/jhu-clsp/mmBERT-small/tree/abc32620dd4f6ab06f5fbe905dc25f310618e09f
