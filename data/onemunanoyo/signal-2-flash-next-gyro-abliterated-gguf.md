# onemunanoyo/Signal-2-Flash-Next-Gyro-Abliterated-GGUF

## Resumen

Signal-2-Flash-Next-Gyro-Abliterated es una edición experimental del modelo AgentionAI Signal 2 Flash Next Gyro-M, un transformer denso de 125.743.653.760 parámetros (unos 125,7 mil millones) derivado a su vez de la familia Qwen3.8 Flash Next. La modificación consiste en una "abliteración": se han eliminado selectivamente las direcciones de activación asociadas a comportamientos de rechazo, usando 48 direcciones calculadas capa a capa a partir de los pesos BF16 del modelo huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated. El autor es onemunanoyo, que publica únicamente la versión cuantizada en GGUF.

El modelo resuelve un problema muy concreto: ofrecer una variante sin los mecanismos de rechazo del modelo original, manteniendo la fidelidad de comportamiento lo más alta posible. La model card reporta un incremento de perplejidad de solo +0,98 % en WikiText-2 (de 2,9028 a 2,9312) y una divergencia KL media de 0,0313 nats/token respecto al original, lo que indica una alteración funcional contenida.

Es relevante ahora porque demuestra una técnica de edición de pesos aplicada sobre un modelo de gran tamaño ya cuantizado, con verificación byte a byte de que solo se han tocado los 144 tensores del conjunto de edición. El repo pesa 129,5 GB y acumula 7.105 descargas, aunque solo 2 likes, lo que sugiere un uso instrumental más que comunitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8 Flash Next); detalles de atención no disponibles |
| Parametros totales | 125.743.653.760 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ2_0 (trellis quantisation de 2 bits para expertos/proyecciones), Q8_0 para proyecciones y tabla PLE; variantes con y sin PLE embebida |
| Idiomas soportados | no disponible |
| Licencia | qwen-community (Qwen Community License 1.0); el campo license del repo figura como "other" |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Se trata de un transformer denso de aproximadamente 125,7 mil millones de parámetros, según el recuento de safetensors del modelo base. No hay información publicada sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo original; la model card solo indica que Qwen3.8 Flash Next se distribuye bajo la Qwen Community License 1.0.

La innovación técnica de esta ficha no está en el entrenamiento sino en la edición post-hoc de pesos. El autor recupera 48 direcciones de activación capa a capa a partir de los pesos BF16 del modelo Huihui abliterated y calcula la magnitud de la edición directamente sobre los pesos decodificados de Signal 2. Las proyecciones Q8_0 se editan con un esquema `fixed_scale_dual` y las proyecciones de expertos TQ2_T con una búsqueda trellis de escala fija. La verificación reportada confirma que todos los bytes de escala de los 144 tensores editados y todos los bytes fuera del conjunto de edición coinciden con el fichero original noPLE, y que ambos modelos cargan en el runtime Strata 0.1.70 devolviendo `55` ante un prompt aritmético simple en Python.

## Capacidades

- Generación de texto conversacional: el repo está etiquetado como `conversational` y `endpoints_compatible`.
- Razonamiento aritmético básico verificado en la model card (respuesta `55` a un prompt de aritmética en Python).
- Edición orientada a reducir rechazos: la abliteración busca eliminar respuestas de negativa del modelo base, sin que se documenten garantías de calidad en dominios sensibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el modelo base Qwen sugiere cobertura multilingüe, pero no se documenta en esta ficha.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre abliteración: el modelo sirve como caso de estudio reproducible de edición de direcciones de activación sobre pesos cuantizados, con métricas de PPL y KL publicadas para validar el método.
- Evaluación de fidelidad tras edición de pesos: equipos que quieran medir cuánto degrada una abliteración a un modelo de 125B pueden usar esta variante como referencia frente al original.
- Experimentación con cuantización trellis de 2 bits: la variante TQ2_0 de 37,6 GB permite estudiar el equilibrio entre compresión agresiva y calidad en modelos de gran tamaño.
- Despliegue en entornos con restricciones de memoria: la variante noPLE de 37,6 GB, combinada con la tabla PLE Q8_0 externa de Delgon, reduce la huella frente a la variante de 92 GB.
- Pruebas de pipelines compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere integración en servicios de inferencia tipo API, útil para validar compatibilidad de runtimes.
- Comparación de runtimes GGUF: la verificación se hizo en Strata 0.1.70 y con `llama-perplexity` de strix-llama.cpp b1078, por lo que sirve para contrastar implementaciones de decodificación trellis.

## Benchmarks y rendimiento

| Métrica | Original | Abliterado | Cambio |
|---|---:|---:|---:|
| Perplejidad WikiText-2 (8 chunks, 1.016 tokens) | 2,9028 | 2,931214 | +0,028414 (+0,98 %) |
| Divergencia KL media (original → abliterado) | — | 0,031318 nats/token | — |

Condiciones de evaluación: `llama-perplexity` de strix-llama.cpp b1078 (`dc55218`, Windows Vulkan) con `-c 256 -b 256 -ub 64 --chunks 8`, sobre los primeros 8 chunks del test split raw de WikiText-2. Ambas ejecuciones usaron el GGUF noPLE con la misma tabla PLE Q8_0 externa. Los valores de PPL provienen de logits sin comprimir; el KL usa las probabilidades de referencia comprimidas a 16 bits de la herramienta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante TQ2_0 completa ocupa 91,97 GB en disco; la variante noPLE, 37,57 GB. A esto hay que sumar la tabla PLE Q8_0 externa en el caso noPLE y el espacio de contexto/KV cache.
- GPU recomendadas: para la variante de 92 GB se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) con offload parcial, o varias GPUs; para la variante noPLE de 37,6 GB, una A100 40GB o dos RTX 4090 de 24 GB.
- Cabe en GPU de consumo: la variante noPLE de 37,6 GB no cabe en una sola RTX 4090 de 24 GB; requiere dos unidades o ejecución parcial en CPU.
- Opciones de despliegue: runtime Strata 0.1.70 (verificado por el autor) y strix-llama.cpp b1078 con soporte Vulkan. Compatibilidad con llama.cpp estándar, vLLM, Ollama o TGI no está confirmada en la información disponible, y la cuantización trellis TQ2_0 probablemente requiera runtimes específicos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---:|---|---|---|---|
| Signal-2-Flash-Next-Gyro-Abliterated (este) | 125,7B | no disponible | TQ2_0 + Q8_0, GGUF | qwen-community | Abliterado, verificado con PPL/KL |
| agentionai/Signal-2-Flash-Next-Gyro-GGUF | 125,7B (base) | no disponible | GGUF | no disponible | Modelo original sin abliterar |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-GGUF | no disponible | no disponible | GGUF | no disponible | Fuente de las 48 direcciones de abliteración |

No se dispone de datos de rendimiento comparativo entre estos tres modelos más allá de la PPL y KL reportadas frente al original.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo: el modelo puede producir contenido que el original bloquearía, con implicaciones legales y de seguridad en producción.
- El incremento de PPL (+0,98 %) y la KL de 0,0313 nats/token indican una desviación medible; en tareas sensibles a la fidelidad la degradación puede ser mayor que en WikiText-2.
- La evaluación se limita a 1.016 tokens de WikiText-2 en Windows con Vulkan: muestra pequeña y no representativa de todos los dominios.
- La licencia Qwen Community License 1.0 impone restricciones de uso comercial que deben revisarse antes de desplegar; el campo del repo figura como "other", lo que añade ambigüedad.
- La cuantización TQ2_0 de 2 bits es agresiva y puede degradar la calidad frente a Q8_0 o BF16, especialmente en razonamiento complejo y código.
- La variante noPLE depende de una tabla PLE externa (Delgon) y de un runtime con soporte Gyro; no es un GGUF estándar portable.
- No hay información sobre sesgos, idiomas soportados ni contexto máximo, lo que impide evaluar su idoneidad multilingüe o para contextos largos.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Signal-2-Flash-Next-Gyro-Abliterated-GGUF
- Modelo base: https://huggingface.co/agentionai/Signal-2-Flash-Next-Gyro-GGUF
- Modelo fuente de abliteración: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-GGUF
- Tabla PLE Q8_0 externa: https://huggingface.co/Delgon/Qwen3.8-Flash-Next-PLE-GGUF
- Runtime strix-llama.cpp b1078: https://github.com/halo-box/strix-llama.cpp/releases/tag/b1078
- Dataset WikiText-2 raw: https://huggingface.co/datasets/ggml-org/ci/blob/927b3642933080f1b0e811e2f916e14c292992f9/wikitext-2-raw-v1.zip
