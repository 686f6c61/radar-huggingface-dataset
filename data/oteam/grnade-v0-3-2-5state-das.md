# oteam/grnade-v0.3.2-5state-das

## Resumen

gRNAde es un modelo de aprendizaje profundo geométrico para el diseño inverso de secuencias de ARN (RNA inverse folding): dada una o varias conformaciones 3D de un esqueleto de ARN, predice una secuencia de nucleótidos compatible con esa estructura. La implementación original procede de Chaitanya K. Joshi et al. (arXiv:2305.14749), y esta variante concreta (`oteam/grnade-v0.3.2-5state-das`) es un port no oficial publicado por el equipo OFoldX dentro de su librería `ofoldx`.

La arquitectura combina un codificador de perceptrón vectorial geométrico (GVP) con un decodificador autorregresivo de nucleótidos. En esta versión v0.3.2 el grafo de entrada utiliza geometría espacial sin canales de secuencia ni de pares de bases, y el sufijo `5state` indica que está entrenada para condicionar el diseño sobre cinco conformaciones alineadas de la misma molécula de ARN. El sufijo `das` identifica una de las tres variantes de datos de entrenamiento (`all`, `das`, `multi`).

Con 2,157 millones de parámetros, es un modelo pequeño que puede ejecutarse en CPU o en GPU de consumo, orientado a investigación en biología computacional y diseño de ARN terapéutico o de nanomateriales. Su relevancia radica en que permite diseñar secuencias estables frente a múltiples estados conformacionales, un problema clave en el diseño de riboswitches y ARN con cambio conformacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador GVP (geometric vector perceptron) multi-conformación + decodificador autorregresivo de nucleótidos |
| Parametros totales | 2.157.052 (2,157 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la entrada es una estructura 3D de ARN, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Pipeline | other (RNA design / inverse folding) |
| Bloques de codificador / decodificador | 4 / 4 |
| Tamano escalar / vectorial de nodo | 128 / 16 |
| Tamano escalar / vectorial de arista | 64 / 4 |
| Canales de arista de entrada | 131 |

## Arquitectura y entrenamiento

gRNAde emplea un codificador GVP que procesa grafos geométricos derivados de coordenadas 3D del esqueleto de ARN. En la versión v0.3.2, el grafo utiliza únicamente geometría espacial (coordenadas atómicas) sin canales explícitos de orden de secuencia ni de pares de bases de estructura secundaria, a diferencia de la v1, que sí incorpora orden de secuencia, pares de bases de estructura secundaria y geometría opcional de P, C4' y nitrógenos de base (132 canales de arista frente a los 131 de v0.3.2). El decodificador es autorregresivo y genera la secuencia nucleótido a nucleótido condicionada por el contexto estructural.

El entrenamiento se realiza mediante recuperación autorregresiva de identidades de nucleótidos a partir del contexto estructural, con un valor de label smoothing de 0,05. Los datos de entrenamiento provienen del conjunto RNASolo de los autores originales, que contiene estructuras de ARN del Protein Data Bank con resolución de 4 Å o mejor y fecha de corte del 31 de octubre de 2023. La variante `5state` está entrenada para condicionar el diseño sobre cinco conformaciones alineadas de la misma secuencia de ARN; la primera conformación actúa como objetivo de diseño y las posteriores aportan contexto estructural.

## Capacidades

- Diseño inverso de secuencias de ARN a partir de una o varias conformaciones 3D del esqueleto.
- Condicionamiento multi-conformación: diseño de una secuencia compatible con hasta cinco estados conformacionales alineados de la misma molécula.
- Generación de múltiples candidatos de secuencia con control de temperatura de muestreo.
- Puntuación de secuencias diseñadas mediante métricas con nombre devueltas por el pipeline.
- Integración con estructuras en formato mmCIF mediante `ofoldx.io.read_structure`.
- Soporte de cadenas múltiples mediante el parámetro `instance_id`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Diseño de riboswitches: el modelo puede generar secuencias de ARN estables en varias conformaciones simultáneas (abierta y cerrada) gracias al condicionamiento `5state`, lo que permite diseñar interruptores de expresión génica.
- Diseño de ARN terapéutico: a partir de una estructura 3D objetivo, se generan candidatos de secuencia que se pliegan en la conformación deseada, útiles para aptámeros y ARN de interferencia.
- Diseño de nanomateriales de ARN: el pipeline acepta estructuras mmCIF y devuelve múltiples candidatos con puntuaciones, lo que facilita explorar variantes de motivos estructurales para origami de ARN.
- Análisis de estabilidad conformacional: al condicionar sobre varias conformaciones alineadas, se pueden evaluar secuencias que mantienen la función pese a cambios de estado.
- Integración en pipelines de biología computacional: la librería `ofoldx` expone `pipeline("design", model=...)` y `GrnadeLoss` para entrenamiento y ajuste fino, lo que permite incorporar el modelo a flujos de diseño automatizado.
- Filtrado y priorización de candidatos: las puntuaciones devueltas por candidato permiten ordenar secuencias generadas antes de validación experimental.
- Reproducción de experimentos académicos: al ser una implementación de la arquitectura publicada en arXiv:2305.14749, sirve para replicar resultados del artículo original en entornos con `ofoldx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (2,157 M de parámetros en float32 ocupan aproximadamente 8,6 MB de pesos; el consumo real depende del tamaño del grafo de la estructura de entrada).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX o incluso en CPU para estructuras de tamaño moderado.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gRNAde v0.3.2 5state das (este) | 2,157 M | 5 conformaciones 3D | Diseño inverso de ARN | AGPL-3.0 | Hugging Face (`oteam`) |
| gRNAde v1 (`oteam/grnade`) | 2,157 M | 1 conformación con secuencia y pares de bases | Diseño inverso de ARN | AGPL-3.0 | Hugging Face (`oteam`) |
| gRNAde v0.3.2 1state all | 2,157 M | 1 conformación | Diseño inverso de ARN | AGPL-3.0 | Hugging Face (`oteam`) |
| gRNAde oficial (`chaitjo/geometric-rna-design`) | 2,157 M | 1 o más conformaciones | Diseño inverso de ARN | no disponible | GitHub |

Las variantes comparten arquitectura y número de parámetros; difieren en el número de estados conformacionales de condicionamiento y en el conjunto de datos de entrenamiento (`all`, `das`, `multi`). No se dispone de datos de rendimiento comparativo entre variantes en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de gRNAde no escribió esta ficha y que se trata de una implementación de OFoldX; puede haber diferencias respecto al modelo oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere evaluar el cumplimiento de la licencia.
- Dependencia de la librería `ofoldx`: el modelo no es utilizable sin instalar esa librería, lo que limita la portabilidad.
- Requiere estructuras 3D de ARN de calidad: la entrada debe ser un fichero mmCIF con coordenadas del esqueleto; estructuras de baja resolución o incompletas pueden degradar el diseño.
- En la variante v0.3.2 el grafo no incluye canales de secuencia ni de pares de bases, por lo que no se aprovecha información de estructura secundaria explícita.
- Las conformaciones múltiples deben contener la misma secuencia de ARN y estar alineadas; el incumplimiento de este requisito invalida el condicionamiento.
- Riesgo de secuencias no funcionales: como todo modelo de diseño inverso, las secuencias generadas requieren validación experimental; no hay garantía de plegamiento ni de función biológica.
- Sin datos de sesgo ni de evaluación de robustez publicados en la información disponible.
- El modelo no es un modelo de lenguaje: no soporta generación de texto, código, matemáticas, visión ni conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-5state-das
- Variante v1: https://huggingface.co/oteam/grnade
- Variante v1 con ODesign: https://huggingface.co/oteam/grnade-odesign
- Variante 1state all: https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Variante 1state das: https://huggingface.co/oteam/grnade-v0.3.2-1state-das
- Variante 1state multi: https://huggingface.co/oteam/grnade-v0.3.2-1state-multi
- Variante 2state all: https://huggingface.co/oteam/grnade-v0.3.2-2state-all
- Variante 3state all: https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Variante 3state das: https://huggingface.co/oteam/grnade-v0.3.2-3state-das
- Variante 3state multi: https://huggingface.co/oteam/grnade-v0.3.2-3state-multi
- Variante 5state all: https://huggingface.co/oteam/grnade-v0.3.2-5state-all
- Variante 5state multi: https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Codigo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Repositorio oficial de gRNAde: https://github.com/chaitjo/geometric-rna-design
- Paper original: https://arxiv.org/abs/2305.14749
- Preprint sobre diseno generativo: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
- Libreria ofoldx: https://ofoldx.valtech.ai/
