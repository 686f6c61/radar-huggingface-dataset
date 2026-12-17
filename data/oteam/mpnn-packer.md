# oteam/mpnn-packer

## Resumen

MPNN Packer es un modelo de empaquetamiento de cadenas laterales de proteinas (side-chain packing) desarrollado por el proyecto OFoldX (OTeam-AI4S) como implementacion no oficial del empaquetador publicado junto a LigandMPNN por Justas Dauparas y colaboradores del laboratorio de David Baker. El modelo predice conformaciones de cadenas laterales de proteinas sobre un esqueleto fijo (backbone), condicionado por una secuencia y, opcionalmente, por contexto atomico local no proteico (ligandos, iones, acidos nucleicos).

Tecnicamente es una red neuronal de paso de mensajes (message passing) que predice una mezcla de von Mises de tres componentes para cada angulo chi de la cadena lateral, seguida de un refinamiento iterativo de coordenadas. Con solo 3,59 millones de parametros, es un modelo muy ligero pensado para ejecutarse en CPU o GPU de consumo, y su relevancia actual radica en que forma parte de un pipeline completo de diseno de proteinas: tras disenar una secuencia sobre un esqueleto, el packer reconstruye las cadenas laterales para evaluar la compatibilidad estructural y las densidades logaritmicas de los angulos chi.

El modelo se distribuye en formato safetensors bajo la libreria `ofoldx` y licencia AGPL-3.0-or-later, con un diseno de contexto atomico que permite modelar interacciones proteina-ligando sin reentrenar la arquitectura base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de paso de mensajes (message passing) con prediccion de mezcla de von Mises sobre angulos chi y refinamiento iterativo de coordenadas |
| Parametros totales | 3.591.140 (3,591 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo estructural, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors |

Configuracion interna segun la model card: hidden size 128, 3 bloques de encoder, 2 bloques de atom-context, 2 bloques de contexto, 3 bloques de decoder, 32 vecinos, 16 atomos de contexto y 3 componentes de mezcla.

## Arquitectura y entrenamiento

MPNN Packer es una red de paso de mensajes que opera sobre grafos de residuos y atomos. Para cada residuo, el modelo agrega informacion de sus 32 vecinos mas cercanos y de hasta 16 atomos de contexto no proteico, y predice una distribucion de mezcla de von Mises de tres componentes para cada angulo chi de la cadena lateral. A partir de esa distribucion se genera una conformacion inicial que se refina iterativamente hasta obtener coordenadas finales de los atomos de la cadena lateral, manteniendo fijos el esqueleto y la secuencia.

El entrenamiento se realizo sobre estructuras proteicas con conformaciones de cadena lateral observadas y, de forma opcional, contexto atomico local no proteico (ligandos e iones). La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos figuran como no disponibles. La innovacion tecnica principal es la representacion de contexto atomico local heredada de LigandMPNN, que permite condicionar el empaquetamiento en presencia de ligandos sin modificar la arquitectura.

## Capacidades

- Prediccion de conformaciones de cadenas laterales de proteinas sobre un esqueleto fijo.
- Empaquetamiento condicionado por secuencia (backbone + secuencia fijos).
- Contexto atomico opcional no proteico: ligandos, iones y otras moleculas locales.
- Prediccion de densidades logaritmicas de angulos chi como metrica de calidad del empaquetamiento.
- Refinamiento iterativo de coordenadas tras la prediccion inicial de torsion.
- Reconstruccion selectiva de cadenas laterales (no todas obligatoriamente).
- Uso integrado en pipelines de diseno de proteinas mediante la libreria `ofoldx`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo estructural especializado.

## Casos de uso

- Diseno computacional de proteinas: tras un paso de diseno de secuencia sobre un esqueleto (por ejemplo con ProteinMPNN o LigandMPNN), MPNN Packer reconstruye las cadenas laterales para evaluar si la secuencia disenada es estericamente compatible con el esqueleto, usando las densidades logaritmicas de chi como criterio de filtrado.
- Diseno de proteinas con ligando: el contexto atomico opcional permite empaquetar cadenas laterales alrededor de un ligando o ion, lo que resulta util en el diseno de sitios de union y enzimas con cofactores.
- Refinamiento de modelos estructurales: dado un modelo predicho por AlphaFold o similar con cadenas laterales mal resueltas, el packer puede reconstruirlas sobre el backbone para mejorar la calidad esterica antes de analisis posteriores.
- Evaluacion de mutantes: para una biblioteca de variantes de una proteina, el modelo empaqueta cada mutante sobre el mismo backbone y compara densidades de chi para priorizar variantes estructuralmente plausibles.
- Analisis de interacciones proteina-ligando: al condicionar por atomos de contexto, permite estudiar como distintas conformaciones de cadena lateral acomodan un ligando en la cavidad de union.
- Pipeline de diseno de anticuerpos o interfaces: el empaquetamiento de residuos de interfaz ayuda a validar disenos de CDR o de superficies de contacto antes de sintesis experimental.
- Prototipado rapido en CPU: con 3,59 M de parametros, se puede ejecutar en portatiles para experimentos exploratorios de empaquetamiento sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,59 M de parametros en precision completa (FP32) los pesos ocupan aproximadamente 14 MB, por lo que la huella de memoria es minima y el cuello de botella sera el grafo de atomos y vecinos, no los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requieren A100 ni H100. Una RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`) con la pipeline `ofoldx.pipeline("pack", model="oteam/mpnn-packer")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MPNN Packer (OFoldX) | 3,59 M | no aplica | Side-chain packing con contexto atomico | AGPL-3.0-or-later | Hugging Face + ofoldx |
| LigandMPNN (oficial) | no disponible en la informacion | no aplica | Diseno de secuencia y empaquetamiento con contexto atomico | no disponible en la informacion | GitHub dauparas/LigandMPNN |
| ProteinMPNN | no disponible en la informacion | no aplica | Diseno de secuencia sobre backbone | no disponible en la informacion | GitHub dauparas/ProteinMPNN |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de parametros, contexto ni rendimiento de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que se trata de una implementacion no oficial del empaquetador de LigandMPNN y que el equipo original no escribio la model card; pueden existir diferencias respecto al modelo oficial.
- Licencia AGPL-3.0-or-later: es una licencia copyleft fuerte; el uso comercial en productos distribuidos o como servicio en red puede obligar a liberar el codigo fuente. Revisar la License FAQ del proyecto antes de uso en produccion.
- Dependencia de la libreria `ofoldx`: el modelo no es autonomo; requiere instalar y usar la libreria del proyecto, lo que limita la portabilidad.
- Sin datos de entrenamiento detallados: no se especifica el numero de estructuras, la composicion del dataset ni si hubo tecnicas de regularizacion o validacion, lo que dificulta evaluar su generalizacion.
- Sin benchmarks publicados: no hay metricas de rendimiento (RMSD de chi, tasas de recuperacion de rotameros, etc.) en la informacion disponible, por lo que no se puede comparar objetivamente con el LigandMPNN oficial.
- Ambito restringido: solo empaqueta cadenas laterales sobre un backbone fijo; no disena secuencias, no predice estructura de backbone ni modela dinamica conformacional.
- Sin soporte de cuantizacion documentado: no se indican formatos cuantizados ni opciones de optimizacion.
- Riesgo de artefactos estericos: como todo modelo de empaquetamiento, las conformaciones generadas deben validarse con herramientas de comprobacion de choques estericos y energia antes de uso experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/mpnn-packer
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/mpnn_packer
- Repositorio original LigandMPNN: https://github.com/dauparas/LigandMPNN
- Paper LigandMPNN (Nature Methods, 2025): https://doi.org/10.1038/s41592-025-02626-1
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Incidencias OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- License FAQ: https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md
