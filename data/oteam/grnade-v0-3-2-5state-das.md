# oteam/grnade-v0.3.2-5state-das

## Resumen

gRNAde es un modelo de aprendizaje profundo geometrico para el diseno inverso de secuencias de ARN (RNA inverse folding): dado el esqueleto tridimensional de una molecula de ARN —y, opcionalmente, su estructura secundaria en notacion dot-bracket— predice una secuencia de nucleotidos que es compatible con esa conformacion. La implementacion oficial corre a cargo del grupo de Chaitanya K. Joshi (repositorio `chaitjo/geometric-rna-design`), mientras que la variante aqui descrita (`oteam/grnade-v0.3.2-5state-das`) es una implementacion no oficial publicada por el equipo OFoldX dentro de la libreria `ofoldx`.

La variante v0.3.2 con etiqueta `5state-das` esta entrenada para condicionar el diseno a cinco conformaciones alineadas de la misma molecula de ARN, lo que permite generar secuencias que estabilizan simultaneamente varios estados conformacionales (por ejemplo, conformaciones abierta y cerrada de un riboswitch). El modelo tiene 2,157 millones de parametros (2,157,052 en los metadatos del Hub), una arquitectura de 4 bloques de encoder GVP y 4 bloques de decoder autorregresivo, y se distribuye en formato `safetensors` bajo licencia AGPL-3.0.

Su relevancia radica en que aborda un problema de diseno biologico computacional dificil —el diseno de secuencias de ARN funcionales y estructuralmente estables— con un modelo pequeno (2,16 M de parametros) que puede ejecutarse en CPU o en GPUs de consumo, y con soporte explicito para diseno multiestado, una capacidad poco comun en las herramientas de diseno de ARN existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder GVP (Geometric Vector Perceptron) multi-conformacion + decoder autorregresivo de nucleotidos |
| Parametros totales | 2.157.052 (2,157 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre grafos de residuos de una cadena de ARN; no hay ventana de contexto en tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biologico; no procesa lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de arquitectura (variante v0.3.2):

| Parametro | Valor |
|---|---|
| Bloques de encoder | 4 |
| Bloques de decoder | 4 |
| Tamano escalar / vectorial de nodo | 128 / 16 |
| Tamano escalar / vectorial de arista | 64 / 4 |
| Canales de arista de entrada | 131 |
| Representacion del esqueleto | Tres beads: P, C4' y N1/N9 |
| Grafo | Vecinos mas cercanos 3D con codificaciones posicionales de distancia y desplazamiento de esqueleto (sin aristas explicitas de pares de bases) |
| FLOPs / MACs | No disponibles para v0.3.2 (v1: 0,009006 G FLOPs y 0,004482 G MACs en la entrada sintetica por defecto) |
| Libreria | ofoldx |
| Pipeline tag | other |

## Arquitectura y entrenamiento

gRNAde combina un encoder geometrico basado en GVP (Geometric Vector Perceptron) con un decoder autorregresivo de nucleotidos. El encoder procesa una o varias conformaciones alineadas de la misma molecula de ARN, cada una representada por tres beads por nucleotido (P, C4' y N1/N9), y las fusiona antes de predecir las identidades de los nucleotidos. En la version v1 el grafo conecta nucleotidos mediante aristas 1D de orden de esqueleto, aristas 2D de pares de bases y pseudoknots de estructura secundaria, y aristas espaciales 3D opcionales. La version v0.3.2 simplifica el grafo a vecinos mas cercanos en 3D con codificaciones posicionales de distancia y desplazamiento de esqueleto, sin aristas explicitas de pares de bases, lo que reduce la dependencia de anotaciones de estructura secundaria.

El decoder genera la secuencia de forma autorregresiva, condicionada por las representaciones del encoder, y admite muestreo con temperatura y generacion de multiples candidatos (`num_candidates`). La variante `5state-das` esta disenada para condicionar el diseno a cinco conformaciones alineadas: la primera actua como objetivo de diseno y las restantes aportan contexto estructural. La model card indica que el modelo esta entrenado para reconstruir secuencias de ARN a partir de conformaciones, pero el detalle completo del proceso de entrenamiento (numero de tokens/estructuras, composicion del dataset, uso de RLHF o DPO) queda truncado en la informacion disponible y no puede detallarse.

## Capacidades

- Diseno inverso de secuencias de ARN a partir de una o varias conformaciones 3D del esqueleto.
- Diseno multiestado: condicionamiento simultaneo a cinco conformaciones alineadas de la misma molecula.
- Integracion de estructura secundaria en notacion dot-bracket como restriccion opcional.
- Generacion de multiples candidatos de secuencia con control de temperatura de muestreo.
- Puntuacion de candidatos generados (scores con nombre incluidos en cada candidato devuelto por el pipeline).
- Soporte de cadenas multiples en un mismo fichero estructural mediante `instance_id`.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni tool calling: es un modelo especifico de biologia estructural.

## Casos de uso

- Diseno de riboswitches multiestado: el modelo puede generar una unica secuencia de ARN compatible con cinco conformaciones alineadas (por ejemplo, estados unidos y ligados), lo que permite disenar interruptores de traduccion o transcripcion que alternen entre estados con una misma secuencia.
- Diseno de aptameros y sensores de ARN: a partir de la conformacion 3D del bolsillo de union, el modelo propone secuencias que preservan la geometria del sitio de union y la estabilidad del esqueleto.
- Ingenieria de ARN terapeutico: generacion de variantes de secuencia de un ARN guia o de un ARN estructural manteniendo la conformacion objetivo, para cribar candidatos con mayor estabilidad termica.
- Diseno de ARN para nanobioingenieria: construccion de motivos de ARN con geometrias especificas (kissing loops, pseudoknots) donde la secuencia debe plegarse en una forma determinada.
- Rediseno de secuencias conservando estructura: dado un PDB/CIF experimental de un ARN, generar secuencias alternativas con la misma topologia para estudios de funcion y evolucion.
- Cribado in silico de bibliotecas: generar varios candidatos por conformacion con distintos valores de temperatura y puntuarlos para priorizar sintesis experimental.
- Integracion en pipelines de diseno de proteinas-ARN: usar el pipeline `design` de `ofoldx` como paso de generacion de secuencia dentro de un flujo mayor que acople diseno de ARN y evaluacion de complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye estimaciones de coste computacional por forward (FLOPs y MACs) para la variante v1 en una entrada sintetica pequena, no metricas de calidad de diseno (como recovery de secuencia o self-consistency).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,157 M de parametros en `safetensors` (float32), el peso ocupa aproximadamente 8,6 MB, por lo que la huella de memoria es minima y el cuello de botella sera el grafo de la estructura de entrada, no los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en GPUs de consumo (RTX 3060, RTX 4090) e incluso puede ejecutarse en CPU para estructuras de tamano moderado.
- Cabe en GPU de consumo: si, con amplio margen.
- Opciones de despliegue: libreria `ofoldx` (instalable con `pip install ofoldx`), que expone un pipeline `design`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. Las unicas cifras publicadas son 0,009006 G FLOPs y 0,004482 G MACs por forward para v1 en la entrada sintetica de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gRNAde v0.3.2 5state-das (este) | 2,157 M | 5 conformaciones alineadas + estructura secundaria opcional | GVP encoder + decoder autorregresivo | AGPL-3.0 | Hugging Face (`oteam/grnade-v0.3.2-5state-das`) |
| gRNAde v1 (`oteam/grnade`) | 2,157 M | 1 conformacion + aristas de pares de bases | GVP encoder + decoder autorregresivo | AGPL-3.0 | Hugging Face (`oteam/grnade`) |
| gRNAde v0.3.2 1state-all (`oteam/grnade-v0.3.2-1state-all`) | 2,157 M | 1 conformacion | GVP encoder + decoder autorregresivo | AGPL-3.0 | Hugging Face |
| gRNAde v0.3.2 3state-all (`oteam/grnade-v0.3.2-3state-all`) | 2,157 M | 3 conformaciones alineadas | GVP encoder + decoder autorregresivo | AGPL-3.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros modelos de diseno inverso de ARN (por ejemplo, RNAinverse, NUPACK o enfoques basados en grafos alternativos), ni de metricas de rendimiento que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que se trata de una implementacion no oficial de gRNAde realizada por el equipo OFoldX, no por los autores originales; los resultados pueden diferir de los del repositorio oficial.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos distribuidos o en servicios en red puede obligar a liberar el codigo derivado. Revisar implicaciones legales antes de integrarlo en produccion.
- Riesgo de disenos no funcionales: como todo modelo de diseno inverso, las secuencias generadas son propuestas computacionales que requieren validacion experimental (plegamiento, afinidad, funcion); no hay garantia de que la secuencia se pliegue en la conformacion objetivo in vivo.
- Dependencia de la calidad estructural: el modelo parte de conformaciones 3D de entrada; estructuras experimentales ruidosas o modelos predictivos imprecisos degradan la calidad del diseno.
- Requisito de alineamiento en modo multiestado: las cinco conformaciones deben corresponder a la misma secuencia de ARN y estar alineadas; no se documenta el comportamiento ante conformaciones mal alineadas o con residuos faltantes.
- Sin datos de sesgo ni de robustez: no se han publicado analisis de sesgos, de calibracion de los scores ni de sensibilidad a la temperatura de muestreo.
- Documentacion incompleta: la seccion de entrenamiento de la model card aparece truncada en la informacion disponible, por lo que se desconocen el dataset, el numero de estructuras de entrenamiento y si se aplico algun tipo de ajuste fino por refuerzo.
- Sin soporte de lenguaje natural ni de tareas generales: no debe emplearse fuera del ambito de diseno de ARN.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-5state-das
- Variante v1: https://huggingface.co/oteam/grnade
- Variante v1 con ODesign: https://huggingface.co/oteam/grnade-odesign
- Variante 1state-all: https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Variante 1state-das: https://huggingface.co/oteam/grnade-v0.3.2-1state-das
- Variante 1state-multi: https://huggingface.co/oteam/grnade-v0.3.2-1state-multi
- Variante 2state-all: https://huggingface.co/oteam/grnade-v0.3.2-2state-all
- Variante 3state-all: https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Variante 3state-das: https://huggingface.co/oteam/grnade-v0.3.2-3state-das
- Variante 3state-multi: https://huggingface.co/oteam/grnade-v0.3.2-3state-multi
- Variante 5state-all: https://huggingface.co/oteam/grnade-v0.3.2-5state-all
- Variante 5state-multi: https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Repositorio oficial de gRNAde: https://github.com/chaitjo/geometric-rna-design
- Paper original (arXiv): https://arxiv.org/abs/2305.14749
- Paper bioRxiv (generative inverse design): https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Libreria ofoldx: https://ofoldx.valtech.ai/
