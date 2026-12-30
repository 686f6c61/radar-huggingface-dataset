# XPERIAAAAAAAA/LFM3-INMU-1.7B

## Resumen

LFM3-INMU-1.7B es un ajuste fino del modelo base LiquidAI/LFM3-1.7B-Base, publicado por el usuario XPERIAAAAAAAA en Hugging Face. El modelo está entrenado para conversar en japonés empleando el argot de «inmu» (淫夢語録), una jerga de Internet asociada a un fenómeno de memes japonés, y está orientado a roleplay y generación de texto conversacional en japonés.

Se distribuye en formato GGUF, con un tamaño de repositorio de 8,8 GB, y cuenta con 1.728.801.600 parámetros según los metadatos del Hub. Su relevancia es limitada y muy específica: se trata de un modelo de nicho, con cero descargas y cero «likes» en el momento de redactar esta ficha, pensado para experiencias conversacionales en japonés con una estética muy concreta y no para tareas de producción generalistas.

El propio autor advierte de que el ajuste se hizo con pocos datos y sobre una base de 1,7B, por lo que la calidad del japonés es deficiente, el modelo ignora el prompt con frecuencia y no debe usarse esperando respuestas coherentes. Además, fue entrenado sin modo de razonamiento, por lo que debe ejecutarse con el razonamiento desactivado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM3-1.7B-Base; no se detalla en la información proporcionada) |
| Parámetros totales | 1.728.801.600 (1,7B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | japonés (ja) |
| Licencia | LFM Open License v1.0 (etiquetada como «other» en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna en la información proporcionada. El modelo deriva de LiquidAI/LFM3-1.7B-Base, un modelo de 1,7B parámetros de Liquid AI, y ha sido ajustado mediante fine-tuning para responder en japonés con el argot «inmu», con etiquetas de roleplay y conversacional.

El autor indica que el volumen de entrenamiento fue escaso y que el ajuste se realizó sin modo de razonamiento. Como consecuencia, el modelo tiende a ignorar el prompt en un porcentaje considerable de casos y produce japonés de baja calidad. No consta información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en japonés con registro de argot «inmu».
- Roleplay y respuestas con estética de meme japonesa.
- Conversación multi-turno (compatibilidad con endpoints de texto, según los tags del Hub).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso; el modelo fue entrenado sin razonamiento y debe ejecutarse con este desactivado.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Multilingüismo limitado al japonés: no hay evidencia de buen rendimiento en otros idiomas.

## Casos de uso

- Roleplay conversacional en japonés: el modelo está ajustado específicamente para responder con argot «inmu», por lo que encaja en chats de personajes o comunidades que buscan ese registro concreto.
- Generación de texto para proyectos de entretenimiento y memes: útil para prototipos de bots recreativos en japonés donde el objetivo es el tono humorístico y no la precisión factual.
- Experimentación académica sobre fine-tuning de modelos pequeños: sirve como ejemplo de ajuste de un base de 1,7B con un dataset de nicho y de las consecuencias de entrenar con pocos datos.
- Evaluación de despliegue GGUF en local: al estar en formato GGUF, puede cargarse en llama.cpp u Ollama para probar inferencia en CPU o GPU de gama baja.
- Pruebas de robustez ante prompts: el propio autor señala que el modelo ignora el prompt con frecuencia, lo que lo convierte en un caso de estudio sobre fallos de seguimiento de instrucciones.
- Generación creativa de diálogos en japonés para guiones o fan fiction: puede usarse como borrador de diálogos con estética «inmu», siempre con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,7B parámetros en GGUF, las cuantizaciones de 4 bits suelen rondar 1-1,5 GB de pesos, aunque el repositorio ocupa 8,8 GB en total (probablemente por incluir varias cuantizaciones).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4060 o superiores, así como en GPUs de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM libre en cuantización de 4 bits, aunque no se aportan medidas oficiales.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; también compatible con endpoints de texto según los tags del Hub (vLLM o TGI no se mencionan explícitamente).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-INMU-1.7B | 1,7B | no disponible | japonés | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1,7B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |
| Otros modelos ajustados a roleplay en japonés de ~1,7B | no disponible | no disponible | japonés | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Calidad del japonés deficiente: el autor advierte explícitamente de que el idioma «está bastante mal» por el escaso entrenamiento y el tamaño de la base.
- Ignora el prompt con frecuencia: no es fiable para tareas que requieran seguir instrucciones con precisión.
- Entrenado sin razonamiento: debe ejecutarse con el razonamiento desactivado (reasoning-budget 0). Si se activa, el modelo intenta forzar la respuesta dentro de las etiquetas think y puede no emitir respuesta.
- Restricciones de licencia: se rige por la LFM Open License v1.0 de Liquid AI; deben revisarse las condiciones para uso comercial antes de desplegarlo.
- Sesgos: al estar ajustado con argot «inmu», puede producir contenido ofensivo o inapropiado según el contexto; no se documentan filtros de seguridad.
- Idiomas: solo japonés; no hay soporte documentado para otros idiomas.
- Contexto: no se especifica la longitud de contexto, lo que dificulta planificar conversaciones largas.
- Madurez: cero descargas y cero «likes» en el momento de la ficha; sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/XPERIAAAAAAAA/LFM3-INMU-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia: https://huggingface.co/XPERIAAAAAAAA/LFM3-INMU-1.7B/blob/main/LICENSE
- README en inglés: https://huggingface.co/XPERIAAAAAAAA/LFM3-INMU-1.7B/blob/main/README_en.md
- Contacto del autor: https://twitter.com/XPERIAAAAAAAA
