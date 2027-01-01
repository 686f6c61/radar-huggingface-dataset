# RLDResearch/rld-magi2-turbo

## Resumen

RLD MAGI-2 Turbo v0.3.0 es un conjunto de optimizaciones de inferencia desarrollado por RLD Research (RLD Technologies LLC) para el modelo de generacion de video MAGI-2 de 482.000 millones de parametros. No es un modelo de pesos nuevo, sino una capa de presets, kernels Triton y enrutado de atencion que permite generar 120 fotogramas nativos a 24 fps (cinco segundos) en una unica GPU Blackwell de 96 GB, sin interpolacion posterior.

El proyecto expone cinco presets (`turbo`, `native24_fast`, `native24`, `native24_pure` y la variante 720P de `native24_fast`) que combinan decodificacion Euler, `k=6` actualizaciones, muestreo DMD2 y retencion selectiva de la cache KV de video para reducir el coste por paso. La documentacion reporta 26 ensayos sobre una RTX PRO 6000 Blackwell Server Edition (SM120) con aceleraciones de entre 2,14x y 3,95x frente al pipeline de referencia, que tardaba 228,57 s en 896x512 y 545,74 s en 1280x720.

Su relevancia es doble: tecnica, porque documenta trucos concretos de optimizacion (kernels INT8 fusionados para expertos MoE, prediccion de velocidad guiada por deriva de video y audio, limpieza de memoria condicional), y de disponibilidad, porque el paquete usa licencia MIT y esta pensado para integrarse en MAGI-2-ComfyUI en lugar de reemplazarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de inferencia optimizado para MAGI-2 (482B); MAGI-2 es un modelo de difusion para generacion de video, no disponible detalle interno adicional |
| Parametros totales | 482.000 millones (corresponden al modelo base MAGI-2, no al paquete de optimizacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana temporal de 120 fotogramas, cinco segundos a 24 fps) |
| Tipos de cuantizacion | INT8 en kernels de expertos (`W4_MOE`); INT8 exact-sink opcional en atencion (`--w4-attn`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio tiene un tamano de 0,0 GB; contiene presets JSON, codigo Python y documentacion, no pesos) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: envuelve a MAGI-2 en una ruta de inferencia de seis pasos con muestreo Euler, `k=6` y `tau=-2.0`, condicionada por el preset elegido. Los presets controlan dos ejes: la tasa de fotogramas de origen y salida (12,5 a 25 fps en `turbo`, 24 a 24 fps en los nativos) y la politica de retencion de cache KV de video a lo largo de los pasos. Las listas como `[0,0,0.40,0.25,0.30,0]` indican la fraccion de bloques KV de video elegibles que se conservan en cada paso; un cero aplica el umbral denso, y los pasos 1, 2 y 6 siempre se ejecutan densos. La region `[V//64, valid//64+1)` protege la frontera mixta, el audio, el texto y el sink aprendido.

Las innovaciones documentadas son de sistemas. `W4_MOE` implementa desempaquetado fusionado y kernels INT8 para expertos en SM120, con una mejora medida de 10,945 a 8,548 ms (1,280x) y 0,0000 % de error L2 relativo. TaylorSeer en modo B sondea dos capas y solo predice la velocidad del paso cinco cuando la deriva local maxima de video baja de 0,16 y la de audio de 0,35; en caso contrario ejecuta el pase completo. `W4_TIDY` omite la limpieza redundante cuando hay mas de 3 GiB libres, y `--w4-attn` activa INT8 exact-sink en pasos densos elegibles con vuelta a Sol si la calibracion alcanza o supera el 1,5 % de error L2 relativo. Un enrutado experimental que ahorraba 0,13 s por paso se descarto tras degradar el texto de un cartel (`GRAND OPENING` -> `GFAND I I-PENNG`).

## Capacidades

- Generacion de texto a video: los presets `turbo` y nativos producen clips de cinco segundos; el preset rapido (`native24_fast`) solo admite text-to-video.
- Salida a 24 fps nativos con 120 fotogramas, sin interpolacion por RIFE en los presets nativos.
- Salida a 12,5 fps con exportacion a 25 fps en el preset `turbo` (con interpolacion).
- Resoluciones soportadas: 540P y 720P (896x512 y 1280x720 en las mediciones de referencia).
- Generacion con audio: el modelo mantiene representaciones de audio y la prediccion de TaylorSeer modo B evalua deriva de audio ademas de la de video.
- Integracion con ComfyUI a traves de MAGI-2-ComfyUI.
- Aceleracion por kernels Triton para GPU Blackwell (SM120).
- No disponible: tool calling, function calling, capacidades de agente, razonamiento multi-paso, soporte multilingue o cualquier capacidad de vision sobre imagen de entrada mas alla del condicionamiento de texto.

## Casos de uso

- Generacion de planos de cinco segundos en produccion publicitaria: `native24_fast` en 540P entrega 120 fotogramas nativos en torno a 87-91 s en una RTX PRO 6000 Blackwell, lo que permite iterar sobre planes concretos con el texto como unica entrada y sin artefactos de interpolacion.
- Prototipado de secuencias para animatica: el preset `turbo` genera a 62,74 s por peticion en 540P (3,643x) y es util para validar guion, encuadre y ritmo antes de producir a mayor resolucion.
- Distribucion de carga en 720P: la variante 720P de `native24_fast` consume unos 207,22 s por clip y mantiene el pico de asignacion en 83,32 GiB, de modo que cabe en una GPU de 96 GB que de otro modo quedaria con margen insuficiente.
- Generacion de video con audio sincronizado: el modelo mantiene representaciones de audio y sus controles de deriva permiten verificar que el ruido acustico no se degrada al activar prediccion en el paso cinco.
- Integracion en flujos ComfyUI existentes: el paquete se instala sobre el entorno Python de MAGI-2-ComfyUI en un commit concreto y anade presets sin reemplazar los nodos existentes, lo que reduce el coste de migracion de pipelines ya productivos.
- Reproduccion de resultados para investigacion: el repositorio incluye un registro de 26 ensayos (`assets/measurements.csv`), manifiesto de medios y sumas de comprobacion, lo que permite reproducir comparativas de latencia y auditar combinaciones descartadas.
- Evaluacion de cuantizacion mixta en difusion de video: `--w4-attn` expone un mecanismo de calibracion con caida automatica a Sol por encima del 1,5 % de error L2, util para equipos que quieren medir el impacto de INT8 en atencion sobre un modelo de 482B.

## Benchmarks y rendimiento

Todas las mediciones son de cinco segundos sobre una RTX PRO 6000 Blackwell Server Edition (SM120), DMD2 v3, semilla `20261231`. Upstream tarda 228,57 s en 896x512 y 545,74 s en 1280x720.

| Ruta y escena | Tiempo de pared | Aceleracion | Enrutador y atencion en ese ensayo |
|---|---:|---:|---|
| Native fast 540P, B04 head turn | 87,05 s | 2,626x | Enrutador experimental, INT8 |
| Native fast 540P, B15 knife | 84,84 s | 2,694x | Enrutador experimental, INT8 |
| Native fast 540P, B20 sign | 91,05 s | 2,510x | Enrutador original, Sol |
| Native fast 720P, B04 | 207,22 s | 2,634x | Enrutador experimental, exact-sink INT8, lazy tidy |
| Native full evaluations 540P, B04 | 107,01 s | 2,136x | Enrutador experimental, Sol |
| Turbo 540P, B04, dos exportaciones | 62,74 s | 3,643x | Enrutador experimental, Sol tras fallback |
| Turbo 720P, B04 | 138,01 s | 3,95x | Referencia previa de seis pasos |

Estimaciones en caliente a 540P: 104,5 s (2,19x) para evaluaciones nativas completas y unos 59,7 s (3,83x) para una unica exportacion `turbo`; el muestreo `turbo` por si solo consumio 53,68 s. No hay una medicion end-to-end de la combinacion final liberada (`route=None`, `W4_TIDY=1`, `W4_ATTN` desactivado) ni una nueva referencia densa.

Kernel `W4_MOE` en el test de expertos: 10,945 ms -> 8,548 ms (1,280x), error L2 relativo del 0,0000 % y 0,00 GiB de asignacion adicional. `W4_TIDY` mantiene el pico en 83,32 GiB en el par de 720P, con un ahorro estimado de 12,5 s sujeto a incertidumbre porque la atencion tambien cambio.

Inspeccion visual: los cuatro clips nativos rapidos seleccionados no mostraron fantasmagoria revisando a 4 fps y 12 fotogramas consecutivos en el pico de movimiento. Un intento previo de B20 a 86,47 s fallo en el rotulado. En la revision `turbo` anterior pasaron 5/5 clips de origen y 4/5 exportaciones interpoladas; en B14 (salto de baloncesto) el balon se desenfoco en dos de 126 fotogramas, ambos sintetizados por RIFE (063 y 065).

## Requisitos de hardware

- VRAM: el modelo base tiene 482.000 millones de parametros; la ruta documentada exige una GPU de 96 GB (RTX PRO 6000 Blackwell Server Edition). El pico medido en 720P es de 83,32 GiB.
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition (SM120), unica configuracion medida. Los kernels Triton y `W4_MOE` estan escritos para SM120.
- GPU de consumo: no hay datos de ejecucion en RTX 4090 ni en otras GPU de consumo; el requisito de 96 GB y los kernels especificos de SM120 lo hacen inviable en el estado actual.
- Despliegue: entorno Python de MAGI-2-ComfyUI en el commit `4fe39197dec399989f9baae381868495d6822dd1`, con PyTorch con CUDA, FFmpeg con NVENC y ffprobe. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 87-91 s por clip de cinco segundos en 540P nativo rapido, 207,22 s en 720P, 62,74 s en `turbo` 540P; entre 2,51x y 3,95x sobre el pipeline de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto o duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLD MAGI-2 Turbo v0.3.0 | Optimiza MAGI-2 de 482B | 120 fotogramas, 5 s a 24 fps | 2,14x-3,95x sobre upstream en una GPU de 96 GB | MIT | Repositorio HF y GitHub, sin pesos (0,0 GB) |
| MAGI-2 (upstream) | 482B | No disponible | 228,57 s en 896x512 y 545,74 s en 1280x720 | No disponible | Via MAGI-2-ComfyUI |
| Otros modelos de generacion de video | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de otros modelos de generacion de video comparables en parametros o tiempos.

## Limitaciones y advertencias

- El paquete no incluye pesos: el repositorio ocupa 0,0 GB y solo aporta codigo, presets y documentacion; requiere descargar MAGI-2 por separado.
- `native24_fast` solo soporta text-to-video; no hay rutas documentadas de imagen a video ni de video a video.
- Las mediciones provienen de una muestra pequena con una unica semilla y una sola GPU, y el propio autor advierte que eso limita lo que los resultados establecen.
- Las filas de la tabla de ensayos corresponden a configuraciones distintas entre si; la combinacion final liberada no tiene medicion end-to-end propia.
- Un enrutador experimental que ahorraba 0,13 s por paso degradaba el texto renderizado en el video, lo que ilustra el riesgo de optimizaciones agresivas sobre este modelo.
- `--w4-attn` puede caer a Sol de forma silenciosa por forma y peticion si la calibracion supera el 1,5 % de error L2; conviene instrumentar esos fallbacks en produccion.
- La ruta de interpolacion RIFE en `turbo` puede introducir artefactos, documentados en B14; los presets nativos evitan esa ruta.
- No hay informacion sobre sesgos, idiomas soportados, alucinacion de contenido ni restricciones adicionales de la licencia MIT del paquete; la licencia del modelo base MAGI-2 no se detalla.
- Requiere GPU Blackwell SM120 de 96 GB: no es ejecutable en hardware de consumo y los kernels son especificos de esa arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RLDResearch/rld-magi2-turbo
- Repositorio GitHub: https://github.com/sdpwh7-ux/rld-magi2-turbo
- Licencia MIT: https://huggingface.co/RLDResearch/rld-magi2-turbo/blob/main/LICENSE
- MAGI-2-ComfyUI (commit probado): https://github.com/alisson-anjos/MAGI-2-ComfyUI/tree/4fe39197dec399989f9baae381868495d6822dd1
- MAGI-2-ComfyUI (repositorio): https://github.com/Alissonerdx/MAGI-2-ComfyUI
- Nota de ingenieria (ingles): docs/hf_blog_en.md
- Informe tecnico (chino): docs/hf_blog_zh.md
- Registro de 26 ensayos: assets/measurements.csv
- Manifiesto de medios y sumas de comprobacion: assets/demos/DEMO_MANIFEST.md
- Sitio del autor: https://rldgo.com
- Contacto: contact@rldgo.com
