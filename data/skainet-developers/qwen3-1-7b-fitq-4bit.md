# SKaiNET-developers/Qwen3-1.7B-FITQ-4bit

## Resumen

Qwen3-1.7B-FITQ-4bit es una version cuantizada a 4 bits del modelo Qwen3-1.7B de Alibaba, publicada por SKaiNET-developers como parte de un experimento de evaluacion de compresion de pesos. La conversion se realizo con la herramienta FITQ 2.0.2 sobre una NVIDIA DGX Spark, fijando las 196 matrices de proyeccion principales a 4 bits y manteniendo el resto de tensores (embeddings, cabeza de salida, informacion de decodificacion) en formatos adicionales. No se aplico ningun fine-tuning posterior.

El checkpoint ocupa 1.269,14 MB en su carpeta original, con un shard de pesos de 1.252,85 MB, lo que equivale a 5,825 bits por parametro unico considerando los embeddings atados una sola vez. Su relevancia reside en que, sobre el corpus de evaluacion de FITQ, obtiene una divergencia KL forward de 0,038034 nats por token y un 94,36% de acuerdo top-1 frente al modelo BF16 de referencia, superando al baseline GGUF Q4_K_M (KL 0,106962, acuerdo 90,56%) en las 84 muestras del corpus.

El modelo no es utilizable con un cargador generico de Safetensors: requiere una herramienta compatible con FITQ 2.0 para decodificar los pesos empaquetados. La inferencia nativa con SKaiNET y FITQ no ha sido validada segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-1.7B) |
| Parametros totales | 546.708.032 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits en 196 matrices de proyeccion principales; embeddings, cabeza de salida y otros tensores en almacenamiento adicional (5,825 bits por parametro unico efectivos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetado con FITQ 2.0 (requiere manifiesto `fitq_manifest.json` y herramienta compatible) |

## Arquitectura y entrenamiento

La ficha se apoya en el modelo base Qwen/Qwen3-1.7B (revision 70d244cc86), creado por el equipo de Qwen. El checkpoint publicado es el resultado de una cuantizacion post-entrenamiento con FITQ 2.0.2, sin fine-tuning adicional. La conversion aplico `--role-widths core=4` para fijar a 4 bits las 196 matrices de proyeccion principales, mientras que embeddings, cabeza de salida, otros tensores e informacion de decodificacion emplean almacenamiento adicional.

La evaluacion se realizo con A16 (activaciones en 16 bits) y A8 simuladas sobre el mismo checkpoint. No se proporcionan datos sobre la composicion del dataset de calibracion de FITQ, el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO en la produccion original de Qwen3-1.7B.

## Capacidades

- Generacion de texto y conversacion, heredadas del modelo base Qwen3-1.7B.
- Razonamiento y matematicas segun las capacidades del modelo base (no se detallan en la informacion disponible).
- Generacion de codigo segun el modelo base (no se detalla).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento (etiquetas think): no confirmado en la informacion proporcionada.
- Capacidad destacada del checkpoint: la cuantizacion FITQ 4-bit conserva el 94,36% de acuerdo top-1 con el BF16 y solo cambia 136 predicciones de alta confianza frente a las 855 del variante FITQ 3-bit.

## Casos de uso

- Evaluacion comparativa de metodos de cuantizacion: el checkpoint sirve como referencia para reproducir las metricas de FITQ (KL forward, acuerdo top-1, perplejidad) y compararlas con baselines GGUF Q3_K_M y Q4_K_M sobre el corpus incluido de 93.447 posiciones y 84 documentos.
- Despliegue en entornos con memoria limitada: al ocupar aproximadamente 1,27 GB en disco y requerir menos memoria que el BF16, permite ejecutar Qwen3-1.7B en GPUs de gama consumer con 4-8 GB de VRAM usando el runtime compatible con FITQ.
- Investigacion experimental de pipelines de compresion: el repositorio incluye scripts de conversion, metodologia y evidencia, util para equipos que quieran aplicar recetas FITQ a otros modelos.
- Generacion de texto en aplicaciones de baja latencia donde el ahorro de memoria prima sobre la fidelidad exacta, dado que el perjuicio medio medido es de 0,038 nats por token.
- Validacion de cadenas de integridad de pesos: el repositorio documenta SHA-256 de `model.safetensors` y `fitq_manifest.json` para procesos de verificacion en pipelines de MLOps.
- Reproduccion estadistica sin GPU: el script `evaluation/verify.py` permite recalcular las comparaciones con NumPy 2, util en entornos de integracion continua.

## Benchmarks y rendimiento

Los datos publicados corresponden a la evaluacion de FITQ sobre su corpus interno de 93.447 posiciones en 84 documentos (incluyendo 12 ejemplos de contexto largo). La metrica Forward KL mide la divergencia en nats por token frente al BF16; el acuerdo top-1 mide coincidencia en la prediccion primera; los "confident flips" cuentan cambios en 57.767 posiciones con confianza de referencia >= 90%.

| Receta | Forward KL | Acuerdo top-1 | Confident flips | Perplejidad |
|---|---:|---:|---:|---:|
| Qwen3-1.7B BF16 (referencia) | 0 | 100% | 0 | 7,137 |
| FITQ W3A16 | 0,152779 | 88,99% | 855 | 8,105 |
| GGUF Q3_K_M | 0,429815 | 80,96% | 2.791 | 9,395 |
| FITQ W4A16 | 0,038034 | 94,36% | 136 | 7,404 |
| GGUF Q4_K_M | 0,106962 | 90,56% | 495 | 7,854 |
| FITQ W3A8, simulado | 0,152703 | 88,96% | 836 | 8,087 |
| FITQ W4A8, simulado | 0,038385 | 94,32% | 141 | 7,431 |

En la comparativa 4 bits A16, FITQ obtiene menor KL forward en los 84 documentos, con una diferencia agrupada (GGUF menos FITQ) de 0,068928 nats por token y un intervalo bootstrap al 95% de 0,061180 a 0,078940. No se reportan resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,27 GB en disco para el checkpoint; el requisito de VRAM en runtime no se especifica en la informacion disponible.
- GPU recomendadas: la conversion se realizo en una NVIDIA DGX Spark; no se especifican GPUs recomendadas para inferencia.
- Capacidad en GPU consumer: previsiblemente utilizable en GPUs de gama consumer con mas de 2-3 GB de VRAM, aunque este dato no se confirma en la documentacion.
- Opciones de despliegue: requiere una herramienta compatible con FITQ 2.0; los cargadores genericos de Safetensors no pueden decodificar los pesos empaquetados. La inferencia nativa con SKaiNET y FITQ no ha sido validada.
- Latencia y throughput: no disponibles; la model card indica explicitamente que la evaluacion no mide velocidad nativa ni memoria pico.

## Comparativa con modelos similares

| Modelo | Receta | KL forward | Acuerdo top-1 | Confident flips | Perplejidad | Licencia |
|---|---|---:|---:|---:|---:|---|
| Qwen3-1.7B-FITQ-4bit | FITQ W4A16 | 0,038034 | 94,36% | 136 | 7,404 | Apache 2.0 |
| Qwen3-1.7B GGUF (Q4_K_M) | GGUF K-quant | 0,106962 | 90,56% | 495 | 7,854 | Apache 2.0 (heredada) |
| Qwen3-1.7B GGUF (Q3_K_M) | GGUF K-quant | 0,429815 | 80,96% | 2.791 | 9,395 | Apache 2.0 (heredada) |
| Qwen3-1.7B BF16 | Sin cuantizar | 0 | 100% | 0 | 7,137 | Apache 2.0 |

La comparativa se limita a las recetas evaluadas en el propio estudio. No hay datos de otros modelos de tamano similar.

## Limitaciones y advertencias

- La comparativa GGUF utilizo K-quants estandar sin matriz de importancia, mientras que FITQ empleo su corpus de calibracion; la comparacion no es homogenea entre metodos.
- La evaluacion no mide velocidad nativa, memoria pico, precision en tareas especificas ni seguridad; solo la divergencia estadistica frente al BF16.
- La comparativa cubre una unica receta y un unico modelo, por lo que no garantiza extrapolacion a otros tamanos o arquitecturas.
- Los pesos requieren una herramienta compatible con FITQ 2.0; intentar cargarlos con un loader generico de Safetensors fallara.
- La inferencia nativa con SKaiNET y FITQ no ha sido validada por el autor.
- El modelo tiene un conteo bajo de descargas y likes en el Hub, lo que indica una distribucion muy reciente y posiblemente experimental.
- Los sesgos y riesgos de alucinacion del modelo base Qwen3-1.7B aplican igualmente; el autor remite a la model card original para orientacion de uso.
- Los idiomas soportados no estan documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/SKaiNET-developers/Qwen3-1.7B-FITQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Repositorio FITQ: https://github.com/Morrowmake/fitq/tree/d39814ecbb72ffe7cfaeb223f8dd32cb801e76e8
- SKaiNET Labs (recetas FITQ): https://github.com/mocarancan/SKaiNET-labs/tree/fd93302e28e16e2bcf380790fd25b7e6c1abf409/fitq
- Pull request SKaiNET Labs: https://github.com/SKaiNET-developers/SKaiNET-labs/pull/7
- Baseline llama.cpp: https://github.com/ggml-org/llama.cpp/tree/1579b02545274244eb159d204218d8dfab37baf0
