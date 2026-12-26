# NeuroPlato/neuroplato-xm

## Resumen
NeuroPlato-XM es la variante cross-view de NeuroPlato (arXiv:2612.24909), un modelo de representacion neural desarrollado por NeuroPlato que proyecta estimulos visuales y respuestas neuronales a un mismo espacio latente de 1.024 dimensiones. El modelo unifica en una sola red senales de EEG, MEG y fMRI humanos, actividad multiunidad y LFP de macaco, y spikes de Neuropixels e imagen de calcio de dos fotones de raton, y permite ademas fusionar varias grabaciones de las mismas imagenes en un unico embedding.

Con 249.751.940 parametros y un Transformer compartido de 12 bloques y anchura 384, soporta tareas de decodificacion (retrieval), codificacion (encoding) y conversion entre modalidades de registro. Su relevancia actual radica en que sustituye la necesidad de entrenar un modelo por modalidad y por individuo por una arquitectura cross-view con atencion entre vistas, orientada a la investigacion en neurociencia computacional y a interfaces cerebro-maquina.

Este checkpoint corresponde a una ejecucion de entrenamiento posterior a la descrita en arXiv v1 (10.000 pasos, semilla 0, cuatro rangos de paralelismo de datos) y no a la ejecucion cuyos numeros aparecen en el articulo. Ademas, incorpora imagen de calcio de dos fotones de raton (Sensorium 2022 y Du et al. 2025) que la version publicada del diseno no incluia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compartido de 12 bloques y anchura 384, con fusion cross-view por atencion (2 capas, 8 cabezas) y sonda de atencion de 4 queries |
| Parametros totales | 249.751.940 (tokenizador y Transformer compartido: 189.915.532; read-out: 12.596.440; fusion cross-view: 6.903.424; torre de imagen: 15.058.944; cabeza de generacion: 9.547.136; proyeccion fMRI compartida: 15.728.640) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible como numero de tokens; 64 fuentes latentes para series temporales y hasta 4 grabaciones fusionadas por `embed_views` |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; verificacion numerica en float32) |
| Idiomas soportados | No disponible (el modelo procesa senales neuronales, no texto) |
| Licencia | mitnc-1.0 (etiquetada como `other` en el Hub, con `license_name: mitnc-1.0`) |
| Formato de pesos | safetensors (1.218 tensores almacenados, 999,1 MB) |

## Arquitectura y entrenamiento
El modelo comparte un Transformer de 12 bloques y anchura 384 (frente a los 8 bloques y anchura 256 del modelo base) con pesos feed-forward especificos por tipo de senal y 64 fuentes latentes para series temporales. La entrada fMRI se resuelve con queries en 256 centros de parche cortical que atienden a los voxeles circundantes, cada uno como clave de sus ocho centros mas cercanos, en lugar de la suma por centro mas cercano del modelo base. Para calcio, las neuronas se agrupan por posicion cortical en hasta 128 parches, y cada neurona entra con un peso calculado a partir de su descripcion y su posicion en el parche. Las descripciones de sensores pueden incluir una huella funcional `fp` de 66 numeros por neurona o unidad, empleada en las grabaciones de raton.

El embedding de una grabacion combina el read-out de latencia del modelo base con una sonda de atencion de cuatro queries sobre la rejilla final de tokens del Transformer compartido, tras dos capas de atencion cross-view con ocho cabezas. El entrenamiento parte del corpus principal de humanos y macacos de arXiv v1 y anade NOD (EEG, MEG y fMRI), spikes de Neuropixels de MTSD e imagen de calcio de dos fotones de Sensorium 2022 y Du et al. 2025; se retuvieron las grabaciones de un raton de cada dataset de calcio y todas las de un raton de MTSD. La ejecucion consta de 10.000 pasos con semilla 0 en cuatro rangos de paralelismo de datos. No se indica el numero total de tokens de entrenamiento ni el uso de RLHF o DPO. La verificacion numerica sobre 30 grabaciones de todos los tipos de senal reproduce los embeddings de la implementacion de investigacion con un error maximo de 3,8 x 10^-5 (relativo 2,5 x 10^-7) en float32 con TF32 desactivado, con identicos resultados de encoding, conversion y top-1 retrieval.

## Capacidades
- Decodificacion (retrieval) de estimulos visuales a partir de senales neuronales en un espacio latente comun de 1.024 dimensiones.
- Codificacion (encoding) de respuestas neuronales predichas a partir de estimulos.
- Conversion entre modalidades y registros dentro del mismo espacio de representacion.
- Procesamiento de EEG, MEG y fMRI humanos; actividad multiunidad y LFP de macaco; spikes de Neuropixels e imagen de calcio de dos fotones de raton.
- Fusion cross-view de hasta cuatro grabaciones de las mismas imagenes en un unico embedding mediante `embed_views`.
- Manejo de huellas funcionales por neurona o unidad (`fp`, 66 valores) y de descripciones de sensores definidas por el usuario con `Source`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: la salida es un embedding o una prediccion de senal.

## Casos de uso
- Decodificacion de estimulos visuales en estudios de EEG: el modelo mapea la senal a un espacio compartido con las imagenes y permite recuperar que estimulo se presento mediante retrieval top-1, aprovechando la alineacion con datos de fMRI y MEG del mismo espacio.
- Analisis conjunto de EEG y MEG del mismo sujeto: `embed_views` fusiona ambas grabaciones de las mismas imagenes en un embedding unico, lo que reduce la varianza especifica de modalidad en experimentos de percepcion visual.
- Investigacion con modelos de roedores: las grabaciones de Neuropixels y de calcio de dos fotones pueden procesarse con el mismo modelo, lo que facilita comparar representaciones entre spikes y calcio sin entrenar dos pipelines.
- Estudios de fMRI en corteza visual: la entrada por 256 centros de parche con atencion a voxeles permite obtener embeddings por presentacion estimular para analisis de regiones corticales.
- Evaluacion de alineacion entre especies: al compartir espacio latente entre datos humanos, de macaco y de raton, el modelo sirve para medir la similitud de representaciones entre modalidades y especies.
- Construccion de pipelines de investigacion en Python: el paquete `neuroplato` expone `from_pretrained`, `embed_brain` y `embed_views`, de modo que se integra en notebooks y scripts de analisis con una API minima.
- Verificacion de implementaciones propias: los errores numericos publicados frente a la implementacion de investigacion permiten usar el checkpoint como referencia de validacion de como mucho 3,8 x 10^-5 en float32.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los numeros de arXiv v1 (Seccion 2.6, Fig. 6f y Fig. 10 suplementaria) describen el diseno, no este archivo, y que los resultados de esta ejecucion se publicaran con la siguiente version del articulo.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,0 GB en float32 para los 249.751.940 parametros, mas activaciones y la rejilla de tokens; no se publican cifras de activaciones.
- GPU recomendadas: no disponible; el modelo esta validado en GPU con float32 y TF32 desactivado.
- Compatibilidad con GPU de consumo: si, el volumen de pesos (999,1 MB) cabe en cualquier GPU de consumo con 8 GB o mas; no se documentan pruebas especificas en RTX 4090 u otras.
- Opciones de despliegue: paquete Python `neuroplato` con carga `from_pretrained("NeuroPlato/neuroplato-xm")`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroPlato-XM | 249.751.940 | Transformer compartido de 12 bloques x 384 con fusion cross-view | Hasta 4 grabaciones fusionadas; EEG, MEG, fMRI, multiunidad y LFP, Neuropixels y calcio | mitnc-1.0 | Hugging Face (NeuroPlato/neuroplato-xm) |
| NeuroPlato (base, v1) | No disponible | Transformer de 8 bloques x 256 | Una grabacion por embedding; entrada fMRI por suma del centro mas cercano | No disponible | Repositorio GitHub del proyecto |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Los resultados de este checkpoint no coinciden con las cifras de arXiv v1: es una ejecucion posterior con datos adicionales de calcio de raton y un Transformer de mayor anchura.
- El repositorio contiene solo pesos: no se incluyen las tarjetas de fuentes (`model.source(name)`), las proyecciones fMRI especificas por participante ni las filas de calcio por neurona de las grabaciones de entrenamiento, por lo que hay que describir cada grabacion con un `Source` propio.
- Para grabaciones nuevas de raton, la huella `fp` debe omitirse: se calcula sobre una base fija de imagenes que todavia no forma parte del paquete.
- En lotes de calcio, la interpretacion de si la entrada es un valor por neurona y donde se situa la ventana de respuesta se deduce de todos los ensayos pasados juntos; hay que pasar los ensayos de una misma grabacion agrupados.
- Aplican los limites del modelo base sobre individuos nuevos, escala de respuesta y cambio de distribucion.
- Riesgo de sesgo y de alucinacion: no evaluado en la informacion disponible; al ser un modelo de representacion y no de generacion de texto, la alucinacion no aplica como en modelos de lenguaje, pero si el riesgo de generalizacion incorrecta fuera de las distribuciones de senal entrenadas.
- La licencia mitnc-1.0 es una licencia `other` con texto en el archivo LICENSE del repositorio; no se detallan en la informacion disponible las restricciones para uso comercial, por lo que hay que revisar el LICENSE antes de cualquier despliegue productivo.
- El numero de descargas y likes del repositorio es muy bajo (71 descargas, 1 like) en la fecha de la ficha, lo que implica poca validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-xm
- Articulo: https://arxiv.org/abs/2612.24909
- Repositorio del paquete de inferencia: https://github.com/NeuroPlato/NeuroPlato
- Documentacion de datos (fuentes y formatos): https://github.com/NeuroPlato/NeuroPlato/blob/main/docs/DATA.md
- Model card del modelo base: https://github.com/NeuroPlato/NeuroPlato/blob/v1/docs/MODEL_CARD.md
