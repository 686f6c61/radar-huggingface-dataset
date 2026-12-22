# omko-ai/Inkling-2-Mini-QNN

## Resumen

Inkling-2-Mini-QNN es una cuantizacion de 2 bits (denominada omko-2bit) del modelo Inkling-2-Mini de Thinking Machines Lab, un modelo MoE de 26.000 millones de parametros totales. El repositorio lo publica omko-ai y esta empaquetado especificamente para ejecutarse en la NPU Hexagon del Snapdragon 8 Elite Gen 5 (SM8850) de telefonos Android, mediante el runtime QAIRT 2.50.40 de Qualcomm y la herramienta `omko`.

El modelo resuelve un problema concreto: llevar un MoE de 26B a un telefono movil con un peso de 9,2 GB y un pico de memoria de 10,5 GB, manteniendo una precision media del 82,4% en seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6), frente al 86,9% del modelo original. En una Xiaomi 17 Ultra alcanza 21,8 tokens/s generando en la NPU, muy por encima de los 5,3-6,8 tokens/s de otras builds de 2 bits ejecutadas en CPU con llama.cpp.

Es relevante ahora porque demuestra que la inferencia de modelos MoE grandes en NPU de movil es viable con cuantizacion agresiva y un runtime especifico, aunque a costa de perder la entrada de imagenes del modelo original y de requerir hardware muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); detalles internos de la arquitectura base no disponibles |
| Parametros totales | 26B (segun la model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 2 bits (omko-2bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | OOML (license_name: ooml, license: other) |
| Formato de pesos | QNN (runtime Qualcomm QAIRT 2.50.40); no es safetensors ni GGUF |
| Tamano del repo | 9,2 GB |
| Memoria pico en dispositivo | 10,5 GB |
| Entrada | Solo texto (el modelo original tambien acepta imagenes) |
| Hardware objetivo | Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon |
| Runtime | QAIRT 2.50.40 |
| Sistema | Android, con ordenador Linux, macOS o Windows y `adb` |
| Libreria | qnn |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE de 26.000 millones de parametros totales desarrollado por Thinking Machines Lab. Esta build concreta no ha sido reentrenada: es una cuantizacion a 2 bits del modelo base, generada con la receta Omko Fit v1, y compilada para el runtime QNN de Qualcomm con el objetivo de ejecutarse en la NPU Hexagon del SM8850.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF o DPO. Tampoco se detallan innovaciones de arquitectura interna mas alla de que se trata de un MoE. La innovacion destacable de esta build es de despliegue: una cuantizacion de 2 bits que conserva el 82,4% de precision media (frente al 86,9% del original) y que se ejecuta en NPU con un pico de 10,5 GB de memoria, con un tiempo hasta el primer token de 1,68 s para un prompt de 512 tokens.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y matematicas: el modelo base se evalua en GPQA Diamond, MMLU-Pro, AIME 2025 y HMMT, lo que indica capacidad de razonamiento avanzado y resolucion de problemas matematicos.
- Generacion de codigo: se evalua en LiveCodeBench v6.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas del repositorio.
- Entrada solo texto: no procesa imagenes, a diferencia del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no soportados en esta build.

## Casos de uso

- Asistente conversacional en el propio telefono: el modelo corre en la NPU Hexagon con 10,5 GB de pico de memoria y 21,8 tokens/s, lo que permite mantener conversaciones multi-turno con hasta 32.768 tokens de contexto sin salir del dispositivo ni enviar datos a la nube.
- Razonamiento matematico y cientifico offline: con 82,4% de precision media en GPQA Diamond, MMLU-Pro, AIME y HMMT, es adecuado para resolver problemas tecnicos en entornos sin conectividad, como tecnicos de campo o estudiantes.
- Asistencia a la programacion en movil: la evaluacion en LiveCodeBench v6 indica capacidad de generar y revisar codigo; puede integrarse en editores o terminales Android para autocompletado y explicacion de fragmentos.
- Prototipado de aplicaciones de IA en Android: los desarrolladores pueden usar el paquete `omko` (wheel de Python) y `adb` para desplegar y probar el modelo en un dispositivo real antes de decidir una arquitectura en la nube.
- Evaluacion de cuantizacion extrema: sirve como referencia para investigar el compromiso entre tamano (9,2 GB), velocidad (21,8 tokens/s en NPU) y precision (82,4%) frente a builds GGUF de 2 bits (5,3-6,8 tokens/s en CPU).
- Procesamiento de documentos largos en dispositivo: con 32.768 tokens de contexto puede resumir o responder preguntas sobre informes, contratos o articulos extensos sin conexion.
- Privacidad y cumplimiento: al ejecutarse localmente en el telefono, es apto para escenarios donde los datos no pueden salir del dispositivo (sanidad, legal, datos personales).

## Benchmarks y rendimiento

Datos publicados en la model card (precision media en seis benchmarks: GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6; velocidad medida en una Xiaomi 17 Ultra):

| Build | Tamano (GB) | Velocidad (tok/s) | Precision | Entorno de ejecucion |
|---|---|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 6,8 | 72,7% | llama.cpp en CPU |
| Unsloth UD-Q2_K_XL | 9,1 | 6,5 | 75,7% | llama.cpp en CPU |
| omko-2bit (esta build) | 9,2 | 21,8 | 82,4% | NPU Hexagon (omko) |
| bartowski IQ2_XXS | 10,3 | 5,3 | 81,4% | llama.cpp en CPU |
| Modelo original | 20,2 | no disponible | 86,9% | no disponible |

No se publican resultados desglosados por benchmark individual, solo la media de los seis. Tampoco hay datos de rendimiento fuera del dispositivo objetivo.

## Requisitos de hardware

- VRAM/memoria: 10,5 GB de pico en el dispositivo; el repositorio ocupa 9,2 GB.
- Hardware objetivo: Snapdragon 8 Elite Gen 5 (SM8850) con NPU Hexagon. No funciona en otras NPU ni en GPU de escritorio con este repositorio.
- No cabe en GPU consumer convencional mediante este formato: para RTX 4090, A100, H100 o similares hay que usar la build GGUF de omko-ai (9,1 a 14,5 GB) con llama.cpp, o la build MLX para Apple Silicon, o la build PTL-OV para Intel Panther Lake.
- Despliegue: herramienta `omko` (wheel Python 0.5.2, instalable con pipx) mas QAIRT 2.50.40 de Qualcomm, que no se redistribuye en el repositorio por restricciones de licencia de Qualcomm. Requiere Android con depuracion USB activada y un ordenador con `adb`.
- Latencia y throughput: primer token en 1,68 s para un prompt de 512 tokens; generacion a 21,8 tokens/s en la NPU de la Xiaomi 17 Ultra.
- Opciones de despliegue alternativas: llama.cpp (build GGUF), oMLX en Apple Silicon, `omko` sobre la GPU Arc B390 de Intel Panther Lake en Linux.
- Comando de diagnostico: `omko doctor omko-ai/Inkling-2-Mini-QNN` comprueba ordenador y telefono.

## Comparativa con modelos similares

| Modelo / build | Parametros | Contexto | Precision (media 6 benchmarks) | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-QNN (omko-2bit) | 26B MoE | 32.768 | 82,4% | 21,8 tok/s (NPU SM8850) | OOML | Hugging Face, solo NPU Snapdragon 8 Elite Gen 5 |
| Inkling-2-Mini original | 26B MoE | no disponible | 86,9% | no disponible | no disponible | Hugging Face (thinkingmachines) |
| Inkling-2-Mini llama_cpp-GGUF | 26B MoE | no disponible | no disponible por build | 5,3-6,8 tok/s (CPU, builds 2 bits) | no disponible | Hugging Face, GPU/CPU con llama.cpp |
| Inkling-2-Mini AppleSilicon-MLX | 26B MoE | no disponible | no disponible | no disponible | no disponible | Hugging Face, Macs Apple Silicon |
| Inkling-2-Mini PTL-OV | 26B MoE | no disponible | no disponible | no disponible | no disponible | Hugging Face, GPU Arc B390 (Panther Lake) |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: pierde la capacidad de entrada de imagenes del modelo original.
- Solo ingles: el campo de idiomas del repositorio indica unicamente `en`; el rendimiento en castellano no esta documentado.
- Perdida de precision: 82,4% frente al 86,9% del original, una caida de 4,5 puntos porcentuales en la media de los seis benchmarks.
- Hardware muy restrictivo: requiere un Snapdragon 8 Elite Gen 5 (SM8850) con NPU Hexagon; no es portable a otros dispositivos.
- Dependencia de QAIRT 2.50.40: Qualcomm no permite redistribuirlo, por lo que el usuario debe descargarlo por su cuenta desde su software center; la herramienta `omko` se detiene si la version no coincide.
- Licencia OOML: es una licencia "other" distinta de las licencias abiertas habituales; hay que revisar el archivo LICENSE antes de cualquier uso comercial o redistribucion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto, agravado por la cuantizacion a 2 bits.
- Memoria: 10,5 GB de pico pueden competir con el resto del sistema en telefonos con 12 GB de RAM; no se documenta comportamiento en dispositivos con menos memoria.
- Instalacion invasiva: la primera ejecucion descarga 9,2 GB e instala el modelo en `/data/local/tmp/omko` del telefono, reemplazando lo que hubiera alli.
- Sin datos de tool calling, agentes ni modo thinking: no se puede asumir su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Build para Apple Silicon (MLX): https://huggingface.co/omko-ai/Inkling-2-Mini-AppleSilicon-MLX
- Build para Intel Panther Lake: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Receta Omko Fit v1 y changelog: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Qualcomm Software Center (QAIRT 2.50.40): https://softwarecenter.qualcomm.com/
- Pagina del autor Thinking Machines Lab en Hugging Face: https://huggingface.co/thinkingmachines
