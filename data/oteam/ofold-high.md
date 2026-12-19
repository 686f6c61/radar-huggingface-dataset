# oteam/ofold-high

## Resumen

OFold-High es un modelo de prediccion de estructura biomolecular a nivel atomico desarrollado por Valhalla Technology (publicado bajo el identificador `oteam/ofold-high` en Hugging Face). Resuelve el problema de predecir la estructura tridimensional de proteinas, acidos nucleicos (RNA y DNA), moleculas pequenas y sus complejos, un ambito historicamente dominado por AlphaFold y herramientas similares. Su relevancia radica en que cubre simultaneamente proteinas y acidos nucleicos con un unico modelo, algo poco comun en la categoria.

Arquitectura Pairformer con tronco "recycled" condicionado por MSA, embeddings de atomos y tokens, embeddings de plantillas, difusion de coordenadas y cabezas de confianza. Es un modelo MoE: comparte arquitectura y numero de parametros con OFold-Medium, con 64 expertos enrutados y 7 activos por capa. El checkpoint cuenta con 2.457.937.280 parametros totales (aproximadamente 2,46 mil millones) y el repositorio ocupa 9,8 GB.

La ficha se redacta a partir de la informacion disponible en la model card y los metadatos del Hub; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con tronco condicionado por MSA, difusion de coordenadas y cabezas de confianza; MoE con expertos compartidos y enrutados |
| Parametros totales | 2.457.937.280 (aproximadamente 2,46 mil millones) |
| Parametros activos | 7 expertos activos de 64 enrutados por capa (mas un experto compartido por capa enrutada); numero exacto de parametros activos no disponible |
| Longitud de contexto | No disponible (entrenado con recortes de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de estructura biomolecular, no de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Tamano del repositorio | 9,8 GB |
| Pipeline | other (prediccion de estructura) |

## Arquitectura y entrenamiento

OFold combina embeddings de atomos y tokens con un tronco Pairformer condicionado por MSA y reciclado, embeddings de plantillas, difusion de coordenadas y cabezas de confianza. La configuracion publicada para OFold-Medium y OFold-High incluye 32 bloques Pairformer, tamano "single" de 384, tamano "pair" de 512, 64 expertos enrutados con 7 activos, 10 pasadas de tronco ("trunk passes") y 200 pasos de muestreo. Cada variante usa un experto compartido por capa enrutada. El enrutamiento de expertos es consciente de la modalidad ("modality-aware expert routing").

El entrenamiento emplea objetivos de denoising de coordenadas, geometricos y de distograma para prediccion de estructura a nivel atomico. Los datos provienen de estructuras biomoleculares del PDB y de estructuras de destilacion de MGnify, BindingDB y AlphaFold DB. Se usan recortes de 512 tokens y 64 muestras de difusion por estructura. La optimizacion combina Muon y AdamW, con una tasa de aprendizaje que sube hasta 0,001 a lo largo de 1.000 pasos y despues se mantiene constante. Tambien se aplican medias moviles exponenciales de los parametros y ponderacion de dominios ERMA con `gamma1=0.01` y `gamma2=0.05`.

## Capacidades

- Prediccion de estructura tridimensional a nivel atomico de proteinas, RNA, DNA, moleculas pequenas y complejos entre ellos.
- Generacion de estructuras por difusion de coordenadas (200 pasos de muestreo), devolviendo las estructuras en orden de muestreo.
- Salida de valores de confianza asociados a la prediccion (cabezas de confianza).
- Condicionamiento por MSA y por plantillas estructurales.
- Enrutamiento de expertos consciente de la modalidad (proteinas frente a acidos nucleicos y ligandos).
- Compatible con el pipeline `fold` de la libreria `ofoldx` mediante `ofoldx.pipeline("fold", model=...)`.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Prediccion de estructuras de proteinas individuales: a partir de un fichero CIF de entrada, el pipeline `fold` devuelve estructuras a nivel atomico con sus valores de confianza, util para anotar secuencias sin estructura experimental.
- Modelado de complejos proteina-ligando: al cubrir moleculas pequenas y complejos, el modelo permite estimar la pose de un ligando en la cavidad de una proteina, relevante en cribado virtual y diseno de farmacos.
- Prediccion de estructuras de RNA y DNA: cubre acidos nucleicos, lo que permite modelar ribosomas, riboswitches o duplex de DNA dentro del mismo flujo que las proteinas.
- Modelado de complejos proteina-acido nucleico: util para estudiar interacciones entre factores de transcripcion y DNA o complejos ribonucleoproteicos.
- Anotacion estructural a escala de genoma: combinando estructuras del PDB con estructuras de destilacion de MGnify y AlphaFold DB, el modelo puede aplicarse a catalogos de proteinas sin estructura conocida.
- Integracion en pipelines de biologia estructural computacional: la API de Python (`read_structure`, `pipeline`, `result`) permite encadenar la prediccion con analisis posteriores como calculo de metricas de confianza o comparacion con estructuras experimentales.
- Generacion de candidatos estructurales para diseno de proteinas: los 200 pasos de muestreo y las 64 muestras de difusion por estructura permiten obtener conjuntos de conformaciones para analisis de ensemble.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint ocupa 9,8 GB en safetensors (2,46 mil millones de parametros), por lo que en precision completa (fp32) se requeririan aproximadamente 9,8 GB solo para pesos, mas memoria para activaciones, MSA y los 200 pasos de muestreo de difusion.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, una GPU con 24 GB o mas (por ejemplo, RTX 4090, A100 40/80 GB, H100) seria el rango tipico para este tipo de modelo, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: no confirmado; el tamano de pesos (9,8 GB) sugiere que podria caber en GPUs de 24 GB, pero no se dispone de datos de VRAM pico ni de cuantizacion publicada.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`) con el pipeline `fold`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / recorte | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OFold-High | 2,46 mil millones (MoE, 64 expertos, 7 activos) | Recortes de 512 tokens en entrenamiento | Proteinas, RNA, DNA, moleculas pequenas y complejos | AGPL-3.0 | Hugging Face (`oteam/ofold-high`) |
| OFold-Medium | Misma arquitectura y numero de parametros | Recortes de 512 tokens en entrenamiento | Proteinas, RNA, DNA, moleculas pequenas y complejos | AGPL-3.0 | Hugging Face (`oteam/ofold-medium`) |
| AlphaFold 2 / AlphaFold 3 | No disponible en la informacion proporcionada | No disponible | Proteinas (AF2); proteinas, acidos nucleicos y ligandos (AF3) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de OFold-High frente a AlphaFold u otras alternativas. La comparativa se limita a parametros, cobertura y licencia segun la informacion publicada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; es necesario revisar su compatibilidad antes de un uso comercial o de integrarla en productos propietarios.
- Riesgo de alucinacion estructural: como todo modelo de prediccion por difusion, puede generar conformaciones plausibles pero incorrectas; se recomienda validar con las cabezas de confianza y, cuando sea posible, con datos experimentales.
- Sesgos de datos: el entrenamiento se basa en el PDB y en estructuras de destilacion de MGnify, BindingDB y AlphaFold DB, por lo que la cobertura y la calidad dependen de la representacion de esas fuentes (sesgo hacia proteinas bien estudiadas y hacia estructuras de AlphaFold DB).
- Contexto limitado en entrenamiento: los recortes de 512 tokens pueden limitar el modelado de complejos o cadenas muy largas; no se especifica la estrategia de inferencia para entradas mayores.
- Dependencia de la libreria `ofoldx`: el modelo no es utilizable sin esa libreria, y no se documentan formatos alternativos de despliegue.
- Modelo muy reciente y poco adoptado: 2 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados; la madurez en produccion es baja.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes; no debe evaluarse con benchmarks de NLP.
- No se documentan tipos de cuantizacion ni requisitos de VRAM, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/ofold-high
- Variante OFold-Medium: https://huggingface.co/oteam/ofold-medium
- Codigo (GitHub): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/ofold
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Incidencias (GitHub): https://github.com/OTeam-AI4S/OFoldX/issues
- Libreria ofoldx: https://ofoldx.valtech.ai/
