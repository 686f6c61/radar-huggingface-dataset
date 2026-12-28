# oteam/protenix

## Resumen

Protenix es un modelo preentrenado para la prediccion de estructura tridimensional atomo-completa de biomoleculas: proteinas, acidos nucleicos (RNA y DNA), moleculas pequenas y sus complejos. La arquitectura original fue desarrollada por el equipo ByteDance AML AI4Science y publicada como una reproduccion independiente y completa de AlphaFold3. Esta ficha corresponde a la implementacion no oficial distribuida por el proyecto OFoldX (oteam) bajo el identificador `oteam/protenix`, que coincide con la variante Base v1.0 de 368,6 millones de parametros.

El modelo combina embeddings de atomos y tokens con un tronco Pairformer alimentado por MSA, difusion de coordenadas EDM y cabezas Distogram y de confianza. Incorpora 48 bloques Pairformer, 4 etapas de MSA, dimensiones Single 384 y Pair 128, y 10 pasadas de tronco. Su relevancia radica en ofrecer una alternativa abierta (licencia AGPL-3.0) a AlphaFold3 para prediccion de estructura de complejos biomoleculares, con variantes ligeras (Mini, Tiny) para entornos con recursos limitados.

Cabe destacar que el equipo original no redacto esta model card; la mantiene el equipo OFoldX. La variante Protenix-v2, de mayor tamano (464,6 M parametros y Pair 256), no se distribuye con pesos abiertos y requiere obtencion de los mismos al titular de derechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con tronco MSA reciclado, difusion de coordenadas EDM y cabezas Distogram y de confianza (prediccion de estructura biomolecular) |
| Parametros totales | 368.599.859 (368,6 M) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible (no aplica en el sentido de ventana de tokens; el limite operativo depende del numero de atomos y residuos de la entrada) |
| Tipos de cuantizacion | No disponible; pesos en safetensors, sin variantes GGUF ni cuantizaciones publicadas |
| Idiomas soportados | No aplicable (modelo de estructura molecular, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repositorio de 1,5 GB) |

## Arquitectura y entrenamiento

Protenix es un predictor de estructura todo-atomo basado en un tronco Pairformer condicionado por alineamientos multiples (MSA), complementado con embeddings de atomos y tokens. La representacion se refina mediante reciclado (10 pasadas de tronco) y se decodifica con un modulo de difusion de coordenadas basado en EDM, junto con cabezas auxiliares de distogramas y de confianza. Las variantes v1.0 y Protenix-v2 admiten plantillas estructurales alineadas. Existen ademas variantes condicionadas por estructura y por restricciones que incorporan evidencia estructural adicional.

La arquitectura de la variante Base v1.0 emplea 48 bloques Pairformer, 4 etapas de MSA, dimensiones Single de 384 y Pair de 128, con 10 pasadas de tronco. Las variantes ligeras reducen estos componentes: Mini v0.5 usa 16 bloques, 1 etapa de MSA y 4 pasadas (134,1 M parametros); Tiny v0.5 usa 8 bloques, 1 etapa y 4 pasadas (109,6 M). Las variantes Mini ESM e ISM alcanzan 2968,0 M parametros por incluir un codificador ESM2 congelado.

No se dispone en la informacion proporcionada de detalles concretos sobre el numero de tokens de entrenamiento, la composicion del conjunto de datos, ni si se aplicaron tecnicas de RLHF o DPO. El modelo se describe como una reproduccion completa de AlphaFold3; los datos de entrenamiento no se detallan en la model card. Las estimaciones de computo publicadas (2,615 GFLOPs y 1,304 GMACs para la variante Base v0.5) corresponden a una unica pasada hacia delante sobre una entrada sintetica pequena.

## Capacidades

- Prediccion de estructura tridimensional todo-atomo de proteinas.
- Prediccion de estructura de acidos nucleicos (RNA y DNA).
- Prediccion de moleculas pequenas y ligandos.
- Prediccion de complejos multimoleculares (proteinas junto con acidos nucleicos, ligandos o ambos).
- Generacion de cabezas de confianza y distogramas junto con las coordenadas predichas.
- Variantes con condicionamiento por plantillas estructurales alineadas (v1.0 y v2).
- Variantes con condicionamiento por restricciones y por estructura (familia v0.5).
- Variantes compactas (Mini, Tiny) para entornos con recursos computacionales reducidos.
- Variantes con codificador ESM2 o ISM congelado (Mini ESM e ISM).
- No soporta tool calling, agentes, capacidades multilingues ni generacion de texto, al ser un modelo especializado de prediccion estructural.

## Casos de uso

- Diseno racional de farmacos: prediccion de complejos proteina-ligando para priorizar moleculas con buen encaje estructural y descartar candidatos antes de sintesis. El soporte de moleculas pequenas y complejos lo hace adecuado para docking estructural y evaluacion de uniones.
- Biologia estructural experimental: uso como hipotesis inicial para interpretacion de datos de cristalografia crioelectronica o RMN, acelerando el refinamiento de modelos atomicos para proteinas y acidos nucleicos.
- Ingenieria de proteinas: modelado de variantes mutacionales y prediccion de su efecto estructural; las cabezas de confianza (pLDDT y metricas asociadas) permiten filtrar predicciones poco fiables antes de validacion experimental.
- Prediccion de interacciones proteina-ADN y proteina-RNA: el modelo cubre explicitamente acidos nucleicos, por lo que sirve para estudio de factores de transcripcion, ribonucleoproteinas y complejos de union a acidos nucleicos.
- Despliegue en entornos de investigacion con recursos limitados: las variantes Mini (134 M) y Tiny (109 M) permiten ejecutar predicciones en GPU de consumo, a cambio de menor precision, para cribados a gran escala o docencia.
- Integracion en pipelines bioinformaticos: la libreria `ofoldx` permite invocar el modelo desde scripts en Python; encaja en flujos automatizados de analisis estructural en lotes.
- Docencia y formacion: los pesos abiertos permiten experimentar con la arquitectura de tipo AlphaFold3 en asignaturas de aprendizaje profundo aplicado a biologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card proporciona unicamente estimaciones de computo para una pasada hacia delante sobre una entrada sintetica pequena: 2,615 GFLOPs y 1,304 GMACs para la variante Base v0.5. No aparecen metricas de precision estructural (RMSD, TM-score, lDDT-CA) ni comparativas cuantitativas con AlphaFold3 u otros predictores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 368,6 M parametros en precisión completa (fp32) el peso ronda los 1,5 GB, a los que hay que anadir las activaciones del tronco Pairformer y de la difusion; no hay cifras publicadas de pico de memoria.
- GPU recomendadas: no consta recomendacion oficial. Por tamano de pesos, la variante Base puede cargarse en GPUs de consumo modernas con 8-16 GB de VRAM en fp16, aunque el pico real depende de la longitud de la secuencia de entrada.
- Cabe en GPU de consumo: las variantes Mini (134 M) y Tiny (109 M) estan disenadas para el modelo de recursos reducidos y son las mas adecuadas para GPUs de consumo. Para la variante Base no hay confirmacion oficial.
- Opciones de despliegue: la libreria `ofoldx` (propia del proyecto OTeam-AI4S). No consta soporte de vLLM, llama.cpp, Ollama ni TGI, frameworks orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. Las cifras publicadas (GFLOPs, GMACs, parametros) son estimaciones por pasada sobre entrada sintetica y no equivalen a latencias reales.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Licencia | Disponibilidad de pesos | Contexto/escala de entrada |
|---|---|---|---|---|---|
| Protenix (esta ficha, Base v1.0) | 368,6 M | Pairformer, tipo AlphaFold3 | AGPL-3.0 | Abiertos en este repositorio | Depende de atomos y residuos; no aplica ventana de tokens |
| Protenix-v2 | 464,6 M (Pair 256) | Pairformer | No especificada (pesos propietarios) | No: requiere obtencion al titular de derechos | No disponible |
| Protenix Mini v0.5 | 134,1 M | Pairformer (16 bloques) | AGPL-3.0 (mismo proyecto) | Abiertos en repositorio hermano | No disponible |
| AlphaFold3 (referencia de la reproduccion) | No disponible | Pairformer + difusion | No open source (pesos no publicados) | No disponible | No disponible |

Otros predictores de estructura comparables (AlphaFold2, ESMFold, Boltz, Chai) no aparecen en la informacion suministrada; no se dispone de datos de comparacion con ellos.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que no la redacto el equipo ByteDance. La correspondencia con los resultados oficiales puede no ser exacta.
- Licencia AGPL-3.0: uso comercial permitido, pero con obligaciones de copyleft. Es imprescindible revisar el cumplimiento si el modelo o sus derivados se sirven en red o se integran en productos distribuidos.
- Protenix-v2: sus pesos son propietarios y no se distribuyen en este repositorio; no pueden reproducirse, distribuirse ni transferirse sin consentimiento escrito del titular. No es usable bajo los terminos de AGPL-3.0.
- Alucinacion y falsos positivos estructurales: como todo predictor de estructura, puede generar conformaciones plausibles pero incorrectas. La cabecera de confianza y los distogramas deben usarse para filtrar antes de tomar decisiones experimentales; no hay metricas publicadas que acoten su fiabilidad.
- Sesgos de datos: no consta informacion sobre la composicion del dataset de entrenamiento ni sobre la cobertura de familias de proteinas, lo que impide evaluar sesgos por tipo de molecula o de organismo.
- Contexto y escala: no aplicable como ventana de tokens; el limite de entrada esta determinado por el numero de atomos/residuos y por la memoria disponible, cuyos datos no se especifican.
- Idiomas: no aplicable (modelo no linguistico).
- Entorno de ejecucion: depende de la libreria `ofoldx`, sin despliegues estandarizados en frameworks de inferencia ampliamente adoptados (vLLM, llama.cpp, Ollama, TGI), lo que eleva la friccion para integrarlo en produccion.
- Tamano del repositorio: 1,5 GB, relevante para el almacenamiento y la descarga en entornos restringidos.
- Popularidad y madurez: 22 descargas y 0 likes en el momento de la consulta; comunidad muy incipiente, con apoyo y documentacion limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/protenix
- Codigo de la implementacion OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Repositorio oficial de Protenix (ByteDance): https://github.com/bytedance/Protenix
- Articulo Protenix (biorxiv): https://doi.org/10.1101/2025.01.08.631967
- Articulo Protenix-Mini (arXiv 2507.11839): https://arxiv.org/abs/2507.11839
- Articulo Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Articulo Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
- Variante entrenada con corte de datos posterior: https://huggingface.co/oteam/protenix-20250630
- Variante base v0.5: https://huggingface.co/oteam/protenix-v0.5
- Variante base v0.5 (alias): https://huggingface.co/oteam/protenix-base
- Variante con condicionamiento por restricciones: https://huggingface.co/oteam/protenix-constraint
- Variante Mini v0.5: https://huggingface.co/oteam/protenix-mini
- Variante Tiny v0.5: https://huggingface.co/oteam/protenix-tiny
- Variante Mini con ESM2 congelado: https://huggingface.co/oteam/protenix-mini-esm
- Variante Mini con ISM congelado: https://huggingface.co/oteam/protenix-mini-ism
- Variante Mini con condicionamiento estructural: https://huggingface.co/oteam/protenix-mini-tmpl
