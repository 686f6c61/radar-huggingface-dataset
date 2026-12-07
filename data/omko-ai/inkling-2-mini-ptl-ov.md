# omko-ai/Inkling-2-Mini-PTL-OV

## Resumen

Inkling-2-Mini-PTL-OV es una compilación cuantizada a 2 bits del modelo Inkling-2-Mini, desarrollado originalmente por Thinking Machines Lab. La ha publicado omko-ai para ejecutarse sobre la GPU integrada Arc B390 de los procesadores Intel Core Ultra serie 3 (arquitectura Panther Lake), usando el runtime propio `omko-run` sobre OpenVINO. El modelo base es un Mixture of Experts (MoE) de 26.000 millones de parámetros totales que, en su versión original, acepta entrada de texto e imágenes.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 26B en hardware de consumo integrado (GPU de portátil), reduciendo el peso de 20,2 GB del modelo original a 8,9 GB con una pérdida de precisión medida de 4,5 puntos porcentuales sobre la media de seis benchmarks. Es, por tanto, una pieza pensada para despliegue local en portátiles Intel de última generación, no para servidores.

Esta build está limitada a entrada de solo texto (la multimodalidad del modelo original se pierde en esta cuantización), a Linux con Ubuntu 24.04 o superior y a máquinas con Panther Lake. Existe una build alternativa en GGUF para llama.cpp pensada para otras GPU, CPU y Macs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; el modelo base es de Thinking Machines Lab. Detalle de capas y atención: no disponible |
| Parametros totales | 26B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (en esta build) |
| Tipos de cuantizacion | 2 bits (omko-2bit); el repo incluye pesos en formato OpenVINO IR |
| Idiomas soportados | en (inglés) |
| Licencia | OOML v1.0 (Omko Open Model License); el modelo base es Apache 2.0 |
| Formato de pesos | OpenVINO IR (runtime `omko-run` 0.5.1, OpenVINO 2026.4.1) |
| Tamano del repo | 9,0 GB (pesos 8,9 GB) |
| Memoria pico en inferencia | 17,2 GB |
| Hardware objetivo | Intel Core Ultra serie 3 (Panther Lake), GPU Arc B390 |
| Entrada | Solo texto en esta build (el original acepta imágenes) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un Mixture of Experts de 26.000 millones de parámetros totales publicado por Thinking Machines Lab. La model card de esta build no detalla el número de expertos, el número de parámetros activos por token, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se especifica el número de tokens de entrenamiento. Toda esa información debe consultarse en la model card del modelo original.

La innovación técnica de esta build concreta no está en la arquitectura, sino en el pipeline de cuantización y en el runtime. omko-2bit consigue 82,4 % de precisión media con 8,9 GB, frente al 72,7 % de AtomicChat AD-IQ2_M (8,7 GB) o el 75,7 % de Unsloth UD-Q2_K_XL (9,1 GB). El runtime `omko-run` instala OpenVINO 2026.4.1 y, si la máquina no tiene driver de GPU Intel, despliega el compute runtime 26.22.38646.4 en el directorio del usuario sin privilegios de administrador. La carga inicial tarda unos 50 segundos y las posteriores unos 10 segundos.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y matemáticas: la evaluación incluye GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025 y HMMT febrero 2026, lo que indica entrenamiento orientado a razonamiento y competición matemática.
- Generación de código: evaluado en LiveCodeBench v6.
- Ventana de contexto de 65.536 tokens, adecuada para documentos largos y conversaciones extensas.
- Solo texto en esta build: la capacidad de visión del modelo original no está disponible aquí.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.
- Multilingüe: limitado a inglés según la metadata del repo.

## Casos de uso

- Asistente de desarrollo en portátil: un ingeniero puede ejecutar el modelo localmente en un portátil Panther Lake con 17,2 GB de memoria pico y usarlo para revisión de código, explicación de fragmentos y generación de tests sin enviar código a la nube.
- Razonamiento matemático offline: con contexto de 65.536 tokens y entrenamiento evaluado en AIME y HMMT, sirve para resolver problemas de competición y verificar demostraciones paso a paso en entornos sin conectividad.
- Procesamiento de documentación larga: la ventana de 65.536 tokens permite resumir contratos, informes técnicos o hilos de correo extensos en una sola pasada.
- Atención al cliente en local: despliegue de un chatbot conversacional en inglés sobre hardware de oficina con GPU integrada, sin coste de API y con datos que no salen del dispositivo.
- Prototipado y evaluación de modelos MoE: investigadores pueden comparar el comportamiento de un MoE de 26B cuantizado a 2 bits frente al original con una diferencia de precisión medida y reproducible.
- Educación y demos: al cargar en unos 10 segundos tras la primera ejecución, es viable para talleres y demostraciones en vivo sobre portátiles Intel.
- Automatización de tareas de código en CI local: integrable en scripts que invoquen `omko chat` para generar parches o revisiones en máquinas de desarrollo con Panther Lake.

## Benchmarks y rendimiento

La model card publica una comparativa de precisión media sobre seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6) entre distintas builds de baja precisión:

| Build | Tamano (GB) | Precision media |
|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 72,7 % |
| omko-2bit (esta build) | 8,9 | 82,4 % |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7 % |
| bartowski IQ2_XXS | 10,3 | 81,4 % |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4 % |
| ISTA IQ3_XXS | 10,6 | 81,4 % |
| Modelo original | 20,2 | 86,9 % |

No se han publicado resultados desglosados por benchmark individual en la información disponible.

## Requisitos de hardware

- GPU: Intel Arc B390 integrada en procesadores Intel Core Ultra serie 3 (Panther Lake). No está pensada para GPU discretas.
- Memoria pico: 17,2 GB durante la inferencia, con pesos de 8,9 GB.
- Sistema operativo: Linux, Ubuntu 24.04 o superior.
- Runtime: `omko-run` 0.5.1, que instala OpenVINO 2026.4.1. Se instala vía `pipx` desde el wheel incluido en el repo.
- Driver: si la máquina no tiene driver de GPU Intel, `omko` instala el compute runtime 26.22.38646.4 en el home del usuario sin permisos de administrador; se puede retirar con `omko gpu-runtime remove`.
- Latencia de carga: unos 50 segundos la primera vez (incluye descarga de 9,0 GB) y unos 10 segundos en ejecuciones posteriores.
- Throughput en tokens por segundo: no disponible.
- Alternativas de despliegue: para otras GPU, CPU y Macs existe la build GGUF del mismo autor (Omko IQ2_XXS de 10,1 GB y Omko Q2_K de 9,1 GB) para llama.cpp. vLLM, TGI y Ollama no están soportados por esta build.
- Diagnóstico: `omko doctor omko-ai/Inkling-2-Mini-PTL-OV` comprueba la máquina e imprime la corrección de cada problema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PTL-OV (esta build) | 26B MoE, 2 bits | 65.536 | 82,4 % | OOML v1.0 | OpenVINO, solo Panther Lake |
| Inkling-2-Mini original | 26B MoE | no disponible | 86,9 % | Apache 2.0 | Pesos completos, texto e imagen |
| Inkling-2-Mini-llama_cpp-GGUF (Omko) | 26B MoE, 2 bits | no disponible | no disponible | OOML v1.0 | GGUF, GPU/CPU/Mac |
| AtomicChat AD-IQ2_M | 26B MoE, 2 bits | no disponible | 72,7 % | no disponible | GGUF |
| Unsloth UD-Q2_K_XL | 26B MoE, 2 bits | no disponible | 75,7 % | no disponible | GGUF |

## Limitaciones y advertencias

- Solo entrada de texto: se pierde la capacidad multimodal (imagen) del modelo original.
- Solo inglés: la metadata del repo declara únicamente `en`.
- Solo Linux Ubuntu 24.04 o superior y solo Panther Lake: no funciona en otras GPU, CPU o Macs; para esos casos hay que usar la build GGUF.
- Pérdida de precisión de 4,5 puntos porcentuales frente al original (82,4 % frente a 86,9 %), con degradación previsible en tareas de razonamiento y matemáticas de alta dificultad.
- Licencia OOML v1.0 para esta build, distinta de la Apache 2.0 del modelo base: hay que revisar los términos de OOML antes de uso comercial.
- Riesgo de alucinación inherente a modelos de 26B cuantizados a 2 bits; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Throughput y latencia por token no publicados: no se puede planificar capacidad de producción sin medirlos en la máquina objetivo.
- La build requiere instalar un runtime propietario del autor (`omko-run`) y, opcionalmente, un driver de GPU Intel en el home del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Thinking Machines Lab en Hugging Face: https://huggingface.co/thinkingmachines
- OpenVINO (repositorio): https://github.com/openvinotoolkit/openvino
- Intel compute runtime (driver de GPU): https://github.com/intel/compute-runtime
