# schift-io/Inkling-2-Mini-Schift-Writer-Tuned

## Resumen

Inkling-2-Mini Schift Writer Tuned es un ajuste fino (fine-tune) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por el usuario schift-io el 27 de diciembre de 2026. El modelo está especializado en redacción breve en coreano con un estilo conversacional, orientado a textos de producto, respuestas a clientes y recomendaciones. La model card indica explícitamente que el ajuste se hizo para que el modelo escriba frases cortas y con tono hablado, algo que el modelo base no hacía de forma satisfactoria según el autor.

La relevancia de esta ficha es limitada pero clara: se trata de un modelo de nicho, con 94 descargas y 0 likes en el momento de la consulta, pensado para un caso de uso muy concreto (copywriting en coreano). La arquitectura declarada en los tags de Hugging Face es `inkling2_loop` con pipeline `image-text-to-text`, lo que indica un modelo multimodal con torre de visión, aunque la model card solo documenta su uso como generador de texto. El repo pesa 20,2 GB y la model card advierte de que la carga en bfloat16 sin comprimir requiere aproximadamente 52 GB de memoria GPU.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas, y viene con cuantización de 8 bits mediante modelopt según los tags del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (transformer multimodal con torre de visión, segun tags) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); safetensors en bfloat16 segun ejemplo de carga |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni del ajuste. Los metadatos de Hugging Face indican que se trata de un modelo de la familia `inkling2_loop`, con capacidad de entrada imagen-texto a texto (`image-text-to-text`), e incluyen la etiqueta `lora`, lo que sugiere que el ajuste se realizó mediante LoRA sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se especifican hiperparámetros de entrenamiento, volumen de tokens, composición del dataset ni si hubo etapas de RLHF o DPO.

El autor documenta una evaluación cualitativa mediante votación ciega: cinco modelos (este ajuste, el Inkling-2-Mini original y tres modelos de terceros no identificados) generaron seis tipos de texto sobre los mismos productos, y nueve evaluadores emitieron 54 votos en total. Inkling-2-Mini Schift Writer Tuned obtuvo 16 votos, frente a 12, 11, 9 y 6 de los demás. El autor señala que en los tres escenarios donde ganó (dos en solitario y uno empatado), sus textos fueron los más cortos de los cinco modelos. Este tipo de evaluación no es un benchmark estandarizado y no proporciona métricas reproducibles.

## Capacidades

- Generación de texto en coreano con estilo breve y conversacional.
- Copywriting de producto: titulares, descripciones y frases de llamada a la acción.
- Redacción de respuestas a clientes y borradores de comunicación profesional.
- Textos de recomendación con tono coloquial (según los ejemplos de la model card).
- Generación condicionada por entrada multimodal (imagen-texto a texto), según el pipeline declarado, aunque la model card no documenta casos de uso con imágenes.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Copywriting de producto en coreano: el modelo está ajustado específicamente para generar titulares y descripciones cortas de producto con tono hablado, como muestra la evaluación del autor con textos de una aplicación de reuniones.
- Respuestas a clientes: la model card lo orienta a "고객 답변" (respuestas a clientes), por lo que encaja en borradores de atención al cliente en coreano que requieran frases breves y naturales.
- Recomendaciones entre pares: el ejemplo de la model card muestra respuestas de dos frases recomendando una aplicación a un compañero de trabajo, un caso típico de contenido generado por usuarios.
- Generación de textos para anuncios y landing pages en coreano: la tendencia del modelo a producir textos más cortos que el resto de modelos evaluados puede ser útil cuando se busca concisión.
- Borradores de correo y mensajes de Slack tras reuniones: el ejemplo de evaluación del autor usa el modelo para redactar borradores de respuesta a partir de transcripciones, un uso realista en herramientas de productividad.
- Experimentación académica con LoRA en coreano: al ser un ajuste pequeño sobre un modelo base abierto con licencia Apache 2.0, puede servir como referencia para estudiar ajustes de estilo en modelos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única evaluación documentada es la votación ciega con 54 votos descrita en la model card:

| Modelo | Votos recibidos (de 54) |
|---|---|
| Inkling-2-Mini Schift Writer Tuned | 16 |
| Tercero A (no identificado) | 12 |
| Inkling-2-Mini original | 11 |
| Tercero B (no identificado) | 9 |
| Tercero C (no identificado) | 6 |

Los 30 textos generados y el recuento de votos por texto están publicados en el dataset `schift-io/Schift-Writer-Compare`.

## Requisitos de hardware

- La model card indica que la carga en bfloat16 sin comprimir requiere aproximadamente 52 GB de memoria GPU para los pesos.
- El ejemplo de código oficial carga la torre de visión en CPU (`model.vision_tower: cpu`) y el modelo de lenguaje y la cabeza LM en CUDA, lo que reduce el requisito de VRAM respecto a la carga completa.
- Los weights están además disponibles en 8 bits (tag `modelopt`), lo que reduce la huella de memoria, aunque no se documenta la VRAM exacta resultante.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en bfloat16 completo; sería necesario cuantizar a 8 bits o inferior, y no se dispone de datos sobre el tamaño cuantizado.
- GPUs recomendadas: no disponible explícitamente; por el requisito de 52 GB, encajaría en A100 80 GB, H100 80 GB o configuraciones multi-GPU de gama profesional.
- Opciones de despliegue: los tags indican compatibilidad con endpoints (`endpoints_compatible`) y la model card muestra un ejemplo con `transformers` 5.27 o superior y `accelerate`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Schift Writer Tuned | no disponible | no disponible | 16/54 votos en votacion ciega del autor | Apache 2.0 | Hugging Face, 94 descargas |
| Inkling-2-Mini (base) | no disponible | no disponible | 11/54 votos en la misma votacion | no disponible en la informacion | Hugging Face (thinkingmachines) |
| Terceros A, B y C | no disponibles | no disponible | 12, 9 y 6 votos respectivamente | no disponibles | no identificados en la model card |

Los modelos comparables de terceros no están identificados en la model card, por lo que no es posible verificar ni reproducir la comparativa con datos públicos de arquitectura o benchmarks.

## Limitaciones y advertencias

- Idiomas: solo se declara coreano (`ko`); no hay evidencia de calidad en otros idiomas, incluido el castellano.
- Evaluación subjetiva: la única métrica disponible es una votación ciega de 54 votos con tres modelos de terceros no identificados, sin protocolo público de evaluación.
- Riesgo de alucinación: no se ha evaluado; la generación de texto de marketing puede producir afirmaciones sobre productos que no sean ciertas.
- La model card contiene texto en coreano; el ejemplo de código visible está cortado a mitad de la estructura `messages`, lo que dificulta reproducir el uso sin completar el prompt.
- El requisito de 52 GB de VRAM en bfloat16 limita su ejecución a infraestructura profesional.
- Contexto máximo no documentado: no se puede garantizar el comportamiento en conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` por si impone condiciones adicionales.
- Soporte de tool calling y agentes no documentado; no asumir estas capacidades en producción.
- El autor del ajuste es un usuario individual con 0 likes y 94 descargas; no hay garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schift-io/Inkling-2-Mini-Schift-Writer-Tuned
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de comparativa: https://huggingface.co/datasets/schift-io/Schift-Writer-Compare
- Imagen de ejemplo 1: https://huggingface.co/schift-io/Inkling-2-Mini-Schift-Writer-Tuned/resolve/main/images/win-1-meeting-reply.png
- Imagen de ejemplo 2: https://huggingface.co/schift-io/Inkling-2-Mini-Schift-Writer-Tuned/resolve/main/images/win-2-app-and-desktop.png
- Imagen de ejemplo 3: https://huggingface.co/schift-io/Inkling-2-Mini-Schift-Writer-Tuned/resolve/main/images/win-3-recommend.png
