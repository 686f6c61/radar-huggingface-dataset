# obuntu-os/obuntu-actor-pro-4b-GGUF

## Resumen

Obuntu Actor Pro 4B (GRPO v7) es un modelo de vision-lenguaje de 4.000 millones de parametros derivado de mPLUG/GUI-Owl-1.5-4B-Instruct, desarrollado por obuntu-os. Su tarea es el GUI grounding en escritorio: dada una instruccion en lenguaje natural y una captura de pantalla, predice las coordenadas del elemento sobre el que hay que hacer clic. Es el actor que alimenta el sistema Obuntu Pilot de automatizacion de escritorio.

La distribucion publicada en este repositorio es una cuantizacion GGUF IQ4_XS (2,17 GB) acompanada de un proyector de vision q8_0 (454 MB), pensada para ejecutarse con llama.cpp. El vocabulario esta podado a 97.344 tokens y el modelo es solo en ingles. La version v7, publicada el 27 de diciembre de 2026, incorpora un ciclo de GRPO sobre la version v1 que mejora los resultados de grounding en todos los conjuntos evaluados, con ganancias estadisticamente significativas (McNemar exacto) en OSWorld-G, UI-Vision y ScreenSpot.

Su relevancia actual esta en que permite ejecutar agentes de computer-use localmente en una GPU de portatil de 55-75 W (RTX 2000 Ada), sin depender de APIs externas, y con un modelo base cuantizado de menos de 3 GB en disco. La mejora sobre modelos de grounding solo-texto es que acepta la pantalla completa como imagen y razona la posicion del objetivo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (mPLUG/GUI-Owl-1.5-4B-Instruct) con proyector multimodal; pesos GGUF para llama.cpp |
| Parametros totales | 3.882.712.576 (~3,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (valor de ejemplo en el comando de llama-server) |
| Tipos de cuantizacion | IQ4_XS (pesos del LLM, 2,17 GB) + q8_0 (proyector de vision, 454 MB) |
| Idiomas soportados | Ingles (vocabulario podado a 97.344 tokens) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Pipeline | image-text-to-text |
| Datasets de entrenamiento | ServiceNow/GroundCUA, xlangai/Jedi, OS-Atlas, recortes sinteticos, obuntu-os/obuntu-desktop-gym-v1 |
| Tamano del repositorio | 4,7 GB |
| Descargas (Hub) | 499 |

## Arquitectura y entrenamiento

El modelo parte de mPLUG/GUI-Owl-1.5-4B-Instruct, un VLM de 4B con vision y lenguaje integrados mediante un proyector entre el encoder de imagen y el LLM. La version distribuida aqui no es un modelo nuevo desde cero sino un destilado/ajustado con QLoRA y una fase posterior de GRPO (Group Relative Policy Optimization) sobre la tarea de grounding. El vocabulario del LLM esta reducido a 97.344 tokens, lo que reduce el tamano de los embeddings y el coste de inferencia.

El entrenamiento tuvo tres etapas: primero QLoRA SFT sobre GroundCUA, Jedi, OS-Atlas y recortes sinteticos; despues varias rondas de GRPO (v1, v4 y v7). La v7 entreno con 578 prompts (416 provenientes de una maquina virtual GNOME y 162 de GroundCUA) seleccionados por ser casos que la v4 resoia solo parcialmente. El codigo y los resultados completos, incluidas las ejecuciones fallidas, estan en el repositorio obuntu-os/obuntu-ai.

La inferencia se realiza con una cascada de tres etapas de recorte y zoom sobre la captura de pantalla. Los resultados publicados corresponden a esa cascada, no a una pasada directa. El propio autor advierte de que sin la cascada el rendimiento cae significativamente en pantallas 4K: con v1, ScreenSpot-Pro se queda en 40,48%.

## Capacidades

- GUI grounding: dada una instruccion en texto y una captura de pantalla, devuelve la posicion del elemento a hacer clic.
- Procesamiento de vision a texto (pipeline image-text-to-text).
- Operacion con cascada de recorte y zoom en tres etapas para localizar objetivos pequenos en pantallas de alta resolucion.
- Soporte de conversaciones (tag conversational) y chat template con `--jinja`.
- Ejecucion local con llama.cpp / llama-server, incluyendo `obuntu-model-fetch pilot` en el entorno Obuntu.
- No incluye soporte multilingue mas alla del ingles.
- No se ha documentado soporte de tool calling, function calling, modo thinking ni salida estructurada especifica.

## Casos de uso

- Automatizacion de escritorio con agentes: integrado en Obuntu Pilot, el modelo recibe la instruccion y la captura y predice donde pinchar; permite secuencias multi-paso cuando el orquestador llama repetidamente al actor sobre nuevas capturas.
- RPA local sin nube: al ejecutarse en una GPU de portatil (RTX 2000 Ada, 55-75 W) y pesar ~2,6 GB, encaja en entornos con requisitos de privacidad donde no se puede enviar la pantalla a una API.
- Asistente de accesibilidad: dado un comando en ingles, sobrelleva la localizacion de botones y controles en interfaces de escritorio para usuarios con dificultades motoras.
- Pruebas de interfaz automatizadas: un arnes de QA puede usar el modelo para hacer clic sobre controles identificados por descripcion textual, cubriendo pruebas exploratorias sobre aplicaciones de escritorio.
- Demostraciones y formacion en computer-use: la cuantizacion IQ4_XS corre en hardware asequible, lo que facilita reproducir evaluaciones sobre ScreenSpot-v2 (93,24%) o OSWorld-G (71,37%) en local.
- Primera pasada en un pipeline de grounding mas grande: el modelo sirve como propositor rapido de coordenadas que un segundo modulo (VLM mas grande o verificador) refina o valida.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, medidos en la misma sesion con el mismo proyector y cascada de recorte-zoom sobre una RTX 2000 Ada:

| Benchmark | n | GRPO v1 | GRPO v7 | victorias/derrotas | p (McNemar exacto) |
|---|---:|---:|---:|---:|---:|
| OSWorld-G | 510 | 68,04% | 71,37% | 28 / 11 | 0,0095 |
| UI-Vision (300 basicos, 300 funcionales, 300 espaciales) | 900 | 32,56% | 35,89% | 59 / 29 | 0,0018 |
| ScreenSpot-v2 | 1.272 | 91,43% | 93,24% | 32 / 9 | 0,0004 |
| ScreenSpot-Pro | 1.581 | 63,50% | 65,15% | 93 / 67 | 0,048 |
| GroundCUA (seis apps no vistas, split interno) | 741 | 63,43% | 65,86% | 39 / 21 | 0,027 |

Notas del autor: la subdivisión espacial de UI-Vision se queda en 22,7% (sin mejora respecto a v1); OSWorld-G corresponde a los 510 items sin los 54 items de rechazo; no se ha evaluado v7 sin la cascada de zoom; existen casi-duplicados de pantallas de entrenamiento en 3 items de OSWorld-G y 20 de UI-Vision.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan ~2,17 GB (LLM IQ4_XS) + ~0,45 GB (proyector q8_0) ≈ 2,6 GB; con la cache KV a 4K tokens y los embeddings de imagen el consumo real ronda los 4-5 GB.
- GPU recomendadas: RTX 2000 Ada 55-75 W (validada por el autor), RTX 4060 Ti 16 GB, RTX 4070+, A100, H100. Cualquier GPU con >=6 GB de VRAM puede ejecutarlo.
- Cabe en GPU de consumo: si, en cualquier tarjeta con >=6 GB (RTX 3060, 4060, 4070, 4080, 4090; Tambien portatiles con 8 GB).
- Opciones de despliegue: llama.cpp / llama-server con `-ngl 99 -c 4096 --image-min-tokens 1024 --flash-attn on --jinja`; en Obuntu mediante `obuntu-model-fetch pilot`. vLLM y TGI no estan documentados para este GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo indica que el modelo se ejecuta en una RTX 2000 Ada de 55-75 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obuntu Actor Pro 4B (GRPO v7) | ~3,9 B | 4.096 | GUI grounding + vision-lenguaje | MIT | GGUF en Hugging Face |
| mPLUG/GUI-Owl-1.5-4B-Instruct | ~4 B | no disponible | GUI grounding + vision-lenguaje | no disponible en la informacion | Hugging Face (modelo base) |
| Modelos GUI grounding de grounding puro (sin VLM) | típicamente <1 B | no disponible | Solo grounding | no disponible | no disponible |
| VLMs generalistas de ~4 B (p. ej. Qwen2-VL-2B / 7B) | 2-9 B | 32K+ | Vision-lenguaje general, no especializado en grounding | Apache-2.0 en algunos casos | Hugging Face |

No se han facilitado datos comparativos directos contra modelos concretos en la informacion disponible. El referente mas cercano es el modelo base mPLUG/GUI-Owl-1.5-4B-Instruct, sobre el que este modelo parte.

## Limitaciones y advertencias

- Instrucciones espaciales debiles: 22,7% en la subdivision espacial de UI-Vision, sin mejora sobre v1.
- Los resultados publicados dependen de una cascada de recorte-zoom en tres etapas; sin ella el rendimiento cae drasticamente (v1: 40,48% en ScreenSpot-Pro). v7 no ha sido medido sin la cascada.
- Solo ingles: vocabulario podado a 97.344 tokens, sin garantia para otros idiomas.
- Predice una posicion: no comprueba si un clic es seguro, deseado o destructivo, y no hace verificacion de efecto.
- Riesgo de alucinacion de coordenadas sobre pantallas fuera de distribucion o paletas/idiomas no vistos.
- Casi-duplicados entre entrenamiento y evaluacion en 3 items de OSWorld-G y 20 de UI-Vision, lo que infla ligeramente las cifras.
- Evaluaciones parciales: OSWorld-G con 510 de 564 items y UI-Vision con 900 de 5.479.
- Sin datos publicados de sesgos conocidos por el autor.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; no obstante, el modelo base mPLUG/GUI-Owl-1.5-4B-Instruct tiene su propia licencia (no detallada aqui) que puede anadir obligaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obuntu-os/obuntu-actor-pro-4b-GGUF
- Modelo base: https://huggingface.co/mPLUG/GUI-Owl-1.5-4B-Instruct
- Repositorio y documentacion de entrenamiento: https://github.com/obuntu-os/obuntu-ai/blob/master/docs/models/actor-pro-ab.md
- Dataset de entorno de escritorio: https://huggingface.co/datasets/obuntu-os/obuntu-desktop-gym-v1
- Dataset GroundCUA: https://huggingface.co/datasets/ServiceNow/GroundCUA
- Dataset Jedi: https://huggingface.co/datasets/xlangai/Jedi
