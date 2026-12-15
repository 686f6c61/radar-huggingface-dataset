# oteam/grnade-v0.3.2-2state-all

## Resumen

gRNAde es un modelo de aprendizaje profundo geometrico para el diseno inverso de ARN (RNA inverse folding): dado el esqueleto tridimensional de una molecula de ARN y su estructura secundaria, predice la secuencia de nucleotidos que adoptara esa conformacion. Lo desarrollan Chaitanya K. Joshi y colaboradores, y esta ficha corresponde a una implementacion no oficial empaquetada por el equipo OFoldX bajo el identificador `oteam/grnade-v0.3.2-2state-all`.

La variante `2state-all` de la version v0.3.2 condiciona el diseno a dos conformaciones alineadas de la misma molecula de ARN, lo que permite generar secuencias compatibles con transiciones conformacionales (por ejemplo, estados abierto y cerrado de un riboswitch). El modelo combina un codificador basado en perceptrones vectoriales geometricos (GVP) con un decodificador autorregresivo de nucleotidos, y cuenta con aproximadamente 2,157 millones de parametros.

Es relevante en el contexto de diseno generativo de moleculas de ARN y biologia estructural computacional, donde los modelos de lenguaje generalistas no capturan la geometria 3D ni las restricciones de apareamiento de bases. La version v0.3.2 simplifica el grafo respecto a v1 eliminando los canales de secuencia y de pares de bases, usando unicamente geometria espacial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador GVP (geometric-vector perceptron) con decodificador autorregresivo de nucleotidos |
| Parametros totales | 2.157.052 (2,157 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de ARN variable; no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Pipeline | other |
| Variante | v0.3.2, 2 estados (`all`) |
| Bloques codificador / decodificador | 4 / 4 |
| Tamano scalar/vector de nodo | 128 / 16 |
| Tamano scalar/vector de arista | 64 / 4 |
| Canales de arista de entrada | 131 |
| Descargas / likes | 11 / 0 |

## Arquitectura y entrenamiento

gRNAde emplea un codificador geometrico basado en GVP (geometric-vector perceptron) que procesa grafos de ARN con coordenadas 3D, seguido de un decodificador autorregresivo que genera la secuencia de nucleotidos posicion a posicion. En la version v0.3.2, el grafo de entrada utiliza unicamente geometria espacial, sin canales de secuencia ni de pares de bases (131 canales de arista frente a los 132 de v1, que si incorporaba orden de secuencia, pares de bases de estructura secundaria y geometria opcional de P, C4' y nitrogenos de base). La variante `2state-all` agrega un mecanismo de combinacion de dos conformaciones alineadas antes de predecir las identidades de los nucleotidos.

El entrenamiento se realiza mediante recuperacion autorregresiva de secuencia de ARN a partir del contexto estructural, con un valor de label smoothing de 0,05. Los datos provienen del conjunto RNASolo de los autores, con estructuras de ARN del Protein Data Bank a resolucion de 4 A o mejor y fecha de corte del 31 de octubre de 2023. No se documenta en la informacion disponible el numero total de tokens ni si hubo etapas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Diseno inverso de ARN: predice secuencias de nucleotidos a partir de esqueleto 3D y estructura secundaria en notacion dot-bracket.
- Diseno multi-conformacion: condiciona una unica secuencia a dos conformaciones alineadas de la misma molecula (variante `2state-all`).
- Generacion de multiples candidatos con control de temperatura y numero de candidatos.
- Puntuacion de secuencias disenadas mediante scores nombrados incluidos en el resultado.
- Seleccion de cadena o instancia de ARN mediante `instance_id` en estructuras con multiples instancias.
- Procesamiento de estructuras en formato mmCIF mediante `read_structure`.
- Integracion con la libreria `ofoldx` mediante pipeline `design`.
- No soporta tool calling, agentes, razonamiento textual ni capacidades multilingues: es un modelo especializado en biologia estructural.

## Casos de uso

- Diseno de riboswitches: la variante `2state-all` permite disenar una secuencia que adopte tanto la conformacion abierta como la cerrada, manteniendo la funcionalidad de conmutacion en respuesta a un ligando.
- Ingenieria de aptameros: dado el esqueleto 3D de un aptamero unido a su diana, el modelo propone secuencias candidatas compatibles con la geometria de union.
- Diseno de ARN no codificante con estructura secundaria definida: se introduce la estructura en dot-bracket y el pipeline genera secuencias que respetan los pares de bases especificados.
- Generacion de bibliotecas de candidatos para cribado experimental: con `num_candidates` y `temperature` se producen multiples secuencias por estructura para su posterior validacion in vitro.
- Rediseno de motivos estructurales conservados: a partir de una estructura cristalografica del PDB se generan variantes de secuencia que preservan el plegamiento.
- Integracion en pipelines de diseno computacional de ARN terapeutico: el modelo se usa como paso de inverse folding tras un paso de generacion de esqueleto (por ejemplo, con herramientas de diseno de estructura).
- Analisis de compatibilidad secuencia-estructura: los scores por candidato permiten priorizar disenos antes de sintetizarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (como recuperacion de secuencia, perplexidad o tasas de exito de diseno) para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,157 M de parametros en safetensors, la huella en precision completa ronda los 8-9 GB, y en cuantizacion de 16 bits aproximadamente 4-5 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano, cabe en GPU de consumo como RTX 3090 o RTX 4090, y en GPU de datacenter como A100 o H100.
- Cabe en consumer GPU: si, previsiblemente en RTX 3080/3090/4080/4090 y superiores, aunque no hay datos oficiales de memoria.
- Opciones de despliegue: libreria `ofoldx` (instalable con `pip install ofoldx`), pipeline `design`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| gRNAde v0.3.2 2state-all (este) | 2,157 M | 2 conformaciones + estructura secundaria | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v1 (`oteam/grnade`) | 2,157 M | 1 conformacion con canales de secuencia y pares de bases | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v0.3.2 1state-all | 2,157 M | 1 conformacion, geometria espacial | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v0.3.2 3state-all | 2,157 M | 3 conformaciones alineadas | AGPL-3.0 | Hugging Face (oteam) |

Todas las variantes comparten arquitectura (4 bloques de codificador y 4 de decodificador) y numero de parametros (2,157 M); difieren en el numero de estados conformacionales y en el tipo de grafo (`all`, `das`, `multi`). No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo original de gRNAde no la escribio ni la respalda; el repositorio oficial es `chaitjo/geometric-rna-design`.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos derivados requiere evaluar el cumplimiento de la licencia.
- Requiere que las conformaciones de entrada contengan la misma secuencia de ARN y esten alineadas; no se documenta el comportamiento ante desalineaciones.
- Depende de la libreria `ofoldx`, lo que limita la portabilidad frente a implementaciones estandar.
- No se han publicado benchmarks ni metricas de rendimiento para esta variante concreta, por lo que no es posible validar su calidad frente a v1 o frente a otras herramientas.
- El modelo es especifico de ARN y no procesa texto, imagenes ni audio; no debe evaluarse con criterios de modelos de lenguaje.
- Riesgo de sesgo derivado del conjunto de entrenamiento: estructuras del PDB a 4 A o mejor con corte de octubre de 2023, lo que puede infrarrepresentar clases estructurales poco depositadas.
- Numero de descargas y likes muy bajo (11 y 0), lo que sugiere poca validacion comunitaria.
- No se documentan cuantizaciones ni requisitos de memoria oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-2state-all
- Variante v1: https://huggingface.co/oteam/grnade
- Variante v1 con ODesign: https://huggingface.co/oteam/grnade-odesign
- Variante 1state-all: https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Variante 1state-das: https://huggingface.co/oteam/grnade-v0.3.2-1state-das
- Variante 1state-multi: https://huggingface.co/oteam/grnade-v0.3.2-1state-multi
- Variante 3state-all: https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Variante 3state-das: https://huggingface.co/oteam/grnade-v0.3.2-3state-das
- Variante 3state-multi: https://huggingface.co/oteam/grnade-v0.3.2-3state-multi
- Variante 5state-all: https://huggingface.co/oteam/grnade-v0.3.2-5state-all
- Variante 5state-das: https://huggingface.co/oteam/grnade-v0.3.2-5state-das
- Variante 5state-multi: https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Codigo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Paper original: https://arxiv.org/abs/2305.14749
- Paper bioRxiv: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
- Libreria ofoldx: https://ofoldx.valtech.ai/
