# Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality

## Resumen

Qwen3.8-Flash-Next-MTPLX-Optimized-Quality es un empaquetado cuantizado a 8 bits en formato MLX del modelo Qwen3.8-Flash-Next, publicado por el usuario Youssofal para su ejecución local en Macs con Apple Silicon mediante la librería MTPLX. El modelo base es un Mixture-of-Experts de 125 000 millones de parámetros (con 6 000 millones activos por token) desarrollado por Qwen, orientado a programación, agentes y comprensión de imágenes, con una ventana de contexto de 262 144 tokens.

El pack ocupa 169,96 GB e incluye la torre de visión completa. Su propósito es ofrecer la mayor fidelidad de cuantización posible entre las tres variantes publicadas por el mismo autor (Bare Speed, Optimized Speed y Optimized Quality), manteniendo todos los expertos, la atención, la tabla de palabras, la salida y la cabeza de borrador en 8 bits con grupos de 64, mientras que las normas, las hiperconexiones y las convoluciones de atención lineal permanecen en 16 bits.

Su relevancia radica en que hace viable la inferencia local de un modelo MoE de 125B en hardware de consumo de gama alta (Mac Studio con M3 o posterior y 256 GB de memoria unificada), con decodificación especulativa mediante una cabeza de borrador propia y soporte de tool calling, visión y agentes de código como Claude Code, Codex, OpenCode, Pi y Hermes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Qwen 4, con tabla n-gram de 51 000 millones de parámetros y cabeza de borrador (draft head) para decodificación especulativa |
| Parametros totales | 125 000 millones (125B) |
| Parametros activos | 6 000 millones por token |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | 8 bits con grupos de 64 para expertos, atención, tabla de palabras, salida y cabeza de borrador; 16 bits para normas, hiperconexiones y convoluciones de atención lineal; BF16 original en la torre de visión (333 tensores); tabla n-gram en 4 bits |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors (MLX, librería `mtplx`) |
| Tamano del repositorio | 169,9 GB |
| Pipeline | image-text-to-text |
| Requisitos de plataforma | macOS 14 o posterior, Apple Silicon M3/M4/M5, MTPLX 2.12 o posterior |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo Mixture-of-Experts con 125B de parámetros totales y 6B activos por token, según la model card. Incluye una tabla n-gram de 51 000 millones de parámetros para secuencias de palabras, una cabeza de borrador propia y una ventana de contexto de 262 144 tokens. La atención lineal con convoluciones y componentes de hiperconexión aparecen mencionados en la descripción de qué partes permanecen en 16 bits, lo que indica la presencia de mecanismos de atención lineal en la arquitectura.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización del pack está documentada por el autor: no emplea rotación de Hadamard ni GPTQ, y la desviación respecto al original (por ejemplo, KL) no ha sido medida todavía. La decodificación especulativa de MTPLX redacta hasta tres tokens por adelantado con la cabeza de borrador del modelo y verifica cada token con el modelo completo aplicando la regla exacta de rechazo, sin modificar las probabilidades del original.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Generación de código y trabajo como agente de programación (etiquetas de la model card: coding, agents).
- Comprensión de imágenes: lectura de capturas de pantalla, diagramas y fotografías (pipeline image-text-to-text, torre de visión incluida en el pack).
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Integración con herramientas de agentes de código: Claude Code, OpenCode, Codex, Pi y Hermes.
- Decodificación especulativa con verificación exacta (hasta tres tokens en borrador), activada por defecto.
- Modo S-Mode opcional para primar velocidad frente a exactitud (desactivado por defecto).
- Caché de contexto conversacional: los mensajes posteriores solo procesan lo nuevo.
- API compatible con OpenAI y Anthropic al servir el modelo (`mtplx serve`, en `127.0.0.1:8000`).
- Muestreo por defecto del modelo original: temperature 1.0, top-p 0.95, top-k 20.

## Casos de uso

- Asistente de código en local integrado en Claude Code o Codex: el pack arranca con un solo comando (`mtplx start claude-code --model ...`) y ofrece tool calling junto con contexto de 262 144 tokens para navegar repositorios completos sin salir del Mac.
- Agentes de programación autónomos multi-paso: la cabeza de borrador propia y la verificación exacta permiten generaciones largas de código (~125 tokens por segundo en un M5 Ultra) sin renunciar a las probabilidades originales del modelo.
- Análisis de capturas de pantalla y diagramas: la torre de visión completa permite describir interfaces, extraer texto de capturas o interpretar diagramas de arquitectura dentro del mismo flujo conversacional.
- Atención al cliente técnica automatizada: ventana de 262 144 tokens y caché incremental para conversaciones largas multi-turno con documentación extensa inyectada como contexto.
- Despliegue como servidor local compatible con OpenAI/Anthropic: `mtplx serve` expone una API en `127.0.0.1:8000` que cualquier herramienta compatible con esos protocolos puede consumir sin modificar código.
- Investigación con privacidad de datos en Apple Silicon: inferencia 100 % local en Mac Studio o MacBook Pro sin envío de datos a la nube, útil para código propietario o datos sensibles.
- Evaluación comparativa de cuantizaciones: al convivir con Bare Speed (4 bits, 106,34 GB) y Optimized Speed (4 bits afinado, 115,06 GB), permite medir el impacto de 8 bits frente a 4 bits en tareas reales de programación y visión.
- Prototipado en modo S-Mode: cuando la latencia importa más que la exactitud estadística, el modo opcional permite verificar el compromiso de velocidad frente al modo sin pérdidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aparecen en la model card).

El autor sí publica mediciones de velocidad en un Mac Studio con M5 Ultra (80 núcleos GPU, 512 GB de memoria) y MTPLX 3.0.0, con el muestreo original del modelo:

| Prueba | Lossless (por defecto) | S-Mode (opcional) |
|---|---:|---:|
| Respuesta larga de código sin límite, tokens por segundo | 125,5 | 126,8 |
| Lectura de un prompt de 4 000 tokens, tokens por segundo | 5 030 | 5 304 |

No hay cifras de desviación de calidad respecto al modelo original (por ejemplo, KL), tal y como indica el propio autor.

## Requisitos de hardware

- Memoria unificada mínima documentada: 256 GB recomendada; 192 GB como instalación justa; 128 GB no está soportado para este pack (correspondería a otros packs más pequeños).
- Plataforma: Apple Silicon M3, M4 o M5 exclusivamente. Los chips M1 y M2 no pueden ejecutar el modelo.
- El pico de memoria indicado en la tabla de calidad del autor es de 136 GiB para este pack.
- Sistema operativo: macOS 14 o posterior; MTPLX 2.12 o posterior.
- No se proporcionan estimaciones de VRAM para GPU NVIDIA/AMD ni opciones de despliegue como vLLM, llama.cpp, Ollama o TGI: el pack es específico de MLX/MTPLX.
- Rendimiento documentado (M5 Ultra, 80 núcleos GPU, 512 GB): 125,5 tokens/s en generación de código extensa y 5 030 tokens/s en prefilling de 4 000 tokens en modo lossless.
- Cabe en Mac Studio y MacBook Pro configurados con al menos 256 GB de memoria unificada; no en GPUs de consumo estándar (RTX 4090, etc.), ya que el formato es MLX sobre Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Requisitos | Licencia | Tamano de descarga |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MTPLX-Optimized-Quality (este) | 125B MoE (6B activos) | 262 144 tokens | 8 bits grupos de 64; vision BF16 | Mac M3/M4/M5, 256 GB (192 GB justo) | qwen-community-1.0 | 169,96 GB |
| Qwen3.8-Flash-Next-MTPLX-Optimized-Speed | 125B MoE (6B activos) | 262 144 tokens | 4 bits grupos de 32; partes sensibles 8 bits | Mac M3/M4/M5, ~192 GB (128 GB justo) | qwen-community-1.0 | 115,06 GB |
| Qwen3.8-Flash-Next-MTPLX-Bare-Speed | 125B MoE (6B activos) | 262 144 tokens | 4 bits grupos de 64 | Mac M3/M4/M5, 128 GB (96 GB justo; 64 GB parcial desde SSD con MTPLX 3.2+) | qwen-community-1.0 | 106,34 GB |

Los tres packs comparten modelo base y licencia; la diferencia es la fidelidad de cuantización frente al tamaño y los requisitos de memoria. No se dispone de comparativa con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La desviación respecto al modelo original no se ha medido (no hay figura de KL), por lo que el impacto real de la cuantización a 8 bits en tareas concretas no está cuantificado.
- Solo funciona en Apple Silicon M3, M4 o M5 con macOS 14+ y MTPLX 2.12+; no es portable a GPUs NVIDIA/AMD ni a otras librerías de inferencia.
- Requiere 256 GB de memoria unificada para un funcionamiento holgado; con 192 GB es un ajuste justo y con menos memoria no está soportado para este pack.
- La tabla n-gram (4 bits en todos los packs) ocupa 32 GB del download y puede residir en SSD cuando la memoria es limitada, con la penalización de velocidad correspondiente.
- Licencia qwen-community-1.0: es una licencia comunitaria con condiciones; hay que revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Riesgo de alucinación inherente al modelo base: no disponible en la información proporcionada, aunque es un riesgo general en modelos de lenguaje; la model card no ofrece tasas de error específicas.
- El modo S-Mode sacrifica exactitud por velocidad y está desactivado por defecto; no debe usarse cuando la fidelidad estadística sea crítica.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- Aviso: el resultado de búsqueda web recibido no guarda relación con el modelo (es contenido para adultos) y se descarta por completo; no se ha usado como fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- MTPLX (web oficial): https://mtplx.com
- Pack Optimized Speed: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Speed
- Pack Bare Speed: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Bare-Speed
- Licencia: archivo LICENSE dentro del repositorio de Hugging Face (licencia qwen-community-1.0)
