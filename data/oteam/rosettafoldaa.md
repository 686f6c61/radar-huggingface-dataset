# oteam/rosettafoldaa

## Resumen

RoseTTAFold All-Atom (RFAA) es un modelo de prediccion de estructuras biomoleculares tridimensionales a nivel atomico, desarrollado por el laboratorio de David Baker y publicado en Science en 2024. Predice complejos formados por proteinas, acidos nucleicos (ADN y ARN), moleculas pequenas, metales y modificaciones covalentes a partir de la secuencia, la identidad del ligando y alineamientos o plantillas opcionales.

El checkpoint distribuido en `oteam/rosettafoldaa` es una implementacion no oficial mantenida por el equipo OFoldX dentro de la libreria `ofoldx`, con 82,95 millones de parametros y un repositorio de 0,3 GB en formato safetensors. La relevancia actual radica en que amplia la prediccion estructural mas alla de las proteinas puras hacia el modelado generalizado de biomoleculas, un paso necesario para el diseno de farmacos y de enzimas.

Al tratarse de un modelo de estructura y no de un modelo de lenguaje, no dispone de ventana de contexto textual ni de soporte multilingue: las entradas son moleculas codificadas como objetos `Structure` de OFoldX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoseTTAFold de tres pistas con actualizaciones SE(3) iterativas y refinamiento atomico completo |
| Parametros totales | 82.951.557 (~82,95 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de estructura, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada molecular, no textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de arquitectura segun la model card:

| Componente | Valor |
|---|---|
| Bloques extra | 4 |
| Bloques principales | 32 |
| Bloques de refinamiento | 4 |
| Ancho de MSA latente | 256 |
| Ancho de MSA extra | 64 |
| Ancho de pares | 192 |
| Ancho de estado | 64 |
| Ranuras de plantilla | 4 |
| Ranuras de atomo | 36 |
| DOF de torsion | 20 |
| Bins de distancia | 61 |
| FLOPs (G) | 0,923 |
| MACs (G) | 0,457 |

## Arquitectura y entrenamiento

RFAA es una red de tres pistas que codifica pistas de MSA latente y MSA extra agrupadas, recicla las predicciones durante varias pasadas, mezcla caracteristicas de plantillas alineadas, actualiza marcos de backbone mediante bloques transformer SE(3) iterativos y refina la geometria atomica completa con caracteristicas de gradiente quiral y de Lennard-Jones diferenciables. La arquitectura emplea 32 bloques principales, 4 bloques extra y 4 bloques de refinamiento, con 36 ranuras de atomo y 20 grados de libertad de torsion.

El entrenamiento se realizo sobre complejos curados del PDB proteina-biomolecula (corte del 30 de abril de 2020, resolucion menor de 4,5 A) que cubren sistemas proteina-molecula pequena, proteina-metal y proteinas modificadas covalentemente, complementados con estructuras cristalinas de moleculas pequenas del Cambridge Structural Database (CSD v5.43), conjuntos de datos de RoseTTAFold2/RoseTTAFoldNA y predicciones de destilacion de AlphaFold2 sobre UniRef50. El procedimiento consto de tres fases: 35.000 y 40.000 pasos con recorte de 256 y 15.000 pasos con recorte de 375, combinando perdidas FAPE atomico completo, de backbone, intraligando e inter-proteina-ligando con perdidas de distograma, recuperacion de tokens enmascarados, torsion, pLDDT, PAE, PDE, union, geometria y choques.

## Capacidades

- Prediccion de estructuras tridimensionales a nivel de todos los atomos de complejos biomoleculares.
- Modelado de proteinas, ARN, ADN, moleculas pequenas, metales y modificaciones covalentes en un mismo complejo.
- Uso opcional de alineamientos multiples de secuencias mediante el parametro `msa=` y de plantillas mediante `templates=`.
- Salida de puntuaciones por prediccion, incluida `mean_plddt`, junto con la estructura generada.
- Reciclado iterativo de predicciones en multiples pasadas para refinar el resultado.
- No es un modelo de lenguaje: no genera texto, no realiza razonamiento textual ni tool calling, y no dispone de capacidades multilingues.
- La libreria anfitriona `ofoldx` expone funciones como `count_parameters`, `calculate_flops` y `calculate_macs` para analisis de la arquitectura.

## Casos de uso

- Prediccion de uniones proteina-ligando para cribado virtual: a partir de la secuencia de la proteina y la identidad de la molecula pequena, el modelo genera el complejo atomico y permite priorizar candidatos antes de simulaciones de dinamica molecular.
- Diseno de enzimas y biocatalizadores: al modelar proteinas modificadas covalentemente y cofactores metalicos, sirve para evaluar disenos de sitios activos con iones y ligandos coordinados.
- Modelado de complejos proteina-ADN y proteina-ARN: la entrada admite acidos nucleicos en el objeto `Structure`, lo que permite estudiar factores de transcripcion o ribonucleoproteinas sin herramientas separadas.
- Analisis de modificaciones postraduccionales: el modelo contempla modificaciones covalentemente unidas, util para comprobar el impacto estructural de una modificacion concreta en una interfaz.
- Validacion de modelos cristalograficos: las puntuaciones pLDDT, PAE y PDE permiten detectar regiones mal ordenadas o interfaces mal predichas antes de resolver una estructura experimental.
- Pipeline de investigacion con alineamientos y plantillas propios: el parametro `msa=` y `templates=` permiten inyectar informacion homologa cuando la prediccion solo con secuencia resulta insuficiente.
- Integracion en flujos de diseño de farmacos: como nodo dentro de un pipeline de OFoldX que combina generacion de ligandos y evaluacion estructural automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye estimaciones de coste computacional (0,923 GFLOPs y 0,457 GMACs por pasada simple sobre una entrada sintetica pequena), pero no cifras de rendimiento estructural como RMSD o porcentaje de aciertos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 82,95 millones de parametros, los pesos ocupan en torno a 0,33 GB en fp32 y unos 0,17 GB en fp16/bf16, pero el consumo real depende de la profundidad del reciclado, el numero de ranuras de atomo y la longitud del complejo.
- GPU recomendadas: no disponible en la documentacion. Un modelo de este tamano es ejecutable en GPU de gama media, aunque complejos grandes con MSA extensos aumentan la memoria y el tiempo de calculo.
- Cabe en GPU de consumo: previsiblemente si, dado el numero de parametros, aunque la model card no lo confirma ni especifica modelos concretos.
- Opciones de despliegue: la via oficial documentada es la libreria `ofoldx` con `ofoldx.pipeline("fold", model="oteam/rosettafoldaa")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Los 0,923 GFLOPs y 0,457 GMACs citados corresponden a una pasada sobre la entrada sintetica pequena del ejemplo de API.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RoseTTAFold All-Atom (este checkpoint) | 82,95 M | Proteinas, ADN, ARN, moleculas pequenas, metales, modificaciones | AGPL-3.0 | Hugging Face via `oteam/rosettafoldaa` y OFoldX |
| RoseTTAFold2 / RoseTTAFoldNA | no disponible | Proteinas y acidos nucleicos | no disponible | Repositorios del laboratorio Baker |
| AlphaFold2 | no disponible | Proteinas y complejos proteicos | no disponible | Codigo y pesos con restricciones de uso |

La model card no ofrece cifras comparativas de rendimiento entre RFAA y estas alternativas. La principal diferencia documentada de RFAA frente a RoseTTAFoldNA y AlphaFold2 es la inclusion explicita de moleculas pequenas, metales y modificaciones covalentemente ligadas en la prediccion de atomos completos.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte expresamente de que el equipo autor de RFAA no redacto esta ficha y de que el checkpoint lo distribuye OFoldX. El repositorio oficial es `baker-laboratory/RoseTTAFold-All-Atom`.
- Licencia AGPL-3.0: impone obligaciones de copyleft, incluyendo la publicacion del codigo fuente de obras derivadas y el uso en red, lo que conviene revisar antes de cualquier uso comercial o en producto cerrado.
- No hay informacion publicada en el repositorio sobre sesgos del modelo ni sobre tasas de error por tipo de ligando.
- Riesgo de estructura incorrecta en complejos grandes o con ligandos poco representados en el PDB: la model card no publica analisis de casos por debajo de la resolucion de 4,5 A, ni cobertura de ligandos no presentes en CSD v5.43.
- El modelo no es texto ni lenguaje: no admite prompts en lenguaje natural y depende totalmente de la API de `ofoldx` y de la representacion `Structure`.
- Dependencia de la libreria `ofoldx`: sin ella el checkpoint no es directamente utilizable, y no se documentan alternativas de integracion.
- No se proporcionan datos de cuantizacion, por lo que el despliegue en entornos de memoria limitada requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/rosettafoldaa
- Articulo en Science: https://www.science.org/doi/10.1126/science.adl2528
- Repositorio oficial (Baker Laboratory): https://github.com/baker-laboratory/RoseTTAFold-All-Atom
- Codigo de la implementacion en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rosettafoldaa
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Incidencias de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Sitio de OFoldX: https://ofoldx.valtech.ai/
