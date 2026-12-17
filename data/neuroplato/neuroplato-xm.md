# NeuroPlato/neuroplato-xm

## Resumen

NeuroPlato-XM es la variante cross-view del modelo NeuroPlato, desarrollada por el equipo NeuroPlato y descrita en arXiv:2612.24909. Se trata de un modelo multimodal de neurociencia computacional que mapea estimulos visuales y respuestas neuronales a un espacio compartido de 1.024 dimensiones, permitiendo tareas de decodificacion (retrieval), codificacion y conversion entre distintos tipos de registro neuronal.

A diferencia del modelo base, NeuroPlato-XM incorpora un Transformer compartido de 12 bloques y anchura 384, fusion cross-view mediante capas de atencion que permiten combinar hasta cuatro registros de las mismas imagenes en un unico embedding, y una entrada especifica para fMRI basada en queries sobre parches corticales de 256 centros. El modelo cubre EEG y MEG humanos, fMRI, actividad multiunitaria y LFP de macaco, y spikes Neuropixels y calcium imaging de dos fotones en raton.

El checkpoint publicado corresponde a una ejecucion de entrenamiento posterior (10.000 pasos, semilla 0, cuatro ranks data-parallel, run XM7LC_fxat_s0) que no es la misma que respalda las cifras del paper arXiv v1, por lo que los resultados publicados deben interpretarse como descripcion del diseno y no del fichero liberado. El repositorio contiene unicamente los pesos (999,1 MB en safetensors), sin las source cards ni las proyecciones especificas por participante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compartido de 12 bloques, anchura 384, con tokenizer, read-out, fusion cross-view, image tower y generation head |
| Parametros totales | 249.750.116 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de senales neuronales, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (1.218 tensores almacenados, 999,1 MB) |

Desglose de parametros por componente: tokenizer y Transformer compartido 189.915.532; read-out 12.596.440; fusion cross-view 6.903.424; image tower 15.058.944; generation head 9.547.136; proyeccion fMRI compartida 15.728.640. Quedan excluidos el encoder de imagen congelado, las proyecciones fMRI por participante y las filas de calcium por neurona de los registros de entrenamiento.

## Arquitectura y entrenamiento

NeuroPlato-XM emplea un Transformer compartido de 12 bloques y anchura 384 (frente a 8 bloques de anchura 256 del modelo base), con 64 fuentes latentes para series temporales y pesos feed-forward especificos por tipo de senal. La entrada de fMRI utiliza queries en 256 centros de parche cortical que atienden a los voxeles circundantes (cada voxel actua como key de sus ocho centros mas cercanos), sustituyendo la suma al centro mas proximo del modelo base. La entrada de calcium agrupa las neuronas por posicion cortical en hasta 128 parches, ponderando cada neurona segun su descripcion y su posicion en el parche. Las descripciones de sensores pueden incluir un fingerprint funcional `fp` de 66 numeros por neurona o unidad, usado en los registros de raton.

La fusion cross-view calcula el embedding de un registro como el read-out de latencia del modelo base mas una sonda de atencion de cuatro queries sobre la rejilla final de tokens del Transformer compartido, tras dos capas de atencion cross-view con ocho cabezas (`neuroplato.fusion`). Esto permite fusionar hasta cuatro registros de las mismas imagenes mediante `model.embed_views`. El entrenamiento utilizo los datasets humanos y de macaco del corpus principal de pretraining (arXiv v1), NOD (EEG, MEG y fMRI), MTSD Neuropixels spikes y calcium imaging de dos fotones de Sensorium 2022 y Du et al. 2025. Se retuvieron un raton de cada dataset de calcium y todos los registros de un raton MTSD. La ejecucion consto de 10.000 pasos, semilla 0 y cuatro ranks data-parallel.

## Capacidades

- Embeddings de senales neuronales en un espacio compartido de 1.024 dimensiones para estimulos visuales y respuestas neuronales.
- Decodificacion (retrieval) entre imagenes y registros neuronales, con top-1 retrieval verificado en 30 registros de prueba que cubren todos los tipos de senal.
- Codificacion (encoding) de estimulos visuales a respuestas neuronales predichas.
- Conversion entre distintos tipos de registro neuronal (por ejemplo, EEG a MEG).
- Fusion cross-view de hasta cuatro registros de las mismas imagenes en un unico embedding.
- Soporte para EEG, MEG y fMRI humanos; actividad multiunitaria y LFP de macaco; spikes Neuropixels y calcium imaging de dos fotones en raton.
- Entrada especifica para fMRI con queries sobre parches corticales y para calcium con agrupacion en parches.
- Descripciones de sensores con fingerprint funcional `fp` de 66 numeros por neurona o unidad.
- No disponible: generacion de texto, tool calling, agentes, capacidades multilingues o thinking mode (el modelo no opera sobre lenguaje natural).

## Casos de uso

- Decodificacion de imagenes percibidas: dado un registro de EEG, MEG o fMRI de un participante que observa un estimulo visual, el modelo recupera la imagen correspondiente mediante retrieval en el espacio compartido de 1.024 dimensiones.
- Codificacion de respuestas neuronales predichas: a partir de una imagen, el modelo genera la respuesta neuronal esperada en un tipo de senal concreto, util para disenar experimentos y validar hipotesis antes de registrar.
- Conversion entre modalidades de registro: transformar una senal EEG en una representacion compatible con MEG o fMRI para analisis comparativos entre tecnicas con distinta resolucion temporal y espacial.
- Fusion multimodal de registros simultaneos: combinar hasta cuatro registros de las mismas imagenes (por ejemplo, EEG y MEG del mismo participante) mediante `embed_views` para obtener un embedding mas robusto que el de cada registro individual.
- Analisis de registros de raton con Neuropixels y calcium imaging: procesar spikes y senales de dos fotones con descripciones de sensores que incluyan el fingerprint funcional `fp` de 66 numeros por neurona.
- Estudios de generalizacion a individuos nuevos: el modelo fue entrenado para manejar neuronas no vistas usando pesos calculados a partir de las descripciones, lo que permite aplicarlo a registros sin filas de calcium por neurona.
- Validacion de pipelines experimentales: comprobar la coherencia entre la respuesta neuronal observada y la predicha por el modelo como control de calidad en experimentos de neurociencia visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras de arXiv v1 corresponden a una ejecucion anterior y no al checkpoint liberado, y que los resultados de este fichero se reportaran con la siguiente version del paper.

Como verificacion numerica, la model card reporta que, sobre presentaciones de prueba de 30 registros que cubren todos los tipos de senal (EEG, MEG, fMRI, LFP, MUA, spikes de raton y calcium imaging), el codigo liberado reproduce los embeddings de la implementacion de investigacion con una diferencia de 3,8 × 10⁻⁵ (relativa 2,5 × 10⁻⁷; float32 en GPU, TF32 desactivado), con embeddings de imagen, salidas de encoding y conversion identicas y el mismo top-1 retrieval en los 30 registros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan 999,1 MB en safetensors, por lo que el modelo completo en float32 ronda los 1 GB de pesos mas activaciones y buffers.
- GPU recomendadas: no disponible; la verificacion numerica se realizo en GPU con float32 y TF32 desactivado, sin especificar modelo de GPU.
- Cabe en GPU consumer: si, dado el tamano de pesos cercano a 1 GB, aunque no se detalla el modelo concreto.
- Opciones de despliegue: paquete de inferencia `neuroplato` (libreria `neuroplato`), con carga mediante `npl.NeuroPlato.from_pretrained("NeuroPlato/neuroplato-xm")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipos de senal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroPlato-XM | 249.750.116 | no disponible | EEG, MEG, fMRI, MUA, LFP, spikes, calcium imaging | apache-2.0 | Hugging Face (solo pesos) |
| NeuroPlato (base) | no disponible | no disponible | EEG, MEG, fMRI, MUA, LFP | no disponible | Referenciado en arXiv:2612.24909 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base NeuroPlato difiere en el Transformer compartido (8 bloques de anchura 256 frente a 12 de anchura 384), carece de fusion cross-view y de la entrada de calcium, y usa suma al centro mas proximo para fMRI en lugar de queries sobre parches corticales. No se dispone de informacion sobre otros modelos comparables de decodificacion neuronal multimodal.

## Limitaciones y advertencias

- Las cifras de arXiv v1 describen el diseno, no este checkpoint; los resultados de esta ejecucion se publicaran con la siguiente version del paper.
- El repositorio contiene solo los pesos: no incluye source cards (`model.source(name)`), proyecciones fMRI por participante ni filas de calcium por neurona de los registros de entrenamiento.
- Para registros nuevos de raton, el fingerprint `fp` se calcula sobre una base de imagenes fija que no forma parte del paquete; debe omitirse en registros nuevos.
- En calcium, si la entrada es un valor por neurona y donde cae la ventana de respuesta se lee de todos los trials pasados juntos; deben pasarse en una misma llamada los trials de un mismo montaje experimental con la misma ventana de respuesta.
- Aplican las limitaciones del modelo base sobre nuevos individuos, escala de respuesta y distribution shift, documentadas en `docs/MODEL_CARD.md` del repositorio GitHub.
- No se especifican sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma (el modelo no procesa lenguaje natural).
- Licencia apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo no es un LLM: no soporta generacion de texto, tool calling ni razonamiento en lenguaje natural, por lo que no debe evaluarse con benchmarks de texto.

## Enlaces

- Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-xm
- Paper: https://arxiv.org/abs/2612.24909
- Repositorio de inferencia: https://github.com/NeuroPlato/NeuroPlato
- Documentacion de datos: https://github.com/NeuroPlato/NeuroPlato/blob/main/docs/DATA.md
- Model card del modelo base: https://github.com/NeuroPlato/NeuroPlato/blob/main/docs/MODEL_CARD.md
