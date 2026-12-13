# ronke21/rlcl-gemma-4-E2B-it-igbo-s123

## Resumen

rlcl-gemma-4-E2B-it-igbo-s123 es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-E2B-it, publicado por el usuario ronke21 en Hugging Face. El nombre sugiere que se trata de un experimento de la técnica RLCL (Reinforcement Learning with Contrastive Learning, o alguna variante similar) aplicada sobre la variante E2B de la familia Gemma 4, con el objetivo de trabajar el idioma igbo y el fenómeno del olvido catastrófico (forgetting, según los tags). El resultado es un modelo image-text-to-text conversacional con los pesos de LoRA ya fusionados (lora-merged) en el checkpoint final.

El modelo hereda la arquitectura multimodal de Gemma 4 en su variante E2B, con aproximadamente 5.123 millones de parámetros según los metadatos del Hub, y un repositorio de 10,3 GB en formato safetensors. Está pensado para tareas de conversación con entrada de imagen y texto, e incluye la etiqueta endpoints_compatible, lo que indica compatibilidad con los endpoints de inferencia de Hugging Face.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo experimental de investigación (0 descargas, 0 likes en el momento de la consulta), útil para quien quiera reproducir o evaluar técnicas de ajuste fino con preservación de capacidades multilingües sobre un modelo base multimodal. No debe confundirse con un modelo de producción: la licencia no está declarada, el acceso es restringido y no hay benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 E2B |
| Parámetros totales | 5.123.178.051 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible (el nombre sugiere igbo; no confirmado en la model card) |
| Licencia | no disponible (acceso restringido/gated) |
| Formato de pesos | safetensors |
| Librería | transformers |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-E2B-it |
| Técnica de ajuste | RLCL con LoRA fusionado (lora-merged) |
| Tamaño del repositorio | 10,3 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo multimodal de la familia Gemma 4 en su variante E2B, capaz de procesar entradas de imagen y texto y generar respuestas conversacionales. La arquitectura concreta del base (número de capas, atención, mecanismo de visión) no está detallada en la información proporcionada; los metadatos del Hub solo confirman el pipeline image-text-to-text y el recuento de parámetros.

El ajuste fino se realizó mediante la técnica RLCL (según el tag rlcl) con adaptadores LoRA que posteriormente se fusionaron en los pesos finales (tag lora-merged). El nombre del repositorio incluye el sufijo "igbo-s123", lo que apunta a un experimento centrado en el idioma igbo, probablemente con una semilla o configuración "s123". El tag forgetting sugiere que el trabajo evalúa o mitiga el olvido catastrófico de capacidades previas tras el ajuste. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base instruct.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text): puede recibir imágenes junto con instrucciones textuales.
- Capacidades multilingües del base Gemma 4, presumiblemente reforzadas o especializadas en igbo tras el ajuste (no confirmado explícitamente).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto reproducible para estudiar cómo el ajuste fino con LoRA en un idioma de bajos recursos (igbo) afecta a las capacidades generales del base Gemma 4 E2B. Se usaría comparando evaluaciones antes y después del ajuste sobre benchmarks del base.
- Evaluación de técnicas RLCL: útil para replicar o contrastar la metodología RLCL frente a ajuste supervisado convencional en tareas multilingües, midiendo retención de capacidades y ganancia en el idioma objetivo.
- Procesamiento de documentos con imágenes en igbo: al ser image-text-to-text, podría emplearse para transcribir o responder preguntas sobre capturas, formularios o material visual con texto en igbo, siempre que se valide su calidad real.
- Prototipado de asistentes conversacionales en igbo: para demos de investigación de atención al cliente o asistentes educativos en ese idioma, con la advertencia de que no hay benchmarks publicados que respalden su calidad.
- Análisis de preservación multilingüe: como caso de estudio en pipelines de evaluación que midan la degradación de idiomas mayoritarios tras un ajuste focalizado.
- Base para nuevos experimentos de ajuste: al estar los LoRA fusionados, sirve como punto de partida para aplicar nuevos adaptadores sin arrastrar la complejidad de gestionar múltiples LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): en torno a 10-11 GB solo para los pesos, más overhead de activaciones y del codificador visual; se recomienda al menos 16-24 GB para un uso cómodo.
- En cuantización de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, alrededor de 3 GB, más overhead.
- GPU recomendadas: A100, H100 o L40S para despliegue de producción; RTX 4090 (24 GB) para inferencia en fp16 sin problemas; RTX 3090/4080 (16-24 GB) también viables.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en fp16, y en 8-12 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si el soporte de Gemma 4 E2B está disponible en esas herramientas; llama.cpp/Ollama solo si se generan pesos GGUF, que no se incluyen en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-gemma-4-E2B-it-igbo-s123 | ~5,1 B | no disponible | imagen-texto | no disponible | gated en HF |
| google/gemma-4-E2B-it (base) | ~5,1 B | no disponible | imagen-texto | Gemma (términos de Google) | pública en HF |
| Gemma 3 4B IT | ~4 B | 128 K | texto e imagen | Gemma | pública en HF |
| Qwen2.5-VL-3B-Instruct | ~3 B | 32 K | imagen-texto | Apache 2.0 | pública en HF |

La comparación directa con el base es la más informativa: este modelo añade el ajuste RLCL + LoRA sobre igbo, pero pierde la licencia clara y la disponibilidad abierta del original. Frente a alternativas multimodales pequeñas como Qwen2.5-VL-3B, la ventaja de licencia y documentación está del lado de Qwen; la ventaja de este checkpoint es únicamente su especialización experimental en igbo.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; además el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en igbo ni de retención de capacidades del base.
- Riesgo de olvido catastrófico: el propio tag forgetting indica que el ajuste puede haber degradado capacidades del modelo base; hay que evaluar antes de usar en producción.
- Riesgo de alucinación: inherente a los modelos generativos; sin evaluación específica no se puede acotar.
- Idiomas soportados no documentados: no se confirma qué idiomas mantiene ni el nivel de competencia en igbo.
- Contexto no documentado: se desconoce la ventana máxima efectiva tras el ajuste.
- Modelo experimental con 0 descargas y 0 likes: sin validación comunitaria; tratar como artefacto de investigación.
- Repositorio de 10,3 GB para ~5,1 B de parámetros: compatible con pesos en bf16, pero sin garantía de que el tokenizador o la configuración de generación estén completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-4-E2B-it-igbo-s123
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Perfil del autor: https://huggingface.co/ronke21
