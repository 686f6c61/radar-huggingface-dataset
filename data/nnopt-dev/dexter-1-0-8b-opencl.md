# nnopt-dev/Dexter-1-0.8B-OpenCL

## Resumen

Dexter-1-0.8B-OpenCL es un port nativo en OpenCL de Dexter-1-0.8B, un modelo de computer use que controla el puntero del raton a partir de dos fotogramas de pantalla, una instruccion en lenguaje natural y 60 estados previos del cursor. Lo publica el usuario nnopt-dev (plataforma nnopt.dev) como artefacto de despliegue optimizado, no como un modelo entrenado desde cero: los pesos derivan de SteelmanLabs/Dexter-1-0.8B y la contribucion del repositorio es el runtime en C++ y kernels OpenCL C que ejecutan todo el calculo en la GPU de un Samsung Galaxy S26+ (Adreno 840) sin otro motor de inferencia.

El modelo tiene 0,8B de parametros, integra un tower de vision y un modelo de lenguaje de la familia Qwen3.5 con capas de tipo gated delta, y consume un prompt de 512 tokens junto con observaciones visuales de 1280x800. El paquete es relevante porque demuestra inferencia multimodal en el propio dispositivo a 1,12-1,14 s por paso en int8 (1,6-1,7 s en FP16), con 2,2 GB de memoria pico, lo que abre la puerta a agentes GUI y de robotica suaves ejecutados localmente sin depender de la nube.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 2,9 GB con dos carpetas, `sm8850-gpu-fp16` y `sm8850-gpu-int8`. La verificacion del autor compara las salidas con el codigo de referencia sobre 15 casos, con coseno minimo de 0,99922 y error relativo maximo de 4,3% en int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: tower de vision + modelo de lenguaje Qwen3.5 con capas de atencion y gated delta, seguido de cabezas de puntero, gesto y estado |
| Parametros totales | 0,8B (0,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens de prompt (`input_ids` y `attention_mask` con forma [1, 512]); ventana de observacion: 2 fotogramas + 60 estados del cursor |
| Tipos de cuantizacion | int8 (pesos y activaciones en todas las matmuls del tower de vision y del LM; embedding y atencion del LM en fp16; residual, normas, estado recurrente y cabezas en fp32) y fp16 (acumulacion fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `build/weights.bin` con `weights.idx` propios del runtime nnopt (1,16 GB en int8; 1,72 GB en fp16), convertidos desde SteelmanLabs/Dexter-1-0.8B |

## Arquitectura y entrenamiento

La arquitectura combina un tower de vision y un modelo de lenguaje de la familia Qwen3.5 que incluye capas gated delta junto con capas de atencion. Sobre ese backbone se anaden cabezas especializadas que producen la posicion del puntero, el tipo de gesto y el estado de la tarea. Las entradas son dos fotogramas de pantalla consecutivos en uint8 con forma [2, 3, 800, 1280], 60 estados de cursor con forma [60, 5], marcas temporales de observacion (`obs_times`) y el texto de la instruccion; la salida es una accion discreta mas las coordenadas del puntero.

No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens vistos, si hubo fine-tuning supervisado, RLHF o DPO, ni sobre el proceso de alineacion. El repositorio tampoco documenta el procedimiento de conversion desde el modelo base. La innovacion tecnica de esta publicacion no esta en el entrenamiento, sino en el proceso de optimizacion: un runtime propio en C++ que ejecuta en la GPU Adreno 840 todas las etapas numericas (redimensionado y normalizacion de fotogramas, tower de vision, LM, cabezas y decodificacion de la accion), mientras la CPU se limita a leer ficheros, copiar buffers y lanzar kernels. La cuantizacion int8 aplicada solo a las matmuls del tower de vision y del LM, manteniendo fp16 en embedding y atencion, reduce el peso de 1,72 GB a 1,16 GB y acelera el paso en 1,6-1,7x sin degradar la coincidencia de gesto y estado de tarea con la referencia.

## Capacidades

- Generacion de acciones de control de raton: coordenadas del puntero y tipo de gesto (por ejemplo, UP con confianza 0,9991).
- Computer use a partir de capturas de pantalla: interpreta frames de 1280x800 y una instruccion textual.
- Seguimiento de estado de tarea ("task in progress"), util para bucles de agente con varios pasos.
- Razonamiento multi-paso sobre historial: consume 60 estados previos del cursor ademas de los dos fotogramas mas recientes.
- Entrada multimodal: combinacion de imagen (vision) y texto de instruccion.
- Inferencia local en GPU movil via OpenCL 3.0, sin servicio remoto.
- Compatible con flujos de trabajo mediante adb para desplegar y ejecutar en dispositivo Android.
- Thinking mode y tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de GUI en Android con agentes locales: el modelo recibe dos fotogramas y la instruccion y devuelve "pointer at (559.4, 405.9), gesture UP"; encaja en asistentes que pulsan botones concretos ("Click the blue Submit button") sin salir del telefono gracias al runtime OpenCL.
- Control de brazos roboticos o manipuladores guiados por vision: la etiqueta `pipeline: robotics` y la salida de puntero y gesto permiten reutilizar la accion como target de trayectoria en tareas de palpado o recogida.
- Pruebas de regresion de UI sobre capturas reales: el int8 reproduce las mismas decisiones de gesto y estado que la referencia en los 15 casos evaluados, lo que sirve para validar pipelines antes de desplegar en produccion.
- Prototipado offline de computer use en campo (tablets, moviles, robots) sin conectividad, aprovechando los 2,2 GB de memoria pico y la carga en 0,54 s en int8.
- Investigacion en agentes GUI con latencia de paso conocida: los 1,12 s en int8 con 1,41 s promedio en 10 minutos sostenidos permiten disenar bucles con presupuesto temporal realista.
- Verificacion de ports a hardware nuevo: el kit de reproduccion (`REPRO.md`, `report.html`, `fetch.sh`, `deploy.sh`) sirve como plantilla para portar otros modelos al Adreno 840 o a Adreno equivalentes.
- Evaluacion comparativa FP16 vs int8 en el propio dispositivo: las dos carpetas permiten medir el compromiso entre latencia (1,75 s frente a 1,12 s), peso (1,72 GB frente a 1,16 GB) y fidelidad numerica (coseno minimo 0,99950 frente a 0,99922).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor solo reporta verificaciones de fidelidad frente al codigo de referencia y mediciones de latencia y memoria en el Xiaomi/Samsung Galaxy S26+.

| Metrica | `sm8850-gpu-int8` | `sm8850-gpu-fp16` |
|---|---|---|
| Tiempo por paso (benchmark del autor) | 1,12 s | 1,75 s |
| Medida en el mismo telefono, lado a lado | 1,14 s | 1,84 s |
| Carga del modelo | 0,54 s | 1,11 s |
| Memoria pico | 2.230 MB | 2.418 MB |
| Peso de los pesos | 1,16 GB | 1,72 GB |
| Coseno minimo (15 casos) | 0,99922 | 0,99950 |
| Error relativo maximo (15 casos) | 4,3% | 3,3% |
| Precision | int8 en matmuls de vision y LM | fp16 con acumulacion fp32 |
| Job nnopt | NN-7D8DBF (optimize de NN-AB1C46) | NN-AB1C46 (port) |

El autor anade que la ejecucion sostenida de 10 minutos en int8 promedia 1,41 s por paso, con un maximo final de 1,54 s por calentamiento del dispositivo. En FP16, el paso se reparte en unos 750 ms para vision y 980 ms para el modelo de lenguaje.

## Requisitos de hardware

- Dispositivo objetivo: movil con GPU Adreno y driver OpenCL 3.0; probado en Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, SM8850, Adreno 840), Android 16.
- Memoria libre necesaria: aproximadamente 2,5 GB (pico medido 2.230 MB en int8 y 2.418 MB en FP16).
- No cabe en GPU de consumo de escritorio en el formato actual: el runtime solo se ha compilado y validado para Android con OpenCL; no se distribuyen pesos en GGUF, safetensors ni version para CUDA o Metal.
- Despliegue: `fetch.sh` y `deploy.sh` via adb (pc con Linux x86-64 o macOS arm64, git, curl, unzip y python3); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Compilacion de kernels OpenCL una vez en el dispositivo durante el despliegue.
- Latencia: 1,12 s por paso en int8 y 1,75 s en FP16 en el benchmark; 1,41 s de media en 10 minutos sostenidos en int8; carga de 0,54 s y 1,11 s respectivamente.
- Reconstruccion del paquete: requiere Linux x86-64 o macOS arm64 con git, curl, unzip y python3 (entorno venv).

## Comparativa con modelos similares

| Modelo | Parametros | Runtime / destino | Latencia por paso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnopt-dev/Dexter-1-0.8B-OpenCL | 0,8B | OpenCL nativo en Adreno 840 (Android) | 1,12 s (int8) / 1,75 s (FP16) | Apache 2.0 | Publicado el 25/12/2026; 0 descargas, 0 likes |
| SteelmanLabs/Dexter-1-0.8B | 0,8B (modelo base) | Referencia sin runtime movil propio documentado | no disponible | Apache 2.0 | Disponible en Hugging Face; repo en GitHub |
| Otros modelos de computer use / agentes GUI de ~0,8B | no disponible | no disponible | no disponible | no disponible | no disponible |

Todos los datos de esta tabla provienen de la informacion proporcionada; no hay caracteristicas publicadas de alternativas equivalentes en tamano o tarea dentro de este material. Los dos modelos comparados comparten pesos en la practica, porque el segundo es el origen del primero; la diferencia real esta en el runtime (OpenCL nativo en GPU movil frente a una ejecucion de referencia).

## Limitaciones y advertencias

- Es un port de ingenieria sobre Dexter-1-0.8B, no un modelo nuevo: cualquier limitacion del modelo base en percepcion visual, precision del puntero o manejo de instrucciones se hereda sin cambios.
- Sesgos conocidos: no se documenta analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion: no evaluado en el material publicado; las pruebas de fidelidad miden coincidencia con la referencia, no correccion funcional sobre tareas reales.
- Idiomas: el autor no declara soporte multilingue; la unica instruccion de ejemplo esta en ingles ("Click the blue Submit button") y no hay datos sobre comportamiento en castellano.
- Contexto muy acotado: 512 tokens de prompt; instrucciones largas o historiales extensos no caben y requieren resumened o troceado previo.
- Resolucion fijada a 1280x800 y formato de entrada rigido (`frames` uint8 [2,3,800,1280], `states` [60,5], `obs_times` [60]); cualquier interfaz de pantalla distinta exige redimensionar y adaptar el pipeline.
- Dependencia de hardware: solo validado en Galaxy S26+ con OpenCL 3.0; otros Adreno, Mali o desktop pueden no compilar o no ejecutarse sin cambios y no hay mediciones.
- Licencia: Apache 2.0 permitiria uso comercial, pero el runtime es codigo especifico de nnopt y las cabezas y pesos derivan de Dexter-1-0.8B; se debe revisar el NOTICE y la licencia del modelo base antes de redistribuir en produccion.
- Repositorio sin traccion ni revisiones: 0 descargas y 0 likes en la fecha de creacion; sin garantia de mantenimiento ni actualizaciones.
- No hay soporte para tool calling, agentes genericos ni modos de razonamiento prolongado documentados; su alcance es la prediccion de acciones de puntero y gesto.
- Latencia degrada con el calor: en 10 minutos sostenidos pasa de 1,14 s a 1,54 s por paso, lo que puede afectar a tareas de larga duracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnopt-dev/Dexter-1-0.8B-OpenCL
- Carpeta int8: https://huggingface.co/nnopt-dev/Dexter-1-0.8B-OpenCL/tree/main/sm8850-gpu-int8
- Carpeta FP16: https://huggingface.co/nnopt-dev/Dexter-1-0.8B-OpenCL/tree/main/sm8850-gpu-fp16
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Codigo del modelo base: https://github.com/Steelman-Labs/dexter
- Plataforma del autor: https://nnopt.dev
- Fichero de configuracion: https://huggingface.co/nnopt-dev/Dexter-1-0.8B-OpenCL/resolve/main/config.json
