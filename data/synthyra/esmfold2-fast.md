# Synthyra/ESMFold2-Fast

## Resumen

ESMFold2-Fast es un modelo de prediccion de estructura de proteinas publicado por Synthyra bajo el identificador `Synthyra/ESMFold2-Fast`. Empaqueta el checkpoint `biohub/ESMFold2.1-Fast` con el runtime FastPLMs para Hugging Face Transformers, e incorpora kernels Triton autocontenidos activados por defecto en GPUs con compute capability 8.0 o superior. El modelo acepta secuencias de aminoacidos en crudo o especificaciones tipadas de complejos moleculares, y devuelve estructuras en formato mmCIF junto con campos de confianza. Es relevante porque ofrece plegamiento de proteinas y complejos multiméricos dentro del ecosistema Transformers estandar, sin necesidad de infraestructura especializada.

Con 188,5 millones de parametros y un tamano de repositorio de 1,5 GB, es un modelo ligero comparado con los plegadores de gran escala. La version actual se actualizo in situ desde ESMFold 2.0 a los pesos de ESMFold2.1-Fast; la release anterior permanece accesible en la etiqueta `v2.0`. La licencia MIT facilita su uso comercial, aunque conviene revisar las condiciones del checkpoint base de Biohub.

El modelo esta optimizado para inferencia de secuencia unica: fue entrenado sin condicionamiento por MSA (alineamiento multiple de secuencias), lo que simplifica el pipeline de entrada a costa de renunciar a la senal evolutiva que aportan los alineamientos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tronco de plegamiento y cabeza de difusion (runtime FastPLMs sobre ESMFold2.1-Fast) |
| Parametros totales | 188.471.875 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo menciona precision bf16 para el submódulo ESM-C y float32 para el modelo) |
| Idiomas soportados | no disponible (modelo de proteinas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un tronco de lenguaje de proteinas con un modulo de plegamiento por difusion. La inferencia de plegamiento se controla mediante parametros como `num_loops` (numero de iteraciones del tronco), `num_diffusion_samples` (muestras de difusion) y `seed`. La variante incluye una cabeza de confianza activada que devuelve campos de confianza junto con la estructura. El checkpoint consta de 24 bloques y esta optimizado para inferencia de secuencia unica; fue entrenado sin condicionamiento por MSA y rechaza explicitamente entradas `ProteinInput.msa` y caracteristicas derivadas de MSA en el forward de bajo nivel.

La implementacion FastPLMs esta embebida en el repositorio y se carga mediante `trust_remote_code=True`. Soporta tres backends de atencion (`eager`, `sdpa`, `flex_attention`); solicitar uno no disponible lanza una excepcion en lugar de cambiar de implementacion silenciosamente. Los kernels Triton se habilitan por defecto en CUDA con compute capability 8.0 o superior. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Prediccion de estructura de proteinas a partir de secuencias de aminoacidos en crudo.
- Plegamiento de complejos multiméricos mediante especificaciones tipadas (`StructurePredictionInput` con multiples `ProteinInput`).
- Salida en formato mmCIF a traves de `result_to_cif`.
- Cabeza de confianza activada que devuelve campos de confianza por residuo.
- Extraccion de caracteristicas (pipeline `feature-extraction`).
- Clasificacion de secuencia y de tokens mediante `AutoModelForSequenceClassification` y `AutoModelForTokenClassification` (cabezas nuevas sin entrenar; requieren fine-tuning).
- Soporte de fine-tuning con PEFT/LoRA sobre el backbone.
- Backends de atencion configurables: `eager`, `sdpa`, `flex_attention`.
- Procesamiento por chunks mediante `set_chunk_size`.
- No soporta tool calling, agentes ni capacidades multilingues de lenguaje natural (no es un modelo de texto).

## Casos de uso

- Prediccion de estructura de proteinas individuales: cargar el modelo y llamar a `fold` con una `ProteinInput` para obtener la estructura 3D en mmCIF, util en pipelines de biologia estructural donde se requiere una primera aproximacion rapida.
- Modelado de complejos proteina-proteina: pasar varias cadenas en `StructurePredictionInput` para predecir la estructura del complejo, adecuado para estudiar interfaces de interaccion.
- Anotacion funcional mediante clasificacion de secuencias: entrenar la cabeza `classifier` sobre el backbone para tareas como prediccion de localizacion subcelular o familias proteicas.
- Prediccion a nivel de residuo: usar `AutoModelForTokenClassification` para tareas como prediccion de sitios activos o regiones desordenadas, aprovechando las etiquetas por posicion biologica.
- Filtrado en pipelines de diseno de proteinas: generar candidatos y usar la cabeza de confianza para descartar plegamientos de baja calidad antes de validacion experimental.
- Extraccion de embeddings de proteinas: usar el pipeline `feature-extraction` para obtener representaciones vectoriales destinadas a busqueda de similitud o clustering.
- Fine-tuning con LoRA sobre dominios especificos: adaptar el backbone con PEFT a un conjunto de datos propio manteniendo bajo el coste de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 188,5 M de parametros, los pesos en float32 ocupan aproximadamente 0,75 GB; en bf16, unos 0,38 GB. El consumo real depende del tamano de la secuencia, el numero de cadenas, `num_loops`, `num_diffusion_samples` y `chunk_size`.
- GPU recomendadas: cualquier GPU CUDA compatible; los kernels Triton requieren compute capability 8.0 o superior (A100, H100, RTX 30xx/40xx y posteriores).
- Cabe en GPUs de consumo: si, dado el reducido tamano del modelo, siempre que la GPU cumpla el requisito de compute capability para los kernels Triton.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; requisitos de Python 3.12-3.14, PyTorch 2.14 y Transformers 5.17. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Condicionamiento MSA | Licencia | Formato |
|---|---|---|---|---|---|
| Synthyra/ESMFold2-Fast | 188,5 M | no disponible | No | MIT | safetensors |
| ESMFold 2.0 (tag `v2.0`) | no disponible | no disponible | no disponible | MIT (segun repo) | safetensors |
| biohub/ESMFold2.1-Fast | no disponible | no disponible | No | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sin condicionamiento por MSA: rechaza `ProteinInput.msa` y caracteristicas derivadas de MSA, por lo que no aprovecha la senal evolutiva.
- Optimizado para inferencia de secuencia unica; el comportamiento en escenarios de secuencias muy largas o complejos grandes no esta documentado.
- Las cabezas de clasificacion de secuencia y de tokens se inicializan nuevas y sin entrenar: sus logits no son predicciones validas hasta hacer fine-tuning.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- Dependencias muy especificas (Python 3.12-3.14, PyTorch 2.14, Transformers 5.17) que pueden complicar la integracion en entornos existentes.
- Los kernels Triton solo se activan en CUDA con compute capability 8.0 o superior; en hardware anterior el rendimiento puede diferir.
- Riesgo de alucinacion estructural: las predicciones son aproximaciones que requieren validacion experimental.
- Sesgos: no documentados en la informacion disponible; al entrenarse sobre proteinas, puede tener sesgo hacia familias sobrerrepresentadas en los datos.
- Licencia MIT declarada, pero el checkpoint base proviene de `biohub/ESMFold2.1-Fast`; conviene verificar las condiciones del modelo original para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Synthyra/ESMFold2-Fast
- Checkpoint base: https://huggingface.co/biohub/ESMFold2.1-Fast
- Revision anterior (ESMFold 2.0): https://huggingface.co/Synthyra/ESMFold2-Fast/tree/v2.0
- Requisitos de instalacion: https://huggingface.co/Synthyra/ESMFold2-Fast/resolve/main/requirements.txt
