# omko-ai/Inkling-2-Mini-QNN

## Resumen

Inkling-2-Mini-QNN es una compilación cuantizada a 2 bits del modelo Inkling-2-Mini (26B de parámetros en arquitectura MoE) desarrollado por Thinking Machines Lab, publicada por omko-ai para ejecutarse sobre la NPU Hexagon del SoC Qualcomm Snapdragon 8 Elite Gen 5 (SM8850). El objetivo es llevar un modelo de razonamiento de escala media a teléfonos Android de gama alta, con un peso de 9,2 GB y un pico de memoria de 10,5 GB, algo viable en dispositivos con 12 o 16 GB de RAM.

La relevancia de esta ficha es doble: por un lado demuestra que la inferencia local de un MoE de 26B en un móvil es hoy una realidad medible (21,8 tokens/s en NPU, 1,68 s hasta el primer token con un prompt de 512 tokens); por otro, el formato es propietario de facto, ya que depende del runtime QAIRT 2.50.40 de Qualcomm y del ejecutable `omko`, lo que condiciona su portabilidad.

Esta build es solo texto (el modelo original acepta también imágenes) y conserva 32.768 tokens de contexto. La licencia del artefacto es la Omko Open Model License (OOML) v1.0, mientras que el modelo base se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base); compilado para NPU Hexagon via QAIRT |
| Parametros totales | 26B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 2 bits (omko-2bit); existen otras builds IQ2_XXS y Q2_K en GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | OOML v1.0 (artefacto); Apache 2.0 (modelo base) |
| Formato de pesos | binario compilado para QNN/QAIRT (no safetensors ni GGUF en este repo) |

Otros datos de la model card: tamano del repo 18,8 GB, tamano del modelo desplegado 9,2 GB, pico de memoria 10,5 GB, runtime QAIRT 2.50.40.260831, sistema Android con ordenador Linux/macOS/Windows y `adb`.

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos (MoE) de 26B parametros, desarrollado por Thinking Machines Lab; la model card de esta build no detalla el numero de parametros activos por token, la composicion del dataset ni si hubo RLHF/DPO. Tampoco se documenta en esta ficha el proceso de entrenamiento del modelo original.

La aportacion tecnica de esta publicacion es la compilacion: el artefacto omko-2bit se ha compilado para el backend QNN de Qualcomm y se ejecuta mediante el runtime QAIRT 2.50.40 sobre la NPU Hexagon del SM8850. El paquete `omko` (wheel de Python 0.2.0) incluye el runtime para el telefono y gestiona la instalacion en `/data/local/tmp/omko` mediante `adb`. La model card reporta que la cuantizacion a 2 bits conserva el 82,4% de la precision media del modelo original (86,9%) segun su conjunto de seis benchmarks, un resultado superior al de otras builds de 2 bits comparadas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de multiples pasos (la model card evalua GPQA Diamond, MMLU-Pro, AIME 2025 y HMMT).
- Generacion de codigo (evaluada con LiveCodeBench v6).
- Razonamiento matematico competitivo (AIME y HMMT).
- Inferencia local en dispositivo sin conexion a red.
- No soporta vision en esta build: el modelo original acepta imagenes, pero esta compilacion es solo texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repo.

## Casos de uso

- Asistente conversacional offline en movil: el modelo se instala en `/data/local/tmp/omko` y responde sin conexion, adecuado para aplicaciones de privacidad estricta donde los datos no pueden salir del dispositivo.
- Razonamiento matematico y cientifico en campo: con 32.768 tokens de contexto y buen rendimiento en AIME/HMMT, sirve para resolver problemas tecnicos en entornos sin red (obra, laboratorio, expediciones).
- Ayuda a la programacion en dispositivo: LiveCodeBench v6 forma parte de su evaluacion, por lo que puede asistir en tareas de codigo desde el propio telefono, sin enviar el codigo a un servidor.
- Prototipado de agentes locales: con 21,8 tokens/s en NPU y 1,68 s de latencia al primer token, es viable para iteraciones interactivas de razonamiento multi-paso en demos de investigacion.
- Evaluacion de cuantizacion extrema: util como referencia para investigadores que comparan tecnicas de compresion a 2 bits frente a IQ2_XXS, Q2_K_XL o AD-IQ2_M.
- Despliegue en hardware Qualcomm para pruebas de campo: permite medir el comportamiento real de un MoE de 26B en NPU movil antes de decidir una arquitectura de producto.
- Educacion y demostraciones: ejecutar un modelo de 26B en un telefono es un caso didactico para explicar MoE, cuantizacion y aceleracion por NPU.

## Benchmarks y rendimiento

Datos de la model card. La precision es la media de seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6). La velocidad se midio en un Xiaomi 17 Ultra: la build propia en NPU y las GGUF en llama.cpp sobre CPU.

| Build | Tamano (GB) | Velocidad (tok/s) | Precision |
|---|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 6,8 | 72,7% |
| Unsloth UD-Q2_K_XL | 9,1 | 6,5 | 75,7% |
| omko-2bit (esta build) | 9,2 | 21,8 | 82,4% |
| bartowski IQ2_XXS | 10,3 | 5,3 | 81,4% |
| Modelo original | 20,2 | no disponible | 86,9% |

Otros datos de rendimiento: primer token en 1,68 s para un prompt de 512 tokens; carga del modelo en unos 5 s tras la primera instalacion; copia inicial al dispositivo de unos 5 minutos.

## Requisitos de hardware

- Dispositivo: telefono Android con Snapdragon 8 Elite Gen 5 (SM8850) y NPU Hexagon; el ejemplo medido es un Xiaomi 17 Ultra.
- Memoria: pico de 10,5 GB, por lo que se recomienda un dispositivo con 12 GB de RAM o mas.
- Almacenamiento: 9,2 GB para el modelo mas el espacio del runtime.
- Runtime: Qualcomm QAIRT 2.50.40.260831, que no se redistribuye en el repo por restricciones de licencia de Qualcomm.
- Entorno de instalacion: ordenador con Linux, macOS o Windows, `adb`, `pipx` y la CLI de Hugging Face.
- GPU de escritorio: no aplica a esta build; para GPUs, CPUs y Macs existe la build GGUF del mismo autor.
- Otras builds del mismo modelo: PTL-OV para la GPU Arc B390 de Intel Panther Lake en Linux.
- Opciones de despliegue: `omko` (wheel de Python) sobre QAIRT; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 21,8 tokens/s en NPU; latencia al primer token de 1,68 s con prompt de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (media 6 bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-QNN (esta build) | 26B MoE, 2 bits | 32.768 | 82,4% | OOML v1.0 | NPU Snapdragon 8 Elite Gen 5 |
| Inkling-2-Mini original | 26B MoE | no disponible | 86,9% | Apache 2.0 | HF, texto e imagen |
| Inkling-2-Mini-llama_cpp-GGUF (Omko IQ2_XXS) | 26B MoE, 2 bits | no disponible | no disponible | OOML v1.0 | llama.cpp en GPU, CPU y Mac |
| AtomicChat AD-IQ2_M | 26B MoE, 2 bits | no disponible | 72,7% | no disponible | llama.cpp |
| Unsloth UD-Q2_K_XL | 26B MoE, 2 bits | no disponible | 75,7% | no disponible | llama.cpp |

## Limitaciones y advertencias

- Solo texto: pierde la capacidad de entrada de imagenes del modelo original.
- Solo ingles: los metadatos del repo declaran unicamente `en`.
- Dependencia fuerte de Qualcomm: requiere QAIRT 2.50.40.260831, cuya licencia impide redistribuirlo; sin el runtime, el modelo no funciona.
- Hardware muy especifico: limitado a Snapdragon 8 Elite Gen 5; no hay soporte para otras NPU ni para GPU de escritorio en este repo.
- Cuantizacion a 2 bits: perdida de 4,5 puntos porcentuales de precision media frente al modelo original (82,4% frente a 86,9%); mayor riesgo de errores en tareas de razonamiento fino.
- Riesgo de alucinacion: no se documenta en la model card; es esperable en un modelo de 2 bits, por lo que conviene validacion externa en produccion.
- Sesgos: no disponibles en la informacion proporcionada.
- Licencia OOML v1.0 para el artefacto: hay que revisar LICENSE y NOTICE antes de uso comercial; el modelo base es Apache 2.0, pero la compilacion anade condiciones propias.
- Proceso de instalacion no trivial: requiere `adb`, USB debugging, `pipx` y unos 5 minutos de copia inicial; no es un despliegue de un solo comando en produccion.
- Sin soporte documentado de tool calling ni de modo agente: no se debe asumir su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Build para Intel Panther Lake: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Organizacion Omko: https://huggingface.co/omko-ai
- Organizacion Thinking Machines Lab: https://huggingface.co/thinkingmachines
- Qualcomm Software Center (QAIRT): https://softwarecenter.qualcomm.com/
