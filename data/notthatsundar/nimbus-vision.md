# notthatsundar/nimbus-vision

## Resumen

Nimbus Vision (v3) es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por el usuario notthatsundar, obtenido mediante ajuste fino del modelo base google/gemma-4-E2B. Está especializado en tareas de computer-use: grounding visual de interfaces gráficas, automatización de navegador, generación de comandos de shell en Unix/Bash, automatización nativa de macOS (AppleScript y CLI) y function calling orientado a agentes.

El modelo se entrenó con una receta de destilación en dos etapas usando como profesor a un modelo Qwen4 35B-A3B, aplicando una extensión multimodal de la herramienta Titrate sobre una única Apple M4 Max de 64 GB. Según el autor, con aproximadamente 2,3B de parámetros efectivos (5,1B totales incluyendo los codificadores multimodales), alcanza un 70,53% de puntuación compuesta en un conjunto de evaluación estrictamente reservado de 755 tareas en cinco dominios, lo que supone +36,64 puntos porcentuales respecto al Gemma 4 E2B nativo y el 92,5% del rendimiento del profesor de 35B.

Su relevancia radica en que demuestra que un modelo pequeño ajustado específicamente para computer-use puede igualar o superar en varias tareas a un profesor mucho mayor, con un coste de inferencia de aproximadamente 0,60 s por tarea y un requisito de memoria de unos 10,5 GB en bfloat16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E2B con codificadores multimodales) |
| Parámetros totales | 5,1B (incluyendo codificadores multimodales); ~2,3B efectivos |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B, un transformer multimodal de la familia Gemma 4, y se ajusta mediante destilación de conocimiento en dos etapas desde un profesor Qwen4 35B-A3B. La receta emplea una extensión multimodal de Titrate (herramienta de destilación del autor) con una función de pérdida basada en KL truncada (truncated-KL), según las etiquetas del repositorio. El entrenamiento se realizó en una sola Apple M4 Max con 64 GB de memoria unificada.

Los datos de entrenamiento provienen de siete conjuntos públicos y privados: OS-Copilot/OS-Atlas-data, GumbiiDigital/macos-gui-agent-train, agentsea/wave-ui-25k, osunlp/Multimodal-Mind2Web, lockon/xlam-function-calling-60k, westenfelder/NL2SH-ALFA y HelloImSteven/applescript-lines-annotated. El repositorio incluye un processor_config.json preconfigurado con max_soft_tokens = 560, el doble de la resolución visual por defecto de Gemma 4 E2B (280), lo que mejora el grounding sobre interfaces de alta resolución. También se incluye un chat_template.jinja verificado y metadatos de entrenamiento saneados en distillation_config.json.

## Capacidades

- Grounding visual de interfaces gráficas (GUI grounding) a partir de píxeles, con salida JSON válida en el 100% de los casos según el autor.
- Automatización de navegador multimodal: identificación de elementos y operaciones en páginas web.
- Generación de comandos de shell para Unix y Bash, con alta validez sintáctica (99,56% según bash -n).
- Automatización nativa de macOS mediante AppleScript y CLI, con validez sintáctica del 100% según zsh -n.
- Function calling y tool calling orientado a agentes (evaluado en BFCL v3).
- Razonamiento multi-paso para tareas de computer-use y agentes.
- Capacidad conversacional en inglés.
- Soporte multimodal imagen-texto (pipeline image-text-to-text).
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Agentes de automatización de escritorio en macOS: el modelo puede recibir capturas de pantalla y generar secuencias de AppleScript o comandos CLI para ejecutar acciones sobre aplicaciones nativas, con una tasa de coincidencia de comando primario del 73,33% en el conjunto reservado del autor.
- Automatización de navegador para pruebas E2E: integrado en un pipeline de QA, el modelo identifica elementos de la página (85,83% de precisión de elemento en Multimodal-Mind2Web) y decide operaciones (90,83% de precisión de operación) para generar pasos de interacción.
- Asistente de terminal para desarrolladores: dado un objetivo en lenguaje natural, genera el comando Bash correspondiente con un 72,89% de coincidencia de comando primario y un 99,56% de validez sintáctica, adecuado para sugerencias en herramientas de línea de comandos.
- Orquestación de agentes con function calling: con un 86,67% de precisión AST en BFCL v3, el modelo puede seleccionar y estructurar llamadas a herramientas en flujos agénticos multi-paso.
- Grounding de elementos en interfaces multiplataforma: con precisión de punto-en-caja del 65% en macOS, 67,5% en Windows (transferencia zero-shot), 55% en web y 55% en móvil, sirve para localizar controles en capturas de pantalla de distintas plataformas.
- Automatización de tareas repetitivas en entornos de escritorio: combinando grounding visual y generación de comandos, el modelo puede encadenar la localización de un control con la acción correspondiente en un flujo de computer-use.
- Evaluación comparativa de destilación: el repositorio incluye eval_results/benchmark_comparison.json y distillation_config.json, útiles como referencia para investigadores que replican recetas de destilación multimodal en hardware de consumo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Tarea | Conjunto | Métrica | Valor |
|---|---|---|---|
| GUI grounding | ScreenSpot-v2 Stratified (n=200, 100 macOS) | Precisión global punto-en-caja | 62,5% |
| GUI grounding | ScreenSpot-v2 Stratified | Precisión macOS | 65,0% |
| GUI grounding | ScreenSpot-v2 Stratified | Precisión Windows | 67,5% |
| GUI grounding | ScreenSpot-v2 Stratified | Precisión Web | 55,0% |
| GUI grounding | ScreenSpot-v2 Stratified | Precisión Mobile | 55,0% |
| Automatización de navegador | Multimodal-Mind2Web (test_task + test_website, n=120) | Tasa de éxito por paso | 79,17% |
| Automatización de navegador | Multimodal-Mind2Web | Precisión de elemento | 85,83% |
| Automatización de navegador | Multimodal-Mind2Web | Precisión de operación | 90,83% |
| Function calling | BFCL v3 (simple + multiple, n=150) | Precisión AST | 86,67% |
| Function calling | BFCL v3 | Precisión de nombre de función | 98,67% |
| Generación de comandos shell | NL2SH-ALFA Test (n=225) | Token F1 | 60,96 |
| Generación de comandos shell | NL2SH-ALFA Test | Coincidencia de comando primario | 72,89% |
| Generación de comandos shell | NL2SH-ALFA Test | Validez sintáctica Bash | 99,56% |
| Automatización macOS | macOS Automation Held-Out Suite (n=60) | Token F1 global | 63,37 |
| Automatización macOS | macOS Automation Held-Out Suite | Token F1 AppleScript | 62,55 |
| Automatización macOS | macOS Automation Held-Out Suite | Coincidencia de comando primario | 73,33% |

El autor reporta además una puntuación compuesta del 70,53% en un conjunto de 755 tareas reservadas en cinco dominios, frente a +36,64 puntos porcentuales sobre Gemma 4 E2B nativo y el 92,5% del rendimiento del profesor Qwen4 35B-A3B.

## Requisitos de hardware

- Memoria estimada: ~10,5 GB en bfloat16 según el autor.
- GPU recomendadas: no disponible de forma explícita; el entrenamiento se realizó en Apple M4 Max de 64 GB, lo que sugiere viabilidad en hardware de Apple Silicon con memoria unificada suficiente.
- Compatibilidad con GPU de consumo: el tamaño de ~10,5 GB en bfloat16 permite inferencia en GPUs con 16 GB o más de VRAM (por ejemplo, RTX 4090, RTX 4080); no se han publicado pruebas específicas en estas GPU.
- Opciones de despliegue: transformers (librería declarada); no se especifican soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~0,60 s por tarea según el autor, aproximadamente 2,9 veces más rápido que el profesor de 35B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nimbus-vision (v3) | 5,1B totales (~2,3B efectivos) | no disponible | 70,53% compuesto (755 tareas); 62,5% ScreenSpot-v2; 86,67% AST BFCL v3 | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B (base) | no disponible | no disponible | ~33,89% compuesto implícito (36,64 pts por debajo de nimbus-vision) | no disponible | Hugging Face |
| Qwen4 35B-A3B (profesor) | 35B (MoE, A3B) | no disponible | 92,5% del compuesto de nimbus-vision; 70,0% en Mind2Web; 72,7% AST en BFCL v3 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; la salida JSON válida del 100% en grounding no implica ausencia de errores semánticos.
- Limitaciones de idioma: el modelo solo declara soporte para inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E2B puede tener términos adicionales que deben revisarse antes de producción.
- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false en todos los casos).
- El conjunto de evaluación de 755 tareas es propio del autor; no es directamente comparable con evaluaciones estándar de terceros.
- El modelo está especializado en computer-use; su rendimiento en tareas generales de lenguaje o razonamiento fuera de ese dominio no está documentado.
- La longitud de contexto no está especificada, lo que dificulta planificar integraciones con conversaciones largas o documentos extensos.
- No se documentan opciones de cuantización ni soporte en motores de inferencia comunes (vLLM, llama.cpp, Ollama), lo que puede limitar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/notthatsundar/nimbus-vision
- Titrate (herramienta de destilación): https://github.com/shaansundar/titrate
- Conjunto ScreenSpot-v2: https://huggingface.co/datasets/HongxinLi/ScreenSpot_v2
- Conjunto Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
- Conjunto BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Conjunto NL2SH-ALFA: https://huggingface.co/datasets/westenfelder/NL2SH-ALFA
- Conjunto applescript-lines-annotated: https://huggingface.co/datasets/HelloImSteven/applescript-lines-annotated
- Conjunto OS-Atlas-data: https://huggingface.co/datasets/OS-Copilot/OS-Atlas-data
- Conjunto wave-ui-25k: https://huggingface.co/datasets/agentsea/wave-ui-25k
- Conjunto xlam-function-calling-60k: https://huggingface.co/datasets/lockon/xlam-function-calling-60k
- Conjunto macos-gui-agent-train: https://huggingface.co/datasets/GumbiiDigital/macos-gui-agent-train
- Modelo base: https://huggingface.co/google/gemma-4-E2B
