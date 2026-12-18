# ruaruaxu/saearth

## Resumen

SAEarth es un conjunto de modelos de interpretabilidad (autoencoders dispersos, o SAE, y modelos k-means) publicados por Wenrui Xu y colaboradores (Universidad de Stanford y University of Cambridge, entre otras afiliaciones) para descifrar los embeddings de observación de la Tierra de AlphaEarth y TESSERA. No es un modelo generativo: cada SAE proyecta un embedding de 64 dimensiones a un espacio disperso de 2.048 dimensiones del que solo se activan unas 4 dimensiones por localización-año, y cada dimensión ha sido descrita en lenguaje natural por un agente LLM. El objetivo es hacer interpretables y auditables las representaciones geoespaciales que hoy se usan en teledetección, cambio climático y seguimiento de cultivos.

La relevancia del trabajo es metodológica: aplica técnicas de interpretabilidad mecanicista (SAE Matryoshka BatchTopK) a embeddings satelitales preentrenados, algo poco explorado fuera de los modelos de lenguaje. Los artefactos son ficheros NumPy ligeros (repo de 0,0 GB), lo que permite a cualquier investigador descomponer sus propios embeddings de AlphaEarth (colección `GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL` de Earth Engine) o TESSERA v1.1 sin reentrenar nada.

El modelo se distribuye como pesos en formato `.npz` (no safetensors ni GGUF), bajo licencias CC BY 4.0 para los modelos AlphaEarth y CC BY-SA 4.0 para los de TESSERA. No dispone de pipeline de Hugging Face ni de idiomas declarados, y en el momento de redactar esta ficha no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Autoencoder (SAE) Matryoshka BatchTopK + k-means (2.048 clusters) |
| Parametros totales | No disponible (se distribuyen matrices `W_enc`, `W_dec`, `b_enc`, `b_dec` en `.npz`; no se declara el recuento) |
| Parametros activos | No aplica (no es MoE). ~4 dimensiones activas por localización-año sobre 2.048 |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (los ficheros se sirven en precisión nativa NumPy) |
| Idiomas soportados | No disponible (las descripciones de dimensiones están en inglés) |
| Licencia | CC BY 4.0 (AlphaEarth) y CC BY-SA 4.0 (TESSERA) |
| Formato de pesos | `.npz` (NumPy): `alphaearth/sae.npz`, `alphaearth/kmeans.npz`, `tessera/sae.npz`, `tessera/kmeans.npz` |

## Arquitectura y entrenamiento

Cada SAE es un Matryoshka BatchTopK SAE con 2.048 dimensiones organizadas de grueso a fino en cuatro niveles: L1 (dimensiones 0–127), L2 (128–383), L3 (384–895) y L4 (896–2.047). El fichero `sae.npz` contiene `W_enc`, `W_dec`, `b_enc`, `b_dec`, `threshold`, `k` y `prefixes`; el fichero `kmeans.npz` contiene los `centers` de 2.048 clusters. La entrada es un embedding de 64 dimensiones (AlphaEarth) y la salida un código disperso de 2.048 dimensiones con aproximadamente 4 valores no nulos por fila.

El SAE de AlphaEarth se entrenó sobre 6,7 millones de localización-años procedentes de las coordenadas de entrenamiento de AlphaEarth (2017–2023), que cubren todas las ecorregiones principales. Los embeddings de TESSERA existen para el 98,3 % de esos localización-años, y el SAE de TESSERA se entrenó únicamente con ese subconjunto. Como innovación destacable, cada dimensión del espacio disperso fue descrita en lenguaje natural por un agente LLM, y esas descripciones se publican en el dataset `ruaruaxu/saearth`; el sitio web del proyecto permite explorar cada dimensión interpretada con imágenes y mapas de ejemplo. Los embeddings de AlphaEarth en GeoTIFF de 8 bits deben dequantizarse con `saearth.dequantize_alphaearth`, y los de TESSERA v1.1 deben normalizarse a longitud unitaria con `saearth.unit_length` antes de codificar.

## Capacidades

- Descomposición dispersa de embeddings de observación de la Tierra (AlphaEarth y TESSERA) en 2.048 dimensiones interpretables.
- Activación dispersa: aproximadamente 4 dimensiones activas por localización-año, lo que facilita el análisis por conceptos.
- Estructura Matryoshka en cuatro niveles (L1 a L4) que permite truncar el código a distintos niveles de granularidad.
- Agrupamiento no supervisado mediante k-means con 2.048 centroides por modelo.
- Descripciones en lenguaje natural de cada dimensión, generadas por un agente LLM y publicadas como dataset.
- Integración directa con la colección de Earth Engine `GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL` (AlphaEarth) y con embeddings TESSERA v1.1 obtenidos vía `geotessera`.
- No soporta generación de texto, tool calling, agentes, visión ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Auditoría de embeddings geoespaciales: codificar los embeddings anuales de AlphaEarth de una región con `saearth.encode` y revisar qué dimensiones se activan para detectar sesgos o conceptos espurios antes de usar esos embeddings en un pipeline de clasificación de cobertura del suelo.
- Seguimiento de cultivos y cambios de uso del suelo: comparar los códigos dispersos de un mismo localización-año entre 2017 y 2023 para identificar dimensiones asociadas a rotación de cultivos, deforestación o urbanización, aprovechando la ventana temporal de 7 años del entrenamiento.
- Análisis de cambio climático regional: agrupar localizaciones con k-means sobre los códigos SAE para segmentar ecorregiones con comportamiento espectral homogéneo y monitorizar su evolución año a año.
- Búsqueda semántica de localizaciones: usar las descripciones en lenguaje natural de las dimensiones para consultar, por ejemplo, "zonas con estrés hídrico en 2022", y recuperar localizaciones cuyas dimensiones activas coincidan con esa descripción.
- Validación de modelos de teledetección: descomponer los embeddings TESSERA v1.1 de un conjunto de validación para explicar qué características temporales-espectrales captura el modelo y compararlas con las de AlphaEarth.
- Investigación en interpretabilidad mecanicista: reutilizar los SAE Matryoshka BatchTopK como referencia metodológica para entrenar SAE sobre otros embeddings (clima, oceanografía, datos de sensores) con el mismo esquema de cuatro niveles.
- Docencia y divulgación: el sitio web del proyecto permite explorar visualmente cada dimensión interpretada con imágenes y mapas, útil para explicar qué información contiene un embedding satelital a audiencias no técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta métricas cuantitativas de reconstrucción, dispersión ni fidelidad de las descripciones generadas por el LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de matrices NumPy de 64 × 2.048 encapsuladas en ficheros `.npz` (repo de 0,0 GB), la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el flujo de uso documentado es NumPy puro (`saearth.encode`), por lo que no requiere GPU.
- Cabe en GPU consumer: sí, y también en CPU; no hay requisitos de VRAM declarados.
- Opciones de despliegue: paquete Python `saearth` (`pip install saearth`) y descarga de ficheros vía `huggingface_hub.hf_hub_download`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del número de localización-años a codificar y del hardware, pero al ser operaciones matriciales pequeñas (64 → 2.048) el coste por fila es mínimo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los SAE publicados para embeddings de teledetección son escasos y la model card no cita alternativas directas; la comparación más cercana sería con SAE de interpretabilidad de modelos de lenguaje (por ejemplo, los de Anthropic o Gemma Scope), pero operan sobre embeddings de texto y no son intercambiables con este caso de uso.

| Modelo | Dominio | Dimensiones del código | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAEarth (AlphaEarth) | Embeddings satelitales | 2.048 (~4 activas) | CC BY 4.0 | Hugging Face, `.npz` |
| SAEarth (TESSERA) | Embeddings satelitales | 2.048 (~4 activas) | CC BY-SA 4.0 | Hugging Face, `.npz` |
| SAE de interpretabilidad de LLM | Embeddings de texto | Variable | Variable | No comparable |

## Limitaciones y advertencias

- Sesgos conocidos: los SAE se entrenaron sobre las coordenadas de entrenamiento de AlphaEarth (2017–2023), que cubren las ecorregiones principales pero no garantizan representatividad global uniforme; el SAE de TESSERA usa solo el 98,3 % de esos localización-años con embedding disponible.
- Riesgo de alucinación: las descripciones de dimensiones las genera un agente LLM y pueden contener interpretaciones imprecisas o sobreajustadas a los ejemplos mostrados; conviene validarlas con datos propios antes de usarlas en producción.
- Limitaciones de contexto o idioma: no aplica contexto de lenguaje; las descripciones están en inglés y no se declaran otros idiomas.
- Restricciones de licencia: los modelos AlphaEarth son CC BY 4.0 (uso comercial permitido con atribución) y los de TESSERA son CC BY-SA 4.0, cuya cláusula share-alike puede obligar a licenciar obras derivadas bajo la misma licencia; revisar el fichero `LICENSE` antes de integrarlos en productos propietarios. Los embeddings de AlphaEarth son de Google/Google DeepMind bajo CC BY 4.0 y los de TESSERA derivan de TESSERA v1.1 (Feng et al., CVPR 2026).
- Caveats para producción: el repo no declara pipeline de Hugging Face, no tiene descargas ni likes registrados y el tamaño del repo es de 0,0 GB, lo que sugiere artefactos muy ligeros pero también poca validación comunitaria; no hay métricas de calidad publicadas.
- Preprocesado obligatorio: los embeddings de AlphaEarth en GeoTIFF de 8 bits deben dequantizarse con `saearth.dequantize_alphaearth` y los de TESSERA v1.1 normalizarse a longitud unitaria con `saearth.unit_length`; omitir estos pasos invalida los códigos.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento ni tool calling; su uso es exclusivamente de análisis y descomposición de embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/ruaruaxu/saearth
- Dataset de descripciones: https://huggingface.co/datasets/ruaruaxu/saearth
- Paper: https://arxiv.org/abs/2612.27330
- Código: https://github.com/ruaruaxu/saearth
- Sitio web del proyecto: https://saearth.wenruixu.com
- Colección AlphaEarth en Earth Engine: https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_SATELLITE_EMBEDDING_V1_ANNUAL
- Coordenadas de entrenamiento de AlphaEarth: https://doi.org/10.5281/zenodo.16585910
- Repositorio geotessera: https://github.com/ucam-eo/geotessera
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
