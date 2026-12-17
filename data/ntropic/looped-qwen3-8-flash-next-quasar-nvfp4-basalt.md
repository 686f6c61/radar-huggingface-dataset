# Ntropic/Looped-Qwen3.8-Flash-Next-QUASAR-NVFP4-Basalt

## Resumen

Looped-Qwen3.8-Flash-Next-QUASAR-NVFP4-Basalt es un adaptador de cuantización publicado por el usuario Ntropic sobre el modelo base alesha-pro/Looped-Qwen3.8-Flash-Next, un transformer con mecanismo de bucle (looped transformer) derivado de la familia Qwen3.8-Flash-Next. El repositorio no contiene pesos completos del modelo, sino checkpoints de adaptador en formato NVFP4 (punto flotante de 4 bits nativo de NVIDIA) empaquetados para el motor de inferencia Basalt. Ocupa 0,3 GB en disco e incluye dos variantes: una que solo cubre las capas mixer y otra de adaptador completo que abarca 863 tensores.

La relevancia de esta ficha radica en que documenta una técnica concreta de compresión extrema (NVFP4) aplicada a un modelo con arquitectura de bucle, con cero tokens de calibración, y con métricas de rendimiento medidas en una RTX 5090 (32 GB). El adaptador permite ejecutar el modelo base en hardware de consumo con velocidades de prefill de 2.503 a 2.840 tok/s y decodificación de aproximadamente 203 tok/s en configuración de dos pasadas de bucle con MTP especulativo (`spec=8`).

La información disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y benchmarks de calidad, por lo que numerosos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con pasadas de bucle); adaptador NVFP4 sobre el modelo base |
| Parametros totales | No disponible (el repo contiene adaptadores, no pesos completos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato nativo NVIDIA); adaptador en dos ediciones: mixer-only y whole-adapter |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (checkpoint de runtime Basalt) y archivo empaquetado de 37,9 MiB; checkpoint de runtime de 130,5 MiB |
| Tamano del repositorio | 0,3 GB |
| Modelo base | alesha-pro/Looped-Qwen3.8-Flash-Next |
| Cobertura del adaptador | 863 tensores (edición whole-adapter), con cero tokens de calibración |
| Libreria / motor | Basalt (motor parcheado requerido) |

## Arquitectura y entrenamiento

El modelo base es un looped transformer, es decir, una arquitectura en la que un mismo bloque de capas se reutiliza en varias pasadas secuenciales sobre la representación, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. El adaptador QUASAR NVFP4 de Ntropic se aplica sobre ese modelo base en dos configuraciones: una restringida a las capas mixer y otra que cubre el adaptador completo con 863 tensores. La cuantización NVFP4 se realiza sin tokens de calibración, lo que simplifica el proceso de conversión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones concretas del modelo base más allá del mecanismo de bucle y el uso de MTP (multi-token prediction) para decodificación especulativa, que el autor emplea con `spec=8` en sus benchmarks. El autor indica que se debe usar el motor Basalt parcheado y mantener el JSON de configuración junto al archivo safetensors correspondiente.

## Capacidades

- Generación de texto autoregresiva mediante el modelo base Qwen3.8-Flash-Next con bucle.
- Decodificación especulativa con MTP (multi-token prediction) en configuración `spec=8`.
- Ejecución en dos pasadas de bucle (two loop passes) según la configuración medida por el autor.
- Cuantización NVFP4 para reducir huella de memoria y acelerar la inferencia en GPUs NVIDIA compatibles.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el adaptador NVFP4 permite ejecutar el modelo base en una RTX 5090 (32 GB) con prefill de 2.503–2.840 tok/s y decodificación de ~203 tok/s, adecuado para prototipado y uso personal.
- Investigación sobre looped transformers: el adaptador facilita experimentar con el número de pasadas de bucle y comparar configuraciones sin necesidad de recalibrar la cuantización.
- Evaluación de cuantización NVFP4: sirve como caso de estudio para medir el impacto de la cuantización de 4 bits sin tokens de calibración sobre la calidad y la velocidad.
- Despliegue con decodificación especulativa: la integración con MTP (`spec=8`) lo hace útil en escenarios donde la latencia de decodificación es crítica, como generación interactiva.
- Benchmarking de motores de inferencia: el autor publica métricas comparando base original y base podada, lo que permite usar el adaptador para validar el rendimiento de motores como Basalt frente a otras alternativas.
- Fine-tuning ligero sobre el adaptador: al ser un adaptador de bajo rango en NVFP4, puede servir como punto de partida para ajustes específicos de dominio manteniendo el modelo base congelado.

## Benchmarks y rendimiento

Métricas publicadas por el autor en RTX 5090 (32 GB), Ryzen 9 7950X, 48 GB DDR5, con dos pasadas de bucle y MTP `spec=8`:

| Metrica | Base original (jesdga/Qwen3.8-Flash-Next-Basalt) | Base podada (Ntropic/Qwen3.8-Flash-Next-Basalt-latin-all) |
|---|---:|---:|
| Prefill | 2.503 tok/s | 2.840 tok/s |
| Decodificacion por peticion | 203,2 tok/s | 203,7 tok/s |

Las cifras corresponden a ejecuciones separadas con los adaptadores indicados (mixer-only y whole-adapter). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; las mediciones se realizaron en una RTX 5090 de 32 GB, lo que sugiere que el modelo base cuantizado en NVFP4 cabe en ese presupuesto.
- GPU recomendadas: RTX 5090 (32 GB) es la única verificada por el autor. No se documentan pruebas en A100, H100 ni otras GPUs.
- GPU de consumo: sí, cabe en RTX 5090; no hay datos para RTX 4090 u otras.
- Opciones de despliegue: motor Basalt parcheado (requerido); el autor enlaza su Inference Manager (https://github.com/Ntropic/inference-manager). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 2.503–2.840 tok/s y decodificación de ~203 tok/s en RTX 5090 con MTP `spec=8` y dos pasadas de bucle.
- Requisito de configuración: mantener el JSON junto al safetensors correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next-QUASAR-NVFP4-Basalt (este) | Adaptador NVFP4 sobre base no especificado | No disponible | Prefill 2.503–2.840 tok/s; decode ~203 tok/s en RTX 5090 | MIT | Hugging Face (0 descargas, 1 like) |
| jesdga/Qwen3.8-Flash-Next-Basalt (base original) | No disponible | No disponible | Prefill 2.503 tok/s; decode 203,2 tok/s | No disponible | Hugging Face |
| Ntropic/Qwen3.8-Flash-Next-Basalt-latin-all (base podada) | No disponible | No disponible | Prefill 2.840 tok/s; decode 203,7 tok/s | No disponible | Hugging Face |
| alesha-pro/Looped-Qwen3.8-Flash-Next (modelo base) | No disponible | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks de calidad para construir una comparativa más amplia con modelos de la misma categoría.

## Limitaciones y advertencias

- El repositorio contiene únicamente adaptadores NVFP4, no pesos completos; es imprescindible descargar el modelo base alesha-pro/Looped-Qwen3.8-Flash-Next.
- Requiere el motor Basalt parcheado y el JSON de configuración junto al safetensors; no es un checkpoint estándar utilizable en vLLM, llama.cpp u otros motores sin adaptación.
- La cuantización NVFP4 de 4 bits puede degradar la calidad respecto al modelo en precisión completa; no se publican métricas de calidad que cuantifiquen esa pérdida.
- Los benchmarks de rendimiento provienen de una única configuración hardware (RTX 5090) y no son extrapolables a otras GPUs.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 1 like, lo que indica que no ha sido validado por la comunidad.
- Aunque la licencia declarada es MIT, el modelo base tiene su propia licencia (MIT según la model card); conviene verificar compatibilidad antes de uso comercial.
- El adaptador se publicó en diciembre de 2026; no hay evidencia de mantenimiento posterior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ntropic/Looped-Qwen3.8-Flash-Next-QUASAR-NVFP4-Basalt
- Checkpoint mixer-only y config: https://huggingface.co/Ntropic/Looped-Qwen3.8-Flash-Next-QUASAR-NVFP4-Basalt/tree/main/mixers
- Checkpoint whole-adapter, archivo y configs: https://huggingface.co/Ntropic/Looped-Qwen3.8-Flash-Next-QUASAR-NVFP4-Basalt/tree/main/whole
- Modelo base: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Base original: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Base podada: https://huggingface.co/Ntropic/Qwen3.8-Flash-Next-Basalt-latin-all
- Inference Manager: https://github.com/Ntropic/inference-manager
