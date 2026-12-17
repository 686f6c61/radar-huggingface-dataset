# oteam/grnade-v0.3.2-1state-multi

## Resumen

gRNAde es un modelo de aprendizaje profundo geometrico disenado para el diseno inverso de ARN (RNA inverse folding): dado el esqueleto tridimensional de una molecula de ARN, predice secuencias de nucleotidos compatibles con esa estructura. La implementacion original fue desarrollada por Chaitanya K. Joshi y colaboradores (Universidad de Cambridge), y esta variante concreta (`oteam/grnade-v0.3.2-1state-multi`) es una implementacion no oficial publicada por el equipo OFoldX dentro de su libreria `ofoldx`.

El modelo emplea un codificador de perceptron vectorial geometrico (GVP) de 4 bloques y un decodificador autorregresivo de nucleotidos de 4 bloques, con 2,157 millones de parametros en total. La variante `1state-multi` corresponde a la version v0.3.2 del grafo, que utiliza geometria espacial sin canales de secuencia ni de pares de bases en las aristas (131 canales de entrada frente a los 132 de v1), y esta configurada para condicionar el diseno a una conformacion de referencia con contexto multiestado.

Es relevante porque el diseno de ARN es un cuello de botella en biologia sintetica y desarrollo de farmacos de ARN, y gRNAde ofrece una via generativa rapida frente a metodos de optimizacion clasicos. El modelo se distribuye bajo licencia AGPL-3.0, con pesos en formato safetensors y dependencia de la libreria `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GVP encoder (4 bloques) + decoder autorregresivo de nucleotidos (4 bloques) |
| Parametros totales | 2.157.052 (2,157 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamano de nodo (escalar / vector) | 128 / 16 |
| Tamano de arista (escalar / vector) | 64 / 4 |
| Canales de entrada de arista | 131 (v0.3.2) |
| Libreria | ofoldx |
| Pipeline | other |

## Arquitectura y entrenamiento

gRNAde combina un codificador GVP que procesa grafos geometricos de ARN con un decodificador autorregresivo que genera la secuencia de nucleotidos posicion a posicion. El grafo de la version v0.3.2 emplea geometria espacial pura (sin canales de secuencia ni de pares de bases en las aristas), a diferencia de v1, que incorporaba orden de secuencia, pares de bases de estructura secundaria y geometria opcional de P, C4' y nitrogenos de base. En la variante `1state-multi`, el codificador fusiona una o mas conformaciones alineadas antes de predecir las identidades de los nucleotidos; la primera conformacion actua como objetivo de diseno y las posteriores aportan contexto estructural.

El entrenamiento se realizo sobre el dataset RNASolo de los autores originales, que contiene estructuras de ARN del Protein Data Bank con resolucion de 4 A o mejor y fecha de corte del 31 de octubre de 2023. El procedimiento es recuperacion autorregresiva de secuencia a partir de contexto estructural, con un valor de label smoothing de 0.05. OFoldX proporciona `GrnadeLoss` para entrenamiento y ajuste fino. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Diseno inverso de ARN: predice secuencias de nucleotidos a partir de esqueletos tridimensionales.
- Condicionamiento multiestado: permite disenar una secuencia a partir de una o varias conformaciones alineadas de la misma molecula.
- Integracion de estructura secundaria: acepta cadenas dot-bracket para guiar el diseno.
- Generacion de multiples candidatos con control de temperatura (`num_candidates`, `temperature`).
- Puntuacion de secuencias disenadas mediante scores con nombre en el resultado.
- Soporte de cadenas multiples mediante `instance_id`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni capacidades linguisticas o multimodales.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Diseno de riboswitches sinteticos: el modelo puede generar secuencias compatibles con un esqueleto tridimensional y una estructura secundaria definida en dot-bracket, lo que permite explorar variantes funcionales de forma rapida antes de la validacion experimental.
- Ingenieria de aptameros: dada la estructura 3D de un aptamero unido a su ligando, gRNAde propone secuencias candidatas que preservan la geometria del sitio de union, acelerando el cribado de variantes.
- Diseno de ARN con cambio conformacional: la variante `1state-multi` permite condicionar el diseno a varias conformaciones alineadas (por ejemplo, abierta y cerrada), util para riboswitches y sensores que alternan entre estados.
- Aumento de datos para entrenamiento de modelos biologicos: las secuencias generadas pueden servir como datos sinteticos para preentrenar o aumentar modelos de prediccion de estructura de ARN.
- Optimizacion de candidatos terapeuticos de ARN: el pipeline admite multiples candidatos con control de temperatura, lo que permite generar un conjunto diverso de secuencias para evaluar estabilidad y expresion en laboratorio.
- Integracion en flujos de diseno computacional: al depender de la libreria `ofoldx` y aceptar estructuras en formato mmCIF, el modelo se puede encadenar con herramientas de prediccion de estructura y de evaluacion de scores en pipelines automatizados.
- Investigacion en diseno generativo geometrico: el modelo sirve como referencia para comparar enfoques de diseno inverso de ARN basados en GVP frente a metodos de optimizacion clasicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 2,157 M de parametros, una estimacion en precision completa rondaria los 8-9 GB, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamano de parametros es plausible en GPUs de consumo con suficiente VRAM, pero no se confirma.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`) mediante el pipeline `design`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gRNAde v0.3.2 1state-multi (este) | 2,157 M | no disponible | Diseno inverso de ARN multiestado | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v1 (oteam/grnade) | 2,157 M | no disponible | Diseno inverso de ARN | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v0.3.2 1state-all | 2,157 M | no disponible | Diseno inverso de ARN (variante de grafo) | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v0.3.2 3state-multi | 2,157 M | no disponible | Diseno inverso de ARN multiestado (3 estados) | AGPL-3.0 | Hugging Face (oteam) |

Las variantes difieren en el numero de estados estructurales condicionados (1, 2, 3 o 5) y en el tipo de grafo (`all`, `das` o `multi`), pero comparten arquitectura y numero de parametros. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo que desarrollo gRNAde no escribio esta model card; la mantiene OFoldX, por lo que puede haber divergencias respecto al modelo original.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de software derivado; es necesario revisar las implicaciones antes de integrarlo en productos propietarios.
- Riesgo de sesgo derivado de los datos: el entrenamiento usa estructuras del PDB con resolucion de 4 A o mejor y corte de octubre de 2023, lo que sesga el modelo hacia estructuras cristalograficas conocidas y puede limitar su generalizacion a conformaciones no representadas.
- Dependencia de la estructura de entrada: el modelo requiere un esqueleto 3D de calidad; errores en la estructura o en la cadena dot-bracket degradan el diseno.
- Restriccion de multiestado: las conformaciones deben contener la misma secuencia de ARN y estar alineadas; la primera es el objetivo de diseno.
- Uso biologico: las secuencias generadas son predicciones computacionales y requieren validacion experimental; no deben interpretarse como resultados funcionales garantizados.
- No es un modelo linguistico: no soporta generacion de texto, codigo, tool calling ni capacidades conversacionales.
- No se dispone de informacion sobre cuantizacion, latencia ni requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-1state-multi
- Variante v1: https://huggingface.co/oteam/grnade
- Variante ODesign: https://huggingface.co/oteam/grnade-odesign
- Variante 1state-all: https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Variante 1state-das: https://huggingface.co/oteam/grnade-v0.3.2-1state-das
- Variante 2state-all: https://huggingface.co/oteam/grnade-v0.3.2-2state-all
- Variante 3state-all: https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Variante 3state-das: https://huggingface.co/oteam/grnade-v0.3.2-3state-das
- Variante 3state-multi: https://huggingface.co/oteam/grnade-v0.3.2-3state-multi
- Variante 5state-all: https://huggingface.co/oteam/grnade-v0.3.2-5state-all
- Variante 5state-das: https://huggingface.co/oteam/grnade-v0.3.2-5state-das
- Variante 5state-multi: https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Paper original: https://arxiv.org/abs/2305.14749
- Paper 2025: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
