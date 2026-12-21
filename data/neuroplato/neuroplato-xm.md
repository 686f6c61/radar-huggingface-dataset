# NeuroPlato/neuroplato-xm

## Resumen

NeuroPlato-XM es la variante cross-view del modelo NeuroPlato, desarrollada por el equipo NeuroPlato y descrita en el articulo arXiv:2612.24909. Se trata de un modelo multimodal para neurociencia que proyecta estimulos visuales y respuestas neuronales en un unico espacio de 1.024 dimensiones, habilitando tareas de decodificacion (retrieval), codificacion y conversion entre modalidades de registro. A diferencia del modelo base, admite de forma conjunta EEG y MEG humanos, fMRI, actividad multiunitaria y LFP de macaco, y spikes Neuropixels y calcium imaging de dos fotones en raton.

El modelo emplea un Transformer compartido de 12 bloques y anchura 384 (frente a los 8 bloques y anchura 256 del base), con 64 fuentes latentes para series temporales y pesos feed-forward especificos por tipo de senal. Su innovacion principal es la fusion cross-view: un probe de atencion con cuatro queries sobre la rejilla final de tokens del Transformer, tras dos capas de atencion cross-view de ocho cabezas, permite combinar hasta cuatro registros de las mismas imagenes en un unico embedding mediante `embed_views`.

Con 249.750.116 parametros y un checkpoint de 999,1 MB en safetensors, el modelo es relevante porque unifica en una sola arquitectura el analisis de senales neurales de distintas especies y modalidades, algo que tradicionalmente requeria modelos especializados por tipo de registro. Esta publicado bajo licencia mitnc-1.0 y se distribuye unicamente con los pesos, sin las source cards ni las proyecciones especificas por participante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compartido (12 bloques, anchura 384) con fusion cross-view y tokenizador por tipo de senal |
| Parametros totales | 249.750.116 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de senales neurales, no de texto) |
| Licencia | mitnc-1.0 (license: other) |
| Formato de pesos | safetensors (1.218 tensores, 999,1 MB) |

Desglose de parametros por componente: tokenizador y Transformer compartido 189.915.532; read-out 12.596.440; fusion cross-view 6.903.424; image tower 15.058.944; generation head 9.547.136; proyeccion fMRI compartida 15.728.640. Quedan excluidos el encoder de imagen congelado, las proyecciones fMRI por participante y las filas de calcio por neurona de los registros de entrenamiento.

## Arquitectura y entrenamiento

El modelo mapea estimulos visuales y respuestas neurales a un espacio comun de 1.024 dimensiones. El Transformer compartido procesa tokens derivados de cada tipo de senal, con 64 fuentes latentes para series temporales y pesos feed-forward especificos por tipo. La entrada fMRI utiliza queries en 256 centros de parches corticales que atienden a los voxeles circundantes (cada voxel es clave de sus ocho centros mas cercanos), sustituyendo la suma al centro mas cercano del modelo base. La entrada de calcio agrupa neuronas por posicion cortical en hasta 128 parches, ponderando cada neurona segun su descripcion y su posicion en el parche. Las descripciones de sensores pueden incluir un fingerprint funcional `fp` de 66 numeros por neurona o unidad, empleado en los registros de raton.

El entrenamiento parte del corpus de pretraining humano y de macaco del articulo (arXiv v1), anadiendo NOD (EEG, MEG y fMRI), spikes Neuropixels de MTSD y calcium imaging de dos fotones de Sensorium 2022 y Du et al. 2025. Se reservaron un raton de cada dataset de calcio y todos los registros de un raton MTSD. La ejecucion consta de 10.000 pasos con semilla 0 en cuatro rangos de paralelismo de datos (run `XM7LC_fxat_s0`). El checkpoint publicado es una ejecucion posterior del mismo diseno y no es el que respalda las cifras de arXiv v1.

## Capacidades

- Decodificacion (retrieval) de estimulos visuales a partir de respuestas neurales en EEG, MEG, fMRI, actividad multiunitaria y LFP de macaco, spikes Neuropixels y calcium imaging de raton.
- Codificacion: prediccion de respuestas neurales a partir de estimulos visuales.
- Conversion entre modalidades de registro dentro del espacio latente compartido.
- Fusion cross-view: combinacion de hasta cuatro registros de las mismas imagenes en un unico embedding mediante `embed_views`.
- Procesamiento de series temporales con 64 fuentes latentes.
- Manejo de descripciones de sensores con fingerprint funcional `fp` (66 numeros por neurona o unidad).
- Entrada fMRI mediante atencion a voxeles desde 256 centros de parches corticales.
- Entrada de calcium imaging con agrupacion de neuronas en hasta 128 parches corticales.
- No dispone de capacidades de generacion de texto, tool calling, agentes ni vision general fuera del dominio de estimulos visuales de neurociencia.

## Casos de uso

- Decodificacion de imagenes percibidas: dado un registro de EEG o MEG de un sujeto expuesto a estimulos visuales, `embed_brain` proyecta la senal al espacio de 1.024 dimensiones y permite recuperar la imagen correspondiente por similitud, gracias a que estimulos y respuestas comparten espacio.
- Fusion multimodal de registros simultaneos: cuando un mismo experimento captura EEG y MEG de las mismas imagenes, `embed_views` combina hasta cuatro registros en un solo embedding, aprovechando la atencion cross-view de ocho cabezas para integrar informacion complementaria.
- Codificacion de respuestas neurales para simulacion: a partir de un estimulo visual, la generation head y la proyeccion fMRI compartida permiten predecir la respuesta esperada en fMRI o en otras modalidades, util para disenar experimentos antes de adquirir datos.
- Conversion entre modalidades: el espacio latente comun permite transformar respuestas de una modalidad en otra (por ejemplo, de spikes Neuropixels a LFP), facilitando la comparacion entre registros de distintas especies o tecnicas.
- Analisis de datos de raton con Neuropixels y calcium imaging: el modelo acepta spikes y calcium de dos fotones, con soporte para descripciones de sensores con fingerprint `fp` y agrupacion en 128 parches corticales, adecuado para pipelines de analisis de circuitos en raton.
- Estudios comparativos entre especies: al unificar EEG/MEG/fMRI humanos, actividad de macaco y registros de raton en un mismo espacio, permite comparar representaciones neurales entre especies bajo el mismo paradigma de estimulos visuales.
- Estandarizacion de pipelines de neurociencia computacional: el paquete `neuroplato` carga los pesos con `NeuroPlato.from_pretrained("NeuroPlato/neuroplato-xm")`, integrándose en flujos de analisis existentes sin reentrenar modelos por modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las cifras de arXiv v1 describen el diseno y no este checkpoint, y que los resultados se reportaran con la siguiente version del articulo.

Unica verificacion numerica publicada: en presentaciones de test de 30 registros que cubren todos los tipos de senal, el codigo liberado reproduce los embeddings de la implementacion de investigacion con una diferencia de 3,8 × 10⁻⁵ (relativa 2,5 × 10⁻⁷; float32 en GPU, TF32 desactivado), con embeddings de imagen identicos, salidas de codificacion y conversion identicas y el mismo top-1 retrieval en los 30 registros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 249.750.116 parametros en float32 los pesos ocupan aproximadamente 1 GB, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponible; el autor reporta verificacion numerica en GPU con float32 y TF32 desactivado.
- Cabe en GPU consumer: si, dado el tamano del checkpoint (999,1 MB en safetensors); no se especifican modelos concretos.
- Opciones de despliegue: paquete de inferencia `neuroplato` (libreria `neuroplato`, carga con `NeuroPlato.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroPlato-XM | 249.750.116 | no disponible | EEG, MEG, fMRI, MUA/LFP macaco, Neuropixels, calcium imaging | mitnc-1.0 | Hugging Face (pesos) |
| NeuroPlato (base) | no disponible | no disponible | EEG, MEG, fMRI, MUA/LFP macaco, Neuropixels (sin calcium) | no disponible | referenciado en el mismo repo |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base difiere en Transformer de 8 bloques y anchura 256, sin fusion cross-view, con entrada fMRI por suma al centro mas cercano y sin soporte de calcium imaging. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado no es la ejecucion que respalda las cifras de arXiv v1; los numeros del articulo describen el diseno, no este archivo.
- El repositorio contiene solo los pesos: no incluye source cards (`model.source(name)`), proyecciones fMRI especificas por participante ni filas de calcio por neurona de los registros de entrenamiento; el usuario debe describir cada registro con su propio `Source`.
- Para registros nuevos de raton, el fingerprint `fp` se calcula sobre una base fija de imagenes que aun no forma parte del paquete; debe omitirse en registros nuevos.
- En lotes de calcium, si la entrada es un valor por neurona y donde cae la ventana de respuesta se lee de todos los trials pasados juntos; los trials de un mismo montaje experimental deben pasarse juntos.
- Aplican los limites del modelo base sobre nuevos individuos, escala de respuesta y desplazamiento de distribucion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: mitnc-1.0 (license: other); no se detallan los terminos de uso comercial en la informacion disponible.
- No se especifican idiomas ni capacidades de texto; el modelo opera sobre senales neurales y estimulos visuales, no sobre lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-xm
- Articulo: https://arxiv.org/abs/2612.24909
- Repositorio de inferencia: https://github.com/NeuroPlato/NeuroPlato
- Documentacion de datos: https://github.com/NeuroPlato/NeuroPlato/blob/main/docs/DATA.md
- Model card del modelo base: https://github.com/NeuroPlato/NeuroPlato/blob/main/docs/MODEL_CARD.md
