# oteam/esmfold2-experimental-fast-base300m-step1500k

## Resumen

ESMFold2 Experimental Fast Base 300M Step 1500k es un checkpoint de prediccion de estructura de proteinas todo-atomo publicado por el equipo OFoldX en Hugging Face (ID `oteam/esmfold2-experimental-fast-base300m-step1500k`). Se trata de una implementacion no oficial de ESMFold2, el modelo descrito en el articulo "Language Modeling Materializes a World Model of Protein Biology" del Biohub. La variante "experimental fast" se emplea dentro del flujo de diseno de binders proteicos, optimizando secuencias mediante gradientes y puntuando candidatos con predicciones de plegado.

El modelo combina un codificador de lenguaje de proteinas congelado (ESMC, en su version de 6B) con un tronco de plegado recurrente de 24 bloques y una cabeza de difusion que genera coordenadas atomicas. Los metadatos del Hub indican 171.244.258 parametros en los pesos almacenados y un tamano de repositorio de 4,7 GB, lo que sugiere que este checkpoint concreto ("base300m") no incluye el codificador ESMC-6B completo, sino la parte entrenable del tronco de plegado correspondiente al escalado de 300M.

Es relevante ahora porque forma parte de la familia de "scaling critics" intermedios (`step250k` a `step1500k`) que el equipo OFoldX libera para estudiar la escalabilidad del plegado y del diseno de binders. El checkpoint corresponde al paso 1500k de entrenamiento. La licencia AGPL-3.0 impone obligaciones copyleft relevantes para uso comercial. El modelo no esta pensado para generacion de texto ni para tareas de proposito general: su pipeline en el Hub es `other` y su dominio es exclusivamente biologico computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tronco de plegado recurrente condicionado por ESMC con cabeza de difusion para coordenadas atomicas (24 bloques en la variante fast) |
| Parametros totales | 171.244.258 (pesos almacenados en el Hub); la ficha del autor indica 6.531,003 M para la variante Experimental Fast incluyendo el codificador ESMC-6B congelado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de plegado de proteinas, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de secuencias de aminoacidos en notacion estandar) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2 utiliza un codificador de lenguaje de proteinas ESMC congelado (6B en las variantes completas) que suministra representaciones de secuencia a un tronco de plegado recurrente. La variante fast reduce el tronco a 24 bloques y elimina el condicionamiento por MSA, operando en modo single-sequence. Una cabeza de difusion genera las coordenadas atomicas y las cabezas de distograma y confianza puntuan la prediccion. Las dimensiones internas indicadas por el autor son: single 384, pair 256, atom 128, token 768, con 4 pasadas de tronco y 14 pasos de muestreo.

El entrenamiento se realiza en tres etapas progresivas con el tallo ESMC-6B congelado, generacion de coordenadas por difusion y cabezas de confianza supervisadas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. Este checkpoint concreto corresponde al paso 1500k de un escalado experimental de 300M, disenado para estudiar el comportamiento del plegado a distintas escalas de parametros.

## Capacidades

- Prediccion de estructura de proteinas todo-atomo (coordenadas atomicas por difusion).
- Prediccion en modo single-sequence (sin MSA) en la variante fast.
- Generacion de distogramas y valores de confianza asociados a la prediccion.
- Acepta tanto secuencias de proteinas en texto como estructuras en formato CIF.
- Soporta inversion diferenciable para el diseno de secuencias de binders proteicos (en el flujo experimental).
- Integracion con el pipeline `design` de OFoldX para optimizacion de secuencias de binder mediante gradientes y ranking de candidatos.
- Deteccion de anticuerpos y puntuacion de CDR mediante ANARCI (requiere el ejecutable `hmmscan` de HMMER en `PATH`).
- No soporta generation de texto, razonamiento, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- Prediccion rapida de estructuras de proteinas: dado un fichero CIF o una secuencia, el pipeline `fold` devuelve estructuras predichas con sus valores de confianza, util para cribar rapidamente candidatos antes de pasar a metodos de mayor coste.
- Diseno de binders proteicos: el pipeline `design` optimiza secuencias de binder con gradientes y clasifica candidatos por prediccion de plegado, siendo el modelo experimental fast el punto de partida para la optimizacion.
- Cribado de mutantes: al operar en modo single-sequence y con un tronco reducido de 24 bloques, permite evaluar rapidamente el impacto estructural de mutaciones puntuales sin requerir alineamientos multiples.
- Ingenieria de anticuerpos: la integracion con ANARCI y la puntuacion de CDR permite detectar regiones determinantes de complementariedad y evaluar su plegado en candidatos terapeuticos.
- Estudio de escalabilidad en investigacion: los checkpoints de los distintos pasos (250k a 1500k) para 300M y 600M permiten analizar curvas de aprendizaje del plegado y comparar frente a la variante completa de 48 bloques.
- Prototipado de pipelines de biologia estructural: servir de componente rapido en entornos de investigacion donde no se dispone de GPU de gran memoria para el modelo completo de 48 bloques con MSA.
- Analisis de confianza estructural: los valores de confianza devueltos por el pipeline sirven para filtrar predicciones dudosas antes de validacion experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 4,7 GB (pesos safetensors), pero el pipeline `fold` necesita ademas el checkpoint ESMC-6B congelado, que se descarga a traves de la cache de Hugging Face y anade requisitos de memoria no detallados.
- GPU recomendadas: no disponibles. Dado el uso de ESMC-6B congelado en el pipeline estandar, previsiblemente se requieren GPUs con memoria suficiente para cargar 6B parametros; las cifras concretas no estan publicadas para este checkpoint.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: uso mediante la libreria `ofoldx` (`pip install ofoldx`) con los pipelines `fold` y `design`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son propios de modelos de texto.
- Latencia y throughput: no disponibles. El autor informa de 51,208 GFLOPs y 25,591 GMACs por pase directo para la variante completa de 48 bloques con ESMC-6B, pero no para este checkpoint de la variante fast.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 Experimental Fast base300m step1500k | 171,2 M en pesos (6.531 M con ESMC-6B incluido segun ficha) | No aplica | No disponible | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Experimental Fast base600m step1500k | No disponible | No aplica | No disponible | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Fast | 6.533,862 M (incluye ESMC-6B) | No aplica | No disponible | No disponible | Hugging Face (oteam/esmfold2-fast) |
| ESMFold2 (completo, 48 bloques) | 6.579,881 M (incluye ESMC-6B) | No aplica | 51,208 GFLOPs, 25,591 GMACs por pase | No disponible | Hugging Face (oteam/esmfold2) |
| ESMFold2 Experimental (binder design) | 6.577,468 M (incluye ESMC-6B) | No aplica | No disponible | No disponible | Hugging Face (oteam/esmfold2-experimental) |

## Limitaciones y advertencias

- Es una implementacion no oficial: la model card indica explicitamente que el equipo de Biohub que publico ESMFold2 no escribio la ficha, sino el equipo OFoldX.
- Es un checkpoint experimental de escalado (paso 1500k de una serie de 300M): no representa el modelo de produccion ni la mejor configuracion disponible de la familia.
- Licencia AGPL-3.0: impone obligaciones de distribucion del codigo fuente derivado, lo que puede ser incompatible con despliegues comerciales cerrados o servicios gestionados sin liberar el codigo.
- Dependencia de la libreria `ofoldx` y, para el pipeline estandar, del checkpoint ESMC-6B de MultiMolecule descargado a traves de la cache de Hugging Face.
- El pipeline `design` requiere ANARCI y el ejecutable `hmmscan` de HMMER en `PATH`, lo que anade dependencias externas fuera de Python.
- No hay resultados de benchmarks publicados para este checkpoint concreto: no se puede evaluar su precision frente a alternativas sin validacion propia.
- No se documenta cuantizacion ni formato GGUF, por lo que el despliegue queda atado a la libreria original y sus formatos safetensors.
- Posible sesgo derivado de los datos de entrenamiento de ESMC y del conjunto usado para el tronco de plegado, no documentado en la informacion disponible.
- No es un modelo de proposito general: no genera texto, no hace razonamiento simboIico y sus salidas son coordenadas atomicas y puntuaciones de confianza, por lo que cualquier uso fuera del dominio estructural no tiene soporte.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base300m-step1500k
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Articulo de referencia: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial de ESMFold2: https://github.com/Biohub/esm
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante fast: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental (binder design): https://huggingface.co/oteam/esmfold2-experimental
- Variante experimental fast: https://huggingface.co/oteam/esmfold2-experimental-fast
- Resto de checkpoints de la serie: `oteam/esmfold2-experimental-fast-base300m-step{250k,500k,750k,1000k}` y `oteam/esmfold2-experimental-fast-base600m-step{250k,500k,750k,1000k,1500k}`
