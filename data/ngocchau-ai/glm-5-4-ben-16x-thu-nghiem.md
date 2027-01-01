# ngocchau-ai/GLM-5.4-BEN-16x-thu-nghiem

## Resumen

GLM-5.4-BEN-16x-thu-nghiem es una version comprimida con perdida (lossy) del modelo zai-org/GLM-5.4, publicado por el usuario ngocchau-ai como experimento para medir hasta donde llega su proceso de compresion sobre un modelo de escala muy grande. Se distribuye como un conjunto de 76 ficheros GGUF que suman 93,5 GB, lo que supone una reduccion de aproximadamente 8,3 veces frente a la descarga oficial de Z.AI (unos 780 GB en 8 bits) y de unas 16 veces frente al mismo modelo almacenado en 16 bits (unos 1.508 GB), de ahi el sufijo "16x". El modelo base tiene alrededor de 754.000 millones de parametros.

No es una publicacion oficial de Z.AI ni cuenta con su respaldo, y el propio autor la etiqueta como experimental. La inferencia no funciona con llama.cpp, Ollama ni LM Studio estandar: requiere el binario incluido en el repositorio (GLM-5.4-BEN-linux.tar.xz) y un programa de escritorio Linux de 64 bits con AVX2, SSD NVMe y preferiblemente 24 GB de RAM. El rendimiento es de segundos por token (9-13 s/token en la configuracion por defecto), con 2-12 minutos hasta el primer token, lo que la sitúa fuera de cualquier escenario de produccion interactiva.

Aun asi, el modelo resulta relevante como referencia metodologica: documenta de forma explicita la relacion entre ratio de compresion, perdida de calidad medida como divergencia KL (0,43 en tokens generados; 0,84 en todos los tokens) y degradacion en preguntas de conocimiento (47/60 frente a 57/59 de la variante 12x), con un coste de inferencia extremadamente bajo en GPU (no necesita GPU). Las etiquetas multilingues y el contexto no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); detalles no disponibles |
| Parametros totales | ~754.000 millones (modelo base GLM-5.4); parametros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF comprimido con perdida; esquema de cuantizacion especifico no disponible |
| Idiomas soportados | no disponible |
| Licencia | glm-5.4-license (Copyright (c) 2026 Z.AI), aplicable tambien a los ficheros modificados; ver clausula 2 para uso como servicio |
| Formato de pesos | GGUF (76 ficheros, 93,5 GB / 93.465.680.096 bytes), verificables con SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del zai-org/GLM-5.4, un modelo MoE de aproximadamente 754.000 millones de parametros. No se aportan detalles sobre la arquitectura interna del base (numero de expertos activos, dimensiones, tipo de atencion) ni sobre el dataset de entrenamiento o el proceso de alineamiento (RLHF/DPO). Lo que el autor documenta es la transformacion aplicada: conversion a GGUF y compresion con perdida, es decir, los pesos no son los originales de Z.AI y no se preserva la calidad del modelo fuente.

La innovacion principal es el propio metodo de compresion (etiquetado "BEN" y "16x") y el programa de inferencia que lo acompana, un fork modificado de llama.cpp bajo licencia MIT publicado como parche (Apache-2.0). Ese programa implementa asignacion configurable de RAM a expertos (`--expert-ram`, con valores probados de 2, 4, 8 y 17 GB) y una opcion experimental `--expert-reuse 0.3` que prioriza expertos ya residentes en memoria para reducir lecturas de disco; el autor reporta una mejora de 8,0-8,7 a 4,7-5,4 segundos por token (aproximadamente 1,7 veces mas rapido) en tres servidores gratuitos, con 47/57 aciertos frente a 46/57 sin la opcion.

## Capacidades

- Generacion de texto: es la unica tarea declarada en la pipeline tag (`text-generation`).
- Preguntas de conocimiento: el autor reporta 47 de 60 respuestas correctas en preguntas cortas de conocimiento (frente a 57 de 59 en la variante 12x).
- Matematicas: 22 de 22 respuestas correctas entre las que llegaron a completarse dentro del limite de tiempo.
- Codigo Python: 6 de 6 respuestas correctas entre las que se completaron; otras 36 respuestas quedaron truncadas por el limite de tiempo.
- Razonamiento de multiples pasos: no disponible (no se documenta).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Capacidades de agente: no disponible (no se documenta).
- Multilingues: no disponible. La documentacion del autor esta en vietnamita e ingles, pero no se especifican los idiomas que comprende el modelo.
- Capacidades especiales: no se documentan modos de razonamiento ni capacidades multimodales.

## Casos de uso

- Experimentacion sobre compresion de modelos: este repositorio sirve como banco de pruebas para medir la degradacion (KL y cuestionarios) de una compresion agresiva a 93,5 GB frente a una variante menos agresiva (12x) del mismo modelo base.
- Investigacion academica con recursos limitados: permite cargar un modelo de la clase de 700B parametros en un servidor con 20-30 GB de RAM y CPU con AVX2, sin GPU, gracias al streaming desde SSD NVMe.
- Evaluacion de politicas de offloading disco-RAM: las opciones `--expert-ram` y `--expert-reuse` sirven para estudiar el compromiso entre memoria residente y velocidad de generacion en arquitecturas MoE con expertos dispersos.
- Generacion de texto offline en entornos regulados: al no requerir GPU ni servicios en la nube, se puede desplegar en un puesto Linux aislado para tareas de texto por lotes (traduccion, resumen) donde el tiempo no sea critico y se toleren respuestas con ruido.
- Referencia para desarrolladores de runtimes GGUF: el patch sobre llama.cpp (Apache-2.0) puede estudiarse para implementar estrategias equivalentes de gestion de expertos en otros modelos MoE.
- Validacion y verificacion de integridad de descargas: el metodo de publicacion con SHA256SUMS y 76 fragmentos GGUF es un ejemplo practico de distribucion de modelos muy grandes para replicar en infraestructuras con ancho de banda limitado.

## Benchmarks y rendimiento

| Metrica | GLM-5.4-BEN-16x | Referencia (variante 12x) |
|---|---|---|
| Divergencia KL, tokens generados (menor es mejor) | 0,43 | ~0,30 (aprox. 42% menos) |
| Divergencia KL, todos los tokens | 0,84 | no disponible |
| Preguntas cortas de conocimiento | 47/60 | 57/59 |
| Matematicas (respuestas completas) | 22/22 | no disponible |
| Python (respuestas completas) | 6/6 | no disponible |
| Respuestas truncadas por limite de tiempo | 36 | no disponible |

Velocidad y memoria (servidor Xeon 2,2 GHz, 4 hilos, 34 GB RAM, SSD NVMe):

| Configuracion | RAM usada por el programa | Segundos por token |
|---|---|---|
| Por defecto (17 GB para expertos) | 29,8 GB | 9-13 |
| `--expert-ram 8` | 20,4 GB | 21 |
| `--expert-ram 4` | 16,3 GB | 15 |
| `--expert-ram 2` | 14,3 GB | 13 |
| `--expert-reuse 0.3` (programa v2) | no disponible | 4,7-5,4 (frente a 8,0-8,7 sin la opcion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecutarse en CPU con streaming desde disco. No se documenta soporte GPU.
- CPU: 64 bits con AVX2. Las mediciones se hicieron en un Xeon a 2,2 GHz con 4 hilos.
- RAM: minimo practico de 16,3 GB (con `--expert-ram 4`), recomendado 24 GB o mas; la configuracion por defecto consume 29,8 GB.
- Almacenamiento: SSD NVMe con espacio para 93,5 GB, mas margen para el sistema. Parte del modelo permanece en disco en todo momento.
- GPUs recomendadas: no procede; no hay datos sobre ejecucion en GPU (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: exclusivamente el binario `GLM-5.4-BEN` incluido en `GLM-5.4-BEN-linux.tar.xz`, que expone una interfaz web en `http://localhost:9931`. llama.cpp estandar, Ollama, LM Studio, vLLM y TGI no pueden abrir estos ficheros.
- Latencia: 9-13 segundos por token en la configuracion por defecto; 2-12 minutos hasta el primer token. La medicion por defecto se hizo con 5 preguntas y las demas con 1 pregunta corta, por lo que pueden variar varios segundos. No probado en un ordenador domestico.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Infraestructura de ejecucion | Calidad documentada |
|---|---|---|---|---|---|---|
| GLM-5.4-BEN-16x-thu-nghiem | ~754.000 M (MoE) | GGUF, 93,5 GB | no disponible | glm-5.4-license | Binario propio (fork de llama.cpp), solo Linux/CPU | 47/60 conocimiento; KL 0,43 en generacion |
| GLM-5.4-BEN 12x (misma familia) | ~754.000 M (MoE) | no disponible | no disponible | glm-5.4-license | Binario propio | 57/59 conocimiento; KL ~42% menor en generacion |
| zai-org/GLM-5.4 (oficial) | ~754.000 M (MoE) | mayoritariamente 8 bits, ~780 GB | no disponible | glm-5.4-license | no disponible | calidad original de referencia |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Compresion con perdida: los pesos no son los originales de Z.AI; la divergencia KL es de 0,43 en tokens generados y 0,84 en todos los tokens, y el autor recomienda usar la variante 12x si hay espacio.
- Repeticiones degeneradas: el autor documenta que algunas respuestas repiten una misma palabra indefinidamente.
- Menor precision en conocimiento: 47/60 frente a 57/59 de la variante 12x, con ruido claramente mayor.
- Velocidad incompatible con uso interactivo: 9-13 segundos por token y hasta 12 minutos hasta el primer token; las mediciones son pocas y aproximadas.
- No es una publicacion oficial: no cuenta con aval de Z.AI y el propio autor pide expresamente que no se use para trabajo real ni se confien las respuestas sin revisarlas.
- Herramientas incompatibles: no se puede abrir con llama.cpp estandar, Ollama ni LM Studio; requiere el binario propietario publicado en el repositorio.
- Licencia: rige la GLM-5.4 License; la clausula 2 debe revisarse antes de ofrecer el modelo como servicio. El programa adjunto es llama.cpp modificado (MIT) y los cambios se publican como parche Apache-2.0.
- Contexto, idiomas y comportamientos de seguridad no documentados: no se especifican longitud de contexto, idiomas soportados, sesgos conocidos ni politicas de rechazo.
- Riesgo de alucinacion elevado por la compresion; el autor menciona nombres inventados y sumas erroneas como sintomas a reportar.
- Solo Linux de 64 bits con AVX2; sin pruebas documentadas en Windows, macOS ni equipos domesticos.

## Enlaces

- Hugging Face: https://huggingface.co/ngocchau-ai/GLM-5.4-BEN-16x-thu-nghiem
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia (en el repositorio): LICENSE
- Binario de ejecucion: GLM-5.4-BEN-linux.tar.xz (incluido en el repositorio)
