# omko-ai/Inkling-2-Mini-QNN

## Resumen

Inkling-2-Mini-QNN es una cuantizacion de 2 bits (denominada omko-2bit) del modelo Inkling-2-Mini de Thinking Machines Lab, un modelo MoE de 26.000 millones de parametros, adaptada para ejecutarse en la NPU Hexagon de los telefonos Snapdragon 8 Elite Gen 5 (SM8850) mediante el runtime QAIRT 2.50.40 de Qualcomm. El repositorio lo publica omko-ai e incluye los pesos cuantizados, el runtime para el telefono y la herramienta `omko` empaquetada como wheel de Python.

El modelo resuelve un problema concreto: ejecutar un MoE de 26B en un telefono de gama alta con un presupuesto de memoria de unos 10,5 GB y una velocidad de generacion util. Segun la model card, alcanza 21,8 tokens/s en la NPU del Xiaomi 17 Ultra, frente a 5,3-6,8 tokens/s de otras builds GGUF de 2 bits ejecutadas en CPU con llama.cpp. La precision media en seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6) es del 82,4 %, frente al 86,9 % del modelo original.

Es relevante porque demuestra que la cuantizacion agresiva a 2 bits combinada con aceleracion NPU permite desplegar modelos de razonamiento de escala 26B en dispositivos moviles, con una perdida de precision de 4,5 puntos porcentuales respecto al modelo original y un tamano de 9,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), modelo base transformer; cuantizacion omko-2bit para NPU Hexagon |
| Parametros totales | 26B (modelo base Inkling-2-Mini) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | omko-2bit (2 bits); el repo hermano GGUF ofrece Omko IQ2_XXS (10,1 GB) y Omko Q2_K (9,1 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | OOML v1.0 (Omko Open Model License); modelo base bajo Apache 2.0 |
| Formato de pesos | Formato propietario QNN para QAIRT 2.50.40 (repo de 9,2 GB); variantes GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un Mixture of Experts de 26.000 millones de parametros desarrollado por Thinking Machines Lab. Acepta entrada de texto e imagen en su version original; esta build QNN es solo de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio cuantizado no los detalla.

La innovacion tecnica destacable de esta build es el pipeline de cuantizacion "Omko Fit v1", que produce pesos de 2 bits optimizados para el motor Hexagon NPU de Qualcomm. El runtime empleado es QAIRT 2.50.40, que no se redistribuye en el repositorio por restricciones de licencia de Qualcomm y debe descargarse aparte desde el Software Center de Qualcomm. La ejecucion se controla desde un ordenador (Linux, macOS o Windows) con `adb` conectado a un telefono Android con depuracion USB activada; el modelo se instala en `/data/local/tmp/omko` del dispositivo.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento de nivel avanzado: el modelo base se evalua en GPQA Diamond, MMLU-Pro, AIME 2025 y HMMT February 2025/2026, lo que indica capacidad de razonamiento cientifico y matematico competitivo.
- Generacion de codigo: evaluado en LiveCodeBench v6.
- Entrada solo de texto en esta build (el modelo original tambien acepta imagenes).
- Capacidades multilingues limitadas al ingles segun el campo de idiomas del repositorio.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional offline en telefono: el modelo se ejecuta integramente en la NPU del Snapdragon 8 Elite Gen 5 con 10,5 GB de memoria pico, lo que permite un asistente sin conexion a la nube con contexto de 32.768 tokens para conversaciones multi-turno largas.
- Razonamiento matematico y cientifico en movilidad: con una precision media del 82,4 % en AIME, HMMT y GPQA Diamond, es adecuado para resolver problemas de competicion y consultas tecnicas desde el telefono.
- Asistencia de programacion en dispositivo: la puntuacion en LiveCodeBench v6 y el contexto de 32K permiten autocompletado, explicacion de codigo y depuracion de fragmentos sin enviar codigo a servicios externos.
- Prototipado de aplicaciones Android con IA local: la herramienta `omko` (wheel de Python, version 0.5.2) y el comando `omko chat` facilitan integrar el modelo en flujos de desarrollo y pruebas sobre dispositivo real.
- Evaluacion de cuantizacion de 2 bits: el repositorio publica una comparativa frente a builds de AtomicChat, Unsloth y bartowski, util para investigar el compromiso entre tamano, velocidad y precision en cuantizacion extrema.
- Diagnostico y soporte de despliegue: el comando `omko doctor` comprueba el ordenador y el telefono e imprime una solucion para cada problema, lo que simplifica la puesta en marcha en entornos de produccion o laboratorio.
- Escenarios con requisitos de privacidad: al ejecutarse localmente en el telefono, los datos no salen del dispositivo, lo que encaja en aplicaciones sensibles donde no se permite el envio a la nube.

## Benchmarks y rendimiento

La model card publica una comparativa de precision media en seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6) y velocidad de generacion medida en un Xiaomi 17 Ultra (la build omko en NPU; las builds GGUF en CPU con llama.cpp):

| Build | Tamano (GB) | Velocidad (tok/s) | Precision |
|---|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 6,8 | 72,7 % |
| Unsloth UD-Q2_K_XL | 9,1 | 6,5 | 75,7 % |
| omko-2bit (esta build) | 9,2 | 21,8 | 82,4 % |
| bartowski IQ2_XXS | 10,3 | 5,3 | 81,4 % |
| Modelo original | 20,2 | no disponible | 86,9 % |

Otros datos de rendimiento de la build: primer token en 1,68 s para un prompt de 512 tokens, memoria pico de 10,5 GB y contexto de 32.768 tokens. No se desglosan las puntuaciones individuales por benchmark.

## Requisitos de hardware

- Hardware objetivo: Snapdragon 8 Elite Gen 5 (SM8850) con NPU Hexagon; el modelo no esta pensado para GPU de escritorio en este repositorio.
- Memoria: 9,2 GB de pesos y 10,5 GB de memoria pico en el dispositivo.
- Telefono Android con depuracion USB activada y un ordenador (Linux, macOS o Windows) con `adb`, `pipx` y la CLI de Hugging Face.
- Runtime obligatorio: Qualcomm QAIRT 2.50.40, descargable desde el Software Center de Qualcomm (no incluido en el repo por licencia).
- Despliegue: herramienta `omko` 0.5.2 (wheel `omko-0.5.2-py3-none-any.whl`), comandos `omko chat`, `omko device install` y `omko doctor`.
- Alternativas en otras plataformas: repo GGUF para llama.cpp en GPU, CPU y Mac (Omko IQ2_XXS de 10,1 GB y Omko Q2_K de 9,1 GB); repo PTL-OV para la GPU Arc B390 de Intel Panther Lake en Linux.
- Latencia y throughput: 21,8 tokens/s de generacion y 1,68 s hasta el primer token con prompt de 512 tokens en el Xiaomi 17 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (media 6 benchmarks) | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-QNN (omko-2bit) | 26B MoE | 32.768 | 82,4 % | 21,8 tok/s (NPU) | OOML v1.0 | Hugging Face, requiere QAIRT 2.50.40 |
| AtomicChat AD-IQ2_M | 26B MoE | no disponible | 72,7 % | 6,8 tok/s (CPU) | no disponible | build GGUF de terceros |
| Unsloth UD-Q2_K_XL | 26B MoE | no disponible | 75,7 % | 6,5 tok/s (CPU) | no disponible | build GGUF de terceros |
| bartowski IQ2_XXS | 26B MoE | no disponible | 81,4 % | 5,3 tok/s (CPU) | no disponible | build GGUF de terceros |
| Inkling-2-Mini (original) | 26B MoE | no disponible | 86,9 % | no disponible | Apache 2.0 | Hugging Face, texto e imagen |

## Limitaciones y advertencias

- Solo entrada de texto: esta build pierde la capacidad de vision del modelo original.
- Solo ingles: el campo de idiomas del repositorio indica unicamente `en`.
- Precision reducida: 82,4 % frente al 86,9 % del original, una perdida de 4,5 puntos porcentuales en la media de seis benchmarks.
- Dependencia de QAIRT 2.50.40: el runtime de Qualcomm no se redistribuye y su licencia impide incluirlo en el repositorio; sin el, el modelo no funciona.
- Licencia OOML v1.0 para esta build (el modelo base es Apache 2.0): es necesario revisar LICENSE y NOTICE antes de uso comercial.
- Hardware muy especifico: solo Snapdragon 8 Elite Gen 5 (SM8850); para otras plataformas hay que usar los repos GGUF o PTL-OV.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo generativo de texto, aplica el caveat habitual en produccion.
- La instalacion en el telefono reemplaza el contenido de `/data/local/tmp/omko` por defecto, lo que puede afectar a otras builds instaladas en esa carpeta.
- No se documentan sesgos conocidos ni soporte de tool calling o agentes en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Build para Intel Panther Lake: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Receta Omko Fit v1 y changelog: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Qualcomm Software Center (QAIRT 2.50.40): https://softwarecenter.qualcomm.com/
- Organizacion Thinking Machines Lab: https://huggingface.co/thinkingmachines
