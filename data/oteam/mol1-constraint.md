# oteam/mol1-constraint

## Resumen

Mol-1-constraint es una variante condicionada por restricciones del modelo Mol-1, un predictor de estructura biomolecular todos-atomos desarrollado por Molence Bio y reimplementado de forma no oficial por el equipo OFoldX. El modelo predice coordenadas tridimensionales de proteinas, acidos nucleicos (RNA y DNA), moleculas pequenas y sus complejos, incorporando ademas mascaras de sitio, exclusion y contacto que guian el plegamiento hacia conformaciones compatibles con evidencia experimental previa.

La arquitectura combina un tronco heterogeneo de 48 bloques (8 bloques PairMixer a 448 canales de pares seguidos de 40 bloques Pairformer a 320 canales, con proyecciones aprendidas), difusion de coordenadas EDM, cabezas de distograma y de confianza, y un transformer de difusion todos-atomos. El checkpoint tiene 577,4 millones de parametros y fue afinado a partir del modelo base Mol-1 con estructuras de interfaces proteina-proteina (50%), proteina-ligando (40%), proteina-DNA (5%) y proteina-RNA (5%).

Es relevante porque ofrece una implementacion abierta (licencia AGPL-3.0) de un modelo de prediccion estructural de proposito general comparable en planteamiento a AlphaFold 3, con soporte explicito de restricciones SITE, EXCLUSION y CONTACT, plantillas estructurales alineadas y alineamientos MSA, dentro de la libreria `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tronco heterogeneo PairMixer + Pairformer (48 bloques: 8 a 448 canales de pares, 40 a 320) con difusion de coordenadas EDM, cabezas de distograma y confianza, y transformer de difusion todos-atomos |
| Parametros totales | 577,574,465 (577,4 M en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre representaciones de tokens y pares con numero de tokens N; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors del Hub; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible (modelo no linguistico; tarea de prediccion estructural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`, pipeline `other`) |

Detalles adicionales de arquitectura recogidos en la model card: 4 etapas MSA, 2 bloques de plantilla, 4 bloques de confianza, tamano single 384, tamanos de par 448 y 320, 20 pasos de reciclado del tronco (trunk passes) y 200 pasos de muestreo. FLOPs y MACs de una pasada directa estimados en el ejemplo de API: 11,427 G FLOPs y 5,701 G MACs.

## Arquitectura y entrenamiento

Mol-1 combina embeddings de atomos y de tokens con un tronco PairMixer y Pairformer condicionado por MSA y con reciclado. Los ocho primeros bloques actualizan la representacion de pares a anchura 448 y los 40 restantes operan a anchura 320, con proyecciones aprendidas entre ambas anchuras. La generacion de coordenadas se realiza mediante difusion de coordenadas EDM (200 pasos de muestreo), acompanada de cabezas de distograma y de confianza. Ambos checkpoints admiten plantillas estructurales alineadas. La variante constraint incrusta ademas mascaras de sitio, exclusion y contacto en la representacion inicial de pares. La funcion de perdida nativa es 4,0 × (MSE + smooth LDDT) + 0,03 × distograma, junto con el entrenamiento de las cabezas de confianza.

El entrenamiento de Mol-1 se realizo sobre estructuras determinadas experimentalmente del PDB publicadas antes del 30 de septiembre de 2021, junto con datos sinteticos curados que cubren modalidades de descubrimiento de farmacos (anticuerpos, moleculas pequenas, peptidos y molecular glues). El reparto del reciclado se programa de forma conjunta con el tamano del crop: los ciclos se muestrean de una Beta discretizada con tope K = 4 (Beta(1,1) al inicio, luego Beta(2,2) y finalmente Beta(2,1) para desplazar hacia trayectorias mas profundas a medida que crecen los crops). El afinado de Mol-1-constraint entrena los condicionadores de restricciones y los ultimos 8 bloques Pairformer (48,7 M de 577,4 M parametros) con restricciones SITE, EXCLUSION y CONTACT muestreadas en linea, con la cabeza de confianza congelada y stop-gradient, anadiendo 0,6 × L_site + 0,1 × L_excl + 0,1 × L_contact a la perdida nativa, con Adam (β1=0,9, β2=0,95, weight decay 1e-8, gradient clipping 10).

## Capacidades

- Prediccion de estructura todos-atomos de proteinas, RNA, DNA, moleculas pequenas y complejos entre ellos.
- Integracion de evidencia estructural: acepta alineamientos MSA (`msa=`), plantillas estructurales alineadas (`templates=`) y, en esta variante, tres mascaras binarias de forma (N, N, 3) en orden de tokens para restricciones (`constraint_features=`).
- Canales de restriccion: SITE y EXCLUSION dirigidos de pareja a residuo, y CONTACT simetrico.
- Generacion de multiples conformaciones en orden de muestreo con sus valores de confianza asociados.
- Predictor de distograma y estimacion de confianza por estructura/contacto.
- Generacion de codigo, lenguaje, razonamiento, tool calling, agentes o multilingue: no aplica; no es un modelo linguistico.
- Requisito explicito de uso: los atomos deben tener elementos y cargas formales conocidos.

## Casos de uso

- Modelado de interfaces proteina-proteina con restricciones: dado un complejo con contactos conocidos por mutagensis o crosslinking, se pueden imponer restricciones CONTACT simetricas para que la difusion converja a orientaciones compatibles con los datos experimentales.
- Diseno de anticuerpos y peptidos: el entrenamiento con datos sinteticos de anticuerpos y peptidos permite predecir complejos peptido-proteina o CDR-epitopo imponiendo sitios (SITE) de union conocidos.
- Prediccion de docking proteina-ligando: el modelo acepta moleculas pequenas como tokens y permite restringir residuos de la cavidad con restricciones de sitio, util en cribados computacionales de farmacos.
- Modelado de complejos proteina-DNA y proteina-RNA: la variante se afino con un 5% de interfaces de cada tipo, por lo que puede emplearse para predecir dominios de union a acidos nucleicos con exclusiones de residuos no implicados.
- Validacion estructural con plantillas experimentales: al admitir plantillas alineadas, se puede usar en pipelines de construccion de modelos para cristalografia o crio-EM donde exista una estructura homologa parcial.
- Filtrado de conformaciones con confianza: el muestreo devuelve estructuras con sus valores de confianza, lo que permite seleccionar la mejor conformacion en un pipeline automatizado antes de refinamiento energetico.
- Exclusion de interacciones aberrantes: las restricciones de exclusion permiten marcar pares de residuos que no deben estar en contacto, reduciendo falsos positivos en modelos de complejos con informacion negativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente proporciona cifras de complejidad computacional del modelo (FLOPs/MACs de una pasada directa sobre la entrada sintetica pequena del ejemplo de API) y el conteo de parametros por componente, pero no resultados tabulados de MMLU, HumanEval, GSM8K ni metricas especificas de biomoleculas como CAMEO o CASP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por tamano (577,4 M parametros y 2,3 GB de repo), una inferencia en fp16/bf16 requiere aproximadamente 1,2-2,5 GB solo de pesos, mas memoria para activaciones del tronco (48 bloques, MSA, pares y difusion de 200 pasos) y para las estructuras de entrada; los picos de memoria durante el muestreo no estan documentados.
- GPU recomendadas: no disponible. No se indican GPU concretas ni requisitos minimos.
- Cabe en GPU de consumo: no disponible de forma explicita. Por tamano de parametros seria potencialmente viable en tarjetas con 8-16 GB si la implementacion y la longitud de la cadena lo permiten, aunque esto no esta confirmado por el autor.
- Opciones de despliegue: se documenta exclusivamente la libreria `ofoldx` mediante pipeline `other` (`ofoldx.pipeline("fold", model="oteam/mol1")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. Solo se aportan FLOPs (11,427 G) y MACs (5,701 G) de una pasada directa en una entrada sintetica pequena, y un numero de pasos de muestreo de 200 sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/mol1-constraint | 577,4 M | Todos-atomos; MSA y plantillas; restricciones SITE/EXCLUSION/CONTACT | Prediccion de estructura biomolecular | AGPL-3.0 | Hugging Face (oteam) |
| oteam/mol1 | 577,4 M (misma arquitectura) | Todos-atomos; MSA y plantillas; sin mascaras de restriccion | Prediccion de estructura biomolecular | AGPL-3.0 | Hugging Face (oteam) |
| Mol-1 oficial (Molence Bio) | No disponible (referencia informe; reimplementacion de 577,4 M) | Todos-atomos con plantillas y, en la rama constraint, con mascaras | Prediccion de estructura biomolecular | No disponible en la informacion | GitHub (molence/Mol-1), rama `constraint` |
| AlphaFold 3 | No disponible en la informacion | Proteinas, acidos nucleicos, moleculas pequenas | Prediccion de estructura biomolecular | No disponible en la informacion | No incluido en la informacion |

La informacion proporcionada no permite comparar metricas de rendimiento frente a AlphaFold 3 u otros predictores, ya que no se publican resultados de benchmarks. La comparativa se limita a parametros descritos, familia arquitectonica y disponibilidad.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte de que se trata de una reimplementacion UNOFFICIAL de Mol-1 escrita por el equipo OFoldX, no por Molence Bio, con lo que puede diferir del modelo original en detalles y resultados.
- Licencia AGPL-3.0: impone obligaciones copyleft. Si se integra en un servicio en red o se distribuye, puede requerir la publicacion del codigo fuente derivado; conviene revisarlo con el departamento legal antes de uso comercial.
- Datos de entrenamiento acotados al PDB anterior al 30 de septiembre de 2021: no cubre estructuras posteriores, lo que puede limitar la generalizacion a dianas o familias descubiertas despues.
- Requisitos de entrada estrictos: todos los atomos deben tener elemento y carga formal conocidos; entradas incompletas pueden fallar o producir resultados invalidos.
- Riesgo de alucinacion estructural: como todo predictor de este tipo, puede generar conformaciones plausibles pero incorrectas, especialmente en regiones flexibles o sin evidencia; los valores de confianza deben usarse como filtro y no como prueba.
- Restricciones solo binarias: las mascaras SITE, EXCLUSION y CONTACT son binarias (N, N, 3) en orden de tokens; no admiten pesos graduados ni incertidumbre experimental.
- Sesgos de dataset: el entrenamiento usa PDB filtrado con criterios tipo AlphaFold 3 y ponderacion por clusters al 40% de identidad, ademas de datos sinteticos; puede estar sesgado hacia familias estructurales bien representadas en el PDB.
- Idioma y texto: no es un modelo linguistico; no tiene capacidades de generacion de texto, razonamiento simbolico, tool calling ni agentes.
- Memoria y coste no documentados: no hay datos publicados de VRAM, latencia ni throughput; las estimaciones pueden variar segun la longitud de la cadena y el numero de tokens.
- Pobre adopcion observada en el Hub: 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte limitados.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/oteam/mol1-constraint
- Variante base en Hugging Face: https://huggingface.co/oteam/mol1
- Codigo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/mol1
- Repositorio oficial Mol-1 (Molence Bio): https://github.com/molence/Mol-1
- Rama constraint del repositorio oficial: https://github.com/molence/Mol-1/tree/constraint
- Informe tecnico Mol-1: https://github.com/molence/Mol-1/blob/main/assets/report.pdf
- Libreria ofoldx: https://ofoldx.valtech.ai/
- PDB (fuente de datos de entrenamiento): https://www.rcsb.org/
