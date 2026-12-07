# SweetPatato/qwen3.5-0.8b-kawaii3d-h1s-e04

## Resumen

SweetPatato/qwen3.5-0.8b-kawaii3d-h1s-e04 es un adaptador LoRA (PEFT) construido sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario independiente SweetPatato y su proposito es especializar un modelo pequeno de 0,8 mil millones de parametros en la generacion de escenas 3D interactivas en formato HTML con Three.js, siguiendo una convencion propia denominada H1s v0.4. El adaptador tiene 6,39 millones de parametros entrenables (r=16, alpha=32) y se distribuye con licencia Apache 2.0.

El problema que aborda es concreto: conseguir que un modelo de muy bajo coste computacional genere codigo de escenas 3D animadas que se ejecuten correctamente en el navegador, reduciendo el tamano de salida respecto a los ficheros HTML monoliticos habituales. Segun la model card, el adaptador pasa de un 0 % de escenas validas en el modelo base a un 62,5 % de escenas completas validas en un conjunto de evaluacion de 8 escenas estratificadas, con una media de 35 mallas 3D renderizadas por escena y unos 2.277 tokens por escena.

Es relevante ahora porque demuestra que el ajuste fino con LoRA sobre modelos por debajo de los 1.000 millones de parametros puede resolver tareas de generacion de codigo estructurado con una calidad medible y verificable en navegador, a un coste de entrenamiento muy bajo (358 pasos en una NVIDIA L4). No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el modelo base Qwen3.5-0.8B no aparece documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-0.8B |
| Parametros totales | 0,8 mil millones (modelo base) + 6,39 M entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales, no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con 6,39 millones de parametros entrenables, aplicado sobre los pesos frescos del modelo base Qwen/Qwen3.5-0.8B (referido como M0 en la model card). El entrenamiento se realizo durante 3 epocas (358 pasos) en una NVIDIA L4 con BF16 y Triton, sobre el dataset SweetPatato/fable-kawaii-3d-h1s-gold159.

El dataset consta de 159 escenas semanticas H1s v0.4 verificadas con Playwright y 954 filas de etapas que incluyen memoria de escena y recuperacion de recetas. La innovacion tecnica principal no esta en la arquitectura del modelo, sino en el pipeline de datos: la verificacion automatica en navegador con Playwright garantiza que las escenas de entrenamiento se ejecutan correctamente, y la estructura por etapas con memoria de escena y recuperacion de recetas condiciona la generacion. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de codigo HTML y JavaScript con Three.js para escenas 3D animadas.
- Generacion de escenas 3D siguiendo la convencion H1s v0.4 con memoria de escena y recuperacion de recetas.
- Produccion de salidas compactas: media de 2.277 tokens por escena, aproximadamente 5,5 veces menor que un HTML monolitico de 12.600 tokens.
- Generacion de multiples mallas 3D por escena (media de 35,0 mallas, 210 mallas heroe en el conjunto de evaluacion).
- Razonamiento de multiples pasos para estructurar una escena en etapas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado rapido de escenas 3D web: el modelo genera codigo Three.js ejecutable en navegador, lo que permite a disenadores y desarrolladores obtener un primer borrador de escena animada sin escribir el codigo manualmente.
- Generacion de escenas kawaii para videojuegos indie: el ajuste sobre un dataset de estetica kawaii lo hace adecuado para producir escenas con estilo coherente en estudios pequenos con presupuesto limitado.
- Educacion en graficos 3D: el modelo puede usarse como generador de ejemplos didacticos de escenas Three.js compactas (unos 2.277 tokens), faciles de leer y modificar por estudiantes.
- Automatizacion de contenido 3D para demos comerciales: al ejecutarse en navegador y validarse con Playwright, las escenas generadas pueden integrarse en pipelines de pruebas automatizadas antes de publicarse.
- Generacion de escenas bajo demanda en entornos con recursos limitados: al ser un modelo de 0,8 mil millones de parametros con adaptador de 6,39 M, puede desplegarse en hardware modesto para generar escenas en lote.
- Base para investigacion en generacion de codigo estructurado: sirve como punto de partida para estudiar como el ajuste fino LoRA sobre modelos pequenos mejora tareas de generacion de codigo verificable en navegador.
- Iteracion de escenas con memoria: la memoria de escena y la recuperacion de recetas del dataset permiten escenarios de refinamiento incremental de una escena existente.

## Benchmarks y rendimiento

Resultados en el conjunto held-out dev_mini (8 escenas estratificadas, niveles L1-L4), segun la model card:

| Metrica | Resultado |
|---|---|
| Ejecucion valida en navegador | 8 / 8 (100 %) |
| Escena completa estricta h1_valid | 5 / 8 (62,5 %) |
| Escenas validas en el modelo base (M0 H0) | 0 % |
| Escenas validas en iteraciones previas (M1 E01, M0 H1s, E02, E03) | 0 % |
| Mallas 3D renderizadas totales | 280 (210 mallas heroe) |
| Media de mallas por escena | 35,0 |
| Media de tokens por escena animada | 2.277 |
| Reduccion frente a HTML monolitico (12.600 tokens) | ~5,5x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 0,8 mil millones de parametros en BF16 se situa en torno a 1,6 GB solo de pesos, mas el adaptador de 6,39 M parametros (unos 13 MB en BF16) y la memoria de activaciones y contexto.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L4; para inferencia son suficientes GPUs consumer modernas, aunque no se confirma en la informacion disponible.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se detalla en la model card.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3.5-0.8B con librerias compatibles (transformers + peft); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-kawaii3d-h1s-e04 | 0,8 B base + 6,39 M adaptador | no disponible | 62,5 % escenas validas (dev_mini propio) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | 0 % escenas validas en la misma prueba | no disponible | Hugging Face |
| Alternativas de generacion de escenas 3D con LLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: el adaptador esta especializado en escenas kawaii 3D en Three.js con la convencion H1s v0.4; su rendimiento fuera de ese dominio no esta documentado y previsiblemente sera pobre.
- Tasa de exito parcial: solo el 62,5 % de las escenas del conjunto dev_mini superan la validacion estricta de escena completa, aunque el 100 % se ejecuta en navegador.
- Conjunto de evaluacion muy pequeno: 8 escenas estratificadas, insuficiente para extrapolar a produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el dataset de estetica kawaii puede introducir sesgos de estilo.
- Riesgo de alucinacion: no evaluado en la model card; al generar codigo, puede producir APIs o estructuras inexistentes que fallen en ejecucion.
- Limitaciones de contexto e idioma: no documentadas; el modelo base Qwen3.5-0.8B no aparece descrito en la informacion disponible.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-0.8B, no confirmada en la informacion disponible.
- Dependencia del pipeline de validacion: los resultados se obtuvieron con verificacion Playwright; sin ese pipeline, la calidad percibida puede ser menor.

## Enlaces

- Hugging Face: https://huggingface.co/SweetPatato/qwen3.5-0.8b-kawaii3d-h1s-e04
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SweetPatato/fable-kawaii-3d-h1s-gold159
- Curva de escalado (imagen en el repo): e04_scaling_curve.png
- Curva de perdida de entrenamiento (imagen en el repo): e04_loss_curve.png
