# omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF

## Resumen

MiniCPM5-15B-A2.5B-llama_cpp-GGUF es un conjunto de cuantizaciones GGUF del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicadas por omko-ai para su uso con llama.cpp. El modelo original es un mixture-of-experts (MoE) conversacional de 15.002.556.640 parámetros totales, de los cuales 2,5B están activos por token, lo que permite un coste de inferencia propio de un modelo mucho más pequeño.

Estas builds están pensadas para ejecutar el modelo en GPU de consumo o en CPU mediante llama.cpp, con tres niveles de cuantización (IQ2_S, IQ3_XS e IQ4_XS) que ocupan entre 5,3 GB y 8,6 GB en disco. El autor publica métricas de fidelidad frente al modelo original en BF16 (same top token y mean KLD sobre 1.163.438 tokens), lo que permite evaluar el compromiso entre tamaño y degradación.

Es relevante ahora porque el modelo original soporta una ventana de contexto de hasta 524.288 tokens y, con estas cuantizaciones de 2 a 4 bits, se puede desplegar en hardware asequible sin renunciar a la arquitectura MoE ni al contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | Hasta 524.288 tokens (según la model card) |
| Tipos de cuantizacion | IQ2_S (5,3 GB), IQ3_XS (7,0 GB), IQ4_XS (8,6 GB); 2-bit, 3-bit y 4-bit |
| Idiomas soportados | No disponible (la model card indica que el modelo original es multilingüe en los prompts de evaluación, sin lista de idiomas) |
| Licencia | OOML v1.0 (Omko Open Model License) para estas cuantizaciones; el modelo base es Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp (build b12969 o superior) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un modelo conversacional de arquitectura mixture-of-experts con 15B de parámetros totales y 2,5B activos por token. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la ficha del modelo original de OpenBMB, no incluida en la información disponible.

La innovación destacable de esta publicación no está en la arquitectura sino en el proceso de cuantización: el autor compara sus builds con otras ocho builds públicas de terceros (bartowski, maternion, mudler) usando dos métricas de fidelidad frente al BF16 original, same top token y mean KLD, calculadas sobre 1.163.438 tokens generados a partir de 600 prompts de chat, código, tool use, matemáticas y multilingüe. El autor indica que ninguno de esos prompts se usó para construir las cuantizaciones.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y matemáticas: el conjunto de evaluación del autor incluye prompts de matemáticas y coding, aunque no se publican resultados por tarea.
- Generación de código: presente en el conjunto de evaluación de fidelidad.
- Tool calling / function calling: mencionado en los prompts de evaluación (tool-use), sin detalles de formato.
- Capacidades multilingües: los prompts de evaluación incluyen datos multilingües; no hay lista de idiomas.
- Ventana de contexto larga: hasta 524.288 tokens según la model card, configurable con el flag `-c` de llama.cpp (el ejemplo usa 32.768).
- Entrada solo de texto: la model card especifica "Text only".
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente conversacional local en GPU de consumo: con la build IQ2_S (5,3 GB) el modelo cabe en tarjetas de 8 GB de VRAM y mantiene el 89,6% de coincidencia de top token con el original, suficiente para chat multi-turno en estación de trabajo.
- Procesamiento de documentos largos: la ventana de hasta 524.288 tokens permite analizar contratos, informes o bases de código extensas en una sola pasada, con la build IQ4_XS (8,6 GB) para minimizar la degradación (94,3% de same top token, KLD 0,027).
- Generación y revisión de código en local: el modelo se evaluó con prompts de coding y tool use; puede integrarse en editores o pipelines de CI/CD mediante llama.cpp sin depender de APIs externas.
- Despliegue en CPU o servidores sin GPU: llama.cpp soporta CPU; la build IQ2_S de 5,3 GB permite inferencia en portátiles o servidores modestos, a cambio de mayor latencia.
- Prototipado de agentes con tool calling: el soporte de tool use en el conjunto de evaluación y el contexto largo facilitan flujos multi-paso con llamadas a herramientas, siempre que se valide el formato de llamada del modelo base.
- Evaluación comparativa de cuantizaciones: las métricas publicadas (same top token y mean KLD por build) permiten elegir el nivel de cuantización según el presupuesto de VRAM y la tolerancia a la degradación en tareas de matemáticas o código.
- Chat multilingüe en entornos con requisitos de soberanía de datos: al ejecutarse 100% en local con llama.cpp, no hay envío de datos a terceros, lo que encaja en entornos con restricciones de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente métricas de fidelidad de la cuantización frente al modelo original en BF16:

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| Omko IQ2_S | 5,29 | 89,6% | 0,096 |
| bartowski IQ2_S | 5,29 | 84,3% | 0,205 |
| maternion IQ2_S-2.84bpw | 5,33 | 83,8% | 0,217 |
| mudler APEX-I-Nano | 5,33 | 76,7% | 0,430 |
| Omko IQ3_XS | 7,00 | 92,2% | 0,054 |
| bartowski IQ3_XS | 7,00 | 88,2% | 0,141 |
| maternion IQ3_S-3.75bpw | 7,04 | 90,1% | 0,080 |
| mudler APEX-I-Compact | 7,38 | 88,5% | 0,106 |
| Omko IQ4_XS | 8,63 | 94,3% | 0,027 |
| bartowski IQ4_XS | 8,63 | 93,4% | 0,036 |
| maternion IQ4_XS-4.60bpw | 8,63 | 94,3% | 0,026 |

Las métricas se midieron sobre 1.163.438 tokens con la misma build de llama.cpp y los mismos ajustes para todas las builds; el autor advierte que el KLD depende del texto y solo debe compararse dentro de la misma columna.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB (IQ2_S), 7,0 GB (IQ3_XS) y 8,6 GB (IQ4_XS) para los pesos, más overhead de contexto KV; con contexto de 32.768 tokens el consumo adicional es moderado, pero con 524.288 tokens el KV cache puede superar con creces el tamaño de los pesos.
- GPU recomendadas: cualquier GPU soportada por llama.cpp (CUDA, Vulkan, Metal); el autor probó Linux con CUDA. Para IQ4_XS se recomienda una GPU de 12 GB o más; para IQ2_S basta una de 8 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB (IQ2_S), 10-12 GB (IQ3_XS) y 12 GB o más (IQ4_XS), siempre que se ajuste el contexto.
- Opciones de despliegue: llama.cpp build b12969 o superior (llama-cli, llama-server); el repo está marcado como endpoints_compatible. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor solo indica que probó los pasos en Linux con CUDA, sin cifras de rendimiento.
- Ejemplo de ejecución del autor: `./llama-cli -hf omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF:IQ2_S-5.3GB -ngl 99 -c 32768 --temp 1.0 --top-p 0.95`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko MiniCPM5-15B-A2.5B GGUF (esta ficha) | 15B totales / 2,5B activos | Hasta 524.288 | GGUF (IQ2_S, IQ3_XS, IQ4_XS) | OOML v1.0 (base Apache 2.0) | Hugging Face, 0 descargas, 1 like |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | Hasta 524.288 | Pesos originales (BF16) | Apache 2.0 | Hugging Face (modelo base) |
| bartowski IQ2_S / IQ3_XS / IQ4_XS | 15B totales / 2,5B activos | Hasta 524.288 | GGUF | Según el modelo base | Builds públicas de terceros, comparadas en la model card |
| maternion IQ2_S-2.84bpw / IQ3_S-3.75bpw / IQ4_XS-4.60bpw | 15B totales / 2,5B activos | Hasta 524.288 | GGUF | Según el modelo base | Builds públicas de terceros, comparadas en la model card |

En rendimiento de cuantización, la build Omko IQ2_S supera a las alternativas en same top token (89,6% frente a 84,3% y 83,8%) y en mean KLD (0,096 frente a 0,205 y 0,217); en IQ3_XS la ventaja es menor frente a maternion (92,2% frente a 90,1%); en IQ4_XS las tres builds están prácticamente empatadas (94,3% y KLD 0,026-0,036). No hay datos de benchmarks de tarea para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no evaluado en la información disponible; al ser una cuantización de 2-4 bits, la degradación de fidelidad (mean KLD de 0,027 a 0,096) puede aumentar errores en tareas sensibles como matemáticas o código.
- Limitaciones de contexto: aunque se anuncia hasta 524.288 tokens, el KV cache a esa longitud puede exceder la VRAM disponible en GPU de consumo; el ejemplo del autor usa 32.768 tokens.
- Restricciones de licencia: las cuantizaciones se publican bajo OOML v1.0, una licencia "other" distinta de la Apache 2.0 del modelo base; es necesario revisar LICENSE y NOTICE antes de uso comercial.
- Entrada solo de texto: no hay soporte de visión ni audio.
- Idiomas: no se publica lista de idiomas soportados; la evaluación multilingüe del autor no especifica qué lenguas cubre.
- Runtime: requiere llama.cpp build b12969 o superior; builds anteriores pueden no cargar estos GGUF.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- El autor no publica resultados de benchmarks estándar, solo métricas de fidelidad de cuantización; no se puede inferir calidad absoluta frente a otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Organización OpenBMB en Hugging Face: https://huggingface.co/openbmb
- Autor Omko en Hugging Face: https://huggingface.co/omko-ai
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
