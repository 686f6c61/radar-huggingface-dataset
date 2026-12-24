# Sui742950/Aether-634M-Instruct

## Resumen
Aether 634M Instruct es un modelo conversacional de la clase 0.6B publicado por Sui742950 (atribuido a S.P Devs y S.K.S Devs) y derivado mediante ajuste fino por LoRA de Qwen/Qwen3-0.6B. El nombre hace referencia a un sistema completo de "634M" parámetros que combina el backbone instruct de 596,05M alojado en este repositorio con un transformer complementario de 38,03M entrenado desde cero, ejecutado en un runtime local con enrutado determinista. El repositorio de Hugging Face solo contiene los pesos del backbone de Qwen3-0.6B ajustado, en safetensors y float16, aptos para cargarse con `transformers` estándar.

El problema que aborda es ofrecer un asistente local ultraligero con razonamiento, chat, generación de código y formateo Markdown, enrutando operaciones aritméticas a un evaluador AST seguro y búsquedas de entidades a la API de Wikipedia fuera del modelo. Su relevancia es acotada: es un experimento de ajuste fino sobre una base de 0,6B con pocos datos (200 muestras curadas, 2 épocas), con 0 descargas y 0 likes en el Hub, y sin benchmarks publicados que respalden su rendimiento.

El contexto, los idiomas y la arquitectura interna del backbone no están detallados en la información disponible; los tags declaran únicamente inglés como idioma soportado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3 Causal LM (dense) con LoRA fusionado; el runtime Aether añade un transformer de 12 capas con GQA |
| Parametros totales | 596.049.920 (~596,05M) en el repositorio; 634.075.136 (~634,08M) en el sistema completo combinado |
| Parametros activos | No aplica (modelo dense, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; pesos publicados en float16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (F16, repositorio de 1,2 GB) |

## Arquitectura y entrenamiento
El backbone es Qwen3-0.6B, un transformer causal denso que fue ajustado con LoRA (`r=8`, `lora_alpha=16`, `lora_dropout=0.05`) sobre las proyecciones `q_proj` y `v_proj`, con 1.146.880 parámetros entrenables (0,192% del total), y posteriormente fusionado de forma limpia en pesos float16. El currículo de ajuste incluyó trazas de razonamiento con etiquetas think, tareas de programación en Python, Q&A factual y alineación de identidad de Aether, sobre 200 muestras curadas durante 2 épocas con `lr=2e-4`. La pérdida de entrenamiento bajó de 4,233 en el paso 5 a 1,726 en la época 1 y a 0,8014 al final de la época 2, con una media final de 1,913.

El componente propietario del sistema es un transformer propio de 38.025.216 parámetros entrenado desde cero en PyTorch: 12 capas, `dim=512`, GQA con 8 cabezas de consulta y 4 de clave/valor, SwiGLU, RoPE, RMSNorm y un tokenizador BPE byte-level de 32.000 tokens, entrenado con destilación de conocimiento y optimización de preferencias ORPO. Este componente no se publica en este repositorio y no se ha fusionado con el backbone; el runtime los orquesta con un enrutador de tres niveles (capa determinista de herramientas, backbone instruct y transformer complementario de respaldo). No hay evidencia de RLHF fuera del ORPO citado ni detalle de la composición del dataset de entrenamiento.

## Capacidades
- Generación de texto conversacional y multi-turno en inglés mediante plantilla de chat de Qwen3 con opción `enable_thinking`.
- Razonamiento de formato abierto mediante trazas de etiquetas think (desactivables con `enable_thinking=False`).
- Generación de código Python y formateo estructurado en Markdown.
- Respuestas factuales básicas y alineación de identidad ("creado por S.P Devs y S.K.S Devs").
- Aritmética y búsqueda de entidades fuera del modelo, delegadas al evaluador AST y a la API de Wikipedia en el runtime Aether (no a los pesos del repositorio).
- Memoria persistente de notas del usuario en JSON, implementada en el runtime del host, no en el modelo.
- Capacidades multilíngües: limitadas al inglés según los metadatos; no hay declaración de soporte de otros idiomas.
- No se declara soporte de visión, audio, tool calling nativo ni agentes autónomos en los pesos publicados.

## Casos de uso
- Chat local de bajo consumo: el backbone de 596M en F16 ocupa ~1,14 GB y puede ejecutarse en CPU con 4 GB de RAM o en cualquier GPU con 2 GB de VRAM, lo que lo hace apto para asistentes embebidos en equipos de escritorio o Raspberry Pi con CUDA/ROCm/MPS.
- Asistencia de código en entornos sin conexión: al heredar la base Qwen3-0.6B, puede generar fragmentos Python y formatear respuestas Markdown en editores locales o pipelines de scripts, aunque la calidad es propia de un modelo de 0,6B.
- Prototipado de alineación e identidad de marca: su currículo de 200 muestras orientado a identidad demuestra un flujo reproducible de LoRA + fusión para crear asistentes con persona definida y licencia permisiva.
- Investigación sobre enrutado híbrido determinista-neural: el diseño de tres capas (AST, backbone, transformer de 38M) sirve como referencia para estudiar cómo derivar matemáticas y búsquedas factuales a herramientas seguras y reducir alucinaciones en modelos pequeños.
- Educación y divulgación: su tamaño permite ejecutarse en portátiles y analizar pesos, pérdidas y trazas de entrenamiento en cursos de ajuste fino con LoRA y compresión de modelos.
- Bases para ajustes específicos de dominio: al estar bajo Apache 2.0 y mantener el tokenizador de Qwen3, puede servir como punto de partida para fine-tuning de tareas concretas (clasificación, extracción) en inglés con presupuesto de hardware muy bajo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM para inferencia en F16: ~1,14 GB de pesos, por lo que el footprint real es ~1,2 GB; en CPU se recomiendan 4 GB o más de RAM libre.
- GPU mínima: cualquier GPU CUDA, ROCm o MPS con 2 GB o más de VRAM; no se indican modelos concretos como A100, H100 o RTX 4090, pero cabe holgadamente en cualquier consumer GPU moderna.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más (por ejemplo, RTX 3050, RTX 4060, GTX 1650 o iGPU compatibles).
- Despliegue: el repositorio está pensado para `transformers` (`AutoModelForCausalLM.from_pretrained(..., dtype=torch.float16, device_map="auto")`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El transformer complementario de 38M requiere código propio del runtime Aether, no publicado en el Hub.
- Latencia y throughput: no disponibles; los únicos tiempos citados son los 0 ms del enrutado determinista, no de la inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aether 634M Instruct (este repo) | 596M (backbone) + 38M en runtime | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-0.6B (base) | ~596M | No disponible en esta información | Apache 2.0 | Público en Hugging Face |
| Otros instruct de clase 0.5B-0.6B | No disponible | No disponible | Apache 2.0 o MIT según caso | Público en Hugging Face |

Frente a su base Qwen3-0.6B, Aether solo añade el ajuste LoRA de 1,15M parámetros y la capa de herramientas del runtime, sin componentes nuevos en los pesos del repo. La comparativa de rendimiento con alternativas no puede realizarse por ausencia de benchmarks publicados.

## Limitaciones y advertencias
- Modelo de 0,6B: se acepta que las matemáticas de varios pasos, trivia específica y síntesis de contexto largo pueden contener imprecisiones; el autor recomienda usar las herramientas deterministas para precisión factual.
- Riesgo de alucinación propio de un modelo muy pequeño ajustado con solo 200 muestras y 2 épocas; la pérdida final de 0,8014 sugiere sobreajuste a ese conjunto reducido.
- El nombre "634M" es engañoso respecto al repositorio: los pesos descargables suman 596,05M y el transformer de 38,03M no está incluido; requiere runtime propio para reproducir el sistema completo.
- La model card muestra un `model_id` interno inconsistente (`Sui742950/Aether-638M-Instruct`) frente al ID real (`Sui742950/Aether-634M-Instruct`), lo que puede causar errores de carga si se copia el ejemplo.
- Solo inglés; no hay soporte declarado de otros idiomas ni de contexto largo más allá de lo que herede de Qwen3-0.6B, dato no documentado.
- No se declara soporte nativo de tool calling, agentes ni visión; la búsqueda web y el renderizado de imágenes requieren hooks externos.
- Licencia Apache 2.0 con atribución obligatoria a S.P Devs, S.K.S Devs y a Qwen; se prohíben usos ilegales, acoso y generación de malware, y se distribuye sin garantía alguna.
- Sin pruebas de benchmarks ni avales independientes: no debe adoptarse en producción sin evaluaciones propias.

## Enlaces
- Hugging Face: https://huggingface.co/Sui742950/Aether-634M-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
