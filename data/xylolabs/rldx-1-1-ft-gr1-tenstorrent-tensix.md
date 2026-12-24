# Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix

## Resumen

RLDX-1.1-FT-GR1-Tenstorrent-Tensix es una version cuantizada del modelo vision-language-action (VLA) RLDX-1.1-FT-GR1 de RLWRLD, empaquetada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el runtime `tensix-runner`. El modelo resuelve el problema de generar trayectorias de manipulacion robotica dexterosa: a partir de cuatro fotogramas de una camara, el estado articular y una instruccion en lenguaje natural, produce 40 pasos de objetivos articulares del robot GR-1.

El modelo base emplea una arquitectura Multi-Stream Action Transformer (MSAT) sobre un backbone VLM preentrenado, afinada para la tarea de mesa (Tabletop) de GR-1 con entrada de video de cuatro fotogramas. Esta variante no cambia la arquitectura: sustituye las matrices del transformer de vision, movimiento y accion por formatos de bloque flotante BFP8 y GPTQ BFP4 propios de Tensix, manteniendo embeddings, normalizaciones y sesgos en BF16.

Su relevancia radica en que demuestra la portabilidad de un VLA de manipulacion a hardware RISC-V con matrices Tensix sin GPU, con un empaquetado BFP4 de 5,24 GB que cabe en aceleradores de borde y con una verificacion de precision frente a BF16 en 16 episodios. El repositorio ocupa 12,2 GB y acumulaba 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con Multi-Stream Action Transformer (MSAT) sobre backbone VLM; cuantizada con block floating point (BFP8 y GPTQ BFP4) para Tensix |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible (entrada fija de 4 fotogramas de camara, estado articular e instruccion; salida de 40 pasos x 29 dimensiones de accion) |
| Tipos de cuantizacion | BFP8 (315 matrices BFP8 + 1 proyeccion BF16); BFP4 mixto (126 matrices GPTQ BFP4 + 190 matrices BFP8); embeddings, normas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | RLWRLD Model License v2.0 (uso no comercial segun LICENSE.md); scripts auxiliares Apache-2.0 |
| Formato de pesos | safetensors empaquetados para `tensix-runner` (carpetas `bfp8/` y `bfp4/`) |

Datos adicionales relevantes: tamaño de los pesos empaquetados de 6.980.347.728 bytes (BFP8) y 5.243.414.168 bytes (BFP4); pipeline `robotics`; modelo base `RLWRLD/RLDX-1.1-FT-GR1`.

## Arquitectura y entrenamiento

RLDX-1.1 es un modelo vision-language-action para manipulacion dexterosa que anade a un backbone VLM preentrenado tres capacidades funcionales: conciencia de movimiento, memoria a largo plazo y percepcion fisica, integradas mediante la arquitectura Multi-Stream Action Transformer (MSAT). El checkpoint FT-GR1 se obtiene por ajuste fino del modelo preentrenado RLDX-1.1-PT sobre el conjunto GR-1 Tabletop con entrada de video de cuatro fotogramas, lo que activa el modulo de movimiento (los checkpoints de video de RLDX-1 no lo utilizaban). El entrenamiento de la familia RLDX-1.1 se realizo con un corpus sinteticamente aumentado combinado con conjuntos de datos roboticos de codigo abierto, e incluye el enmascarado de dimensiones de accion rellenas para que el ruido del flow matching no afecte a articulaciones no usadas (`mask_padded_action_dims=True`).

La innovacion de esta publicacion concreta es la cuantizacion para Tensix: las matrices de los transformers de vision, movimiento y accion se convierten a BFP8, y en la variante BFP4 se aplica GPTQ a 126 matrices del decodificador mientras otras 190 permanecen en BFP8. La proyeccion `state_encoder.layer1.W` se mantiene en BF16 en la variante BFP8, igual que embeddings, normalizaciones y sesgos en ambas. El flujo de inferencia lo ejecuta `tensix-runner` (v0.2.0 o posterior) con `tensix-bfp-gptq` (v0.5.0 o posterior). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas: mapea cuatro fotogramas de una camara, el estado articular y una instruccion en 40 pasos de objetivos articulares del GR-1 (chunks de 40x29).
- Percepcion visual por video de cuatro fotogramas, con modulo de movimiento activado en los checkpoints de video.
- Comprension de instrucciones en lenguaje natural (integracion VLM); idiomas concretos no disponibles.
- Memoria a largo plazo y percepcion fisica propias de la arquitectura RLDX-1.1.
- Planificacion de manipulacion dexterosa de multiples pasos mediante flow matching (acciones continuas).
- Ejecucion sobre aceleradores Tenstorrent Tensix (Blackhole/Wormhole) mediante `tensix-runner`, sin GPU.
- Soporte de tool calling, function calling y modo agente generalista: no disponible (el modelo esta especializado en control robotico).

## Casos de uso

- Control de un robot GR-1 en entornos de borde: el modelo traduce observaciones (4 fotogramas + estado articular + instruccion) en 40 objetivos articulares y se ejecuta en hardware Tensix, lo que permite pilotar un GR-1 sin GPU junto a la celda robotica.
- Investigacion en VLA sobre silicio RISC-V: sirve para validar pipelines de cuantizacion block floating point y GPTQ sobre un modelo real de manipulacion, comparando BFP8 y BFP4 frente a BF16 en emulacion float32.
- Prototipos de manipulacion dexterosa en laboratorio con hardware limitado: la variante BFP4 (5,24 GB) reduce la huella frente a BFP8 (6,98 GB) manteniendo 16/16 casos por debajo de los umbrales de nMSE y coseno.
- Validacion offline de politicas con `tensix-runner check --host`: permite comprobar la integridad del paquete y simular la politica antes de desplegarla en un Blackhole o Wormhole fisico.
- Integracion en pipelines de desarrollo de robtica con el ecosistema Xylolabs: `tensix-runner policy` acepta un `observation.safetensors` y un procesador (`gr1-processor`) para generar `action.safetensors` reproduciblemente.
- Evaluacion comparativa de precision numerica: la tabla de precision (nMSE, coseno, nRMSE) sirve para decidir entre BFP8 y BFP4 segun las tolerancias del controlador, a costa de 1,74 GB de memoria.
- Demo y documentacion en un Model Zoo: el run guide de Xylolabs facilita la reproduccion de resultados para revisores externos.

## Benchmarks y rendimiento

Precision frente a BF16 en emulacion GPU float32 (TF32 desactivado), 16 observaciones, chunks de accion 40x29:

| Carpeta | Casos superados | nMSE max. (<=0.001) | cos min. (>=0.995) | nRMSE max. (<=0.05) |
|---|---:|---:|---:|---:|
| Xylolabs BFP8 | 16/16 | 0.00028362 | 0.99985927 | 0.01684103 |
| Xylolabs BFP4 | 16/16 | 0.00006168 | 0.99996963 | 0.00785340 |

Las 16 pruebas corresponden a episodios en GPU FP32 mas emulacion Blackhole `ttsim` en las configuraciones `00-1`/`04-1`; segun la model card no se ha ejecutado todavia en hardware fisico. La variante BFP4 obtiene metricas de error mas bajas que BFP8 en esta muestra, aunque se empaqueta con menos bits, probablemente porque el decodificador cuantizado con GPTQ compensa el coste de representacion.

No se han publicado resultados de benchmarks de tareas (exito en GR-1 Tabletop, LIBERO, etc.) en la informacion disponible. Para la familia RLDX-1.1 el autor declara entrenamiento 2,27 veces mas rapido que RLDX-1 e inferencia hasta 9,4 veces mas rapida en H100 y 3,7 veces en RTX 5090, con fp8 y nvfp4, datos que corresponden a las versiones GPU y no a este empaquetado Tensix.

## Requisitos de hardware

- Acelerador objetivo: Tenstorrent Tensix (Blackhole/Wormhole) con soporte de `tensix-runner` v0.2.0+ y `tensix-bfp-gptq` v0.5.0+.
- Huella de memoria de los pesos empaquetados: 6,98 GB (BFP8) y 5,24 GB (BFP4); el repositorio completo ocupa 12,2 GB.
- VRAM en GPU: no aplica al despliegue Tensix; las pruebas de precision se hicieron mediante emulacion GPU float32 y `ttsim` en CPU.
- GPU recomendada: no disponible para este paquete. La documentacion del modelo base cita H100, RTX 5090, Jetson Thor y GB10 para sus versiones fp8/nvfp4.
- Compatibilidad con GPU de consumo: no disponible para este empaquetado Tensix.
- Opciones de despliegue: `tensix-runner` (`check --host`, `policy ... --processor gr1-processor`); el ajuste fino y la evaluacion en GPU requieren el repositorio RLDX-1 v1.1.0.
- Latencia y throughput: no disponibles para Tensix. En el modelo base se informa de hasta 9,4x de mejora en inferencia en H100 y 3,7x en RTX 5090 respecto a RLDX-1, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-1.1-FT-GR1-Tenstorrent-Tensix (este) | VLA GR-1, MSAT | 4 fotogramas + estado + instruccion | BFP8, GPTQ BFP4/BFP8 | RLWRLD v2.0 (no comercial) | Hugging Face, repo 12,2 GB |
| RLWRLD/RLDX-1.1-FT-GR1 | VLA GR-1, MSAT | Igual | BF16 original | RLWRLD v2.0 | Hugging Face |
| RLWRLD/RLDX-1.1-FT-GR1-IMG | VLA GR-1, imagen | Imagen (sin video) | BF16 | RLWRLD v2.0 | Hugging Face |
| RLDX-1.1-FT-LIBERO / FT-ROBOCASA | VLA otras tareas | Video | BF16 | RLWRLD v2.0 | Hugging Face |

Comparativas de parametros totales y rendimiento por tarea no disponibles. En memoria ocupada, este paquete BFP4 (5,24 GB) reduce aproximadamente un 40% el tamaño del BFP8 (6,98 GB); no se facilitan cifras de BF16 del modelo original para comparar directamente.

## Limitaciones y advertencias

- Licencia no comercial: los pesos estan bajo RLWRLD Model License v2.0, marcada como licencia completa no comercial en la model card; el uso comercial requiere licencia aparte. Los scripts auxiliares son Apache-2.0.
- Validacion sin hardware real: las pruebas se hicieron en emulacion GPU FP32 y `ttsim` sobre dos configuraciones de Blackhole, sin ejecucion en silicio fisico; el comportamiento real en Tensix puede diferir.
- Muestra de evaluacion pequena: solo 16 observaciones, lo que no permite descartar casos limite fuera de esa muestra.
- Especializacion estrecha: el modelo solo genera acciones para un robot GR-1 y una tarea de mesa; no es un asistente de proposito general y no hay soporte documentado de tool calling, agentes o generacion de texto libre.
- Riesgo de alucinacion y fallo de planificacion: no se documentan tasas de exito en tareas ni analisis de fallos; en control robotico un error de accion puede tener consecuencias fisicas.
- Dependencias de version fijas: `tensix-runner` >= v0.2.0 y `tensix-bfp-gptq` >= v0.5.0; el empaquetado no es compatible con runtimes GPU estandar (vLLM, llama.cpp, Ollama, TGI).
- Restriccion de ajuste fino: debe mantenerse `mask_padded_action_dims=True` al reentrenar desde este checkpoint.
- Marcas y afiliacion: proyecto comunitario independiente, sin afiliacion, respaldo o patrocinio de Tenstorrent Inc.
- Sesgos e idiomas: no disponibles; la model card no detalla composicion del dataset ni idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-FT-GR1
- Preentrenado: https://huggingface.co/RLWRLD/RLDX-1.1-PT
- Coleccion RLWRLD RLDX-1.1: https://huggingface.co/collections/RLWRLD/rldx-11
- Paper RLDX-1.1: https://arxiv.org/abs/2605.03269
- Paper referenciado: https://arxiv.org/abs/2505.09388
- Paper referenciado: https://arxiv.org/abs/2511.17441
- Pagina del proyecto: https://rlwrld.ai/rldx-1
- Codigo RLDX-1 v1.1.0: https://github.com/RLWRLD/RLDX-1/tree/v1.1.0
- Documentacion de optimizacion: https://github.com/RLWRLD/RLDX-1/blob/v1.1.0/docs/optimization.md
- Runtime Tensix: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion GPTQ BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/rldx-1.1-ft-gr1-tenstorrent-tensix/
- Licencia: LICENSE.md en el repositorio de Hugging Face
- Aviso de terceros: NOTICE en el repositorio de Hugging Face
