# oteam/ligandmpnn-noise010

## Resumen

LigandMPNN (variante noise010) es una implementación no oficial, distribuida por el equipo OFoldX, del modelo LigandMPNN descrito por Dauparas et al. en Nature Methods (2025). Se trata de una red neuronal de paso de mensajes (message-passing neural network) autoregresiva para el diseño inverso de secuencias de proteínas (inverse folding) condicionada por una estructura tridimensional fija y por el contexto atómico no proteico circundante: ligandos, ácidos nucleicos, metales y otras moléculas pequeñas. A diferencia de modelos de inverse folding clásicos como ProteinMPNN, que solo consideran el esqueleto proteico, LigandMPNN incorpora explícitamente los átomos vecinos no proteicos, lo que permite diseñar secuencias adaptadas a interfaces de unión y sitios activos.

El modelo es extremadamente compacto: 2.631.800 parámetros totales según el archivo safetensors, con un tamaño de repositorio de 0.0 GB. Esta variante concreta se entrenó con un ruido de perturbación de coordenadas de 0,10 Å, una de las cuatro variantes publicadas (0,05, 0,10, 0,20 y 0,30 Å) que permiten al usuario elegir el nivel de robustez frente a imprecisiones en la estructura de entrada.

Su relevancia radica en que resuelve un problema práctico del diseño computacional de proteínas: generar secuencias que se plieguen sobre un esqueleto dado y que, además, sean compatibles con la presencia de ligandos o cofactores en el sitio de unión. Es una herramienta de uso investigador en biología estructural y diseño de fármacos, no un modelo de lenguaje general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing) con codificador, bloques de contexto atómico, bloques de contexto y decodificador; generación autoregresiva de secuencias |
| Parametros totales | 2.631.800 (2,632 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de tokens; vecinos por nodo: 32; átomos de contexto: 25 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Detalles de arquitectura según la model card: hidden size 128, 3 bloques de codificador, 2 bloques de contexto atómico, 2 bloques de contexto, 3 bloques de decodificador, 32 vecinos y 25 átomos de contexto.

## Arquitectura y entrenamiento

LigandMPNN es una red de paso de mensajes sobre grafos de átomos. El codificador procesa la geometría del esqueleto proteico y el contexto atómico no proteico; los bloques de contexto atómico integran la información química local de ligandos, metales y ácidos nucleicos; y el decodificador genera la secuencia de aminoácidos de forma autoregresiva, prediciendo residuo a residuo condicionado por los ya generados. El modelo tiene 128 dimensiones ocultas y solo 2,632 M de parámetros, lo que lo hace muy ligero comparado con modelos de lenguaje.

El entrenamiento se realizó sobre ensamblados proteicos del PDB disponibles hasta el 16 de diciembre de 2022, incluyendo estructuras con ligandos, ácidos nucleicos y metales, con secuencias agrupadas al 30 % de identidad. El objetivo es la recuperación de secuencia (sequence recovery) a partir de la geometría del esqueleto y el contexto atómico. Se aplicaron perturbaciones de coordenadas durante el entrenamiento para dotar de robustez al modelo; esta variante usa ruido de 0,10 Å. La model card no detalla el uso de RLHF ni DPO (no aplica en este dominio), ni el número exacto de tokens o estructuras de entrenamiento.

## Capacidades

- Diseño inverso de secuencias de proteínas sobre un esqueleto fijo (fixed-backbone sequence design).
- Condicionamiento por contexto atómico no proteico: ligandos, iones metálicos, ácidos nucleicos y moléculas pequeñas.
- Puntuación (scoring) de secuencias: calcula la log-verosimilitud negativa (NLL) global y por residuo en nats por residuo.
- Generación autoregresiva con múltiples órdenes de decodificación (por ejemplo, `num_decoding_orders=8`) para explorar diversidad de secuencias.
- Diseño y empaquetado (design and packing): combinable con un MPNN Packer independiente para generar coordenadas de cadenas laterales tras el diseño.
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidad especial: robustez configurable frente a ruido de coordenadas mediante las variantes 0,05/0,10/0,20/0,30 Å.

## Casos de uso

- Diseño de sitios de unión a ligando: dado un complejo proteína-ligando en formato CIF, el modelo genera secuencias que acomodan el ligando en el bolsillo, útil para rediseñar enzimas o receptores manteniendo la afinidad.
- Rediseño de enzimas con cofactores metálicos: al incorporar iones metálicos como contexto atómico, permite proponer secuencias compatibles con centros metálicos en el sitio activo.
- Ingeniería de interfaces proteína-ácido nucleico: el contexto incluye ácidos nucleicos, por lo que sirve para diseñar dominios de unión a ADN o ARN sobre una estructura dada.
- Puntuación de variantes en pipelines de cribado: la función de scoring devuelve NLL por residuo, lo que permite priorizar mutaciones o secuencias candidatas en un flujo computacional.
- Diseño y empaquetado de cadenas laterales: combinando el diseñador con el MPNN Packer del proyecto OFoldX se obtienen estructuras completas con cadenas laterales para validación posterior.
- Estabilización de estructuras experimentales ruidosas: la variante noise010 tolera imprecisiones de 0,10 Å en las coordenadas de entrada, adecuada para estructuras de crio-EM o modelos predictivos imperfectos.
- Generación de bibliotecas de secuencias diversas: con múltiples órdenes de decodificación y semillas controladas (`seed=1016`) se producen conjuntos de candidatos reproducibles para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2,632 M de parámetros en precisión de 32 bits los pesos ocupan aproximadamente 10,5 MB, más el grafo de cómputo y las estructuras de entrada.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU de gama media son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2-4 GB de VRAM; también es viable en CPU para estructuras pequeñas.
- Opciones de despliegue: la librería `ofoldx` (instalable con `pip install ofoldx`), que expone pipelines `design` y `score`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto atomico no proteico | Licencia | Disponibilidad |
|---|---|---|---|---|
| LigandMPNN (noise010, esta ficha) | 2,632 M | Si (ligandos, metales, acidos nucleicos) | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN | No disponible en la informacion | No (solo esqueleto proteico) | No disponible | Repositorio oficial dauparas |
| LigandMPNN oficial (dauparas) | No disponible en la informacion | Si | No disponible | GitHub dauparas/LigandMPNN |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La diferencia principal frente a ProteinMPNN es la incorporación del contexto atómico no proteico; frente a la implementación oficial, esta es una reimplementación no oficial dentro del ecosistema OFoldX.

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente de que el equipo original de LigandMPNN no escribió esta ficha ni validó necesariamente esta reimplementación.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; el uso comercial o la integración en servicios en red puede requerir liberar el código derivado. Revisar términos antes de uso en producción.
- Dependencia de la estructura de entrada: la calidad del diseño depende de la precisión del esqueleto y del contexto atómico; estructuras ruidosas pueden degradar los resultados (de ahí las variantes de ruido).
- Sesgo hacia el PDB: entrenado con estructuras depositadas hasta diciembre de 2022 y agrupadas al 30 % de identidad; puede estar sesgado hacia familias proteicas sobrerrepresentadas.
- Riesgo de secuencias no plegables: como todo modelo de inverse folding, no garantiza que la secuencia diseñada se pliegue correctamente; requiere validación estructural y experimental.
- Idiomas y contexto de tokens: no aplica; no es un modelo de lenguaje y no procesa texto libre.
- Datos no disponibles: no se documentan benchmarks, cuantizaciones ni métricas de latencia, lo que limita la evaluación previa a su uso.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/ligandmpnn-noise010
- Variante noise005: https://huggingface.co/oteam/ligandmpnn-noise005
- Variante noise020: https://huggingface.co/oteam/ligandmpnn-noise020
- Variante noise030: https://huggingface.co/oteam/ligandmpnn-noise030
- Alias del modelo: https://huggingface.co/oteam/ligandmpnn
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/ligandmpnn
- Paper: https://doi.org/10.1038/s41592-025-02626-1
- Repositorio oficial LigandMPNN: https://github.com/dauparas/LigandMPNN
- Documentacion OFoldX: https://ofoldx.valtech.ai/
- Guia de pipelines: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- PDB: https://www.rcsb.org/
