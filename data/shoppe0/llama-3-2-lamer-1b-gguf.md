# shoppe0/Llama-3.2-Lamer-1B-GGUF

## Resumen

Llama-3.2-Lamer-1B es un ajuste fino mediante LoRA del modelo typhoon-ai/llama3.2-typhoon2-1b-instruct, un derivado tailandés de Llama 3.2 de 1B parámetros. Lo publica el usuario shoppe0 bajo el identificador shoppe0/Llama-3.2-Lamer-1B-GGUF y su propósito es darle al modelo una personalidad concreta: la de un asistente "medio dormido, medio despierto" (ละเมอ, "sonámbulo" o "hablar entre sueños" en tailandés) que conversa en tailandés coloquial, con tono somnoliento y cercano.

El modelo no busca competir en capacidades generales, sino servir como personaje conversacional para aplicaciones de chat en tailandés. Se distribuye únicamente en formato GGUF, lo que lo hace desplegable en CPU y en GPU de gama baja mediante llama.cpp u Ollama. El repositorio pesa 0,8 GB y el modelo cuenta con 1.235.814.432 parámetros reales según los safetensors del modelo base.

Es relevante para quienes trabajan con modelos pequeños en tailandés y quieren un caso de estudio de ajuste de personalidad con LoRA sobre una base instruct ya adaptada al idioma. La licencia es la Llama 3.2 Community License, heredada de la cadena de modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA sobre typhoon-ai/llama3.2-typhoon2-1b-instruct |
| Parametros totales | 1.235.814.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF (el repo contiene pesos GGUF; no se detallan los niveles de cuantizacion disponibles) |
| Idiomas soportados | Tailandes (th) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de la familia Llama 3.2 con 1.235.814.432 parámetros, previamente ajustado al tailandés por Typhoon (typhoon-ai/llama3.2-typhoon2-1b-instruct). Sobre esa base, el autor aplicó un ajuste fino con LoRA para imprimir una personalidad conversacional concreta. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales.

La innovación técnica aquí no está en la arquitectura, sino en el condicionamiento de estilo: el autor documenta el system prompt utilizado durante el entrenamiento, que define al modelo como un AI "medio dormido, medio despierto" que habla tailandés informal, cuenta sueños, responde de forma útil y breve, admite cuando no sabe algo y evita ayudar en tareas que puedan causar daño. Para reproducir la personalidad completa, la model card recomienda insertar ese mismo system prompt en la aplicación. El resultado se distribuye en GGUF, lo que permite inferencia cuantizada en hardware modesto.

## Capacidades

- Generación de texto conversacional en tailandés con un registro coloquial y un tono de personaje concreto (somnoliento, cercano).
- Conversación multi-turno orientada a chat de acompañamiento o entretenimiento.
- Adopción de una persona definida mediante system prompt, documentada por el autor.
- Respuestas breves y directas, según las instrucciones de entrenamiento.
- Reconocimiento explícito de desconocimiento ("si no lo sé, lo digo") como comportamiento entrenado.
- Rechazo de peticiones potencialmente dañinas, según el system prompt de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al tailandés según la etiqueta de idioma del repo.

## Casos de uso

- Chatbot de personaje para entretenimiento: el modelo está entrenado específicamente para mantener una persona somnolienta y cercana en tailandés, por lo que encaja en apps de chat lúdico o de acompañamiento sin necesidad de ingeniería de prompt compleja.
- Compañero conversacional en tailandés para practicar el idioma: su registro coloquial y sus respuestas breves lo hacen adecuado para conversaciones informales de práctica, aunque sin garantías de corrección gramatical formal.
- Prototipado rápido en local: al distribuirse en GGUF y pesar 0,8 GB, se puede ejecutar en portátiles y en CPU para validar ideas de producto conversacional antes de invertir en modelos mayores.
- Prueba de concepto de ajuste de personalidad con LoRA: sirve como referencia técnica para equipos que quieran replicar el flujo (base instruct + LoRA + exportación GGUF) con otros idiomas o personajes.
- Generación de diálogos con estilo para guiones o narrativa: el tono onírico y somnoliento puede aprovecharse para escribir escenas o textos creativos en tailandés.
- Asistente de bajo consumo en dispositivos con recursos limitados: su tamaño permite desplegarlo en entornos donde un modelo de 7B o superior no cabría, aceptando la pérdida de capacidad general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,24B parámetros, una cuantización Q4 requiere aproximadamente 1 GB de memoria y una Q8 en torno a 1,5 GB, aunque el repo no detalla los niveles GGUF incluidos.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM libre (por ejemplo, GTX 1650, RTX 3050, RTX 4060) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, con holgura, incluso en modelos de gama baja y en placas integradas con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia tipo Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.2-Lamer-1B | 1,24B | no disponible | Tailandes | Llama 3.2 Community | GGUF |
| typhoon-ai/llama3.2-typhoon2-1b-instruct (base) | 1,24B | no disponible | Tailandes (y otros) | Llama 3.2 Community | safetensors |
| Llama 3.2 1B Instruct (Meta) | 1,24B | 131.072 tokens | Multilingue | Llama 3.2 Community | safetensors, GGUF |

La comparación relevante es con su modelo base Typhoon 1B Instruct: Lamer añade una personalidad concreta y un formato GGUF listo para desplegar, pero no documenta mejoras de capacidad. Frente al Llama 3.2 1B Instruct original de Meta, Lamer está especializado en tailandés y en un personaje, por lo que pierde generalidad multilingüe.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste de personalidad sobre un modelo pequeño, puede reproducir sesgos del corpus tailandés de la base.
- Riesgo de alucinación: alto en un modelo de 1B parámetros; el system prompt pide admitir desconocimiento, pero no garantiza que se cumpla.
- Limitaciones de contexto e idioma: solo se declara tailandés; el rendimiento en castellano u otros idiomas no está garantizado. La longitud de contexto efectiva no se documenta.
- Restricciones de licencia: se rige por la Llama 3.2 Community License, que impone condiciones de uso comercial, atribución y restricciones de redistribución; conviene revisar el texto completo antes de usarlo en producción.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, sin benchmarks ni validación externa; no hay evidencia pública de calidad más allá de la model card.
- La personalidad depende del system prompt documentado; sin él, el comportamiento puede desviarse del esperado.
- No se documenta soporte de herramientas, agentes ni funciones avanzadas, por lo que no es adecuado para pipelines de automatización complejos.

## Enlaces

- Hugging Face: https://huggingface.co/shoppe0/Llama-3.2-Lamer-1B-GGUF
- Modelo base: https://huggingface.co/typhoon-ai/llama3.2-typhoon2-1b-instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
