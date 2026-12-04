# Savage-22/reporte-ciudadano-qwen2.5-3b-lora

## Resumen

ReporteCiudadano Huánuco es un adaptador LoRA entrenado con QLoRA sobre Qwen2.5-3B-Instruct, desarrollado por Jeik Pasquel (Savage-22) en el marco de un proyecto final de la Universidad Nacional Hermilio Valdizán (Huánuco, Perú, 2026). Su objetivo es sustituir un modelo en la nube por uno pequeño, local y especializado que se ejecute en una laptop con GPU de 4 GB mediante Ollama, sin coste por consulta y sin que los datos de los ciudadanos abandonen el equipo.

El adaptador cubre tres funciones de un asistente municipal: clasificación de incidencias urbanas en un catálogo cerrado de 8 categorías (con salida JSON y abstención ante ambigüedad), asistencia con RAG sobre guías del portal y normativa peruana (citando fuentes o absteniéndose), y generación de resúmenes administrativos a partir de conteos agregados y anonimizados. No incluye los pesos del modelo base: es un adaptador PEFT sobre Qwen2.5-3B-Instruct cuantizado en 4 bits.

Es relevante como ejemplo de ajuste fino de bajo coste para dominios administrativos locales: parte de un modelo de 3B y logra una accuracy de clasificación del 93,3 % frente al 10,0 % del modelo base, con latencias de 2,9 s en T4. La versión actual es la v3, con 744 ejemplos de entrenamiento auditados y 88 casos límite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen2.5-3B-Instruct tiene 3,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Entrenamiento QLoRA en 4 bits; exportacion GGUF Q4_K_M y Q5_K_M |
| Idiomas soportados | Espanol (Peru) |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); exportacion GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA (cuantizacion 4 bits del modelo base) mediante las librerias Unsloth y TRL, con ajuste supervisado (SFT). El modelo base es Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2.5. El adaptador no modifica la arquitectura del modelo base: anade matrices de bajo rango sobre las capas existentes y se carga con PEFT.

El dataset de la v3 contiene 744 ejemplos e incorpora una auditoria de etiquetas, reglas de desempate, 88 casos limite, consultas sobre normativa peruana y revision con un LLM juez. Las versiones anteriores (piloto y v2) partian de 446 ejemplos sinteticos; la v2 anadio revision humana y la v3 la auditoria de etiquetas que elevo la accuracy del 65,0 % al 93,3 %. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de estas cifras. El diseno de los prompts del sistema incluye defensas contra inyeccion de instrucciones (catalogo y descripcion tratados como datos, no como instrucciones).

## Capacidades

- Clasificacion de incidencias ciudadanas en 8 categorias (Infraestructura, Limpieza, Seguridad, Salud, Educacion, Transporte, Agua y Desague, Otros) con salida JSON estructurada.
- Abstraccion ante descripciones ambiguas: devuelve `null` en lugar de forzar una categoria.
- Generacion de respuestas con RAG citando fuentes en formato `[Fuente N]`.
- Abstencion cuando los fragmentos recuperados no respaldan la respuesta.
- Generacion de resumenes administrativos ejecutivos (panorama, hallazgos, prioridades) a partir de conteos agregados.
- Salida JSON valida en el 100 % de los casos evaluados.
- Capacidad multilingue limitada al espanol de Peru (el modelo base soporta mas idiomas, pero el ajuste esta orientado a espanol).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Clasificacion automatica de reportes ciudadanos: el modelo recibe la descripcion libre del ciudadano y el catalogo de 8 categorias y devuelve un JSON con `categoriaId`, `categoriaNombre` y `justificacion`, lo que permite enrutar la incidencia al area municipal correspondiente sin intervencion manual.
- Asistente de atencion ciudadana con RAG: integrado con el modelo de embeddings BAAI/bge-m3 y MariaDB 12.3 (VECTOR(1024) con indice HNSW), responde preguntas sobre guias del portal y normativa peruana citando `[Fuente N]` y absteniendose cuando no hay evidencia.
- Generacion de resumenes ejecutivos para gestores municipales: a partir de conteos agregados y anonimizados por municipalidad, categoria y estado, produce un panorama con hallazgos y prioridades sugeridas para reunion de coordinacion.
- Despliegue en entornos con privacidad estricta: al ejecutarse en local con Ollama en una GPU de 4 GB, los datos de los ciudadanos no salen del equipo, lo que facilita el cumplimiento de normativa de proteccion de datos en administraciones publicas.
- Prototipado rapido de asistentes administrativos: el adaptador sirve como plantilla para otros municipios o dominios que necesiten clasificacion cerrada con abstruccion y RAG con citas, reutilizando el mismo esquema de prompts.
- Reduccion de costes operativos: sustituye llamadas a API en la nube por inferencia local, eliminando el coste por consulta y manteniendo latencias de 2,9 s en T4 y 11,6 s en GGUF Q4_K_M sobre RTX 3050 Ti.
- Evaluacion de calidad de datos en dominios administrativos: la evolucion por versiones (piloto, v2, v3) documenta como la auditoria de etiquetas y los casos limite mejoran la accuracy del 57,9 % al 93,3 %, util como referencia metodologica.

## Benchmarks y rendimiento

Conjunto de prueba de la v3: 74 ejemplos (30 clasificaciones, 37 consultas y 7 resumenes). Decodificacion voraz (temperatura 0) y mismos prompts en todos los modelos.

| Metrica | Qwen2.5-3B sin ajustar | Adaptador (T4, 4-bit) | Adaptador GGUF Q4_K_M (RTX 3050 Ti) | DeepSeek v4 flash (API, referencia) |
|---|---:|---:|---:|---:|
| Accuracy de clasificacion | 10,0 % | 93,3 % | 83,3 % | 96,7 % |
| F1 macro (9 clases) | 0,070 | 0,930 | 0,818 | 0,962 |
| JSON valido | 96,7 % | 100 % | 100 % | 100 % |
| Cita la fuente cuando corresponde | 38,7 % | 93,5 % | 96,8 % | 100 % |
| Abstencion correcta sin evidencia | 66,7 % | 100 % | 100 % | 100 % |
| Resumen con el total exacto | 100 % | 100 % | 100 % | 100 % |
| Latencia media por respuesta | 3,2 s | 2,9 s | 11,6 s | 3,5 s |

Evolucion por version (cada una evaluada sobre su propio conjunto de prueba):

| Version | Ejemplos | Cambio principal | Accuracy (base → ajustado) | F1 macro ajustado |
|---|---:|---|---:|---:|
| Piloto | 446 | Primer dataset sintetico, sin revision | 15,8 % → 57,9 % | 0,507 |
| v2 | 446 | Revision humana de los ejemplos sinteticos | 15,0 % → 65,0 % | 0,659 |
| v3 | 744 | Auditoria de etiquetas, reglas de desempate, 88 casos limite, normativa peruana, LLM juez | 10,0 % → 93,3 % | 0,930 |

Notas del autor: con 30 casos de clasificacion cada acierto vale 3,3 puntos porcentuales, por lo que las cifras son indicativas; DeepSeek genero o audito parte de las etiquetas, por lo que su resultado es una cota optimista; la cuantizacion GGUF Q4_K_M cuesta unos 10 puntos de accuracy en casos limite y se recomienda Q5_K_M.

## Requisitos de hardware

- VRAM estimada: 4 GB para el modelo base cuantizado en 4 bits con el adaptador; el autor confirma ejecucion en una laptop con GPU de 4 GB mediante Ollama.
- GPU recomendadas: NVIDIA T4 (usada en la evaluacion, latencia de 2,9 s) y RTX 3050 Ti (usada con GGUF Q4_K_M, latencia de 11,6 s). Cabe en GPU de consumo con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: si, en RTX 3050 Ti y equivalentes con 4 GB o mas.
- Opciones de despliegue: Ollama (mencionado por el autor), Transformers + PEFT (ejemplo de codigo en la model card), exportacion a GGUF para llama.cpp. No se documenta vLLM ni TGI.
- Latencia y throughput: 2,9 s de latencia media por respuesta en T4 con 4 bits; 11,6 s en RTX 3050 Ti con GGUF Q4_K_M. No se proporciona throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy clasificacion | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ReporteCiudadano Qwen2.5-3B LoRA (este) | 3,09B base + adaptador | No disponible | 93,3 % (T4, 4-bit) | qwen-research | Hugging Face, 30 descargas |
| Qwen2.5-3B-Instruct sin ajustar | 3,09B | No disponible | 10,0 % | qwen-research | Hugging Face (oficial) |
| DeepSeek v4 flash (API) | No disponible | No disponible | 96,7 % | No disponible | API en la nube |
| Adaptador como GGUF Q4_K_M | 3,09B base | No disponible | 83,3 % (RTX 3050 Ti) | qwen-research | Exportacion GGUF |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos de otros adaptadores especializados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no incluye los pesos del modelo base: requiere descargar Qwen2.5-3B-Instruct por separado.
- El conjunto de prueba de la v3 tiene solo 74 ejemplos (30 de clasificacion), por lo que las metricas son indicativas y no concluyentes.
- DeepSeek genero o audito parte de las etiquetas de evaluacion, lo que introduce sesgo de circularidad en la comparacion con la referencia en la nube.
- La cuantizacion GGUF Q4_K_M reduce la accuracy unos 10 puntos en casos limite; se recomienda Q5_K_M.
- El ajuste esta orientado al espanol de Peru y al dominio de gestion municipal de Huanuco, Amarilis y Pillco Marca; el rendimiento fuera de ese dominio o en otros paises no esta evaluado.
- Riesgo de alucinacion en las respuestas RAG mitigado con abstruccion, pero no eliminado; la calidad depende de los fragmentos recuperados por BAAI/bge-m3.
- Licencia qwen-research: no es una licencia de uso comercial general; es necesario revisar los terminos de Qwen para uso en produccion.
- No se documentan sesgos especificos del adaptador; el modelo base Qwen2.5 puede heredar sesgos de sus datos de entrenamiento.
- No se documenta soporte de tool calling, agentes multi-paso ni vision, por lo que no es adecuado para pipelines que requieran esas capacidades.
- El repositorio tiene 30 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Savage-22/reporte-ciudadano-qwen2.5-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base cuantizado usado en entrenamiento: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Licencia Qwen: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Modelo de embeddings del RAG: https://huggingface.co/BAAI/bge-m3
