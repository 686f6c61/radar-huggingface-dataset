# Synthyra/ESMFold2-600

## Resumen

ESMFold2-600 es un modelo de prediccion de estructura de proteinas empaquetado por Synthyra a partir del checkpoint experimental `biohub/ESMFold2-Experimental-Fast-base600M-step1500k`. Aunque la etiqueta de pipeline en Hugging Face es `feature-extraction`, el modelo es en realidad un predictor de estructura tridimensional de proteinas y complejos proteicos: acepta secuencias de aminoacidos en crudo o especificaciones tipadas de complejos moleculares y devuelve estructuras en formato mmCIF junto con puntuaciones de confianza (pLDDT, PAE, pTM, ipTM).

El paquete integra el runtime de FastPLMs, la implementacion de referencia del autor embebida en el repositorio, y una cabeza de confianza nativa adaptada por Synthyra. Esta cabeza se entreno sobre AtlasFold-Data con el backbone y el modelo de folding congelados, y es la que permite obtener estimaciones calibradas de la calidad del plegado. El modelo tiene 178,9 millones de parametros en pesos safetensors y un repositorio de 1,4 GB.

Es relevante porque ofrece, bajo licencia MIT y con la interfaz estandar de Transformers, un pipeline completo de plegado de proteinas y complejos multiméricos con decodificacion por difusion, recycling y calculo opcional de confianza, algo que hasta ahora solia requerir toolchains especializadas y menos accesibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (backbone de proteinas con modulo de folding por difusion), implementacion FastPLMs |
| Parametros totales | 178.940.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo documenta ejecucion en float32 con backbone en bf16) |
| Idiomas soportados | no disponible (modelo de proteinas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (con codigo custom cargado via `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje de proteinas con un modulo de plegado generativo. La inferencia se realiza por difusion: la model card documenta `num_sampling_steps` (15 pasos en el ejemplo de inicio rapido, 50 en la evaluacion de confianza), `num_loops` de recycling (3 en la evaluacion) y `num_diffusion_samples` para generar varias propuestas por objetivo. El backbone se ejecuta en bf16 (`esmc_precision="bf16"`) mientras el modelo global se carga en float32, y se recomienda `attn_implementation="sdpa"`. Tambien expone `set_chunk_size(32)` para controlar el consumo de memoria en secuencias largas.

El checkpoint base es `biohub/ESMFold2-Experimental-Fast-base600M-step1500k`, un modelo experimental de la familia ESMFold2. Sobre el, Synthyra entreno unicamente la cabeza de confianza: 780 actualizaciones durante 18,1 horas sobre AtlasFold-Data, muestreando de 475.969 estructuras elegibles (monomeros, dimeros y complejos mayores), con backbone y modelo de folding congelados y evaluacion sobre el checkpoint final de media movil exponencial. El modelo acepta tanto secuencias en crudo como tensores de caracteristicas preparados en la llamada forward de bajo nivel.

## Capacidades

- Prediccion de estructura 3D de proteinas individuales a partir de secuencia de aminoacidos.
- Plegado de complejos multiméricos: el ejemplo oficial pliega dos cadenas (`ProteinInput` con identificadores A y B) en un unico mmCIF.
- Generacion de multiples muestras por objetivo mediante difusion (`num_diffusion_samples`), con seleccion de la mejor prediccion.
- Calculo de confianza: pLDDT por atomo, PAE, pTM e ipTM, con cabeza de confianza activada por defecto y desactivable.
- Identificacion de residuos no resueltos (proxy de desorden estructural), con AUROC de 0,8727 frente a residuos resueltos.
- Exportacion directa a mmCIF mediante `result_to_cif`.
- Clases de clasificacion de secuencia y de token que reutilizan el backbone, aunque sus cabezas estan inicializadas de cero y requieren fine-tuning.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Prediccion de estructura de proteinas en investigacion: dado un FASTA de una proteina de interes, el modelo genera un mmCIF con coordenadas atomicas y pLDDT por residuo, util para priorizar dianas antes de cristalografia o crio-EM.
- Modelado de complejos proteina-proteina: la interfaz `StructurePredictionInput` permite pasar varias cadenas y obtener una estructura conjunta con ipTM, adecuada para estudiar interfaces de dimerizacion o ensamblajes.
- Filtrado de diseno de proteinas: integrado en un pipeline de diseno generativo, el modelo pliega cada candidato y usa pLDDT e ipTM como criterio de seleccion; la model card documenta metricas de seleccion dentro de objetivo (regret top-1 de 0,0195 frente a 0,0203 de eleccion aleatoria).
- Anotacion de desorden estructural: la separacion entre residuos resueltos y no resueltos (pLDDT medio 0,791 frente a 0,506) permite marcar regiones probablemente desordenadas en estudios de proteomica a escala.
- Extraccion de caracteristicas para modelos downstream: el backbone puede usarse como extractor de embeddings de proteina para tareas de clasificacion o regresion tras fine-tuning de las cabezas.
- Validacion cruzada de predicciones experimentales: las correlaciones de pLDDT con lDDT atomico (Spearman 0,852) y de pTM con TM-score (0,862) permiten usar la confianza como filtro de calidad en pipelines automatizados de anotacion estructural.
- Experimentacion docente o prototipado: al cargarse con `AutoModel.from_pretrained` y licencia MIT, es viable montar un servidor de plegado interno sin dependencias propietarias.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 512 objetivos del split de test existente, con 5 predicciones por objetivo, 3 loops de recycling y 50 pasos de difusion. Intervalos al 95% por bootstrap sobre objetivos.

| Metrica | ESMFold2-600 | Intervalo 95% |
|---|---:|---|
| pLDDT frente a lDDT atomico (Spearman) | 0,85185 | 0,81670 - 0,87953 |
| pTM frente a TM-score (Spearman) | 0,86219 | 0,83103 - 0,88565 |
| ipTM frente a DockQ (Spearman) | 0,84507 | 0,81196 - 0,87120 |
| Error absoluto medio de pLDDT atomico | 0,07950 | 0,07625 - 0,08277 |
| Error de calibracion (10 bins) | 0,00567 | 0,00293 - 0,01027 |
| Entropia cruzada de pLDDT | 2,68398 | 2,62732 - 2,73986 |
| Entropia cruzada de PAE | 2,75040 | 2,69624 - 2,79981 |
| Precision de seleccion lDDT dentro de objetivo | 0,50962 | 0,41981 - 0,59490 |
| Precision de seleccion ipTM/DockQ dentro de objetivo | 0,50993 | 0,43450 - 0,58957 |
| Regret de seleccion top-1 | 0,01946 | 0,01503 - 0,02496 |
| Regret de eleccion aleatoria | 0,02029 | no disponible |
| AUROC residuos no resueltos frente a resueltos | 0,87270 | 0,85106 - 0,89298 |
| pLDDT medio de residuos resueltos | 0,79139 | 0,77773 - 0,80532 |
| pLDDT medio de residuos no resueltos | 0,50637 | 0,48717 - 0,52610 |

Acuerdo con ESMFold2 de produccion (medias por objetivo): pLDDT Spearman 0,71212 con diferencia media -0,05294; pTM Spearman 0,78433 con -0,01344; ipTM Spearman 0,68299 con +0,02579 (320 objetivos multicadena). La model card advierte que estas correlaciones no miden precision de plegado, ya que cada modelo predice sus propias estructuras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo se carga en float32 con backbone en bf16 y el repositorio pesa 1,4 GB, por lo que el peso en memoria supera esa cifra y crece con el tamano de la secuencia y el numero de muestras de difusion.
- GPU recomendadas: no disponible; la model card solo indica que la validacion se ejecuta en Docker sobre cualquier dispositivo CUDA compatible, sin exigir un producto de GPU concreto.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; `set_chunk_size(32)` sugiere que el consumo se puede acotar en hardware limitado, pero no hay cifras publicadas.
- Despliegue: carga via Transformers con `trust_remote_code=True` y el runtime FastPLMs embebido; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Como referencia de coste, el entrenamiento de la cabeza de confianza requirio 18,1 horas para 780 actualizaciones, y la evaluacion uso 50 pasos de difusion y 3 loops por objetivo.
- Entorno: Python 3.12-3.14, PyTorch 2.14 y Transformers 5.17; dependencias instalables desde el `requirements.txt` del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2-600 (Synthyra) | 178,9 M | no disponible | pLDDT, PAE, pTM, ipTM (cabeza propia) | MIT | Hugging Face, Transformers |
| ESMFold2 de produccion | no disponible | no disponible | pLDDT, PAE, pTM, ipTM | no disponible | referencia externa citada en la model card |
| ESMFold2-Experimental-Fast-base600M-step1500k | no disponible (checkpoint base) | no disponible | sin cabeza adaptada | no disponible | Hugging Face (biohub) |

La model card solo aporta comparacion cuantitativa frente a ESMFold2 de produccion en acuerdo de confianza, no en precision de plegado. No se dispone de datos de otros predictores como AlphaFold3 o Boltz en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proteinas: no procesa lenguaje natural ni dispone de soporte multilingue; la etiqueta `feature-extraction` del Hub no refleja su funcion real de plegado.
- Checkpoint experimental: parte de `ESMFold2-Experimental-Fast-base600M-step1500k`, por lo que hereda el caracter no definitivo de esa version.
- Las cabezas de clasificacion de secuencia y de token estan inicializadas de cero; sus logits no son predicciones validas sin fine-tuning previo.
- Los residuos no resueltos son un proxy de desorden, no etiquetas definitivas de desorden estructural, segun la propia model card.
- La seleccion entre multiples predicciones del mismo objetivo apenas supera el azar (precision cercana a 0,51), con regret top-1 (0,0195) muy proximo al de eleccion aleatoria (0,0203).
- Las correlaciones con ESMFold2 de produccion comparan medias de confianza por objetivo, no precision de estructuras; no deben interpretarse como equivalencia de plegado.
- Las secuencias largas se evaluaron por separado (64 objetivos frente a 46 del modelo de produccion) y no se incluyen en las tablas principales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegar en produccion.
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni soporte del autor.
- Riesgo de calibracion deficiente en regiones de baja confianza: el 55,7% de los residuos no resueltos cae por debajo de pLDDT 0,5, frente al 9,6% de los resueltos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synthyra/ESMFold2-600
- Checkpoint base: https://huggingface.co/biohub/ESMFold2-Experimental-Fast-base600M-step1500k
- Dataset de entrenamiento de la cabeza de confianza: https://huggingface.co/datasets/lhallee/AtlasFold-Data
- Guia de entrenamiento de confianza de FastPLMs: https://github.com/Synthyra/FastPLMs/blob/main/docs/confidence_training.md
- Repositorio FastPLMs: https://github.com/Synthyra/FastPLMs
- Dependencias del modelo: https://huggingface.co/Synthyra/ESMFold2-600/resolve/main/requirements.txt
