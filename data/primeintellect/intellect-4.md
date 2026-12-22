# PrimeIntellect/INTELLECT-4

## Resumen
INTELLECT-4 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por PrimeIntellect, con 284 000 millones de parámetros totales y 13 000 millones activos por token. Se ha obtenido mediante post-entrenamiento (finetune) sobre DeepSeek-V4-Flash-Base y está diseñado específicamente para trabajo agéntico de largo horizonte, con entrenamiento nativo como modelo de lenguaje recursivo (RLM).

Su rasgo diferencial es que opera escribiendo código Python en un kernel persistente: invoca herramientas desde el código, compacta su propio contexto para superar la ventana disponible y delega subtareas en subagentes. Se distribuye con una ventana de contexto de 1 millón de tokens, en precisión MXFP8 (con una variante BF16 publicada aparte) y bajo licencia MIT.

Es relevante ahora porque propone un paradigma distinto al chat convencional: en lugar de un único turno de generación, el modelo ejecuta bucles de razonamiento y acción persistentes, algo que interesa a quienes construyen agentes autónomos y pipelines de ingeniería de software automatizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (derivada de DeepSeek-V4-Flash) |
| Parámetros totales | 284B (284 334 567 511 según metadatos del Hub) |
| Parámetros activos | 13B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | MXFP8 (variante publicada); BF16 disponible en repo separado |
| Idiomas soportados | Inglés (el propio autor marca el dato como pendiente de confirmar) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 296,3 GB) |

## Arquitectura y entrenamiento
El modelo parte de DeepSeek-V4-Flash-Base, un transformer con mezcla de expertos de 284B parámetros totales y 13B activos. PrimeIntellect realiza un post-entrenamiento orientado a agentes, entrenado con su framework prime-rl y el sistema de recompensas verificables verifiers. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica principal es el entrenamiento nativo como modelo de lenguaje recursivo (RLM): el modelo actúa escribiendo Python en un kernel persistente, llama a herramientas desde código, compacta su contexto cuando se aproxima al límite de la ventana y delega subtareas en subagentes. Dispone de tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`). Se recomienda ejecutarlo en el arnés Prime Agent, y se señala que usa un renderer personalizado del proyecto `renderers` en lugar de plantilla Jinja.

## Capacidades
- Generación de texto y razonamiento en modo agéntico, con tres niveles de esfuerzo (`low`, `high`, `max`).
- Ejecución de código Python en un kernel persistente como mecanismo de acción principal.
- Llamada a herramientas (tool calling) desde el propio código.
- Compactación autónoma de contexto para operar más allá de la ventana de 1M tokens.
- Delegación de subtareas a subagentes y razonamiento multi-paso de largo horizonte.
- Capacidades de programación e ingeniería de software (evaluado en DeepSWE 1.1 y SWE-sweep).
- Capacidades de "knowledge work" (trabajo de conocimiento), con puntuación reportada del 62,0 %.
- Modelo solo de texto; no se indica soporte de visión ni audio.
- Soporte multilingüe: únicamente inglés confirmado (el autor marca el campo como pendiente de verificar).

## Casos de uso
- Agentes de ingeniería de software autónoma: el modelo puede clonar repositorios, escribir y ejecutar código en su kernel persistente, iterar sobre pruebas y resolver incidencias de largo alcance, aprovechando su ventana de 1M tokens para mantener el contexto del proyecto.
- Automatización de pipelines de CI/CD: al invocar herramientas desde código, puede lanzar comandos, leer logs y corregir fallos de forma recursiva dentro de un bucle de razonamiento multi-paso.
- Investigación y análisis de repositorios extensos: la compactación de contexto le permite procesar bases de código que superan la ventana nominal, resumiendo y delegando partes a subagentes.
- Orquestación de subagentes: en tareas complejas puede descomponer el trabajo y delegar subtareas, útil en sistemas multiagente coordinados.
- Trabajo de conocimiento de largo horizonte: tareas de análisis documental o generación de informes extensos donde el modelo mantiene estado entre pasos mediante su kernel.
- Evaluación e investigación en RL: al estar entrenado con prime-rl y verifiers y publicarse con licencia MIT, sirve como base para experimentos de aprendizaje por refuerzo y agentes verificables.
- Despliegue en entornos con presupuesto de cómputo ajustado: sus 13B parámetros activos reducen el coste por token frente a modelos densos de tamaño comparable, siendo adecuado para servir cargas agénticas de forma económica.

## Benchmarks y rendimiento
Evaluación realizada en el arnés nativo RLM para INTELLECT-4 y en arneses de producción para los modelos comparados (Claude Code para GLM-5.3 Flash, DeepSeek Harness para DeepSeek-V4-Flash-0731, Pi para Inkling 2 y Beam 1.0), todos con su ajuste de razonamiento más alto y parámetros de muestreo recomendados. Porcentajes, mayor es mejor.

| Benchmark | INTELLECT-4 | GLM-5.3 Flash | DS-V4 Flash-0731 | Inkling 2 Small | Inkling 2 Mini | Beam 1.0 |
|---|---|---|---|---|---|---|
| Parámetros activos/totales | 13B/284B | 18B/320B | 13B/284B | 17B/594B | 3,4B/26,4B | 23,4B/501B |
| DeepSWE 1.1 | 58,0 | 63,7 | 54,4 | 72,1 | 48,2 | 44,4 |
| SWE-sweep | 2,35 | 0,76 | 0,47 | no disponible | no disponible | no disponible |

Además, la model card indica una puntuación global media del 54,3 %, con 43,2 % en programación y 62,0 % en trabajo de conocimiento. El resto de filas de la tabla de benchmarks no está disponible en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: en MXFP8, los 284B parámetros totales ocupan aproximadamente 284 GB de pesos, por lo que se requiere un nodo multi-GPU (del orden de 4×H100 80GB o similar) para cargar el modelo completo; con 13B parámetros activos el coste de cómputo por token es mucho menor que el de un modelo denso de 284B.
- GPU recomendadas: H100, H200 o A100 80GB en configuración multi-GPU; no es viable en una GPU de consumo por el tamaño total de pesos.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090, etc.) por el volumen de pesos, salvo cuantizaciones agresivas no publicadas en la información disponible.
- Opciones de despliegue: vLLM es la librería indicada en el Hub (`library_name: vllm`); el arnés recomendado es Prime Agent. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros activos/totales | Contexto | DeepSWE 1.1 | Licencia |
|---|---|---|---|---|
| INTELLECT-4 | 13B/284B | 1M | 58,0 | MIT |
| DeepSeek-V4-Flash-0731 | 13B/284B | no disponible | 54,4 | no disponible |
| GLM-5.3 Flash | 18B/320B | no disponible | 63,7 | no disponible |
| Inkling 2 Small | 17B/594B | no disponible | 72,1 | no disponible |
| Beam 1.0 | 23,4B/501B | no disponible | 44,4 | no disponible |

DeepSeek-V4-Flash-0731 es el comparable más cercano por compartir modelo base y tamaño (13B/284B activos/totales); INTELLECT-4 obtiene 58,0 frente a 54,4 en DeepSWE 1.1 y 2,35 frente a 0,47 en SWE-sweep. Inkling 2 Small lidera en DeepSWE 1.1 (72,1) con un modelo de mayor tamaño total.

## Limitaciones y advertencias
- El modelo está entrenado y evaluado principalmente en inglés; el soporte de otros idiomas no está confirmado.
- Modelo solo de texto: no hay capacidades de visión ni audio.
- Requiere un arnés específico (Prime Agent) y un renderer personalizado sin plantilla Jinja, lo que complica la integración en pilas de chat estándar.
- El paradigma RLM (escritura de código en kernel persistente) implica riesgos de ejecución de código y requiere sandboxing en producción.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM, puede generar contenido incorrecto, especialmente en tareas de largo horizonte.
- Sesgos conocidos: no se documentan en la información proporcionada.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar las obligaciones de atribución.
- El autor marca el campo de idiomas como pendiente de confirmar, lo que indica que la documentación puede estar incompleta.
- Los benchmarks comparados se ejecutaron en arneses distintos (RLM nativo frente a arneses de producción), por lo que la comparación no es estrictamente homogénea.

## Enlaces
- Hugging Face: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Variante BF16: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Informe técnico (PDF): https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog: https://www.primeintellect.ai/blog/intellect-4
- Repositorio prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- Repositorio verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Arnés Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- Renderers: https://github.com/PrimeIntellect-ai/renderers
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
