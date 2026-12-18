# Valen-Team/Valen-Decision-1.5-0.8B

## Resumen

Valen-Decision-1.5-0.8B es un modelo especializado en toma de decisiones estructuradas desarrollado por Valen-Team. Se construye sobre el modelo base Qwen/Qwen3.5-0.8B mediante ajuste fino y añade capacidades de clasificación multimodal: recibe texto e imágenes (y potencialmente vídeo, según la documentación del proyecto) y devuelve salidas tipadas como probabilidades para preguntas de tipo predicado, elección y puntuación, además de cajas delimitadoras (bounding boxes) para preguntas de tipo bbox. Con 857 millones de parámetros, está pensado para tareas de enrutamiento, cribado y etiquetado en producción donde se necesita una respuesta estructurada y determinista en una sola pasada de inferencia.

La relevancia de este modelo radica en su enfoque: en lugar de generar texto libre, expone una API de decisión con formatos compatibles con SystemOne (Jev) y Decisions (OpenAI), lo que facilita su integración en pipelines existentes. El equipo publica cinco tamaños (0,8B, 2B, 4B, 9B y 27B) en tres formatos (pesos nativos, ONNX y GGUF), junto con código de entrenamiento y una API gratuita alojada, lo que reduce la barrera de entrada para evaluar el modelo sin infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional por bloques (block-bidirectional attention) y cabeza de grounding bbox; derivada de Qwen3.5 |
| Parametros totales | 857.464.173 (aproximadamente 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 para el backbone y FP32 para las cabezas de decisión y grounding en pesos nativos; GGUF disponible para el runtime Valen llama.cpp 0.2.0; ONNX disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nativos), ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ajusta para tareas de decisión estructurada. La innovación principal es la incorporación de atención bidireccional por bloques, que permite que una única pasada hacia adelante devuelva simultáneamente probabilidades para preguntas de predicado, elección y puntuación, así como cajas delimitadoras para preguntas de tipo bbox. Los pesos nativos almacenan el backbone en BF16 y las cabezas de decisión y grounding en FP32, lo que sugiere que estas últimas se entrenaron o mantienen con mayor precisión para preservar la calibración de las probabilidades.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. El código de entrenamiento sí está disponible en el repositorio de GitHub del proyecto, lo que permite reproducir el proceso de ajuste fino sobre datos propios.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicado, elección y puntuación con salidas de probabilidad.
- Verificación de imágenes contra requisitos definidos por el usuario, con devolución de cajas delimitadoras para localizar objetos o regiones relevantes.
- Identificación de acciones en vídeos (según la documentación del proyecto).
- Salidas estructuradas y tipadas en una sola pasada de inferencia, sin generación de texto libre.
- Soporte de dos formatos de API de decisión: SystemOne (Jev) y Decisions (OpenAI).
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Integración con Transformers mediante `trust_remote_code=True`.
- No se documenta soporte explícito de tool calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica mensajes de clientes en categorías predefinidas mediante preguntas de elección, devolviendo probabilidades que permiten aplicar umbrales de confianza y derivar casos ambiguos a revisión humana.
- Cribado de imágenes de producto: se definen preguntas de predicado sobre requisitos (por ejemplo, "el producto aparece centrado" o "el fondo es blanco") y el modelo devuelve probabilidades junto con cajas delimitadoras para verificar visualmente la decisión.
- Etiquetado de vídeo: identificación de acciones concretas en fragmentos de vídeo mediante preguntas de predicado, adecuado para pipelines de moderación o catalogación automática.
- Moderación de contenido en plataformas: clasificación de texto e imágenes contra políticas definidas como preguntas estructuradas, con salidas calibradas que facilitan la auditoría.
- Control de calidad en comercio electrónico: verificación automática de que las imágenes subidas por vendedores cumplen requisitos de formato, presencia de producto y ausencia de elementos prohibidos.
- Extracción de decisiones en formularios o documentos: uso de preguntas de puntuación para asignar valores numéricos a criterios definidos, integrable en flujos de aprobación automatizados.
- Evaluación de incertidumbre en producción: al devolver probabilidades en lugar de texto, el modelo permite implementar políticas de abstención cuando la confianza es baja, algo difícil de conseguir con modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un "Decision Index" como métrica propia del proyecto, pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en BF16 para los pesos nativos (tamaño del repo de 1,7 GB); en GGUF cuantizado podría reducirse por debajo de 1 GB, aunque no se especifican los niveles de cuantización disponibles.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para los pesos nativos en BF16; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs NVIDIA modernas con más de 3 GB de VRAM.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (recomendado `attn_implementation="sdpa"`), ONNX Runtime, y el runtime Valen llama.cpp 0.2.0 para los pesos GGUF. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-0.8B | 0,8B | No disponible | Sí (imagen-texto) | Apache 2.0 | Pesos nativos, ONNX, GGUF, API gratuita |
| Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No disponible | No disponible | Hugging Face |
| Valen-Decision-1.5-2B | 2B | No disponible | Sí | Apache 2.0 | Pesos nativos, ONNX, GGUF |
| Valen-Decision-1.5-4B | 4B | No disponible | Sí | Apache 2.0 | Pesos nativos, ONNX, GGUF |

La comparación más directa es con el propio modelo base Qwen3.5-0.8B, del que Valen-Decision hereda la arquitectura pero al que añade cabezas de decisión y grounding. Dentro de la familia Valen-Decision, las versiones 2B, 4B, 9B y 27B ofrecen mayor puntuación en el Decision Index a cambio de más memoria y cómputo. No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que dificulta evaluar sesgos potenciales en las decisiones del modelo.
- El modelo está diseñado para devolver probabilidades y cajas, no texto generativo; no es adecuado para tareas de generación libre.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano u otros idiomas distintos del inglés no está garantizado.
- La longitud de contexto no está documentada, lo que limita la planificación de casos con entradas largas.
- Requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar código del autor y debe considerarse en entornos de producción con requisitos de seguridad estrictos.
- El soporte de vídeo se menciona en la documentación del proyecto pero no se detalla en la model card; conviene verificar su disponibilidad real en la versión 0.8B.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B podría tener condiciones adicionales que conviene revisar antes de desplegar en producción.
- Al ser un modelo de 0,8B, su capacidad de razonamiento complejo es limitada en comparación con versiones mayores de la misma familia; para tareas exigentes se recomienda evaluar 2B, 4B o superiores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Paper (arXiv): https://arxiv.org/abs/2612.19976
- Paper en Hugging Face: https://huggingface.co/papers/2612.19976
- Repositorio GitHub: https://github.com/Valen-Team/Valen
- Demo web y API gratuita: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Cookbook oficial: https://valen-team.github.io/cookbook/
- Documentación de Transformers: https://valen-team.github.io/docs/valen/quickstart/
- Versión ONNX: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-ONNX
- Versión GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-GGUF
- Versión 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Versión 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Versión 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Versión 27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
