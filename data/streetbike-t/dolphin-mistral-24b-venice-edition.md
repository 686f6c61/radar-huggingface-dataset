# streetbike-T/Dolphin-Mistral-24B-Venice-Edition

## Resumen

Dolphin Mistral 24B Venice Edition es un ajuste fino (fine-tune) del modelo Mistral-Small-24B-Instruct-2501 de Mistral AI, desarrollado por el equipo de Dolphin (dphn.ai) en colaboración con Venice.ai. El objetivo declarado es producir la variante "más sin censura" del modelo Mistral de 24.000 millones de parámetros para su uso dentro del ecosistema Venice, donde se ha desplegado como "Venice Uncensored", el modelo por defecto para todos los usuarios de la plataforma.

El modelo hereda la arquitectura Mistral Small 3 de su base: un transformer denso de 24.011.361.280 parámetros con capacidades multimodales (image-text-to-text) y una ventana de contexto de hasta 131.072 tokens según la configuración de vLLM recomendada por el autor. Mantiene la plantilla de chat original de Mistral (formato V7-Tekken) y está pensado como un modelo de propósito general orientado a la generación de texto y conversación.

La relevancia de esta edición radica en su enfoque de "alineación controlada por el propietario": el autor sostiene que el sistema prompt define el tono y las directrices del modelo, sin imponer una alineación única. Se publica bajo licencia Apache 2.0 y se entrenó sobre 8 GPU B200 proporcionadas por Targon. El repositorio tiene 48,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral Small 3, tag `mistral3`) |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (según configuración vLLM recomendada) |
| Tipos de cuantizacion | no disponible (el autor no detalla cuantizaciones publicadas; el repo contiene safetensors) |
| Idiomas soportados | no disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Mistral-Small-24B-Instruct-2501, un transformer denso de aproximadamente 24.000 millones de parámetros de la familia Mistral Small 3. La model card indica que el ajuste se realizó sobre 8 GPU B200 proporcionadas por Targon, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias: se conserva la arquitectura, el tokenizador y la plantilla de chat originales de Mistral.

El elemento diferencial del entrenamiento es el énfasis en la ausencia de censura y en la "capacidad de direccionamiento" (steerability) mediante el system prompt. El autor mantiene el template de chat de Mistral (formato V7-Tekken, con etiquetas `[SYSTEM_PROMPT]`, `[INST]` y `[/INST]`) y recomienda temperaturas bajas, en torno a 0,15, para la inferencia. El modelo soporta entrada multimodal (image-text-to-text) según los tags del repositorio y la configuración de vLLM con límite de 10 imágenes por prompt.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 131.072 tokens).
- Entrada multimodal de imágenes (image-text-to-text), con soporte de hasta 10 imágenes por prompt según la configuración de vLLM.
- Soporte de tool calling / function calling, con parser `mistral` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento y respuesta a instrucciones siguiendo el system prompt definido por el operador.
- Capacidades multilingües: la model card no las detalla, aunque el ejemplo de uso incluye respuestas en francés.
- Comportamiento "sin censura" cuando se configura un system prompt explícito en ese sentido.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en múltiples frameworks.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 131.072 tokens, manteniendo el tono y las reglas definidas por el operador en el system prompt.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines que requieran invocación de funciones, con despliegue en vLLM para inferencia de baja latencia.
- Procesamiento de documentos con imágenes: al aceptar entradas image-text-to-text, puede extraer información de capturas, formularios o diagramas junto con texto en una misma petición.
- Asistentes conversacionales personalizados: permite definir personajes, estados de ánimo y reglas de comportamiento mediante el system prompt, útil para productos donde se necesita control total sobre la alineación.
- Investigación sobre alineación y seguridad: al ser una variante sin censura, sirve para estudiar comportamientos del modelo ante prompts sensibles en entornos controlados.
- Despliegue on-premise con control de datos: al publicarse bajo Apache 2.0 y poder ejecutarse con vLLM, TGI, SGLang, Ollama o LM Studio, permite mantener las consultas dentro de la infraestructura propia.
- Automatización de tareas con agentes: la combinación de tool calling y contexto largo facilita flujos multi-paso que requieren mantener estado a lo largo de muchas iteraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que ejecutar el modelo en GPU requiere más de 60 GB de GPU RAM en precisión completa (comentario en el ejemplo de vLLM).
- GPU recomendadas: el autor menciona el entrenamiento sobre 8 GPU B200; para inferencia, el ejemplo de vLLM usa `tensor_parallel_size=8`. No se detallan GPU concretas adicionales.
- Cabe en GPU de consumo: no disponible; con 24.000 millones de parámetros y más de 60 GB en precisión completa, no cabe en una sola GPU de consumo sin cuantización, y el autor no publica cuantizaciones.
- Opciones de despliegue: vLLM (recomendado por el autor), TGI, SGLang, Ollama, LM Studio y Hugging Face Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dolphin Mistral 24B Venice Edition | 24.011.361.280 | 131.072 tokens | Apache 2.0 | Hugging Face (repo propio) |
| Mistral-Small-24B-Instruct-2501 (base) | ~24.000 millones | 131.072 tokens | Apache 2.0 | Hugging Face (Mistral AI) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría. La comparación con el modelo base se limita a parámetros, contexto y licencia, que se conservan.

## Limitaciones y advertencias

- El modelo está deliberadamente alineado para minimizar la censura; el autor recomienda un system prompt explícito para controlar el tono, lo que implica que sin él puede responder de forma no deseada.
- Riesgo elevado de generar contenido sensible, ofensivo o potencialmente ilegal si no se establecen directrices claras en el system prompt; no es adecuado para aplicaciones orientadas al público general sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; no se documentan evaluaciones de fiabilidad.
- La model card no detalla la composición del dataset de entrenamiento ni los idiomas soportados, lo que dificulta evaluar sesgos y cobertura lingüística.
- Aunque la licencia es Apache 2.0, el uso comercial debe evaluar el cumplimiento normativo (por ejemplo, la Ley de IA de la UE) dado el carácter sin censura del modelo.
- No se han publicado cuantizaciones ni benchmarks, lo que limita la planificación de despliegues en hardware modesto.
- El repositorio no registra descargas ni validación de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/streetbike-T/Dolphin-Mistral-24B-Venice-Edition
- Web de Dolphin: https://dphn.ai
- Twitter de Dolphin: https://x.com/dphnAI
- Chat web: https://chat.dphn.ai
- Bot de Telegram: https://t.me/DolphinAI_bot
- Venice.ai: https://venice.ai/
- Targon: https://targon.com/
- vLLM: https://github.com/vllm-project/vllm
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
