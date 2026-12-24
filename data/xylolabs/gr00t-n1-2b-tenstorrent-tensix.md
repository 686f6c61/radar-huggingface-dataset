# Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix

## Resumen

GR00T-N1-2B-Tenstorrent-Tensix es una version cuantizada del modelo fundacional de robotica nvidia/GR00T-N1-2B, publicada por Xylolabs como proyecto comunitario independiente. Se trata de un modelo de vision-lenguaje-accion (VLA) de 2.000 millones de parametros que combina un backbone VLM Eagle-2 con una cabeza de accion DiT de 16 capas entrenada mediante flow matching. El problema que resuelve es ejecutar inferencia VLA sobre hardware Tenstorrent Tensix (Blackhole) sin depender de GPUs NVIDIA.

La relevancia de esta publicacion radica en que redistribuye los pesos ya calibrados sobre las mallas de punto flotante en bloque (block floating point) nativas de TT-NN, en concreto BFP8 y BFP4, en lugar de entregar un checkpoint sin adaptar. El repo ocupa 8,8 GB e incluye dos variantes (bfp8/ y bfp4/), ambas de 4,38 GB de pesos, pensadas para ejecutarse con tensix-runner sobre una tarjeta Blackhole p300c.

La cuantizacion se realizo con OBS/GPTQ sobre la rejilla nativa [in, out] de TT-NN, y el autor publica metricas de fidelidad frente a BF16 tanto en la cabeza de accion como en el backbone VLM, junto con rendimiento y consumo en p300c. No se dispone de informacion sobre el contexto maximo ni sobre los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone VLM Eagle-2 + cabeza de accion DiT de 16 capas con flow matching |
| Parametros totales | 2.000 millones (2B, segun nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 y BFP4 (block floating point de Tenstorrent), calibrados con OBS/GPTQ sobre rejilla TT-NN [in, out] |
| Idiomas soportados | no disponible |
| Licencia | other (nvidia-license) |
| Formato de pesos | safetensors en BF16 con pesos precalibrados a las mallas BFP8/BFP4 |

## Arquitectura y entrenamiento

El modelo original es un VLA compuesto por un backbone de vision-lenguaje Eagle-2 y una cabeza de accion basada en un DiT (Diffusion Transformer) de 16 capas que genera trayectorias de accion mediante flow matching. La variante publicada por Xylolabs no reentrena el modelo: toma la revision fc879581ca32 de nvidia/GR00T-N1-2B y aplica calibracion post-entrenamiento OBS/GPTQ para ajustar los pesos a las rejillas block floating point que Tenix ejecuta de forma nativa.

El detalle tecnico destacable es que la calibracion se hace directamente sobre la rejilla [in, out] que espera TT-NN, de modo que los pesos se empaquetan al cargar y no requieren conversion adicional en tiempo de ejecucion (el informe indica "packed on load" para bfp8 y una tasa de coincidencia exacta de 345/345 tensores en bfp4). El autor incluye tambien un comparador con cuantizacion RTN nativa bfloat4_b para evidenciar la mejora de OBS/GPTQ. No se dispone de informacion sobre el numero de tokens ni la composicion del dataset de entrenamiento del modelo base.

## Capacidades

- Generacion de acciones de robotica a partir de observaciones visuales y lenguaje (politica VLA).
- Percepcion visual y comprension de instrucciones en lenguaje natural mediante el backbone Eagle-2.
- Planificacion motora de horizonte corto mediante la cabeza DiT de flow matching.
- Inferencia en hardware Tenstorrent Tensix (Blackhole) con pesos BFP8/BFP4 precalibrados.
- Ejecucion en lazo abierto de la cabeza de accion y en lazo cerrado sobre el checkpoint hermano GR00T-N1.7-LIBERO.
- Soporte de tool calling, agentes multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Manipulacion robotica en interiores con LIBERO: el modelo esta evaluado sobre 40 fotogramas retenidos de LIBERO y sobre LIBERO-Spatial y LIBERO-10 en el checkpoint hermano, por lo que encaja en tareas de pick-and-place y manipulacion de objetos con instrucciones en lenguaje.
- Despliegue en hardware Tenstorrent Blackhole p300c: los pesos bfp8/ y bfp4/ estan calibrados para ejecutarse con tensix-runner sobre una tarjeta p300c a 180 W, con 223,62 ms (bfp8) y 220,19 ms (bfp4) por inferencia en modo eager, lo que permite integrar el modelo en un brazo robotico sin GPU NVIDIA.
- Sustitucion de GPU en celdas de robotica de bajo presupuesto energetico: el consumo medido es de 33 W (bfp8) y 36 W (bfp4) en p300c, util para estaciones embebidas o moviles donde una GPU dedicada no es viable.
- Investigacion en cuantizacion post-entrenamiento de VLA: el repo incluye quant_report.json, BENCHMARKS.md y un comparador RTN bfloat4_b, lo que lo convierte en referencia para estudiar el impacto de BFP4 con OBS/GPTQ frente a BF16 en tareas de accion.
- Evaluacion de fidelidad de politicas: las metricas de Action PCC (0,996389 en bfp4, 0,998891 en bfp8), Action Cosine y Action MSE frente a BF16 permiten decidir si la perdida de precision es aceptable para una tarea concreta antes de desplegar en produccion.
- Benchmarking de pipelines TT-NN: la coincidencia exacta 345/345 en la rejilla [in, out] sirve para validar instalaciones de ttnn 0.83.0 y de tensix-runner en entornos de desarrollo de Xylolabs o Tenstorrent.
- Demostraciones en lazo cerrado: el checkpoint hermano GR00T-N1.7-LIBERO con la misma receta OBS/GPTQ obtuvo 98,0 % en LIBERO-Spatial y 96,0 % en LIBERO-10 (146/150 combinado frente a 143/150 en BF16), lo que respalda su uso en validaciones de simulacion MuJoCo.

## Benchmarks y rendimiento

Rendimiento en Blackhole p300c (1 tarjeta, 180 W, batch 1, modo safe, eid=0, ttnn 0.83.0, tensix-runner 2026-12-19):

| Carpeta | Modo | Tiempo (ms) | Frecuencia (Hz) | Consumo (W) |
|---|---|---:|---:|---:|
| bfp8/ | eager | 223,62 | 4,47 | 33,0 |
| bfp4/ | eager | 220,19 | 4,54 | 36,0 |

Fidelidad frente a BF16 sobre 40 fotogramas retenidos de LIBERO, medida en NVIDIA H200 (PyTorch 2.9.0+cu128, transformers 4.57.3):

| Build | Carpeta | Pesos (GB) | Action PCC | Action Cosine | Action nRMSE (/std) | Action MSE | VLM Cosine | VLM Rel-L2 | Coincidencia exacta TT-NN [in, out] |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | - | - | 1,000000 | 1,000000 | 0,00000 | 0,000000 | 1,000000 | 0,00000 | - |
| Xylolabs 8-bit (TT-NN) | bfp8/ | 4,38 | 0,998891 | 0,998890 | 0,04711 | 0,001588 | 0,997141 | 0,07577 | empaquetado al cargar |
| RTN bfloat4_b nativo | comparador | - | 0,987171 | 0,987166 | 0,16012 | 0,018344 | 0,834097 | 0,59229 | 345/345 |
| Xylolabs 4-bit OBS/GPTQ | bfp4/ | 4,38 | 0,996389 | 0,996390 | 0,08498 | 0,005167 | 0,973849 | 0,22727 | 345/345 |

Referencia en lazo cerrado (checkpoint hermano nvidia/GR00T-N1.7-LIBERO, MuJoCo, receta OBS/GPTQ [in, out]): 98,0 % en LIBERO-Spatial (100 episodios por brazo) y 96,0 % en LIBERO-10 Long (50 episodios por brazo), 146/150 combinado frente a 143/150 en BF16.

## Requisitos de hardware

- Pesos: 4,38 GB por variante (bfp8/ o bfp4/), sobre un repo total de 8,8 GB.
- Hardware objetivo: 1 tarjeta Tenstorrent Blackhole p300c, 180 W, consumo medido de 33 W (bfp8) y 36 W (bfp4).
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible en la informacion proporcionada. Las metricas de fidelidad se midieron en H200, pero los pesos estan calibrados para la rejilla TT-NN.
- Opciones de despliegue: tensix-runner de Xylolabs sobre TT-NN 0.83.0. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 223,62 ms / 4,47 Hz (bfp8) y 220,19 ms / 4,54 Hz (bfp4) en p300c, batch 1, modo eager.
- Memoria: no se detalla la huella de VRAM o de SRAM Tensix necesaria en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Hardware | Rendimiento clave | Licencia |
|---|---|---|---|---|---|
| Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix (bfp4) | 2B | BFP4 OBS/GPTQ | Blackhole p300c | Action PCC 0,9964; VLM Cosine 0,9738; 4,54 Hz | nvidia-license |
| Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix (bfp8) | 2B | BFP8 OBS/GPTQ | Blackhole p300c | Action PCC 0,9989; VLM Cosine 0,9971; 4,47 Hz | nvidia-license |
| nvidia/GR00T-N1-2B (base) | 2B | BF16 | GPU (H200 para evaluacion) | Referencia 1,0000 PCC frente a si mismo | nvidia-license |
| nvidia/GR00T-N1.7-LIBERO (hermano, receta OBS/GPTQ) | no disponible | BFP4 OBS/GPTQ | MuJoCo (evaluacion) | 98,0 % LIBERO-Spatial, 96,0 % LIBERO-10 | nvidia-license |

## Limitaciones y advertencias

- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. segun la propia model card.
- Licencia nvidia-license: el uso comercial y la redistribucion estan sujetos a los terminos de NVIDIA; hay que revisar LICENSE antes de integrarlo en produccion.
- Los pesos estan calibrados especificamente para Blackhole p300c y TT-NN 0.83.0; es probable que el rendimiento y la compatibilidad se degraden en otras versiones de software o en otras arquitecturas.
- La cuantizacion BFP4 introduce perdida frente a BF16: Action MSE pasa de 0,000000 a 0,005167 y VLM Rel-L2 de 0,00000 a 0,22727. La variante bfp8 reduce el error a un Action MSE de 0,001588 y un VLM Rel-L2 de 0,07577.
- Las metricas en lazo abierto se midieron sobre 40 fotogramas retenidos de LIBERO; no hay evaluacion en lazo cerrado del propio GR00T-N1-2B en este repo, solo del checkpoint hermano GR00T-N1.7-LIBERO.
- No se dispone de informacion sobre sesgos, idiomas soportados, contexto maximo ni riesgos de alucinacion del backbone VLM.
- El numero de descargas y likes es 0 en el momento de redactar la ficha, por lo que la validacion por parte de la comunidad es todavia escasa.
- La documentacion incluye una referencia a revision concreta (fc879581ca32) del modelo base; cualquier actualizacion de GR00T-N1-2B no estara cubierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1-2B
- Revision del modelo base: https://huggingface.co/nvidia/GR00T-N1-2B/tree/fc879581ca32
- Checkpoint hermano: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gr00t-n1-2b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
