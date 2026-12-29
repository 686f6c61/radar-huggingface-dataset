# OzzyGT/gnm_diffusers

## Resumen

GNM Diffusers es un paquete de pesos en formato PyTorch/Diffusers que adapta los modelos GNM (Google) para su uso con bloques modulares de Diffusers y generar cabezas humanas 3D a partir de una fotografia, una tarea de image-to-3d. Lo publica el usuario OzzyGT en Hugging Face; no es un modelo original, sino una conversion de los pesos de Google GNM, GMR, GLR y del mapeador de expresiones a la libreria `diffusers`. El pipeline se encuentra descrito como image-to-3d, con salida en formato glTF binario (`.glb`).

El modelo resuelve el problema de obtener una malla 3D de la cabeza humana a partir de una sola imagen 2D, util en avatares, videojuegos, realidade virtual y herramientas de accesibilidad. El repositorio ocupa aproximadamente 2,2 GB y el autor indica un requisito de unos 3 GB de VRAM para el pipeline de cabeza. Las etiquetas del repositorio incluyen `gnm`, `modular-diffusers`, `3d`, `avatar`, `human-head`, `human-body` y `image-to-3d`. La licencia es Apache-2.0, heredada de los pesos originales de Google.

No se ha publicado informacion sobre arquitectura interna, numero de parametros, contexto o benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Diffusers/PyTorch) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Repositorio | OzzyGT/gnm_diffusers |
| Libreria | diffusers |
| Pipeline | image-to-3d |
| Modelos base | google/gnm-v4, google/gmr-v4, google/glr-v4, google/gnm-expression-mapper-v4 |
| Tamano del repo | 2,2 GB |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-28 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo original ni detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas). Los pesos originales fueron creados por Google y el autor del repositorio indica que han sido convertidos a PyTorch y empaquetados en formato Diffusers mediante bloques modulares (`OzzyGT/gnm_custom_blocks`).

El bloque destacable desde el punto de vista de ingenieria es la integracion con `ModularPipelineBlocks` de Diffusers, que permite cargar por separado el componente de regresion de malla (`mesh_regressor`) en bf16 mientras el resto de componentes se cargan en float32. La salida del pipeline es un `.glb` de una cabeza humana generada a partir de una fotografia.

## Capacidades

- Generacion de cabezas humanas 3D (malla en formato `.glb`) a partir de una sola imagen 2D (image-to-3d).
- Soporte de avatares de cuerpo completo mediante los bloques modulares (`OzzyGT/gnm_custom_blocks`).
- Uso de un mapeador de expresiones faciales (base `google/gnm-expression-mapper-v4`).
- Integracion en codigo Python mediante `ModularPipelineBlocks` de Diffusers.
- Carga selectiva en precisiones mixtas (float32 + bfloat16 para el regresor de malla).
- No se dispone de informacion sobre tool calling, agentes, razonamiento multi-paso ni otras capacidades de texto.

## Casos de uso

- **Generacion de avatares para videojuegos**: a partir de una foto del jugador se genera una malla `.glb` de la cabeza, integrable en pipelines de modelado o engines como Unity o Unreal.
- **Prototipado rapido de personajes**: en estudios pequenos, obtener cabezas 3D desde referencias fotograficas acelera la fase de bloqueo antes del modelado final.
- **Herramientas de videoconferencia con avatar**: convertir la imagen del usuario en un avatar 3D en tiempo de configuracion, reduciendo la captura de camara en directo.
- **Aplicaciones de realidad virtual y aumentada**: generar avatares personalizados sin necesidad de escaneo 3D dedicado.
- **Accesibilidad y comunicacion**: crear avatares personalizados para personas que prefieren no mostrar su imagen real en entornos sociales o profesionales.
- **Creadores de contenido**: producir cabezas 3D para escenas animadas a partir de fotos promocionales de manera rapida.
- **Generacion de retratos 3D para impresion**: obtener una representacion tridimensional inicial para retoques y preparacion de impresion, siempre con supervision humana.
- **Investigacion en reconstruccion 3D**: usar el pipeline como linea base reproducible en experimentos de image-to-3d facial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para el pipeline de cabeza (dato indicado por el autor en la model card).
- GPU recomendadas: cualquier GPU NVIDIA con 3 GB o mas de VRAM libres; el ejemplo usa `cuda` con `mesh_regressor` en `bfloat16`, por lo que se recomienda hardware Ampere o posterior (RTX 30/40, A10, A100, H100).
- Compatibilidad con GPU de consumidor: si, cualquier GPU con 3 GB libres de VRAM, incluidas RTX con 4-8 GB.
- Opciones de despliegue: Diffusers con `ModularPipelineBlocks`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un modelo de generacion 3D de este tipo.
- Latencia y throughput: no disponibles.
- Conversion de pesos: se carga por defecto en `float32`, con el regresor de malla en `bfloat16`; el tamano del repositorio es 2,2 GB.

## Comparativa con modelos similares

No se dispone de informacion enough sobre modelos comparables en la informacion proporcionada. Se puede senalar como referencia que el propio repositorio depende de modelos base de Google disponibles en Hugging Face (GNM, GMR, GLR y expression mapper), pero no se aportan datos numericos comparativos.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OzzyGT/gnm_diffusers | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| google/gnm-v4 | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| google/gmr-v4 | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| google/glr-v4 | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card esta en ingles; el idioma del prompt y de la documentacion es limitado a `en`.
- No se describe el dominio de robustez del reconstructor (iluminacion, angulos, oclusiones o fondos complejos), por lo que la calidad fuera de fotos frontales estandar no esta garantizada.
- El pipeline de ejemplo carga todo en `float32` salvo el regresor en `bfloat16`; usar `float32` completo aumenta la VRAM por encima de los 3 GB indicados.
- Es un repositorio recien creado (2026-12-28) con 0 descargas y 0 likes, por lo que no ha sido validado por una comunidad amplia.
- El pipeline depende de `trust_remote_code=True` para los bloques modulares (`OzzyGT/gnm_custom_blocks`), lo que supone ejecutar codigo remoto en local; conviene revisarlo antes de usarlo en produccion.
- La salida es una malla inicial no riggeada ni texturizada segun la informacion disponible; para produccion requerira retoques y, en su caso, rigging posterior.
- Al ser una conversion no oficial, la correspondencia exacta con los pesos originales de Google no esta verificada en la informacion disponible.
- La licencia Apache-2.0 se hereda de los pesos originales de Google; la lengua (tongue) incluye trabajo de Salvador Medina bajo licencia MIT, segun la model card. Conviene conservar avisos de atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzzyGT/gnm_diffusers
- Bloques modulares: https://huggingface.co/OzzyGT/gnm_custom_blocks
- Modelo base GNM: https://huggingface.co/google/gnm-v4
- Modelo base GMR: https://huggingface.co/google/gmr-v4
- Modelo base GLR: https://huggingface.co/google/glr-v4
- Expression mapper: https://huggingface.co/google/gnm-expression-mapper-v4
- Repositorio Google GNM: https://github.com/google/GNM
- Licencia: https://huggingface.co/OzzyGT/gnm_diffusers/blob/main/LICENSE
- Video de ejemplo: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/gnm/gnm_video_wireframe.mp4
