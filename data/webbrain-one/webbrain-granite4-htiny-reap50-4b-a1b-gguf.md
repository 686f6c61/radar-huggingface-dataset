# webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b-gguf

## Resumen

WebBrain-Granite-4.0-H-Tiny-REAP50 es una especialización en automatización de navegador y tool calling derivada de IBM Granite 4.0 H-Tiny, publicada por WebBrain (release v4). El modelo conserva la arquitectura híbrida del original (36 capas Mamba-2 y 4 de atención, con mezcla de expertos) tras aplicar una poda REAP del 50 % de expertos, pasando de 64 a 32 expertos y reduciendo los pesos a aproximadamente 3,9 mil millones de parámetros.

La relevancia del modelo radica en su relación entre tamaño y rendimiento: con cuantizaciones Q4_K_M de 2,39 GB cabe en una GPU de consumo de 8 GB y mantiene una ventana de contexto de hasta 64K tokens nativa en llama.cpp, con velocidades de prefill de 15,6K a 17,0K tok/s en RTX 5090. El autor argumenta que la poda calibrada por dominio (en lugar de la poda REAP estándar calibrada con matemáticas) preserva la precisión en tool calling general y mejora el anclaje de referencias DOM largas.

Los datos de entrenamiento y los benchmarks presentados en la model card proceden del propio autor y no han sido verificados de forma independiente. El modelo se distribuye en GGUF con licencia Apache 2.0 y compatibilidad con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida GraniteMoEHybrid: 36 capas Mamba-2 + 4 capas de atención, con mezcla de expertos (MoE), 32 expertos tras poda REAP del 50 % |
| Parametros totales | 3.917.172.288 (~3,9B) |
| Parametros activos | ~1B (A1B) |
| Longitud de contexto | Hasta 64K tokens en llama.cpp (entrenado hasta 10.240 tokens; evaluación publicada a 2K–32K y 64K) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | No disponible en los metadatos del Hub ni en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | ibm-granite/granite-4.0-h-tiny |
| Librería | gguf (llama.cpp) |
| Tamaño del repo | 12,6 GB (tamaño total de los ficheros GGUF en el Hub) |

Ficheros GGUF incluidos: Q4_K_M (2,39 GB), Q5_K_M (2,80 GB), Q6_K (3,23 GB) y Q8_0 (4,17 GB).

## Arquitectura y entrenamiento

El modelo parte de IBM Granite 4.0 H-Tiny, una arquitectura híbrida que combina capas Mamba-2 (36) con un pequeño número de capas de atención (4) y bloques de mezcla de expertos. Sobre esa base, WebBrain aplica una poda de expertos REAP del 50 % (de 64 a 32 expertos) calibrada específicamente en trazas de agente de navegador y de tool calling general, en lugar de la calibración matemática estándar. Según el autor, el cálculo de saliencia usa pesos por frecuencia sobre activaciones: la suma ponderada de la norma L2 de las activaciones de cada experto a lo largo de las trazas. La máscara resultante difiere de la de AMD en un solapamiento Jaccard medio de 0,472 por capa (unos 11,5 expertos distintos cada 20 capas en las 40 capas del modelo). Los índices de expertos retenidos se publican en `retained_experts.json`.

El ajuste fino v4 emplea un dataset de 2.834 trazas de entrenamiento y 83 de validación con ventana máxima de 10.240 tokens. La composición incluye 434 turnos reales de WebBrain con `ref_id` (con inclusión garantizada del turno de observación del `ref_id` objetivo), 1.150 turnos de agente WebBrain con menús de 46–50 herramientas en el 35 % de los casos, 500 trazas sintéticas de anclaje Long-DOM (50 % con contenido de página sin marcar y 50 % en formato JSON escapado) y 750 trazas de function calling general (250 llamadas simples, 250 llamadas paralelas de 2 a 4 herramientas, 250 casos de abstención por irrelevancia o argumentos ausentes). El autor afirma que los conjuntos de evaluación no tienen solapamiento ni fugas de datos. No se especifica uso de RLHF o DPO, ni la composición multilingüe del corpus.

## Capacidades

- Generación de texto conversacional.
- Tool calling y function calling estructurado: llamadas simples, llamadas paralelas de 2 a 4 herramientas y abstención cuando falta información o la herramienta es irrelevante.
- Agentes de navegador multi-turno: acciones sobre `get_accessibility_tree`, `click_ax`, `set_field`, `type_ax`, `navigate`, `clarify` y `done`.
- Anclaje de identificadores opacos de 13 dígitos (`ref_id`) en árboles de accesibilidad largos, con generalización zero-shot hasta 32K y 64K tokens pese a entrenarse solo hasta 10K.
- Ventana de contexto larga: soporte de hasta 64K tokens en llama.cpp.
- Razonamiento de un solo paso, sin bucles recurrentes de profundidad, lo que permite uso directo en `llama.cpp` y `transformers` sin infraestructura adicional.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Automatización de navegador supervisada: el modelo ejecuta un bucle de acción-observación sobre árboles de accesibilidad, usando los `ref_id` devueltos por `get_accessibility_tree` para elegir la acción correcta en páginas con miles de nodos. Su ventana de 64K y su precisión de anclaje lo hacen adecuado para portales con DOM muy grande.
- Extracción y rellenado de formularios en back office: con `set_field` y `type_ax`, puede completar formularios multi-paso, gestionando llamadas paralelas y pidiendo aclaración (`clarify`) cuando falta un dato. La tasa baja de alucinación de identificadores (0,0 % en las evaluaciones del autor) reduce el riesgo de actuar sobre el elemento equivocado.
- Orquestación de herramientas en asistentes conversacionales: el modelo mantiene tool calling general si la ventana se configura en el backend, y abstiene correctamente ante herramientas irrelevantes o argumentos ausentes, lo que evita invocaciones espurias en producción.
- Despliegue en GPU de consumo para agentes locales: con Q4_K_M en 2,39 GB cabe en tarjetas de 8 GB y ofrece prefill de 147–175 tok/s en contextos de 32K en RTX 5090 CUDA, lo que permite usar el modelo como agente de navegador en equipos de sobremesa.
- Servicios de automatización de pruebas web: puede ejecutar secuencias de referencia de flujos de usuario sobre páginas reales generando acciones reproducibles y llamadas estructuradas, integrando la salida en pipelines de CI.
- Investigación sobre poda de MoE en agentes: por la publicación de la máscara de expertos retenidos (`retained_experts.json`) y la receta de calibración, sirve como modelo de referencia para estudiar la interacción entre compresión de expertos y tareas de agente.
- Asistentes de documentación técnica con contexto extenso: la ventana de 64K permite ingerir páginas completas en formato de árbol de accesibilidad o HTML y responder preguntas con referencias concretas, reduciendo el riesgo de citar identificadores inexistentes.

## Benchmarks y rendimiento

Los siguientes datos provienen de la model card del autor y se midieron con `llama.cpp` b13361 en RTX 5090 CUDA con conjuntos de evaluación declarados sin solapamiento. No están verificados de forma independiente.

| Modelo | Formato / Tamaño | BFCL v4 (400) | Long-DOM QF (2K–32K) | Long-DOM DF (2K–32K) | 64K Long-DOM QF | Real WebBrain ToolAcc (177) | Real WebBrain Ref (34) | TTFA real |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| WebBrain-Granite-4.0-H-Tiny (64e, v4) | Q4_K_M · 4,23 GB | 72,00 % | 94,4 % (32K: 88,9 %) | 66,7 % | 83,3 % (3,87 s) | 47,46 % | 20,6 % | 969 ms |
| WebBrain-Granite-4.0-H-Tiny-REAP50 (32e, v4) | Q4_K_M · 2,39 GB | 66,50 % | 95,8 % (32K: 94,4 %) | 79,2 % | 77,8 % (4,12 s) | 40,11 % | 14,7 % | 1.016 ms |
| IBM Granite 4.0 H-Tiny Base (64e) | Q4_K_M · 4,23 GB | 72,75 % | 50,0 % (32K: 44,4 %) | 20,8 % | 22,2 % (3,85 s) | 31,07 % | 8,8 % | 1.058 ms |
| AMD Granite 4.0 H-Tiny REAP-50 (calibración matemática, 32e) | Q4_K_M · 2,39 GB | 58,50 % | 29,2 % (32K: 22,2 %) | 12,5 % | No disponible | No disponible | No disponible | No disponible |
| WebBrain-REAP-50 `sum` (zero-shot, sin SFT, 32e) | Q4_K_M · 2,39 GB | 66,50 % | 50,0 % (32K: 44,4 %) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen3.5-4B (sin thinking, referencia) | Q4_K_M · 2,62 GB | 75,50 % | 98,6 % (32K: 94,4 %) | 77,8 % | 61,1 % (6,93 s) | 39,55 % | 44,1 % | 1.985 ms |
| WebBrain-LingLoop-2 (8B-A1,3B, referencia) | Q4_K_M · 4,85 GB | 70,00 % | 65,3 % (32K: 33,3 %) | 66,7 % | No disponible | 28,81 % | 26,5 % | 3.936 ms |

Datos adicionales del autor: en un DOM de 64K (172K caracteres), el tokenizador de Granite codifica el mismo árbol de accesibilidad en 63,5K tokens frente a los 87,1K de Qwen3.5-4B (+37,3 %), lo que se traduce en un TTFA de aproximadamente 3,9 s frente a 6,93 s. La poda REAP de dominio reduce el huella en disco y VRAM un 43,4 % (de 4,23 GB a 2,39 GB en Q4_K_M) y la model card reporta 0,0 % de identificadores alucinados en sus pruebas de anclaje.

## Requisitos de hardware

- VRAM estimada en inferencia: Q4_K_M de 2,39 GB con 5,35 GB de VRAM para contexto de 32K; Q5_K_M (2,80 GB), Q6_K (3,23 GB) y Q8_0 (4,17 GB) escalan proporcionalmente.
- GPU recomendadas: RTX 5090 para las cifras publicadas (15,6K–17,0K tok/s de prefill en 32K–64K, 147–175 tok/s de prefill citados en la sección de highlights), A100/H100 para servidores.
- GPU de consumo: cabe completamente en una GPU de 8 GB con Q4_K_M y contexto de 32K; en tarjetas de 12 GB y 16 GB puede usarse Q6_K o Q8_0 con contexto amplio.
- Despliegue: nativo en llama.cpp (`llama-server` con `--jinja`, `-fa on`, `-ngl 99`); compatible con la librería `transformers`; el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia del Hub.
- Latencia: TTFA real de 1.016 ms en episodios WebBrain multi-turno según el autor.
- Advertencia hardware: en GPU AMD Polaris (GCN 4.0, Radeon Pro WX 5100 / RX 480–580) con Vulkan en Windows existe una condición de carrera conocida en el shader `ssm_scan` que puede provocar salidas repetitivas intermitentes en modelos híbridos Granite.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v4 | Long-DOM QF 2K–32K | Licencia | Tamaño Q4_K_M |
|---|---|---:|---:|---:|---|---:|
| WebBrain-Granite-4.0-H-Tiny-REAP50 (este modelo) | 3,9B-A1B (32e) | 64K en llama.cpp | 66,50 % | 95,8 % | Apache 2.0 | 2,39 GB |
| IBM Granite 4.0 H-Tiny Base | 4B-A1B (64e) | 64K (según base) | 72,75 % | 50,0 % | Apache 2.0 | 4,23 GB |
| Qwen3.5-4B (sin thinking) | 4B denso | No disponible en la información | 75,50 % | 98,6 % | No disponible en la información | 2,62 GB |
| WebBrain-LingLoop-2 | 8B-A1,3B | No disponible en la información | 70,00 % | 65,3 % | No disponible en la información | 4,85 GB |

El modelo sacrifica 6–9 puntos de BFCL frente a Granite Base y Qwen3.5-4B, pero mejora en más de 40 puntos el anclaje Long-DOM respecto al base y recorta casi a la mitad el tamaño en disco. Frente a Qwen3.5-4B, ofrece un TTFA cuatro veces menor en episodios reales de WebBrain y un tokenizador más eficiente para árboles de accesibilidad.

## Limitaciones y advertencias

- Los benchmarks y métricas de rendimiento proceden del autor y no incluyen evaluación independiente; deben tratarse como orientativos.
- La poda de expertos del 50 % reduce la precisión de tool calling general frente al base (72,75 % a 66,50 % en BFCL v4) y el anclaje de referencias reales en tráfico WebBrain (20,6 % a 14,7 % en el subconjunto Ref de 34 casos).
- El entrenamiento se limita a 10.240 tokens; el uso a 32K y 64K depende de la generalización zero-shot declarada por el autor y puede degradarse en distribuciones distintas a las evaluadas.
- Riesgo de alucinación en identificadores y argumentos de herramientas, aunque el autor reporta 0,0 % de identificadores alucinados en su suite Long-DOM.
- No hay datos sobre idiomas soportados ni sesgos conocidos en la información proporcionada.
- Uso comercial permitido por la licencia Apache 2.0 del modelo; el comportamiento del modelo base IBM Granite 4.0 H-Tiny puede estar sujeto a restricciones adicionales si se combinan componentes.
- En producción conviene validar el comportamiento de abstención (`clarify`, omisión de llamadas) frente a herramientas no vistas durante el entrenamiento.
- Condición de carrera conocida en Vulkan/Windows con GPU AMD Polaris que puede generar repeticiones; evitar en ese entorno o usar otra backend.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b-gguf
- Modelo base IBM Granite 4.0 H-Tiny: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- Poda REAP estándar (AMD, calibración matemática): https://huggingface.co/amd/granite-4.0-h-tiny-reap-50-llmcompressor
- Repositorio llama.cpp: no disponible en la información proporcionada (se cita la build b13361)
- `retained_experts.json`: incluido en el repositorio del modelo en Hugging Face
- Paper, demo o blog del autor: no disponibles en la información proporcionada
