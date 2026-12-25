# obuntu-os/obuntu-actor-pro-4b-GGUF

## Resumen

Obuntu Actor Pro 4B GGUF es la distribucion cuantizada en formato GGUF de un modelo vision-lenguaje de 3.882 millones de parametros especializado en GUI grounding y computer-use, es decir, localizar elementos de interfaz en capturas de pantalla y actuar sobre ellos. Lo publica el proyecto obuntu-os y deriva del modelo base mPLUG/GUI-Owl-1.5-4B-Instruct (Apache-2.0), sobre el que se ha aplicado un ajuste con datos propios orientados a escritorio: los datasets obuntu-desktop-gym-v1 y obuntu-intents-v1.

El modelo resuelve un problema concreto de automatizacion de escritorio: dada una captura y una instruccion en lenguaje natural, devolver la coordenada o region de la interfaz que corresponde al objetivo. Su interes inmediato es practico: con un archivo IQ4_XS de 2,10 GB mas un proyector multimodal mmproj de 454 MB (unos 2,55 GB en total), el autor reporta 83-95 tok/s de decodificacion y 3.666-3.900 tok/s de prefill en una GPU de portatil de 8 GB (RTX 2000 Ada a 55 W), lo que lo situa en el rango de ejecucion local sin dependencia de API.

La release se presenta como "true open-source": codigo de entrenamiento y evaluacion abierto, datasets publicos y pesos en GGUF con licencia Apache-2.0. El publico objetivo son desarrolladores que integran agentes de escritorio o automatizacion de tareas sobre sistemas operativos reales, no consumidores finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (modelo base mPLUG/GUI-Owl-1.5-4B-Instruct); arquitectura interna no detallada en la model card |
| Parametros totales | 3.882.712.576 (aproximadamente 3,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | IQ4_XS (pesos) y q8_0 (proyector multimodal mmproj); no se detallan otros niveles |
| Idiomas soportados | en (ingles, con vocabulario recortado a 97.344 tokens) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales de la release: tamano del repositorio 2,6 GB; SHA-256 publicado para ambos archivos (`obuntu-actor-pro-IQ4_XS.gguf` y `obuntu-actor-pro-mmproj-q8_0.gguf`).

## Arquitectura y entrenamiento

La model card no detalla el diseno interno de la red: describe el resultado como un modelo vision-lenguaje de 4B para grounding de interfaz, derivado de mPLUG/GUI-Owl-1.5-4B-Instruct, con un proyector multimodal separado (mmproj) en formato gabinete GGUF para uso con llama.cpp. Se menciona un vocabulario recortado al ingles de 97.344 tokens y un `imatrix` de dominio aplicado durante la cuantizacion, lo que explica el tamano reducido del archivo IQ4_XS (2,10 GB) frente a los 3,9B parametros del modelo.

El ajuste de dominio se apoya en dos datasets publicos del proyecto: obuntu-desktop-gym-v1 (entorno de gimnasio de escritorio) y obuntu-intents-v1 (intenciones de usuario). No se informa del numero de tokens de entrenamiento, de la composicion detallada del dataset ni de si se emplearon tecnicas de RLHF o DPO. La evaluacion reportada incluye 54 muestras de rechazo y las 40 poligonos de OSWorld-G, lo que sugiere que el modelo ha sido entrenado tambien para responder con rechazo cuando el objetivo no es determinable, aunque la model card no detalla el mecanismo.

## Capacidades

- Image-text-to-text: razonamiento sobre capturas de pantalla junto con instrucciones en ingles.
- GUI grounding: localizacion de elementos de interfaz mediante coordenadas puntuales y regiones poligonales (el modo estricto de OSWorld-G evalua `point_in_polygon`).
- Computer-use como actor: el nombre "Actor" y el pipeline `image-text-to-text` indican generacion de acciones sobre la GUI, aunque la model card no especifica el formato exacto de salida.
- Razonamiento multi-etapa mediante una cascada de 3 etapas con crop-zoom, que mejora de forma significativa los resultados frente al modo de una sola pasada.
- Rechazo controlado: evaluado sobre 54 muestras de refusals, con cero salidas no parseadas segun el autor.
- Multilingue: limitado al ingles (idioma declarado `en` y vocabulario recortado).
- No se mencionan tool calling, function calling, modo thinking ni capacidades de audio.

## Casos de uso

- Automatizacion de escritorio en local: el modelo devuelve coordenadas de elementos a partir de una instruccion en ingles y una captura, por lo que puede alimentar un agente que ejecute clics y entradas en un escritorio virtual. Su tamano de 2,55 GB lo hace viable en el propio equipo del usuario.
- Ampliacion de resolucion de objetivos en pantallas densas: la cascada de crop-zoom de 3 etapas eleva ScreenSpot-Pro del 40,48% al 63,19% y UI-Vision del 28,91% al 35,23%, lo que la hace adecuada para flujos donde los iconos son pequenos (IDE, paneles de administracion, aplicaciones de diseno).
- Agentes de soporte que reproducen pasos: dado un ticket en ingles, el modelo localiza los controles necesarios en la aplicacion y permite generar un guion reproducible de acciones para diagnostico o documentacion.
- Testing de interfaz asistido: grounding sobre capturas de la aplicacion bajo prueba permite localizar botones y campos sin depender de selectores DOM, util en aplicaciones de escritorio o canvas.
- Ejecucion en portatiles con GPU de 8 GB: con 83-95 tok/s de decodificacion y 3.666-3.900 tok/s de prefill en una RTX 2000 Ada a 55 W, es apto para demostraciones y pilotos en equipos de desarrollo sin servidor dedicado.
- Despliegue bajo demanda con liberacion de VRAM: la model card cita OnDemandPilotProxy de Obuntu, que descarga el modelo a 0 MB de VRAM en reposo, lo que encaja en escritorios compartidos o estaciones que no pueden reservar GPU de forma permanente.
- Reentrenamiento o ajuste fino propio: al publicarse el codigo de entrenamiento y los datasets, equipos que necesiten adaptar el grounding a una aplicacion concreta pueden partir de esta base y de su pipeline.

## Benchmarks y rendimiento

Resultados publicados por el autor en modo IQ4_XS sobre GPU RTX 2000 Ada de 8 GB, con `--strict-official` (sin submuestreo, `point_in_polygon` estricto en las 40 poligonos de OSWorld-G, 54 refusals y las 5.479 muestras de UI-Vision; 0 salidas no parseadas). Total de muestras evaluadas: n = 8.896.

| Modo | ScreenSpot-v2 (n=1.272) | ScreenSpot-Pro (n=1.581) | OSWorld-G (n=564, estricto) | UI-Vision (n=5.479) |
|---|---:|---:|---:|---:|
| Single-pass (crop_zoom=0) | 92,06% | 40,48% | 57,98% | 28,91% |
| Cascada crop-zoom de 3 etapas | no disponible | 63,19% | 61,17% | 35,23% |

No se han publicado en la informacion disponible resultados de benchmarks externos independientes ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM para inferencia: los archivos suman 2,55 GB en disco (2,10 GB IQ4_XS + 454 MB mmproj q8_0); a ello hay que anadir la cache KV para el contexto, no cuantificada en la model card.
- GPU de referencia del autor: RTX 2000 Ada de 8 GB de portatil a 55 W, con 83-95 tok/s de decodificacion y 3.666-3.900 tok/s de prefill.
- Cabe en GPU de consumo: si, en el rango de 8 GB o superior (a modo orientativo, cualquier tarjeta de 8 GB o mas deberia acomodar el modelo; la model card solo confirma la RTX 2000 Ada).
- Opciones de despliegue: llama.cpp (`llama-server` con `-m`, `--mmproj` y `-ngl 99`), Ollama, LM Studio y el motor obuntu-inferd; tambien compatible con endpoints (`endpoints_compatible`).
- Contexto de ejemplo: `-c 4096` en el comando de arranque publicado.
- Latencia y throughput: solo los datos del autor indicados arriba; no se reportan latencias p95 ni throughput por lote.

## Comparativa con modelos similares

La model card no incluye comparativa frente a otros modelos. Como referencia, la unica relacion documentada es con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado por el autor |
|---|---|---|---|---|---|
| obuntu-actor-pro-4b-GGUF | 3,88B | 4096 (ejemplo de uso) | GGUF (IQ4_XS + mmproj q8_0) | apache-2.0 | ScreenSpot-v2 92,06%; ScreenSpot-Pro 40,48% (63,19% con cascada) |
| mPLUG/GUI-Owl-1.5-4B-Instruct (base) | no disponible en la informacion | no disponible | safetensors (previsiblemente; no confirmado) | apache-2.0 | no disponible en la informacion |

No se dispone de datos de otros modelos de grounding comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles declarado (`en`) y vocabulario recortado a 97.344 tokens, por lo que el rendimiento fuera del ingles no esta garantizado y probablemente sea peor.
- Los benchmarks los publica el propio autor con su harness (`--strict-official`); no hay verificacion independiente en la informacion disponible.
- En pantallas densas el rendimiento cae de forma marcada: UI-Vision se queda en 28,91% en una sola pasada y 35,23% con cascada, y ScreenSpot-Pro en 40,48% frente al 92,06% de ScreenSpot-v2.
- La cascada de crop-zoom de 3 etapas implica tres pases de inferencia y mayor coste de latencia, no cuantificado en la model card.
- La salida es de grounding; el modelo no ejecuta acciones por si mismo, de modo que la seguridad del bucle de agentes (confirmacion, limites de accion) recae en el sistema que lo integra.
- Riesgo de alucinacion de coordenadas: sin un mecanismo de verificacion en la aplicacion cliente, un clic erroneo sobre la interfaz es posible, aunque el autor reporta 54 muestras de rechazo evaluadas.
- Licencia Apache-2.0 permite uso comercial, pero hereda las condiciones del modelo base mPLUG/GUI-Owl-1.5-4B-Instruct, tambien Apache-2.0 segun la model card.
- La model card no documenta sesgos, composicion de los datasets de entrenamiento ni numero de tokens, por lo que no se puede evaluar el sesgo de dominio de las pantallas utilizadas.
- Formato GGUF: la calidad en IQ4_XS es inferior a la del modelo en precision completa; no se publican comparativas contra FP16/BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obuntu-os/obuntu-actor-pro-4b-GGUF
- Modelo base: https://huggingface.co/mPLUG/GUI-Owl-1.5-4B-Instruct
- Codigo de entrenamiento y evaluacion: https://github.com/obuntu-os/obuntu-ai
- Dataset de entrenamiento: https://huggingface.co/datasets/obuntu-os/obuntu-desktop-gym-v1
- Dataset de intenciones: https://huggingface.co/datasets/obuntu-os/obuntu-intents-v1
- SHA-256 IQ4_XS: `af579843fd9a9b4613b8c72843f8586287c980f780655847df85c320ab0f2cf8`
- SHA-256 mmproj q8_0: `6006f5bfc9d3e6d9ba2b466c54277c5ed7dd3831e99b7e01092c934c2c1946b7`
