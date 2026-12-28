# oteam/openfold3

## Resumen
OpenFold3 es un modelo de prediccion de estructura biomolecular atomo-todo (all-atom) para proteinas, acidos nucleicos, moleculas pequenas y sus complejos. El modelo original lo desarrolla The OpenFold3 Team (repositorio oficial `aqlaboratory/openfold-3`), mientras que la ficha analizada corresponde a una implementacion no oficial distribuida por el equipo OFoldX bajo el identificador `oteam/openfold3`.

La variante publicada aquı corresponde a los parametros OpenBind-0 (`of3-ob-2025-06-30-174k.pt`), entrenados durante 174.000 pasos con fecha de corte de datos en junio de 2025, y cuenta con 368,3 millones de parametros (16,9 millones de parametros activos no disponibles, no es un modelo MoE). Su relevancia radica en que ofrece una implementacion abierta de un predictor de estructura comparable en planteamiento a AlphaFold 3, con capacidad de predecir coordenadas atomicas y multiples metricas de confianza (pLDDT, PAE, PDE, pTM, ipTM), bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con tronco reciclado condicionado por MSA, bloques de plantilla, difusion de coordenadas y cabezas de distograma y confianza |
| Parametros totales | 368,3 M (368.433.022 segun metadatos del Hub; tabla del autor: 368,297 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrenado con secuencias de 384, 640 y 768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de dominio biologico, no de lenguaje natural) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (tamano del repo: 1,5 GB) |

## Arquitectura y entrenamiento
El modelo combina embeddings de atomos y tokens con un tronco Pairformer reciclado condicionado por MSA, embeddings de plantillas estructurales, un modulo de difusion para coordenadas y cabezas de distograma y confianza. La configuracion de la variante OpenBind-0 emplea 48 bloques Pairformer, 2 bloques de plantilla, 24 bloques de denoiser, 4 etapas de MSA, tamano single de 384 y tamano pair de 128, con 4 pasadas de tronco (trunk passes) y 200 pasos de muestreo. El coste aproximado es de 1.360 GFLOPs y 0,678 GMACs en una pasada directa para la entrada sintetica pequena de ejemplo.

En cuanto al entrenamiento, se usan estructuras biomoleculares del PDB junto con datasets de autodestilacion de monomeros y ARN (MGnify 2025_03 y Rfam v15.1). La receta de preview2 sigue el esquema del suplemento de AlphaFold 3 (131.500 pasos iniciales con 384 tokens, 8.000 pasos con 640 tokens y 15.500 pasos con 768 tokens) sobre 256 GPU NVIDIA H100 con precision mixta bf16. OpenBind-0 se entreno durante 174.000 pasos con corte de datos del 30 de junio de 2025 e incorpora una normalizacion de capa pair actualizada en el transformer de difusion. Los objetivos de entrenamiento incluyen difusion, distograma y confianza.

## Capacidades
- Prediccion de estructura atomo-todo de proteinas, ARN, ADN y moleculas pequenas, incluidas cadenas no canonicas y complejos multimoleculares.
- Generacion de coordenadas atomicas mediante difusion, con multiples muestras ordenadas por confianza.
- Prediccion de distancias por pares (distograma), pLDDT, PAE, PDE, pTM e ipTM.
- Soporte de plantillas estructurales para cadenas proteicas y de pools de MSA mediante los argumentos `msa=` y `templates=`.
- No se ha documentado soporte de tool calling, capacidades de agente ni razonamiento multi-paso, al tratarse de un modelo de dominio especifico.
- No se han documentado capacidades multilingues de procesamiento de texto natural; el modelo opera sobre representaciones biomoleculares.

## Casos de uso
- Prediccion de estructura proteica individual: se introduce un archivo de entrada (`input.cif`) con la secuencia o estructura y se ejecuta el pipeline `fold` para obtener coordenadas atomicas y valores de pLDDT que permiten filtrar residuos de baja confianza antes de modelar o analizar.
- Modelado de complejos proteina-ligando: el modelo predice interacciones de moleculas pequenas con cadenas proteicas, lo que resulta util en cribado virtual y priorizacion de candidatos antes de validacion experimental.
- Prediccion de complejos proteina-ARN y proteina-ADN: los acidos nucleicos y las cadenas no canonicas estan soportados, lo que permite estudiar interacciones de regulacion transcripcional o de ribonucleoproteinas.
- Prediccion asistida por plantillas: cuando existen estructuras homologas conocidas, se pueden suministrar como plantillas para refinar la prediccion en regiones con homologia fuerte.
- Analisis de incertidumbre estructural: el modelo devuelve PAE y PDE, utiles para identificar dominios rigidos, regiones flexibles y posibles errores de plegado antes de disenar experimentos.
- Integracion en pipelines de biologia estructural: al distribuirse en safetensors y ejecutarse con la libreria `ofoldx`, se puede incorporar a flujos automaticos de anotacion estructural con seeds reproducibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El modelo tiene 368,4 M de parametros y un repo de 1,5 GB; en bf16 los pesos ocupan aproximadamente 0,74 GB, pero el coste real dependera del tamano de la entrada (MSA, plantillas y numero de pasos de difusion, fijado en 200).
- GPU recomendadas para entrenamiento: 256 NVIDIA H100 con precision mixta bf16 segun la receta de entrenamiento documentada.
- Inferencia en GPU de consumo: no se detalla; por el tamano de parametros es plausible en GPUs consumer con suficientes gigas de VRAM, pero el pico de memoria con secuencias largas y 200 pasos de difusion no esta documentado.
- Opciones de despliegue: libreria `ofoldx` (`pip install ofoldx`), con pipeline `ofoldx.pipeline("fold", model="oteam/openfold3")`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/openfold3 (OpenBind-0) | 368,3 M | Secuencias hasta 768 tokens en entrenamiento; MSA y plantillas | AGPL-3.0 | Hugging Face (`oteam/openfold3`) |
| oteam/openfold3-p2-155k | No disponible | No disponible | AGPL-3.0 | Hugging Face (`oteam/openfold3-p2-155k`) |
| oteam/openfold3-p2-145k | No disponible | No disponible | AGPL-3.0 | Hugging Face (`oteam/openfold3-p2-145k`) |
| oteam/openfold3-p1 | No disponible | No disponible | AGPL-3.0 | Hugging Face (`oteam/openfold3-p1`) |

## Limitaciones y advertencias
- Es una implementacion no oficial de OpenFold3: el equipo original que publico el modelo no ha redactado esta ficha; la ficha la ha elaborado el equipo OFoldX.
- Licencia AGPL-3.0: implica obligaciones de copyleft para uso y redistribucion; conviene revisar las condiciones antes de integrar el modelo en productos propietarios.
- Riesgo de alucinacion estructural: como todo predictor de estructura, puede generar conformaciones plausibles pero incorrectas, especialmente en regiones de baja confianza (pLDDT bajo) o en cadenas sin homologia.
- Dependencia de la libreria `ofoldx`: el modelo no funciona sin esta libreria y su version del pipeline `fold`.
- Fecha de corte de datos en junio de 2025 para OpenBind-0: estructuras publicadas con posterioridad no habran estado en el entrenamiento.
- No se han documentado sesgos especificos, capacidades multilingues ni soporte de cuantizacion.
- Metricas de FLOPs y MACs proceden de una entrada sintetica pequena, por lo que pueden no reflejar el coste de entradas reales de mayor tamano.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/oteam/openfold3
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/openfold3
- Repositorio oficial de OpenFold3: https://github.com/aqlaboratory/openfold-3
- Informe tecnico de OpenFold3-preview2: https://portal.openfold.omsf.io/reports/of3p2_technical_report.pdf
- Anuncio de OpenBind-0: https://openbind.uk/news/blog-openbind-0-advancing-open-molecular-structure-prediction/
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Incidencias de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Zenodo (DOI de OpenFold3-preview): 10.5281/zenodo.17485509
- PDB (fuente de datos de entrenamiento): https://www.rcsb.org/
- Variantes del autor: https://huggingface.co/oteam/openfold3-p2-155k, https://huggingface.co/oteam/openfold3-p2-145k, https://huggingface.co/oteam/openfold3-p1
