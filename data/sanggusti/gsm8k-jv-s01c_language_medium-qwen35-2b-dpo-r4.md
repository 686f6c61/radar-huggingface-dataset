# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4` es un ajuste fino por DPO (Direct Preference Optimization) de un modelo base Qwen de la familia 3.5, con aproximadamente 1.880 millones de parametros (1.881.825.088 segun los pesos en safetensors). Lo publica el usuario sanggusti en Hugging Face y esta orientado a generacion de texto conversacional, presumiblemente con enfasis en razonamiento matematico, a juzgar por el identificador del repositorio, que referencia el dataset GSM8K y la variante linguistica "jv" (javanés). El modelo se distribuye en formato safetensors y es compatible con la libreria transformers mediante la arquitectura `qwen3_5_text`.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: la model card es la plantilla autogenerada de Hugging Face, sin secciones completadas, sin licencia declarada, sin idiomas declarados y sin resultados de evaluacion. El repositorio no tiene descargas ni likes en el momento de la consulta. Se trata, por tanto, de un experimento de ajuste fino de autor individual, no de un modelo de referencia para produccion.

A pesar de la escasez de documentacion, el identificador y las etiquetas permiten reconstruir parte del pipeline: modelo base Qwen 3.5 de ~2B, entrenamiento DPO con TRL sobre un dataset derivado de GSM8K en una configuracion linguistica concreta ("language_medium", posiblemente un nivel de mezcla de idiomas), y publicacion en safetensors para uso con transformers. Todo lo que no se pueda deducir de estos metadatos se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tipo `qwen3_5_text`, segun la etiqueta del Hub) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no aplica (no es MoE segun los metadatos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el identificador sugiere trabajo con javanés, sin confirmacion) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 3,9 GB |
| Libreria | transformers |
| Etiquetas | trl, dpo, conversational, endpoints_compatible |
| Fecha de creacion | 2026-12-10 |
| Fecha de actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas del Hub es `qwen3_5_text`, lo que indica un transformer decoder-only de la familia Qwen 3.5, en su variante exclusivamente de texto (sin torre de vision). Con 1,88 mil millones de parametros encaja en el tramo de modelos pequenos de la familia, pensados para inferencia en GPU de consumo. No se dispone de informacion sobre numero de capas, dimension oculta, cabezas de atencion, tipo de atencion (completa o hibrida) ni vocabulario.

El entrenamiento documentado es un ajuste por DPO (Direct Preference Optimization) mediante la libreria TRL, segun la etiqueta `dpo` y la referencia a `trl` en los tags. El identificador del repositorio sugiere que el dataset de preferencias se construyo a partir de GSM8K (problemas aritmeticos de primaria) en una configuracion denominada `s01c_language_medium`, con la variante linguistica `jv`. No se especifican hiperparametros de DPO (beta, learning rate, numero de pasos), composicion del dataset de preferencias, ni si hubo una fase previa de SFT. Tampoco se documenta el numero de tokens de entrenamiento ni la mezcla de datos del modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational`).
- Razonamiento aritmetico de varios pasos, presumiblemente reforzado mediante el ajuste DPO sobre GSM8K; sin datos de evaluacion que lo confirmen.
- Alineacion por preferencias (DPO), lo que en principio favorece respuestas mas acordes con el formato esperado del dataset de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el identificador sugiere javanés, pero no se confirma.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Experimentacion academica con DPO: el modelo sirve como caso de estudio de ajuste por preferencias sobre un modelo base pequeno, util para comparar curvas de entrenamiento y configuraciones de beta en TRL.
- Evaluacion de transferencia linguistica en matematicas: dado el identificador `jv`, puede emplearse para medir si el razonamiento aritmetico aprendido en un idioma se transfiere a otro, con GSM8K traducido como conjunto de prueba.
- Prototipado de asistentes de resolucion de problemas aritmeticos: con 1,88B de parametros cabe en una GPU de consumo y permite iterar rapidamente sobre prompts y formatos de respuesta antes de escalar a un modelo mayor.
- Generacion de datos sinteticos de razonamiento: el modelo puede producir cadenas de razonamiento para aumentar datasets de entrenamiento de modelos mayores, siempre con filtrado y verificacion automatica de la respuesta final.
- Base para nuevos ajustes: al estar en safetensors y ser compatible con transformers, sirve como punto de partida para SFT o RLHF adicionales sobre dominios concretos.
- Pruebas de regresion en pipelines de evaluacion: util como modelo de referencia pequeno para validar harness de evaluacion tipo lm-evaluation-harness en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion completada y el repositorio no adjunta metricas de GSM8K, MMLU ni de ningun otro conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1,1 GB, aunque no se publican pesos cuantizados y habria que generarlos con herramientas externas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4, A100. Cabe holgadamente en cualquier GPU de consumo con 8 GB o mas en fp16.
- Despliegue: transformers (libreria declarada), y por compatibilidad de arquitectura deberia poder servirse con vLLM o TGI si la arquitectura `qwen3_5_text` esta soportada por esas herramientas; llama.cpp y Ollama requeririan conversion previa a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles. Para un modelo de 1,88B en una RTX 4090 en fp16, es razonable esperar decenas de tokens por segundo en decodificacion, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4 | 1,88B | no disponible | no disponible | Hugging Face, sin descargas |
| Qwen 2.5 1.5B Instruct | 1,54B | 32k (segun model card oficial) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen 2.5 3B Instruct | 3,09B | 32k (segun model card oficial) | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2 1.7B Instruct | 1,71B | 8k (segun model card oficial) | Apache 2.0 | Hugging Face |

La comparacion es estructural: el modelo evaluado pertenece al mismo tramo de tamano que las alternativas, pero carece de licencia declarada, de contexto documentado y de evaluacion publicada, lo que lo situa por debajo de las alternativas en madurez y trazabilidad para uso en produccion.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada de Hugging Face y no contiene informacion sustantiva: no hay descripcion, usos previstos, datos de entrenamiento ni evaluacion.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; en la practica, debe tratarse como no licenciado hasta que el autor lo aclare.
- No se declaran idiomas soportados; el identificador sugiere trabajo con javanés pero no hay confirmacion ni evaluacion por idioma.
- Riesgo de alucinacion y de sobreajuste al formato del dataset de preferencias: un ajuste DPO sobre GSM8K puede degradar la calidad conversacional general del modelo base.
- El modelo base Qwen 3.5 no esta identificado con version ni checkpoint concreto, lo que impide reproducir el ajuste.
- Sin descargas ni likes, no hay evidencia de uso comunitario ni de validacion independiente.
- No se publican pesos cuantizados ni scripts de conversion, lo que limita el despliegue en entornos sin transformers.
- No hay informacion sobre sesgos, filtrado de datos ni evaluacion de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4
- Paper de DPO (referenciado en las etiquetas del modelo): https://arxiv.org/abs/2305.18290
- Paper de TRL: https://arxiv.org/abs/2005.02260
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Lacoste et al. (2019), cuantificacion de emisiones: https://arxiv.org/abs/1910.09700
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
