# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step121

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step121 es un checkpoint intermedio de ajuste supervisado (SFT) sobre el modelo base google/gemma-4-E4B-it, publicado por el usuario thkim0305-SNU. Se trata de un experimento de investigacion orientado a alinear el modelo en seguridad y razonamiento, entrenado sobre un conjunto de datos denominado newmix con trayectorias generadas por un profesor de mayor tamano (Gemma-4-31B-it) y un total de 61.863 ejemplos.

El checkpoint corresponde al paso 121 de 968 (iteracion 120 de Megatron, epoca 0,25 de 2) de un entrenamiento realizado con el framework slime sobre Megatron, con una tasa de aprendizaje de 1e-5 y entrenamiento de PLE (parameter-level embeddings). El repositorio pesa 16,0 GB y contiene 7.996.156.490 parametros en metadatos del Hub, con pesos en formato safetensors compatibles con Hugging Face transformers.

Su relevancia es limitada fuera del contexto de investigacion: no es un modelo final, no tiene descargas ni likes, y la model card advierte explicitamente que se trata de un checkpoint de investigacion. Aun asi, resulta util para estudiar la dinamica del SFT en seguridad, la destilacion de trayectorias de razonamiento desde un profesor de 31B y el efecto de la tasa de aprendizaje y el numero de epocas en un modelo Gemma 4 de ~8B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer; el modelo base google/gemma-4-E4B-it incluye torres de vision y audio y capas con KV compartida segun la model card) |
| Parametros totales | 7.996.156.490 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (compatible con Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revision 4ecc2ba6), un modelo de la familia Gemma 4 de aproximadamente 8.000 millones de parametros. La model card indica que el modelo base incorpora torres de vision y audio, asi que la arquitectura no es exclusivamente de texto; no obstante, el entrenamiento SFT descrito se centra en datos de seguridad y razonamiento y no se especifica que se hayan actualizado esas torres. Los tensores que el entrenamiento no produjo (torres de vision y audio, y las claves/valores de las capas con KV compartida) se conservan como tensores sin cambios del modelo base, segun la utilidad de exportacion gemma4_export_hf.py citada en la model card.

El entrenamiento se realizo con el framework slime sobre Megatron, con entrenamiento de PLE, una tasa de aprendizaje de 1e-5 y una duracion planificada de 2 epocas (968 pasos en total). El conjunto de datos, denominado newmix, contiene 61.863 ejemplos de seguridad y razonamiento con trayectorias generadas por el profesor Gemma-4-31B-it. El checkpoint publicado corresponde al paso 121 (iteracion 120 de Megatron, epoca 0,25 de 2) y pertenece a la misma ejecucion que el checkpoint final ...-2ep-step968. No se documentan detalles sobre el metodo de alineacion adicional (RLHF, DPO) ni sobre la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Gemma 4 E4B-it esta orientado a tareas de razonamiento, y el ajuste SFT se ha realizado sobre datos de seguridad y razonamiento.
- Seguridad y moderacion: el ajuste se centra en comportamiento seguro, aunque no se documentan evaluaciones cuantitativas de seguridad en la informacion disponible.
- Capacidades multimodales heredadas del base: la model card menciona torres de vision y audio conservadas del modelo base, pero no se especifica si el ajuste SFT mantiene o degrada esas capacidades.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el entrenamiento incluye trayectorias de razonamiento del profesor Gemma-4-31B-it, lo que sugiere practica en razonamiento multi-paso, aunque no se detalla.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre SFT en seguridad: el checkpoint permite estudiar la evolucion de las metricas de seguridad y razonamiento a lo largo del entrenamiento comparando el paso 121 con el checkpoint final (paso 968) y con el modelo base.
- Destilacion de trayectorias de razonamiento: al haberse entrenado con trayectorias de Gemma-4-31B-it, sirve para analizar como un modelo de ~8B absorbe patrones de razonamiento de un profesor de 31B y que fraccion de esas trayectorias se retiene en etapas tempranas.
- Analisis de hiperparametros: el checkpoint intermedio a epoca 0,25 con lr 1e-5 permite estudiar curvas de aprendizaje, sobreajuste y estabilidad del entrenamiento con Megatron y slime.
- Evaluacion de seguridad en pipelines de moderacion: como punto de partida para experimentos de clasificacion y respuesta segura en entornos controlados de investigacion, siempre que se valide antes su comportamiento.
- Estudio de la preservacion de capacidades multimodales: al conservar las torres de vision y audio del base, permite medir si el SFT sobre datos de texto degrada o mantiene las capacidades multimodales originales.
- Reproduccion de experimentos de alineacion: el repositorio documenta la configuracion (lr, epocas, framework, dataset), lo que facilita reproducir o extender el entrenamiento en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~8.000 millones de parametros, en fp16/bf16 se requieren aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones basadas en el numero de parametros, no datos publicados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado; GPUs consumer de 16 GB o menos requieren cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en fp16 con contexto limitado, y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: al estar en formato Hugging Face transformers, es compatible con vLLM y TGI; para cuantizacion y consumo en consumer, llama.cpp y Ollama requieren conversion previa a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step121 | ~8.000 M | no disponible | sin benchmarks publicados | gemma | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (base) | ~8.000 M | no disponible | no disponible en esta ficha | gemma | Hugging Face |
| Gemma-4-31B-it (profesor) | ~31.000 M (segun nombre) | no disponible | no disponible en esta ficha | gemma | Hugging Face |
| Checkpoint final ...-2ep-step968 (misma ejecucion) | ~8.000 M | no disponible | sin benchmarks publicados | gemma | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint intermedio de investigacion: corresponde al paso 121 de 968 (epoca 0,25 de 2), por lo que no representa el estado final del entrenamiento y su calidad puede ser inferior a la del checkpoint final.
- Sin evaluaciones publicadas: no hay benchmarks de seguridad, razonamiento ni capacidades generales, lo que impide validar su comportamiento en produccion.
- Riesgo de alucinacion: no cuantificado; al ser un ajuste sobre datos de razonamiento destilados, puede heredar errores del profesor Gemma-4-31B-it.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el dataset newmix no se describe en detalle.
- Capacidades multimodales no verificadas: las torres de vision y audio son las del modelo base sin cambios, pero no se documenta si el ajuste SFT afecta a su funcionamiento.
- Restricciones de licencia: la licencia es "gemma", que impone terminos de uso especificos de Google; es necesario revisar la licencia Gemma antes de cualquier uso comercial.
- Uso en produccion no recomendado sin validacion: la model card lo califica explicitamente como checkpoint de investigacion y el repositorio no tiene descargas ni validacion de la comunidad.
- Idiomas y contexto: no se especifican, por lo que no se puede garantizar cobertura multilingue ni una ventana de contexto concreta.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step121
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint final de la misma ejecucion (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
- Repositorio slime (framework de entrenamiento citado): no disponible como enlace en la informacion proporcionada
- Repositorio Megatron (framework de entrenamiento citado): no disponible como enlace en la informacion proporcionada
