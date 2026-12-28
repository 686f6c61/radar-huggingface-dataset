# oteam/rhofold

## Resumen

RhoFold+ es un modelo de prediccion de estructura tridimensional de ARN de cadena unica desarrollado originalmente por Tao Shen, Zhihang Hu, Siqi Sun y colaboradores (publicado en Nature Methods en 2024). Esta ficha corresponde a la implementacion no oficial distribuida por el equipo OFoldX bajo el identificador `oteam/rhofold`, que empaqueta el modelo RhoFold+ junto con su codificador congelado RNA-FM (MultiMolecule RNA-FM). El modelo resuelve el problema de predecir el plegamiento 3D de moleculas de ARN a partir de su secuencia (A, C, G, U) y, opcionalmente, de un alineamiento multiple de secuencias (MSA).

Arquitectonicamente combina un codificador de lenguaje de ARN congelado (RNA-FM, 12 bloques, anchura 640, 20 cabezas, preentrenado con modelado de lenguaje enmascarado sobre mas de 23,7 millones de secuencias de ARN no codificante de RNAcentral100) con un tronco de estilo Evoformer reciclado (12 bloques, 10 ciclos de reciclaje, anchura de pares 128, anchura de MSA 256, anchura single 384) y un modulo estructural de atencion a puntos invariantes (8 bloques, 23 slots de coordenadas por residuo, 40 bins de distancia). El modelo completo tiene 126,552 millones de parametros (126.552 en la tabla del autor, expresado en millones) y consume aproximadamente 16,940 GFLOPs y 8,433 GMACs por forward pass sobre la entrada sintetica por defecto.

Su relevancia actual radica en que la prediccion de estructura de ARN estaba historicamente menos desarrollada que la de proteinas; RhoFold+ aporta una alternativa open source (AGPL-3.0) con prediccion de coordenadas all-atom, angulos de torsion, pLDDT por residuo, probabilidades de estructura secundaria y mapas de distancia por pares, todo en un unico pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNA-FM congelado + tronco Evoformer reciclado + modulo estructural de atencion a puntos invariantes |
| Parametros totales | 126.552.869 (126,55 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (profundidad de MSA: 128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales del modelo:

| Parametro | Valor |
|---|---|
| Bloques del tronco | 12 |
| Ciclos de reciclaje | 10 |
| Anchura de pares | 128 |
| Anchura de MSA | 256 |
| Anchura single | 384 |
| Bloques del modulo estructural | 8 |
| Slots de coordenadas por residuo | 23 |
| Bins de distancia | 40 |
| FLOPs por forward (entrada sintetica por defecto) | 16,940 G |
| MACs por forward (entrada sintetica por defecto) | 8,433 G |
| Tamano del repositorio | 0,5 GB |
| Libreria | ofoldx |
| Pipeline | other |

## Arquitectura y entrenamiento

El modelo incrusta una consulta de ARN estandar (A, C, G, U) y, opcionalmente, un MSA de ARN mediante el codificador congelado RNA-FM. A continuacion refina las representaciones de MSA y de pares a traves de un tronco de estilo Evoformer con reciclaje (12 bloques, 10 ciclos), y finalmente predice marcos de backbone, angulos de torsion, coordenadas all-atom por residuo, pLDDT por residuo, probabilidades de estructura secundaria y mapas de distancia por pares. RNA-FM tiene 12 bloques, anchura 640 y 20 cabezas, y se preentreno con modelado de lenguaje enmascarado durante un mes sobre ocho GPU A100.

RhoFold+ se entreno sobre 5.583 estructuras de ARN de cadena unica curadas del PDB (BGSU 2022-04-13; 782 clusters al 80% de identidad) junto con 27.732 secuencias de autodestilacion procedentes de RNAStralign y bpRNA-1M. La funcion de perdida combina recuperacion de tokens enmascarados, distribuciones de distancia P/C4/N de 40 bins, estructura secundaria, FAPE, distancia de pares de bases, clash y pLDDT. El entrenamiento uso el optimizador Adam con tasa de aprendizaje 0,0003 durante 300.000 iteraciones con tamano de lote 16. La relajacion Amber opcional esta desactivada por defecto y se activa mediante `RhoFoldProcessorConfig` (`relax=True`).

## Capacidades

- Prediccion de estructura 3D de ARN de cadena unica a partir de secuencia (A, C, G, U).
- Uso opcional de un MSA de ARN como entrada adicional (`msa=`).
- Prediccion de marcos de backbone y angulos de torsion.
- Prediccion de coordenadas all-atom por residuo.
- Salida de pLDDT por residuo como medida de confianza.
- Prediccion de probabilidades de estructura secundaria.
- Prediccion de mapas de distancia por pares (40 bins).
- Relajacion Amber opcional de la estructura predicha.
- No soporta tool calling, agentes, ni capacidades linguisticas o multimodales: es un modelo biologico de proposito especifico.

## Casos de uso

- Anotacion estructural de ARN no codificante: dado un transcrito de ARN no codificante sin estructura experimental, el modelo predice su conformacion 3D y aporta pLDDT por residuo para identificar regiones de baja confianza antes de validacion experimental.
- Priorizacion de candidatos en cribado de ARN terapeutico: en el diseno de aptameros o ARN de interferencia, la prediccion de estructura secundaria y terciaria permite descartar secuencias con plegamientos anomalos antes de sintesis y ensayos in vitro.
- Integracion en pipelines de biologia estructural: como paso previo a docking molecular o simulacion de dinamica molecular, el modelo genera coordenadas all-atom que pueden relajarse con Amber (`relax=True`) y servir como estructura inicial.
- Analisis de mutaciones y su efecto estructural: comparando las predicciones de la secuencia wild-type y de variantes, se pueden detectar cambios en angulos de torsion y mapas de distancia que sugieran alteraciones de plegamiento.
- Enriquecimiento de bases de datos de ARN: procesamiento por lotes de miles de secuencias de RNAcentral o RNAStralign para generar anotaciones estructurales a escala y alimentar modelos posteriores de funcion.
- Investigacion de motivos de union a ligandos: la prediccion de bolsillos y mapas de distancia por pares permite localizar cavidades candidatas para acoplamiento de pequenas moleculas o proteinas de union a ARN.
- Docencia y formacion en bioinformatica: el modelo, bajo licencia AGPL-3.0 y con un pipeline Python de pocas lineas, es adecuado para practicas de prediccion estructural en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta las metricas de coste computacional por forward pass (16,940 GFLOPs y 8,433 GMACs sobre la entrada sintetica por defecto), sin cifras de precision estructural (RMSD, TM-score, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 126,55 M de parametros y 0,5 GB de repositorio, la inferencia en precision completa ocupa del orden de 0,5 a 1 GB de pesos, mas el estado de activaciones del tronco Evoformer y del MSA (profundidad 128), que puede elevar el consumo segun la longitud de la secuencia.
- GPU recomendadas: no se especifican en la model card; el preentrenamiento de RNA-FM se realizo sobre ocho GPU A100, lo que sugiere que GPU de clase datacenter (A100, H100) son las mas adecuadas para lotes grandes.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8-24 GB (RTX 3060, RTX 4090) para secuencias cortas y lotes pequenos, aunque no hay cifras oficiales verificadas.
- Opciones de despliegue: el modelo depende de la libreria `ofoldx` (`pip install ofoldx`) y se invoca mediante `ofoldx.pipeline("fold", model="oteam/rhofold")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; solo se conocen los costes por forward pass (16,940 GFLOPs, 8,433 GMACs).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RhoFold+ (oteam/rhofold) | 126,55 M | Secuencia de ARN + MSA opcional (profundidad 128) | AGPL-3.0 | Hugging Face, implementacion no oficial OFoldX | Prediccion 3D de ARN con RNA-FM congelado |
| RhoFold+ oficial (ml4bio/RhoFold) | no disponible | Secuencia de ARN + MSA opcional | no disponible en la informacion | Repositorio GitHub oficial | Implementacion de referencia de los autores |
| RNA-FM (componente) | no disponible (12 bloques, anchura 640, 20 cabezas) | Secuencia de ARN | no disponible en la informacion | Incluido en este repositorio como codificador congelado | Modelo fundacional de ARN, no predictor 3D por si solo |

No se dispone de datos de benchmarks ni de otros modelos comparables dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que el equipo autor de RhoFold+ no escribio esta ficha; fue redactada por el equipo OFoldX. Para cuestiones sobre el metodo original debe consultarse el repositorio oficial `ml4bio/RhoFold`.
- Ambito restringido: el modelo solo cubre ARN de cadena unica con nucleotidos estandar (A, C, G, U); no se documenta soporte para ARN modificado, cadenas multiples ni complejos ARN-proteina.
- Dependencia de libreria: requiere la libreria `ofoldx`, lo que limita la portabilidad frente a formatos estandar como GGUF.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en servicios en red obliga a liberar el codigo fuente derivado, lo que supone una restriccion relevante para produccion propietaria.
- Riesgo de alucinacion estructural: como todo predictor, puede generar conformaciones plausibles pero incorrectas en regiones de baja confianza; se recomienda filtrar por pLDDT y validar experimentalmente.
- Sesgos de datos: el entrenamiento procede de estructuras del PDB y de RNAStralign/bpRNA-1M, por lo que clases de ARN poco representadas en esas bases pueden tener peor rendimiento.
- Sin benchmarks publicados en esta ficha: no hay cifras verificables de RMSD o TM-score en la informacion disponible para comparar frente a alternativas.
- Idiomas soportados: no aplica ni esta disponible, al tratarse de un modelo biologico.
- Cuantizacion: no se documentan tipos de cuantizacion soportados.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/rhofold
- Paper RhoFold+ (Nature Methods): https://www.nature.com/articles/s41592-024-02487-0
- Paper RNA-FM (arXiv): https://arxiv.org/abs/2204.00300
- Repositorio oficial RhoFold+: https://github.com/ml4bio/RhoFold
- Codigo OFoldX para RhoFold+: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rhofold
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Web de OFoldX: https://ofoldx.valtech.ai/
- Licencia AGPL-3.0 de OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- Incidencias OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
