# stuchapin/Qwen4-35B-A3B-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound es una cuantizacion de solo pesos a 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario stuchapin. No se trata de un modelo nuevo, sino de una version de precision reducida del modelo base del equipo Qwen, orientada a facilitar su despliegue en hardware de consumo. La cuantizacion se ha realizado con AutoRound 0.18.0 y empaquetado GPTQ, reduciendo el peso en disco de aproximadamente 106 GiB a 61 GiB.

El modelo base es un transformer hibrido con arquitectura de mezcla de expertos (MoE) que combina atencion lineal Gated DeltaNet en 30 capas con atencion dispersa completa en 10 capas, e incluye una tabla de lookup n-gram (PLE) de 38 GiB que se mantiene en BF16 y esta pensada para residir en RAM de CPU. El repositorio declara 27.825.874.835 parametros reales en safetensors, aunque el nombre comercial del modelo base hace referencia a 35B. La ventana de contexto no se especifica en la informacion disponible; el ejemplo de despliegue con vLLM usa `--max-model-len 32768`.

La relevancia de esta ficha es practica: demuestra que un MoE de este tamano puede repartirse entre dos GPU de 24 GB (RTX 3090) manteniendo los pesos cuantizados en GPU y la tabla n-gram en RAM. Es una publicacion reciente (diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, y sin benchmarks de precision publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal Gated DeltaNet (30 capas) y atencion dispersa completa (10 capas); incluye tabla de lookup n-gram (PLE) |
| Parametros totales | 27.825.874.835 (segun safetensors); el nombre del modelo base indica 35B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa 32768) |
| Tipos de cuantizacion | W4A16 int4, group size 128, simetrico, empaquetado GPTQ; pesos sensibles en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa a lo largo de 40 capas, combinando dos mecanismos de atencion: Gated DeltaNet lineal en 30 capas y atencion dispersa completa en 10 capas. Incorpora ademas un experto compartido, un router (`mlp.gate`), mezcladores de hiperconexion, un indexador de atencion dispersa y una cabeza de prediccion multi-token (MTP). La tabla PLE de n-gram (capa 1) actua como memoria de lookup de 38 GiB. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La cuantizacion de este repositorio se realizo con AutoRound 0.18.0, 50 iteraciones y 128 muestras de calibracion de 2048 tokens de texto general, empaquetado `auto_round:auto_gptq`. Se cuantizaron a int4 los expertos MoE enrutados (`gate_proj`, `up_proj`, `down_proj`) y las proyecciones `q/k/v/o` de las 10 capas de atencion completa. Se mantuvieron en BF16 las capas de atencion lineal Gated DeltaNet (por su sensibilidad al redondeo), el experto compartido, el router, los mezcladores de hiperconexion, el indexador, las normas, la tabla PLE y sus proyecciones, los embeddings, `lm_head`, el codificador de vision y la cabeza MTP. La calibracion fue solo de texto y el torre de vision no se cuantizo. El proceso se ejecuto bloque a bloque en una RTX 3090 en unos 86 minutos.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es multimodal de tipo image-text-to-text, por lo que conserva la capacidad de procesar imagenes junto con texto.
- Generacion de codigo: la prueba de humo del autor incluye una busqueda binaria correcta con anotaciones de tipo en Python.
- Matematicas basicas: resuelve formulas como distancia = velocidad x tiempo.
- Seguimiento de instrucciones: responde a peticiones de listas numeradas y explicaciones tecnicas.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el modelo base incluye modo de razonamiento (thinking), segun se deduce de la nota sobre el parser de razonamiento en vLLM.
- Capacidades multilingues: no disponibles.
- Capacidad especial: cabeza de prediccion multi-token (MTP) conservada en BF16 y tabla de lookup n-gram (PLE) para memoria de contexto.

## Casos de uso

- Despliegue en hardware de consumo: el modelo cuantizado permite servir un MoE de gran tamano en dos RTX 3090 (24 GB cada una) con los pesos repartidos (11,2 GiB en GPU 0 y 10,3 GiB en GPU 1) y la tabla n-gram en RAM de CPU; adecuado para laboratorios y desarrolladores sin acceso a A100/H100.
- Inferencia multimodal local: al conservar el codificador de vision en BF16 y la pipeline image-text-to-text, permite tareas de descripcion de imagenes y preguntas sobre documentos escaneados en entornos con GPU limitada.
- Generacion de codigo asistida: las pruebas del autor muestran funciones Python correctas con type hints; puede integrarse en asistentes de programacion locales que requieran privacidad de datos.
- Experimentacion con cuantizacion: sirve como referencia para estudiar el impacto de AutoRound W4A16 en arquitecturas hibridas con atencion lineal, comparando el comportamiento de las capas cuantizadas frente a las mantenidas en BF16.
- Servicio de chat con contexto medio: con `--max-model-len 32768` en vLLM y plantilla de chat Jinja, puede desplegarse como endpoint compatible con OpenAI para conversaciones multi-turno de hasta 32k tokens.
- Investigacion sobre arquitecturas MoE hibridas: el repositorio conserva la cabeza MTP y la tabla PLE, lo que permite reproducir y analizar el comportamiento de estos componentes en un modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las pruebas realizadas son una comprobacion de cordura, no un benchmark, y que no se midieron perplejidad ni precision.

| Prueba | Resultado | Notas |
|---|---|---|
| Codigo (busqueda binaria) | Correcto | Funcion `def binary_search(...)` con type hints |
| Matematicas (distancia) | Correcto | Usa la formula adecuada |
| Arquitectura (explicacion MoE) | Correcto | Menciona gating, expertos y dispersion |
| Seguimiento de instrucciones (lista) | Correcto | Tres puntos numerados |
| Hecho factual (capital de Australia) | Correcto | "Canberra", Parliament House |
| vLLM TP=2 (capital de Francia) | Correcto | "The capital of France is Paris." |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,2 GiB en GPU 0 y 10,3 GiB en GPU 1 para los pesos cuantizados; el total en disco es de 61 GiB, de los cuales unos 38 GiB corresponden a la tabla PLE que debe residir en RAM de CPU.
- RAM de sistema: aproximadamente 41 GB libres recomendados para la tabla n-gram en vLLM (`--engram-config '{"cpu_offload": true}'`).
- GPU recomendadas: 2x RTX 3090 (probado por el autor); previsiblemente 2x RTX 4090 o cualquier par de GPU con al menos 12 GB libres por tarjeta.
- Cabe en GPU de consumo: si, en dos GPU de 24 GB; no cabe en una sola GPU de 24 GB por la tabla PLE y el reparto de capas.
- Opciones de despliegue: vLLM (probado con nightly `0.35.0rc1.dev201` y registro Qwen4 del PR #71659, o imagen `vllm/vllm-openai:qwen4`) y Transformers (`transformers>=5.26`, `auto-round>=0.18`, `trust_remote_code=True`).
- Latencia y throughput: no disponibles; el autor no realizo pruebas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-AutoRound (este) | 27,8B reales (nombre 35B) | no disponible | W4A16 int4 GPTQ | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 27,8B reales (nombre 35B) | no disponible | BF16 | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks de precision; la cuantizacion W4A16 puede degradar el rendimiento en tareas sensibles al redondeo, especialmente en las capas de atencion lineal, que se mantuvieron en BF16 precisamente por este motivo.
- La calibracion se realizo solo con texto general; el torre de vision no se cuantizo, pero tampoco se valido su comportamiento tras la cuantizacion.
- El soporte de Qwen4 en vLLM es reciente y requirio un nightly y un PR abierto en el momento de la prueba; la estabilidad en produccion no esta garantizada.
- La tabla PLE de 38 GiB debe residir en RAM de CPU; un mal manejo del `device_map` con accelerate puede provocar OOM en tarjetas de 24 GB.
- El tokenizador de Qwen4 formatea chats en Python (`encoding_qwen4.py`); en vLLM es necesario pasar explicitamente la plantilla Jinja de `tokenizer-compat/`.
- Sin un parser de razonamiento, el texto de razonamiento del modelo aparece antes de la respuesta.
- Posibles sesgos y riesgo de alucinacion: no documentados en la informacion disponible; se heredan del modelo base.
- Idiomas soportados: no disponibles.
- Licencia apache-2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el modelo cuantizado.
- Repositorio con cero descargas y cero likes; sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stuchapin/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- AutoRound (herramienta de cuantizacion): https://github.com/intel/auto-round
- vLLM PR #71659 (registro de Qwen4): no disponible como URL directa en la informacion proporcionada
- Imagen vLLM con soporte Qwen4: `vllm/vllm-openai:qwen4` (no se proporciona URL)
