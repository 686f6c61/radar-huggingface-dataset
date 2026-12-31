# oteam/grnade-v0.3.2-1state-multi

## Resumen

gRNAde es un modelo de aprendizaje profundo geometrico para el diseno inverso de ARN (RNA inverse folding): dada una o varias conformaciones 3D de un esqueleto de ARN, predice secuencias de nucleotidos compatibles con esa estructura. La implementacion original procede de Chaitanya K. Joshi y colaboradores (paper arXiv:2305.14749 y su extension bioRxiv de 2025, "Generative inverse design of RNA structure and function with gRNAde"); esta ficha corresponde a una implementacion no oficial publicada por el equipo OFoldX bajo el identificador `oteam/grnade-v0.3.2-1state-multi`.

La variante v0.3.2-1state-multi usa un encoder de perceptron vectorial geometrico (GVP) que combina una o varias conformaciones alineadas antes de decodificar la secuencia con un decoder autorregresivo de nucleotidos. Frente a la v1, el grafo de la v0.3.2 emplea vecinos mas cercanos en 3D con codificaciones posicionales de distancia y desplazamiento de esqueleto, sin aristas explicitas de pares de bases. Es relevante porque permite disenar secuencias que se pliegan en una estructura objetivo y, en esta variante, que sean compatibles con varios estados conformacionales simultaneamente, un problema central en el diseno de riboswitches y ARN funcional.

El modelo es muy pequeno (2,157 millones de parametros, es decir ~2,16 M) y esta pensado para ejecutarse en CPU o GPU modesta dentro de pipelines bioinformaticos, no como modelo de lenguaje de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder GVP multi-conformacion (4 bloques) + decoder autorregresivo de nucleotidos (4 bloques) |
| Parametros totales | 2.157.052 (~2,16 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por el numero de nucleotidos de la cadena de ARN de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biologico; alfabeto de nucleotidos A, C, G, U) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Pipeline | other (diseno de secuencia de ARN) |
| Representacion de backbone | Tres cuentas: P, C4' y N1/N9 |
| Dimensiones nodo / arista | 128 escalar / 16 vectorial; 64 escalar / 4 vectorial |
| Canales de arista de entrada | 131 |
| FLOPs / MACs | 0,009006 G / 0,004482 G (estimacion de un forward con el ejemplo sintetico de la API) |
| Tamano del repositorio | 0,0 GB (según metadatos del Hub) |
| Descargas / likes | 27 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura gRNAde: un encoder de red neuronal geometrica basado en GVP (geometric-vector perceptron) que procesa grafos de ARN con representacion de tres cuentas por nucleotido (P, C4' y N1/N9). En la version v0.3.2 el grafo se construye con aristas de vecinos mas cercanos en 3D, acompanadas de codificaciones posicionales de distancia y de desplazamiento a lo largo del esqueleto, y sin aristas explicitas de pares de bases (a diferencia de la v1, que combina aristas 1D de orden de backbone, 2D de estructura secundaria y pseudoknots, y aristas 3D opcionales). El encoder tiene 4 bloques y el decoder autorregresivo otros 4, con dimensiones de nodo 128/16 y de arista 64/4.

En la variante `multi`, el encoder agrega una o varias conformaciones alineadas de la misma secuencia de ARN antes de predecir las identidades de los nucleotidos; la primera conformacion actua como objetivo de diseno y las siguientes aportan contexto estructural. El numero de estados que da nombre a la variante (`1state`) indica cuantas conformaciones se usan como entrada en el entrenamiento o inferencia de esta version concreta.

Los detalles de entrenamiento (numero de tokens o estructuras, composicion del dataset, uso de RLHF/DPO o tecnicas de refuerzo) no estan disponibles en la informacion proporcionada: la model card se interrumpe en la seccion "Training Details". Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Diseno inverso de ARN: genera secuencias de nucleotidos compatibles con una estructura 3D de esqueleto dada.
- Diseno condicionado a estructura secundaria: acepta una cadena dot-bracket que cubre la cadena de ARN seleccionada.
- Diseno multi-conformacion: condiciona una unica secuencia a varias conformaciones alineadas de la misma molecula (por ejemplo, estados abierto y cerrado).
- Generacion de multiples candidatos con control de temperatura (`num_candidates`, `temperature`).
- Puntuacion de secuencias candidatas: cada candidato incluye puntuaciones con nombre y registros de diseno en `result.records`.
- Seleccion de instancia: parametro `instance_id` para estructuras con varias instancias de ARN.
- Capacidades de lenguaje natural, codigo, matematicas, vision, tool calling, agentes o razonamiento multi-paso: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Diseno de riboswitches: usando la variante multi-conformacion, se puede disenar una secuencia que adopte tanto la conformacion abierta como la cerrada de un aptamero, de modo que la molecula mantenga la conmutacion conformacional necesaria para su funcion regulatoria.
- Diseno de aptameros y sensores de ARN: partiendo de una estructura 3D objetivo (por ejemplo, un bolsillo de union a ligando) se generan candidatos de secuencia y se puntuan para priorizar los que mejor encajan con el esqueleto.
- Ingenieria de ARN no codificante funcional: para ARN con estructura secundaria conocida (dot-bracket), el modelo propone secuencias que preservan los motivos de pares de bases y pseudoknots documentados en la estructura objetivo.
- Aumento de datos para entrenamiento de modelos de ARN: generar secuencias compatibles con estructuras resueltas experimentalmente amplia el conjunto de pares estructura-secuencia disponible para otros modelos.
- Filtrado previo en pipelines de diseno de vacunas de ARN o terapeuticos de ARN: el modelo actua como generador de candidatos que despues se validan con predictores de plegamiento (por ejemplo, AlphaFold 3 o modelos de estructura secundaria) antes de sintesis.
- Integracion en flujos de trabajo bioinformaticos via `ofoldx`: al ser un modelo de ~2,16 M de parametros, puede ejecutarse en CPU dentro de un pipeline de Python que lea ficheros mmCIF y devuelva candidatos con puntuaciones, sin necesidad de GPU dedicada.
- Diseno de ARN con restricciones de estructura secundaria en estudios de evolucion: comparar secuencias generadas con secuencias naturales para analizar la degeneracion del mapa estructura-secuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye estimaciones de coste computacional (FLOPs y MACs) para un forward con una entrada sintetica pequena, no metricas de calidad de diseno (como recovery de secuencia nativa o diversity score).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en precision completa (2,16 M de parametros en safetensors); el cuello de botella es la memoria para grafos de estructuras grandes, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 3060 o superior es mas que suficiente, y una GPU integrada o CPU es viable.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y en CPU.
- Opciones de despliegue: la libreria `ofoldx` (instalable con `pip install ofoldx`) expone `ofoldx.pipeline("design", model="oteam/grnade")`. No se documentan otros backends (vLLM, llama.cpp, Ollama, TGI) porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. Las estimaciones de FLOPs (0,009006 G) y MACs (0,004482 G) corresponden a un ejemplo sintetico pequeno y no permiten extrapolar latencias reales sobre estructuras de ARN completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gRNAde v0.3.2-1state-multi (este) | 2,157 M | 1 conformacion (`multi`) + estructura secundaria | Diseno inverso de ARN multi-conformacion | AGPL-3.0 | Hugging Face (`oteam/grnade-v0.3.2-1state-multi`) |
| gRNAde v1 (`oteam/grnade`) | 2,157 M | Grafo con aristas 1D, 2D y 3D | Diseno inverso de ARN | AGPL-3.0 | Hugging Face (`oteam/grnade`) |
| gRNAde v0.3.2-3state-multi (`oteam/grnade-v0.3.2-3state-multi`) | 2,157 M | 3 conformaciones (`multi`) | Diseno inverso de ARN multi-conformacion | AGPL-3.0 | Hugging Face |
| gRNAde v0.3.2-1state-all (`oteam/grnade-v0.3.2-1state-all`) | 2,157 M | 1 conformacion (`all`) | Diseno inverso de ARN | AGPL-3.0 | Hugging Face |

Todas las variantes comparten arquitectura y numero de parametros (2,157 M); las diferencias estan en el numero de estados conformacionales (1, 2, 3 o 5) y en el conjunto de datos de entrenamiento (`all`, `das` o `multi`). No se dispone de datos de rendimiento comparativo entre variantes en la informacion proporcionada. No se han identificado en la informacion disponible otros modelos comparables de diseno inverso de ARN.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo original de gRNAde no la escribio; el repositorio oficial es `chaitjo/geometric-rna-design`. Cualquier discrepancia con el modelo original debe verificarse contra ese repositorio.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos o servicios en red puede obligar a liberar el codigo fuente derivado. Revisar implicaciones legales antes de integrarlo en produccion.
- Riesgo de alucinacion estructural: como todo modelo generativo de secuencias, puede producir secuencias que no se pliegan en la estructura objetivo; las puntuaciones del modelo no sustituyen la validacion experimental o con predictores de estructura independientes.
- Dependencia de la alineacion: en el modo multi-conformacion, las conformaciones deben contener la misma secuencia de ARN y estar alineadas; una alineacion incorrecta degrada el diseno.
- Entrada limitada a la cadena seleccionada: la cadena dot-bracket debe cubrir la cadena de ARN elegida; en estructuras con varias instancias es obligatorio usar `instance_id`.
- Sin datos de entrenamiento documentados en esta ficha: la seccion de entrenamiento de la model card esta truncada, por lo que no se puede evaluar la composicion del dataset ni posibles sesgos hacia estructuras sobrerrepresentadas.
- Idiomas: no aplica; el modelo solo maneja el alfabeto de nucleotidos de ARN.
- Dependencia de la libreria `ofoldx`: los pesos no son directamente utilizables sin esa libreria; no se documenta compatibilidad con otros frameworks.
- Uso en produccion: el numero de descargas (27) y la ausencia de benchmarks publicados sugieren que la variante es poco validada por la comunidad; se recomienda evaluacion propia antes de adoptarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-1state-multi
- Variante v1: https://huggingface.co/oteam/grnade
- Variante v1 con ODesign: https://huggingface.co/oteam/grnade-odesign
- Variante v0.3.2-1state-all: https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Variante v0.3.2-1state-das: https://huggingface.co/oteam/grnade-v0.3.2-1state-das
- Variante v0.3.2-2state-all: https://huggingface.co/oteam/grnade-v0.3.2-2state-all
- Variante v0.3.2-3state-all: https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Variante v0.3.2-3state-das: https://huggingface.co/oteam/grnade-v0.3.2-3state-das
- Variante v0.3.2-3state-multi: https://huggingface.co/oteam/grnade-v0.3.2-3state-multi
- Variante v0.3.2-5state-all: https://huggingface.co/oteam/grnade-v0.3.2-5state-all
- Variante v0.3.2-5state-das: https://huggingface.co/oteam/grnade-v0.3.2-5state-das
- Variante v0.3.2-5state-multi: https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Codigo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Paper original (arXiv:2305.14749): https://arxiv.org/abs/2305.14749
- Paper de 2025 en bioRxiv: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial de gRNAde: https://github.com/chaitjo/geometric-rna-design
- Documentacion de la libreria ofoldx: https://ofoldx.valtech.ai/
