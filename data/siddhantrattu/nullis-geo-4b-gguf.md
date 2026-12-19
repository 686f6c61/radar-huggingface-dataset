# siddhantrattu/Nullis-Geo-4B-GGUF

## Resumen

Nullis-Geo-4B es un modelo de lenguaje de 4.000 millones de parametros derivado de Qwen/Qwen3-4B mediante QLoRA SFT, orientado a ciencias ambientales, ingenieria geoespacial y RAG estrictamente fundamentado. Lo desarrolla el autor siddhantrattu como pieza central de Nullis, una aplicacion de escritorio y CLI de codigo abierto (Apache-2.0) con recuperacion hibrida local (sqlite-vec + FTS5), reranking en CPU via ONNX, DuckDB embebido y una base de referencia offline con 12.868 registros verificados.

La distribucion disponible en este repositorio es unicamente GGUF en cuantizacion Q4_K_M (2,50 GB), pensada para ejecucion local en CPU o GPUs de 4-8 GB de VRAM sin llamadas a la nube. El modelo hereda de Qwen3-4B su ventana de contexto y sus etiquetas think, aunque el autor recomienda desactivarlas para obtener respuestas directas en tareas de RAG y SQL.

Su relevancia practica esta en el nicho: un modelo pequeno, apache-2.0 y totalmente offline que combina conocimiento de dominio (EPSG, GDAL/OGR, PROJ, CF-1.8, Darwin Core, hidrologia) con calibracion de rechazo cuando la informacion no esta en el contexto recuperado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B) |
| Parametros totales | 4B (segun nombre del modelo y modelo base; recuento no verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion recomendada en la model card; el maximo nativo de Qwen3-4B no se indica en la informacion disponible) |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant); unico archivo publicado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo con 2,9 GB; archivo Q4_K_M de 2,50 GB / 2,33 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parametros, y se ajusta con QLoRA en modalidad supervisada (SFT); los adaptadores se fusionan en los pesos base y el resultado se convierte y cuantiza a GGUF en formato Q4_K_M. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

El dataset de entrenamiento es siddhantrattu/nullis-apex-geo-15b (split phase3_sft), compuesto por env_geo_sft.jsonl con 2.791 ejemplos de preguntas y respuestas de ciencias ambientales e ingenieria geoespacial, nullis_rag_sft.jsonl con 1.200 ejemplos de Q&A fundamentado sobre bloques [Retrieved Context] con citas inline, SQL sobre DuckDB y calibracion de rechazo, y general_chat.jsonl para alineamiento conversacional general. La validacion reportada converge con val_loss = 0,2865 y val_ppl = 1,33.

## Capacidades

- Generacion de texto conversacional en ingles con seguimiento de instrucciones general.
- RAG estrictamente fundamentado: extrae medidas del contexto recuperado, cita en formato [filename.pdf, p.X], compara valores con umbrales regulatorios y responde explicitamente "Not present in the provided context." cuando el dato no aparece.
- Conocimiento geoespacial: transformaciones CRS/EPSG, flujos GDAL/OGR y PROJ, convenciones CF-1.8 para NetCDF, esquemas Darwin Core (DwC-A), directrices de calidad de agua y aire, y QA/QC en hidrologia y ecologia.
- Generacion de SQL para DuckDB y SQL espacial, con comprobaciones de cordura de coordenadas (ABS(lat) <= 90, ABS(lon) <= 180) y filtrado por umbrales.
- Generacion de comandos de linea de comandos geoespaciales (por ejemplo, gdalwarp con reproyeccion y remuestreo bilineal).
- Modo de razonamiento heredado de Qwen3 mediante etiquetas think, desactivable con --reasoning-budget 0 en llama.cpp o "think": false en la API de Ollama.
- No se documentan capacidades de vision, audio, tool calling nativo ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Auditorias ambientales con RAG local: el modelo lee registros de campo recuperados de una base documental y responde con citas exactas de pagina; por ejemplo, identifica una concentracion de arsenico de 14,0 ug/L frente al umbral de 10 ug/L de la OMS/EPA y la marca como excedida, sin inventar datos ausentes.
- Analisis de datos geoespaciales con DuckDB: traduce preguntas en lenguaje natural a consultas SQL espaciales concisas, con filtros de umbral y validacion de rangos de latitud y longitud, lo que permite ejecutarlas directamente sobre tablas embebidas en la aplicacion de escritorio.
- Reprocesamiento de raster y vector en pipelines GIS: genera comandos gdalwarp, ogr2ogr y proj listos para usar en scripts de reproyeccion a EPSG concretos con remuestreo especificado, reduciendo la busqueda manual de sintaxis.
- Normalizacion de metadatos cientificos: ayuda a aplicar convenciones CF-1.8 en NetCDF (unidades canonicas como sea_surface_temperature) y esquemas Darwin Core para conjuntos de datos de biodiversidad.
- Asistente offline en campo o entornos sin conectividad: al ejecutarse en ~2,5 GB de RAM/VRAM con llama.cpp u Ollama, puede desplegarse en portatiles para consultar normativa y guias tecnicas sin enviar datos a servicios en la nube.
- Control de calidad de series hidrologicas y ecologicas: responde preguntas de QA/QC sobre registros validados, banderas de calidad y comparaciones con umbrales regulatorios, manteniendo trazabilidad mediante citas inline.
- Integracion en la aplicacion Nullis: actua como modelo por defecto del motor llama-server integrado, combinado con recuperacion hibrida sqlite-vec + FTS5 y la base de referencia offline de 12.868 registros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la convergencia de validacion del ajuste: val_loss = 0,2865 y val_ppl = 1,33.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,5 GB para el archivo Q4_K_M (2,33 GiB), segun la model card; el autor indica que funciona en CPU o en GPUs de 4-8 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; por el tamano del archivo, cabe en GPUs consumer de gama media con 4-8 GB (categoria RTX 3050/4060/3060). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en tarjetas con al menos 4 GB de VRAM dedicada; tambien en CPU con ~2,5 GB de RAM libre.
- Opciones de despliegue: llama.cpp (llama-cli con --jinja y --reasoning-budget 0), Ollama (via Modelfile con num_ctx 8192), LM Studio y el motor llama-server integrado en la aplicacion Nullis.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Configuracion recomendada: temperature 0,1-0,2, top_p 0,9, contexto de 8.192 tokens y modo think desactivado para RAG, citas y SQL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Nullis-Geo-4B | 4B | 8.192 (recomendado) | Ciencias ambientales, GIS, RAG fundamentado | Apache-2.0 | GGUF Q4_K_M |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta ficha | Proposito general, multilingue | Apache-2.0 | safetensors y GGUF de terceros |
| Alternativas de dominio geoespacial | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa de rendimiento frente a Qwen3-4B u otros modelos de 4B no esta disponible, ya que no se han publicado benchmarks en la informacion proporcionada. La diferencia principal frente al modelo base es el ajuste especifico en datos ambientales y geoespaciales, el formato de citas inline y la calibracion de rechazo.

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado y etiquetado solo en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: aunque el ajuste calibra el rechazo en el formato RAG con [Retrieved Context], fuera de ese formato o con contexto irrelevante el modelo puede generar respuestas plausibles pero incorrectas.
- Sesgos: no se documentan evaluaciones de sesgo; el conocimiento de dominio proviene de un dataset de ajuste pequeno (2.791 + 1.200 ejemplos), por lo que puede estar sesgado hacia las fuentes y jurisdicciones representadas.
- Contexto: la configuracion recomendada es de 8.192 tokens; no se documenta el comportamiento con ventanas mas largas.
- Licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-4B, tambien Apache-2.0.
- El recuento de parametros de 4B no esta verificado por la plataforma; no debe inferirse VRAM a partir de el, sino del tamano real del archivo GGUF.
- Unica cuantizacion publicada (Q4_K_M); no hay versiones de mayor precision para evaluar la perdida por cuantizacion.
- El modelo esta disenado para el ecosistema Nullis; fuera de el, el formato de prompt y las citas deben replicarse manualmente.
- Advertencia de la model card: desactivar el modo think (etiquetas think) para respuestas rapidas y directas en RAG y SQL.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/siddhantrattu/Nullis-Geo-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/siddhantrattu/nullis-apex-geo-15b
- Aplicacion Nullis (GitHub): https://github.com/SiddhantRattu/Nullis
- Releases de Nullis: https://github.com/SiddhantRattu/Nullis/releases
