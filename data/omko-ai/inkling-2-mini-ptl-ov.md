# omko-ai/Inkling-2-Mini-PTL-OV

## Resumen

Inkling-2-Mini-PTL-OV es una compilación cuantizada a 2 bits del modelo Inkling-2-Mini, desarrollado originalmente por Thinking Machines Lab, preparada por Omko para ejecutarse sobre la GPU integrada Arc B390 de los procesadores Intel Core Ultra serie 3 (arquitectura Panther Lake). El modelo base es un transformer con mezcla de expertos (MoE) de 26.000 millones de parámetros, orientado a generación de texto y razonamiento conversacional, y esta compilación lo reduce de 20,2 GB a 8,9 GB para hacerlo viable en hardware de consumo integrado.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 26B en una GPU integrada mediante cuantización agresiva (2 bits) y el runtime OpenVINO. El compromiso es claro: se pierde la entrada de imágenes del modelo original y se reduce el contexto a 65.536 tokens, pero se conserva un 82,4% de precisión media en seis benchmarks frente al 86,9% del modelo original.

La compilación usa el runtime propietario `omko` 0.1.0, que instala OpenVINO 2026.4.1, y está limitada a Linux (Ubuntu 24.04 o superior) sobre Panther Lake. Para otras GPUs, CPUs o Macs, Omko publica una build GGUF separada para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 26B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | 2 bits (omko-2bit); build GGUF alternativa con IQ2_XXS y Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | OOML v1.0 (Omko Open Model License); modelo base bajo Apache 2.0 |
| Formato de pesos | OpenVINO (runtime `omko`); build alternativa en GGUF |
| Tamano del repo | 9,0 GB |
| Memoria pico | 17,2 GB |
| Entrada | Solo texto (el original tambien acepta imagenes) |
| Hardware objetivo | Intel Core Ultra serie 3 (Panther Lake), GPU Arc B390 |
| Runtime | omko 0.1.0 con OpenVINO 2026.4.1 |
| Sistema operativo | Linux, Ubuntu 24.04 o superior |
| Driver GPU incluido | Intel 26.22.38646.4 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos de 26.000 millones de parámetros desarrollado por Thinking Machines Lab. La model card de esta compilación no detalla el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas específicas más allá de la propia naturaleza MoE del modelo.

La aportación técnica de esta compilación es la cuantización a 2 bits (denominada omko-2bit) y su empaquetado para el runtime `omko`, que integra kernels GPU propios y OpenVINO 2026.4.1. Según la model card, esta build alcanza un 82,4% de precisión media con 8,9 GB, frente a otras builds de 2-3 bits del mismo modelo base que obtienen entre 72,7% y 81,4% con tamaños de 8,7 a 10,6 GB. El modelo original, sin cuantizar, ocupa 20,2 GB y alcanza un 86,9%.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas de nivel avanzado (evaluado en GPQA Diamond, MMLU-Pro, AIME 2025 y HMMT).
- Generación de código (evaluado en LiveCodeBench v6).
- Razonamiento matemático y de competición.
- Capacidades multilingües limitadas al inglés según la model card.
- Entrada de solo texto: la compilación no conserva la capacidad de procesar imágenes del modelo original.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local en portátiles con Panther Lake: el modelo cabe en 17,2 GB de memoria pico y se ejecuta sobre la GPU integrada Arc B390, lo que permite desplegar un asistente de chat sin GPU dedicada ni conexión a la nube.
- Razonamiento técnico y resolución de problemas en el dispositivo: con contexto de 65.536 tokens y buen rendimiento en GPQA Diamond y MMLU-Pro, es adecuado para consultas de dominio especializado que requieran privacidad de datos.
- Generación y revisión de código en entornos de desarrollo locales: el modelo obtiene resultados en LiveCodeBench v6 y puede integrarse en editores o scripts de revisión sin enviar el código a servicios externos.
- Prototipado de aplicaciones de IA en hardware Intel: desarrolladores que quieran validar flujos de texto con un MoE de 26B antes de escalar a infraestructura mayor pueden usar esta build como banco de pruebas.
- Educación y tutoría matemática: su rendimiento en AIME 2025 y HMMT lo hace útil para explicar y resolver problemas de competición en local.
- Procesamiento por lotes de documentos largos: la ventana de 65.536 tokens permite resumir o analizar contratos, informes o transcripciones extensas en una sola pasada sobre hardware de consumo.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar esta build como referencia de 2 bits frente a las alternativas GGUF (IQ2_XXS, Q2_K) para estudiar el impacto de la compresión en precisión.

## Benchmarks y rendimiento

La model card publica una comparativa de precisión media sobre seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6) frente a otras builds de baja precisión:

| Build | Tamano (GB) | Precision media |
|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 72,7% |
| omko-2bit (esta build) | 8,9 | 82,4% |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7% |
| bartowski IQ2_XXS | 10,3 | 81,4% |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4% |
| ISTA IQ3_XXS | 10,6 | 81,4% |
| Modelo original | 20,2 | 86,9% |

No se desglosan los resultados por benchmark individual ni se comparan con modelos de otros fabricantes en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 17,2 GB de memoria pico durante la inferencia; el modelo ocupa 8,9 GB en disco.
- GPU: exclusivamente Intel Arc B390 integrada en procesadores Intel Core Ultra serie 3 (Panther Lake). No se documenta compatibilidad con GPUs dedicadas.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) según la información disponible; para esas plataformas existe la build GGUF para llama.cpp.
- Sistema operativo: Linux, Ubuntu 24.04 o superior.
- Despliegue: runtime `omko` 0.1.0 (instala OpenVINO 2026.4.1). No se menciona soporte para vLLM, TGI, Ollama o llama.cpp en esta build concreta.
- Latencia de carga: aproximadamente 50 segundos la primera vez y unos 10 segundos en ejecuciones posteriores.
- Throughput y latencia de generación: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PTL-OV (esta build) | 26B MoE | 65.536 | 82,4% | OOML v1.0 | OpenVINO, solo Panther Lake |
| Inkling-2-Mini (original) | 26B MoE | no disponible | 86,9% | Apache 2.0 | Pesos originales, texto e imagen |
| Inkling-2-Mini-llama_cpp-GGUF (Omko IQ2_XXS) | 26B MoE | no disponible | no disponible | OOML v1.0 | GGUF, llama.cpp en GPUs, CPUs y Macs |
| bartowski IQ2_XXS (build de terceros) | 26B MoE | no disponible | 81,4% | segun modelo base | GGUF |

La comparativa se limita a builds del mismo modelo base porque la información disponible no incluye datos de modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantización a 2 bits degrada la precisión: 82,4% frente al 86,9% del modelo original, una pérdida de 4,5 puntos porcentuales en la media de seis benchmarks.
- Solo procesa texto; se ha eliminado la capacidad de entrada de imágenes del modelo original.
- Contexto limitado a 65.536 tokens, frente a un máximo no especificado del modelo base.
- Soporte de idiomas limitado al inglés según la model card.
- Dependencia de hardware muy específica: solo funciona en Panther Lake con GPU Arc B390 y Linux Ubuntu 24.04 o superior.
- El runtime `omko` es propietario y de versión temprana (0.1.0); no se documenta compatibilidad con ecosistemas estándar como vLLM, TGI u Ollama.
- La licencia OOML v1.0 es distinta de la Apache 2.0 del modelo base; es necesario revisar los términos para uso comercial.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El modelo instala un driver GPU de Intel en el directorio home si no se detecta uno; conviene revisar este comportamiento en entornos gestionados.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Organización Omko en Hugging Face: https://huggingface.co/omko-ai
- OpenVINO (repositorio): https://github.com/openvinotoolkit/openvino
- Intel compute runtime: https://github.com/intel/compute-runtime
