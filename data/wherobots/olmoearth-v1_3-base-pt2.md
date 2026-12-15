# wherobots/olmoearth-v1_3-base-pt2

## Resumen

OlmoEarth-v1_3-Base (PT2) es un modelo de visión por satélite publicado por Wherobots, derivado del modelo base OlmoEarth-v1_3-Base de AllenAI, orientado a la generación de representaciones y predicciones sobre series temporales de imágenes Sentinel-2. El modelo opera sobre parches de 16 píxeles y consume 12 bandas espectrales anuales de Sentinel-2 (`s2med_annual`), incluyendo bandas visibles, infrarrojo cercano, red-edge y SWIR.

La variante PT2 (probablemente una fase intermedia de preentrenamiento, aunque la model card no lo detalla) se distribuye con 563 cabezas o dimensiones de salida etiquetadas como `dim_0` a `dim_562`, lo que sugiere un modelo de embeddings o representaciones de alta dimensionalidad, no un generador de texto. El repositorio ocupa 0,9 GB y está pensado para ejecutarse en CUDA.

Su relevancia radica en que forma parte del ecosistema OlmoEarth, una familia de modelos abiertos para teledetección y observación de la Tierra, que permite a desarrolladores e investigadores trabajar con embeddings satelitales sin depender de APIs propietarias. La licencia `olmoearth-artifact-license` es personalizada y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision por satelite, probablemente transformer sobre parches) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (parches de 16 pixeles; `clip_size: 0`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, no de texto) |
| Licencia | olmoearth-artifact-license |
| Formato de pesos | no disponible (tamano del repo: 0,9 GB) |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Patch size | 16 |
| Clip size | 0 |
| Dispositivo | cuda |
| Bandas de entrada | 12 bandas Sentinel-2 anuales (B01, B02, B03, B04, B05, B06, B07, B08, B08A, B09, B11, B12) |
| Dimension de salida | 563 (`dim_0` a `dim_562`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna en la model card. Por el nombre (`Base`), el tipo de entradas (parches de 16 píxeles con 12 bandas espectrales) y el ecosistema OlmoEarth de AllenAI, se trata previsiblemente de un modelo de vision tipo transformer adaptado a imagenes multiespectrales de teledeteccion, pero no se confirma en la informacion disponible.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste fino supervisado. El sufijo `pt2` sugiere una segunda fase de preentrenamiento, pero la model card no lo explicita. No se dispone de informacion sobre innovaciones tecnicas como atencion lineal, decodificacion especulativa o estrategias de enmascaramiento.

## Capacidades

- Procesamiento de imagenes Sentinel-2 anuales con 12 bandas espectrales (visibles, red-edge, NIR y SWIR).
- Generacion de representaciones o predicciones vectoriales de 563 dimensiones por entrada.
- Operacion sobre parches de 16 x 16 pixeles.
- Ejecucion en GPU CUDA.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision generalista, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingue ni de instrucciones en lenguaje natural.

## Casos de uso

- Clasificacion de cobertura del suelo: usar los embeddings de 563 dimensiones como caracteristicas de entrada para un clasificador ligero (regresion logistica, XGBoost) entrenado sobre etiquetas de uso del suelo, aprovechando las 12 bandas anuales para separar cultivos, bosque, agua y suelo urbano.
- Deteccion de cambios multitemporales: comparar embeddings de un mismo parche en dos anos distintos para identificar deforestacion, expansion urbana o cambios en masa de agua, con un pipeline de similitud coseno o distancia euclidea.
- Monitorizacion agricola: alimentar un modelo aguas abajo con las representaciones para estimar tipo de cultivo, estado fenologico o rendimiento, usando las bandas red-edge (B05, B06, B07, B08A) sensibles a clorofila.
- Segmentacion semantica de imagenes satelitales: conectar el modelo como encoder congelado a una cabeza de segmentacion (U-Net, FPN) para mapas de cobertura a nivel de parcela.
- Analisis de humedales y recursos hidricos: aprovechar las bandas SWIR (B11, B12) para discriminar agua, humedad del suelo y vegetacion inundada en estudios de sequia.
- Investigacion en teledeteccion: generar un banco de embeddings para estudios comparativos sobre representaciones auto-supervisadas en observacion de la Tierra, sin depender de APIs propietarias.
- Integracion en pipelines geoespaciales: usar el modelo como paso de feature extraction dentro de un flujo con Wherobots o herramientas equivalentes para enriquecer datos vectoriales con embeddings satelitales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0,9 GB, lo que sugiere que el modelo en precision completa o media puede caber en GPU consumer de gama media-alta, pero no se confirma.
- GPU recomendadas: no disponible. La model card solo indica `device: cuda`.
- Compatibilidad con GPU consumer: no confirmada, aunque el tamano del repo (0,9 GB) es compatible con tarjetas de 8-12 GB de VRAM en cuantizacion o precision reducida.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama, TGI ni similares; al no ser un modelo de texto, estas herramientas probablemente no aplican).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OlmoEarth-v1_3-Base (PT2, Wherobots) | no disponible | no disponible | olmoearth-artifact-license | Hugging Face |
| OlmoEarth-v1_3-Base (AllenAI) | no disponible | no disponible | olmoearth-artifact-license | Hugging Face |
| Otros modelos de teledeteccion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas como Prithvi, SatMAE o Scale-MAE, ya que la informacion proporcionada no incluye parametros, contexto ni benchmarks de ninguno de ellos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al entrenarse sobre datos Sentinel-2 podria heredar sesgos geograficos y temporales del dataset de preentrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en la interpretacion aguas abajo de embeddings; los resultados dependen de la calidad de la cabeza de prediccion anadida.
- Limitacion de entrada: solo acepta 12 bandas Sentinel-2 anuales y parches de 16 pixeles; no se documenta soporte para otras misiones (Landsat, MODIS, SAR) ni resoluciones distintas.
- Restricciones de licencia: la licencia `olmoearth-artifact-license` es personalizada y no se ha revisado su texto en esta ficha; es obligatorio leer el enlace antes de cualquier uso comercial.
- No se documenta el proceso de entrenamiento, por lo que no se puede evaluar la calidad de los embeddings ni su robustez fuera de la distribucion de Sentinel-2.
- El modelo no es un modelo de lenguaje: no admite prompts en lenguaje natural ni tool calling; cualquier uso requiere construir un pipeline aguas abajo especifico.
- La ausencia de benchmarks publicados impide verificar el rendimiento frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/wherobots/olmoearth-v1_3-base-pt2
- Licencia: https://huggingface.co/allenai/OlmoEarth-v1_3-Base/blob/9e9e918a369701c105dde7ef56789b0ff1d47f50/LICENSE.txt
- Modelo base de AllenAI: https://huggingface.co/allenai/OlmoEarth-v1_3-Base
