# thebiggesttool/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF de una versión sin censura (mediante técnicas de abliteration) del modelo Qwen4-35B-A3B de Qwen. La ficha corresponde al repositorio publicado por el usuario thebiggesttool, que apunta como modelo base a Qwen/Qwen4-35B-A3B y etiqueta la cuantización como obra de AtomicChat. El pipeline declarado es image-text-to-text, por lo que el modelo base admite entrada de imagen y texto, aunque la model card no detalla las capacidades multimodales concretas.

El interés de esta variante reside en que elimina (o reduce) las capas de rechazo del modelo original, lo que permite usarlo en tareas donde la versión estándar bloquea respuestas legítimas (análisis de seguridad, redacción de contenido sensible, investigación). Al estar distribuido en GGUF, puede ejecutarse localmente con llama.cpp y herramientas compatibles, y se ofrecen cuantizaciones con técnica imatrix para preservar calidad en niveles bajos de precisión.

El repositorio ocupa 517,5 GB, un tamaño que refleja que contiene múltiples cuantizaciones GGUF y probablemente también pesos en safetensors (el tag incluye safetensors), no un único archivo. No hay descargas ni likes registrados en el momento de la ficha (0 y 0), lo que indica que es un repositorio recién creado (28 de diciembre de 2026) y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; la nomenclatura A3B sugiere arquitectura MoE con aproximadamente 3B de parámetros activos, pero no se confirma en la información proporcionada) |
| Parametros totales | 35B según el nombre del modelo base ("Qwen4-35B-A3B"); el recuento de parámetros del repositorio no está verificado |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, sin confirmación) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con técnica imatrix; se mencionan variantes adicionales GSQ-RCO ("24 more GGUF sizes"), MLX-AD-4bit para Apple silicon, Basalt para RTX 50 y Strata para el motor Strata; los niveles concretos (Q4_K_M, Q5_K_S, etc.) no se detallan |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf, llama.cpp) y safetensors (tag declarado) |

## Arquitectura y entrenamiento

La información disponible sobre la arquitectura es mínima: la model card no describe la arquitectura del modelo base Qwen4-35B-A3B ni los datos de entrenamiento. El nombre "35B-A3B" sigue la convención habitual de Qwen para modelos Mixture of Experts (35B totales con aproximadamente 3B activos), pero esto no se confirma explícitamente en el material proporcionado. El pipeline image-text-to-text indica que el modelo base es multimodal (visión y lenguaje), aunque no se especifican el codificador visual ni los detalles de fusión multimodal.

En cuanto al proceso de modificación, la model card indica que se trata de una versión "Uncensored" realizada mediante abliteration (eliminación de direcciones de representación asociadas al rechazo en los pesos del modelo) y cuantizada con imatrix (matrices de importancia para calibrar la cuantización). La cuantización la atribuye la model card a AtomicChat, mientras que el repositorio está alojado bajo el usuario thebiggesttool. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas adicionales. El repositorio incluye además una variante "Unlooped" descrita como "fewer answers cut off at the limit", que sugiere ajustes de generación para reducir cortes prematuros, sin más detalle técnico.

## Capacidades

- Generación de texto y conversación multi-turno (capacidades heredadas del modelo base Qwen4, no detalladas en la ficha).
- Entrada multimodal imagen-texto según el pipeline declarado (image-text-to-text), sin especificación de tareas concretas (VQA, OCR, captioning) en la información disponible.
- Respuestas sin las capas de rechazo típicas del modelo alineado, gracias a la abliteration; orientado a contenido que la versión original bloquearía.
- Razonamiento y generación de código: no disponible (no se documentan capacidades específicas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo idiomas está vacío en el repositorio).
- Modo thinking u otras capacidades especiales: no disponible.
- Compatibilidad con llama.cpp y las herramientas que lo consumen (Ollama, LM Studio, servidores compatibles) por el formato GGUF; además hay una variante MLX para Apple silicon, Basalt para GPU RTX 50, un formato GSQ-RCO y una variante para el motor Strata.

## Casos de uso

- Investigación en seguridad de IA: auditoría de mecanismos de rechazo y evaluación de cómo cambia el comportamiento de Qwen4-35B-A3B tras la abliteration; permite comparar el modelo original con la variante sin censura en el mismo entorno local.
- Redacción profesional de contenido sensible: artículos sobre seguridad ofensiva, análisis de malware o documentación de ficción con violencia o temas delicados, donde el modelo alineado suele negarse; la variante sin censura responde sin cortes.
- Ejecución local en estación de trabajo con GPU consumer o Apple silicon: la distribución GGUF con imatrix permite desplegar un modelo de clase 35B (con pocos parámetros activos si se confirma la arquitectura MoE) mediante llama.cpp, y la variante MLX-AD-4bit cubre Mac con Apple silicon.
- Desarrollo de aplicaciones conversacionales en local sin depender de API: el GGUF se integra con llama.cpp y la app Atomic Chat (open source) para chat de escritorio; la variante "Unlooped" está pensada para reducir respuestas cortadas al límite de tokens en estas aplicaciones.
- Procesamiento de entradas mixtas imagen y texto: al declararse pipeline image-text-to-text, puede emplearse en tareas de descripción de imágenes o extracción de información de capturas, siempre que el modelo base lo soporte (no verificado en la ficha).
- Evaluación de cuantizaciones: las múltiples variantes (GSQ-RCO con 24 tamaños GGUF adicionales, Basalt para RTX 50) permiten comparar calidad y tamaño en pipelines de despliegue y elegir el punto óptimo entre VRAM y fidelidad.
- Generación de contenido para juegos o narrativa interactiva con temáticas adultas o violentas, dentro de la responsabilidad del usuario final y de la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamaño del repositorio (517,5 GB) agrupa muchas cuantizaciones y pesos, por lo que no infiere el tamaño de un único archivo; no se debe derivar VRAM del recuento de parámetros sin verificar. Para un modelo de 35B en GGUF, las cuantizaciones de 4 bits suelen rondar ~18-22 GB de peso, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. La model card menciona una variante Basalt específica para NVIDIA RTX 50 y otra MLX para Apple silicon, pero no da requisitos de VRAM.
- GPU consumer: no confirmado. La existencia de variante Basalt para RTX 50 y MLX-AD-4bit para Apple silicon sugiere intención de soportar hardware consumer, sin datos concretos de qué modelos caben.
- Motores de despliegue: llama.cpp (librería principal del repo), aplicación Atomic Chat (open source), y según la model card también el motor Strata; además hay formatos compatibles con MLX y Basalt (probablemente llama.cpp optimizado para Blackwell). Se mencionan opciones vLLM, Ollama o TGI: Ollama puede cargar GGUF compatibles, pero no se documenta explícitamente; vLLM y TGI no son compatibles de forma nativa con GGUF en todos los casos y no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar rendimiento o contexto; la comparativa se limita a formatos y disponibilidad de la misma familia según la model card.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B-Uncensored-GGUF) | 35B (no verificado) | no disponible | GGUF, safetensors | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B (no verificado) | no disponible | MLX (4 bits) | no disponible | Hugging Face (AtomicChat) |
| Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 35B (no verificado) | no disponible | GGUF (24+ tamaños) | no disponible | Hugging Face (AtomicChat) |
| Qwen4-35B-A3B-Uncensored-Basalt | 35B (no verificado) | no disponible | Basalt (RTX 50) | no disponible | Hugging Face (AtomicChat) |
| Qwen4-35B-A3B (base original) | 35B (según nombre) | no disponible | no disponible | probablemente Apache 2.0 (no confirmado en la ficha) | Hugging Face (Qwen) |

## Limitaciones y advertencias

- La abliteration elimina el alineamiento de seguridad: el modelo puede generar contenido peligroso, ilegal o dañino sin rechazo; el usuario asume la responsabilidad legal y ética del uso.
- La abliteration suele degradar capacidades generales (razonamiento, instrucciones, precisión factual) respecto al modelo original; no hay benchmarks publicados que cuantifiquen el deterioro.
- Riesgo de alucinación: no documentado específicamente, pero inherente a los modelos de lenguaje y potencialmente mayor tras la modificación de pesos.
- Sin documentación de idiomas soportados; el rendimiento en castellano no está garantizado.
- Longitud de contexto desconocida; no apto para tareas que requieran ventanas largas sin verificar el modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero la model card incluye enlaces de afiliación y promoción de servicios de terceros (Atomic Chat, aimlapi) sin garantías de soporte; el repositorio lo aloja un usuario distinto (thebiggesttool) del que aparece como cuantizador (AtomicChat), por lo que la procedencia de los archivos debería verificarse antes de usarlos en producción.
- 0 descargas y 0 likes en el momento de la ficha: repositorio sin validación comunitaria; el tamaño de 517,5 GB y la ausencia de descripción de cada archivo dificultan saber qué cuantizaciones concretas contiene y cuál descargar.
- Los tags incluyen safetensors y GGUF a la vez: no está claro si los safetensors corresponden a la abliteration sin cuantizar; para auditar los pesos sería necesario revisar el desglose de archivos del repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thebiggesttool/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_qwen4_35b_a3b_uncensored&utm_content=h1_guide
- Aplicación Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_qwen4_35b_a3b_uncensored&utm_content=bullet_app_v2
- Código de Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- API de terceros (aimlapi): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored?utm_campaign=qwen4-35b-a3b-uncensored&utm_medium=referral&utm_source=huggingface&utm_content=qwen4-35b-a3b-uncensored-gguf_btn
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- Variante MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Variante Basalt: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Variante Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Variante Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
