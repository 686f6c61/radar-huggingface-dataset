# omegabiel/Kimi-K2.7-Code

## Resumen

Kimi K2.7 Code es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) especializado en tareas de programación y flujos de trabajo agénticos, desarrollado por Moonshot AI. Se construye sobre Kimi K2.6 y está orientado a la resolución de tareas de ingeniería de software de horizonte largo (long-horizon), es decir, aquellas que requieren múltiples pasos, uso de herramientas y contexto extenso. El modelo declara una mejora sustancial en la finalización de tareas de extremo a extremo, además de una reducción de aproximadamente el 30 % en el uso de tokens de razonamiento (thinking tokens) respecto a K2.6, lo que se traduce en menor latencia y menor coste por tarea.

La arquitectura es un transformer MoE con 1 billón (1T) de parámetros totales y 32 000 millones (32B) activos por token, 61 capas (una de ellas densa), 384 expertos con 8 seleccionados por token más un experto compartido, atención MLA (Multi-head Latent Attention), activación SwiGLU y un vocabulario de 160 000 tokens. Incorpora además un codificador visual MoonViT de 400 millones de parámetros, lo que habilita la entrada de imágenes (pipeline `image-text-to-text`). La longitud de contexto declarada es de 256 000 tokens.

El modelo resulta relevante en el momento actual porque combina un tamaño de activación relativamente contenido (32B) con una ventana de contexto muy amplia y capacidades agénticas orientadas a herramientas (MCP, function calling), lo que lo posiciona como una alternativa de pesos abiertos frente a modelos propietarios de primer nivel en tareas de código. La ficha se basa exclusivamente en la información disponible en el repositorio de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención MLA, activación SwiGLU y codificador visual MoonViT |
| Parametros totales | 1 026 879 376 368 (≈1T), según safetensors |
| Parametros activos | 32B |
| Longitud de contexto | 256K tokens (262 144 en evaluación) |
| Tipos de cuantizacion | Pesos en compressed-tensors (formato de compresión declarado en los tags); no se detallan los esquemas concretos (no disponible) |
| Idiomas soportados | no disponible |
| Licencia | modified-mit (etiquetada como `license:other`, `license_name: modified-mit`) |
| Formato de pesos | safetensors (con compresión compressed-tensors); requiere `trust_remote_code` por el tag `custom_code` |
| Capas | 61 (1 densa) |
| Dimension oculta de atención | 7168 |
| Dimension oculta MoE por experto | 2048 |
| Cabezas de atención | 64 |
| Expertos | 384 (8 seleccionados por token + 1 compartido) |
| Vocabulario | 160K |
| Parametros del codificador visual | 400M (MoonViT) |
| Tamano del repositorio | 595.2 GB |

## Arquitectura y entrenamiento

Kimi K2.7 Code es un transformer decoder-only con arquitectura MoE de activación dispersa: de los 384 expertos enrutables se activan 8 por token, más un experto compartido siempre activo, sobre 61 capas (una densa y el resto MoE). La atención emplea MLA (Multi-head Latent Attention), un mecanismo que comprime las representaciones de clave-valor en un espacio latente para reducir el coste de memoria de la caché KV, algo especialmente relevante con una ventana de 256K tokens. La dimensión oculta de atención es 7168 con 64 cabezas, y la dimensión por experto es 2048. El modelo integra un codificador visual MoonViT de 400M de parámetros, lo que lo convierte en un modelo multimodal de entrada imagen-texto.

El modelo se presenta como una evolución de Kimi K2.6, con mejoras centradas en tareas de código de horizonte largo y en eficiencia de tokens de razonamiento (reducción de ~30 % frente a K2.6). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o aprendizaje por refuerzo con verificación de ejecución. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. Todos estos datos deben considerarse "no disponible".

## Capacidades

- Generación de código y resolución de tareas de ingeniería de software de extremo a extremo, con énfasis en tareas reales de horizonte largo (backend, infraestructura, rendimiento).
- Razonamiento multi-paso con modo de pensamiento (thinking mode) habilitado por defecto en las evaluaciones; se mencionan etiquetas think en la model card.
- Uso de herramientas y function calling: los benchmarks MCP Atlas y MCP Mark Verified indican soporte del protocolo Model Context Protocol.
- Comportamiento agéntico sostenido (benchmark Kimi Claw 24/7 Bench), orientado a tareas que se prolongan en el tiempo.
- Entrada multimodal imagen-texto gracias al codificador MoonViT (pipeline `image-text-to-text`).
- Eficiencia de razonamiento: menor consumo de tokens de pensamiento (~30 % menos que K2.6) manteniendo o mejorando resultados.
- Capacidades multilingües: no disponible (no se detalla la cobertura de idiomas).
- Extracción de características (`feature-extraction`) según los tags del repositorio.

## Casos de uso

- Agente de codificación autónomo en CLI o IDE: el modelo puede ejecutar tareas de varios pasos (leer repositorio, editar ficheros, ejecutar tests) gracias a su contexto de 256K tokens y a su soporte de tool calling, integrándose en herramientas tipo Kimi Code CLI.
- Resolución de incidencias en producción: con contexto largo puede ingerir trazas, logs y fragmentos de código simultáneamente para diagnosticar y proponer parches, un escenario alineado con las tareas de incidentes de producción que evalúa Kimi Code Bench V2.
- Integración en pipelines de CI/CD: mediante function calling y MCP puede conectarse a servidores de herramientas (repositorios, sistemas de tickets, ejecutores de tests) para automatizar revisiones y correcciones.
- Asistencia en migraciones y refactorizaciones grandes: la ventana de 256K permite mantener múltiples ficheros y dependencias en contexto, útil para cambios que afectan a varios módulos.
- Automatización de tareas de infraestructura: el modelo cubre tareas de backend e infraestructura, por lo que encaja en la generación y revisión de manifiestos, scripts de despliegue y configuraciones.
- Análisis de documentación técnica con imágenes: al aceptar entrada imagen-texto, puede interpretar diagramas de arquitectura o capturas junto con texto para responder preguntas o generar código a partir de ellos.
- Evaluación y generación de tests: puede redactar y validar suites de pruebas sobre código existente, apoyándose en su capacidad de razonamiento multi-paso.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (thinking mode, temperatura 1.0, top-p 0.95, contexto de 262 144 tokens para K2.6 y K2.7 Code):

| Benchmark | Kimi K2.6 | Kimi K2.7 Code | GPT-5.5 | Claude Opus 4.8 |
|---|---|---|---|---|
| Kimi Code Bench v2 | 50.9 | 62.0 | 69.0 | 67.4 |
| Program Bench | 48.3 | 53.6 | 69.1 | 63.8 |
| MLS Bench Lite | 26.7 | 35.1 | 35.5 | 42.8 |
| Kimi Claw 24/7 Bench | 42.9 | 46.9 | 52.8 | 50.4 |
| MCP Atlas | 69.4 | 76.0 | 79.4 | 81.3 |
| MCP Mark Verified | 72.8 | 81.1 | 92.9 | 76.4 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1T de parámetros totales y pesos en safetensors/compressed-tensors, el repositorio ocupa 595.2 GB; la inferencia en precisión reducida requiere del orden de varios centenares de GB de memoria agregada. No se dispone de cifras oficiales de VRAM por cuantización (no disponible).
- GPU recomendadas: despliegue multi-GPU en nodos con A100 80 GB, H100 80 GB o H200; el tamaño del modelo descarta su ejecución en una única GPU consumer.
- GPU consumer: no cabe en tarjetas consumer (RTX 4090, 24 GB) en ninguna configuración razonable; se requeriría cuantización extrema no documentada.
- Opciones de despliegue: la librería declarada es transformers con `custom_code`, por lo que se necesita `trust_remote_code=True`. El soporte en vLLM, SGLang, llama.cpp, Ollama o TGI no está confirmado en la información disponible.
- Latencia y throughput: no disponible. La reducción de ~30 % en tokens de pensamiento respecto a K2.6 implica menor tiempo por tarea en modo razonamiento, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Kimi Code Bench v2 | MCP Mark Verified |
|---|---|---|---|---|---|---|
| Kimi K2.7 Code | 1T | 32B | 256K | modified-mit | 62.0 | 81.1 |
| Kimi K2.6 | 1T (no confirmado) | no disponible | no disponible | no disponible | 50.9 | 72.8 |
| GPT-5.5 | no disponible | no disponible | no disponible | propietaria | 69.0 | 92.9 |
| Claude Opus 4.8 | no disponible | no disponible | no disponible | propietaria | 67.4 | 76.4 |

La comparativa se limita a los datos publicados en la model card. No se dispone de información sobre parámetros, contexto ni licencia de los modelos propietarios comparados, ni de alternativas abiertas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan en la información disponible; al ser un modelo entrenado sobre datos web y de código, es probable que herede sesgos de esas fuentes, pero no hay análisis publicado.
- Alucinación: no se publican tasas de alucinación ni evaluaciones de fiabilidad factual; en tareas de código el riesgo se mitiga con ejecución y tests, pero el modelo puede generar APIs o dependencias inexistentes.
- Contexto e idioma: la ventana es de 256K tokens, pero no se especifica la cobertura multilingüe ni el rendimiento fuera del inglés.
- Licencia: se etiqueta como `modified-mit` con `license:other`; es una licencia modificada, no MIT estándar, por lo que deben revisarse los términos concretos antes de un uso comercial.
- Repositorio: el autor del repositorio en Hugging Face es `omegabiel`, no la organización oficial `moonshotai`; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- Despliegue: requiere `trust_remote_code` por el código personalizado, lo que implica ejecutar código del repositorio; auditar antes de desplegar.
- Madurez: el repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere una disponibilidad reciente o escasa validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omegabiel/Kimi-K2.7-Code
- Organización oficial en Hugging Face: https://huggingface.co/moonshotai
- Página de Kimi Code: https://www.kimi.com/code
- Web de Moonshot AI: https://www.moonshot.ai
- Twitter/X de Kimi: https://twitter.com/kimi_moonshot
- Discord de Kimi: https://discord.gg/TYU2fdJykW
- ModelScope de Moonshot AI: https://modelscope.cn/organization/moonshotai
- Licencia (referencia en la model card): https://huggingface.co/moonshotai/Kimi-K2.7-Code/blob/main/LICENSE
