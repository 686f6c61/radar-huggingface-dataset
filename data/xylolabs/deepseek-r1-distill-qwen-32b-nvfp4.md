# Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4

## Resumen

DeepSeek-R1-Distill-Qwen-32B-NVFP4 es una version cuantizada en formato NVFP4 (4 bits con escalado de bloque) del modelo DeepSeek-R1-Distill-Qwen-32B, publicada por Xylolabs mediante la herramienta ModelOpt de NVIDIA. El modelo base es un transformer denso de 32.000 millones de parametros derivado de Qwen2.5-32B, destilado a partir de DeepSeek-R1 para tareas de razonamiento, y esta orientado a generacion de texto conversacional con modo de razonamiento extendido (etiquetas think).

La cuantizacion W4A16_NVFP4 reduce el peso del checkpoint a 20,670 GB en cinco shards, manteniendo en BF16 las capas `embed_tokens`, `lm_head` y las layer norms. Segun las mediciones del autor en NVIDIA H200, la perdida de calidad frente al modelo BF16 es muy baja: KL de 0,021780 en WikiText-2 y 0,011824 en texto held-out, con una tasa de acuerdo top-1 superior al 93 % en los tres conjuntos evaluados.

Es relevante ahora porque permite ejecutar un modelo de razonamiento de 32B en GPUs con soporte nativo de FP4 (arquitectura Blackwell), reduciendo el consumo de memoria y aumentando el throughput respecto al BF16 sin una degradacion apreciable de la calidad. La licencia MIT del repositorio facilita su uso comercial, aunque el modelo base tiene su propia licencia que debe verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, base Qwen2.5-32B) |
| Parametros totales | 32B (modelo base; recuento sin verificar en el repo cuantizado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos FP4, activaciones BF16), ModelOpt |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (repositorio); licencia del modelo base sujeta a verificacion |
| Formato de pesos | safetensors (5 shards, 20,670 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B` (revision `711ad2ea6a`). El modelo base es un transformer denso de tipo Qwen2 con 32B de parametros, obtenido por DeepSeek mediante destilacion de capacidades de razonamiento desde DeepSeek-R1 sobre la arquitectura Qwen2.5-32B. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica principal de esta ficha es la cuantizacion NVFP4 realizada con ModelOpt de NVIDIA en modo W4A16: los pesos de las capas lineales se almacenan en FP4 con escalado de bloque, mientras que `embed_tokens`, `lm_head` y las layer norms permanecen en BF16 para preservar la precision en las capas mas sensibles. El autor reporta mediciones de divergencia KL y acuerdo top-1 frente al modelo BF16 en WikiText-2, chat y texto held-out, con valores de KL entre 0,011824 y 0,021780 y acuerdo top-1 entre 93,84 % y 95,94 %. En una prueba de respuesta ("Answer check") el modelo cuantizado obtiene 17/40 frente a 19/40 del BF16, lo que indica una ligera perdida en tareas de exactitud estricta.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y otros idiomas (idiomas no detallados en la informacion disponible).
- Razonamiento extendido mediante modo de pensamiento con etiquetas think, heredado de DeepSeek-R1.
- Razonamiento matematico y resolucion de problemas paso a paso.
- Generacion y comprension de codigo, con soporte de razonamiento previo a la respuesta.
- Capacidad de seguir instrucciones y mantener conversaciones con historial.
- No se documenta en la informacion proporcionada soporte explicito de tool calling, function calling, agentes o vision.

## Casos de uso

- Asistente de razonamiento tecnico: el modelo puede resolver problemas de matematicas, logica y analisis paso a paso gracias a su modo de razonamiento con etiquetas think, adecuado para entornos donde se requiere una cadena de pensamiento explicita antes de la respuesta final.
- Generacion de codigo asistida: puede integrarse en editores o pipelines de revision para explicar codigo, proponer correcciones y razonar sobre errores, aprovechando su entrenamiento en tareas de programacion.
- Despliegue en GPUs Blackwell con memoria limitada: al ocupar 20,670 GB en NVFP4, cabe en una unica GPU con soporte FP4 (por ejemplo, B200 o RTX 5090) donde el BF16 de 32B no cabria con margen para el contexto.
- Servicio de chat de alta concurrencia: la reduccion de memoria y el mayor throughput de FP4 permiten servir mas peticiones simultaneas por GPU que la version BF16, util para APIs de generacion de texto.
- Evaluacion y prototipado de modelos de razonamiento: investigadores que necesitan comparar el comportamiento de DeepSeek-R1-Distill-Qwen-32B en un entorno de bajo coste de memoria pueden usar esta version cuantizada como aproximacion fiel al BF16.
- Generacion de documentacion tecnica y resumenes: el modelo puede redactar explicaciones y resumenes de contenido tecnico en conversaciones multi-turno, con la ventaja de su ventana de contexto (no detallada en la informacion disponible).
- Fine-tuning ligero o adaptacion con LoRA: al ser compatible con `transformers` y estar en safetensors, puede cargarse en frameworks de entrenamiento para adaptaciones especificas, aunque la cuantizacion FP4 limita el entrenamiento directo de los pesos base.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16:

| Conjunto | Metrica | Xylolabs NVFP4 | BF16 |
|---|---|---|---|
| WikiText-2 | KL | 0,021780 | referencia |
| WikiText-2 | Top-1 | 93,84 % | referencia |
| Chat | KL | 0,013920 | referencia |
| Chat | Top-1 | 95,94 % | referencia |
| Held-out | KL | 0,011824 | referencia |
| Held-out | Top-1 | 95,79 % | referencia |
| Answer check | Aciertos | 17/40 | 19/40 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,670 GB solo para pesos en NVFP4; con cache KV y overhead de ejecucion, se recomienda al menos 24 GB en GPUs con soporte FP4 nativo.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 5090) por el soporte nativo de FP4; en H200 el autor realizo las mediciones en modo W4A16, por lo que es ejecutable pero sin las ventajas de rendimiento de FP4 nativo.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) con soporte FP4; en GPUs Ampere o Ada (RTX 4090, 24 GB) la ejecucion requiere de-cuantizacion o kernels compatibles y no se garantiza el rendimiento esperado.
- Opciones de despliegue: `transformers` (biblioteca declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4 | 32B | No disponible | NVFP4 W4A16 (20,670 GB) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 32B | No disponible | BF16 | Licencia del modelo base (verificar) | Hugging Face |
| Qwen2.5-32B | 32B | No disponible | BF16 y cuantizaciones comunitarias | Licencia Qwen (verificar) | Hugging Face |

La comparativa se limita a los datos disponibles; no se dispone de informacion sobre otras cuantizaciones NVFP4 del mismo modelo base ni de resultados de benchmarks comparativos entre ellas.

## Limitaciones y advertencias

- La cuantizacion FP4 introduce una perdida medible de calidad: el acuerdo top-1 frente a BF16 es del 93,84 % en WikiText-2 y la prueba de respuesta exacta baja de 19/40 a 17/40, por lo que no es recomendable para tareas que exijan exactitud estricta sin validacion.
- Requiere GPU con soporte FP4 nativo (Blackwell) para aprovechar el formato; en otras arquitecturas el rendimiento puede degradarse o requerir conversion.
- La licencia MIT del repositorio no exime de cumplir la licencia del modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B`, que debe verificarse antes de uso comercial.
- No se documentan en la informacion disponible los idiomas soportados ni la longitud de contexto, datos criticos para planificar despliegues.
- El modelo hereda los sesgos y el riesgo de alucinacion del modelo base destilado; el modo de razonamiento con etiquetas think puede generar cadenas de pensamiento erroneas que no deben tratarse como hechos verificados.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano real de los pesos.
- El numero de descargas (88) y likes (0) indica un modelo reciente y poco validado por la comunidad; conviene realizar evaluaciones propias antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Repositorio de la herramienta de cuantizacion (Xylolabs tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/accuracy-by-size.csv
