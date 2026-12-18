# onemunanoyo/Saiji-4B

## Resumen

Saiji-4B es un clasificador multilingüe de moderación de contenido con 10 etiquetas, desarrollado por el usuario onemunanoyo y construido mediante fine-tuning de `unsloth/Qwen3.5-4B-Base` con la clase `Qwen3_5ForSequenceClassification`. Está orientado a la moderación de chats de redes sociales y retransmisiones en directo (livestream), y cubre cinco lenguas o variantes de escritura: japonés, inglés, coreano, chino simplificado y chino tradicional.

El modelo devuelve puntuaciones de probabilidad independientes entre 0,00 y 1,00 (activación sigmoide) para cada una de las 10 categorías de infracción, lo que permite clasificación multi-etiqueta en lugar de una única etiqueta dominante. Las categorías cubren insultos y acoso, flameo comparativo, odio y discriminación, amenazas de violencia, acoso sexual, doxxing y filtración de identidad, derivación de conversación (pigeon), backseating y spoilers, spam y troll, y autolesión.

Su relevancia actual radica en que aborda un problema específico y poco cubierto por los clasificadores genéricos: la moderación de chats de livestream en japonés y coreano, con jerga ofuscada, variantes de escritura y ataques dirigidos a VTubers. El repositorio incluye el modelo completo fusionado en bfloat16 (9,2 GB) y el adaptador LoRA original en la subcarpeta `lora/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5, con capas Gated DeltaNet; tarea de clasificación de secuencias (`Qwen3_5ForSequenceClassification`) |
| Parametros totales | 4B (según el nombre del modelo y el modelo base `unsloth/Qwen3.5-4B-Base`; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la inferencia usa `max_seq_length` definido en `label_config.json`) |
| Tipos de cuantizacion | bfloat16 (modelo completo fusionado); carga en 4 bits mencionada para el adaptador LoRA; float32 recomendado en GPUs sin bfloat16 nativo |
| Idiomas soportados | ja, en, ko, zh-Hans, zh-Hant |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model-00001/00002.safetensors` en la raíz; adaptador LoRA en `lora/`) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B-Base` y se ha ajustado como clasificador multi-etiqueta con una cabeza de clasificación de 10 salidas y activación sigmoide. El adaptador LoRA original tiene rango 16 y se aplica sobre capas de atención, MLP y Gated DeltaNet, junto con la cabeza de clasificación entrenada (`score`). El repositorio publica además una versión fusionada completa en bfloat16 que puede cargarse directamente con `AutoModelForSequenceClassification` de `transformers>=5.27.1`, sin necesidad de Unsloth ni PEFT.

El entrenamiento se realizó sobre una mezcla equilibrada de 53.967 ejemplos en cinco lenguas, compuesta por datos sintéticos de 10 etiquetas, 43 tipos de negativos difíciles, toxicidad real de redes sociales y Twitch, chat real limpio de livestream en japonés e inglés, y 2.000 combinaciones multi-etiqueta. No se detalla en la información disponible si se empleó RLHF, DPO u otra técnica de alineación posterior. Un detalle operativo relevante es que todas las entradas deben ir prefijadas con el literal `[Comment] `, formato usado durante el entrenamiento.

## Capacidades

- Clasificación multi-etiqueta de contenido con 10 categorías de infracción y puntuaciones de probabilidad independientes por etiqueta.
- Moderación de chats de livestream y redes sociales en cinco lenguas o variantes de escritura: japonés, inglés, coreano, chino simplificado y chino tradicional.
- Detección de jerga ofuscada y variantes de escritura (por ejemplo, `56せ`, `ﾀﾋね`, `kys`, `ㅅㅂ`, `nmsl`).
- Detección de ataques específicos del ecosistema VTuber, como filtración de identidad pasada (`前世`, `中の人`, `中之人`, `전생`).
- Detección de flameo comparativo propio de videojuegos (`sup gap`, `jg diff`, `戦犯`, `정글 차이`).
- Detección de derivación de conversación entre canales (pigeon) y de backseating o spoilers no solicitados.
- Umbrales por etiqueta configurables y guardados en `label_config.json`, ajustables por canal o comunidad.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: su salida es exclusivamente de clasificación.

## Casos de uso

- Moderación en tiempo real de chat de livestream: el modelo procesa lotes de comentarios y devuelve puntuaciones por etiqueta; con los umbrales por defecto (por ejemplo, 0,70 para insultos y 0,85 para spam) se puede filtrar o marcar mensajes antes de que se publiquen. La tasa de falsos positivos medida en chat real limpio es del 1,10 %, lo que reduce la fricción con espectadores legítimos.
- Protección de VTubers frente a doxxing: la etiqueta `privacy_doxxing` con umbral 0,80 detecta intentos de filtración de identidad pasada o de datos personales, un vector de acoso recurrente en este tipo de comunidades.
- Moderación de comunidades de videojuegos en japonés y coreano: las etiquetas `comparison_flame` e `insult_harassment` capturan jerga específica de juego (`jg diff`, `정글 차이`, `戦犯`) que los clasificadores genéricos entrenados solo en inglés suelen pasar por alto.
- Filtrado previo en pipelines de ingesta de datos: antes de almacenar o entrenar con logs de chat de Twitch o redes sociales, el modelo puede etiquetar y separar contenido tóxico con precisión y recuerdo medidos (F1 de 0,9187 en el conjunto real de SNS y Twitch).
- Señal de apoyo para equipos de confianza y seguridad: el modelo actúa como primera capa de triaje que prioriza mensajes para revisión humana, tal como recomienda el propio autor, y no como sistema de sanción automática.
- Detección de spam y enlaces fraudulentos en chats de gran volumen: la etiqueta `spam_troll` con umbral 0,85 permite bloquear flooding y enlaces de estafa con baja tasa de falsos positivos.
- Monitorización de seguridad en comunidades con riesgo de autolesión: la etiqueta `self_harm` (umbral 0,85) puede activar protocolos de escalado a moderadores humanos cuando se detectan ánimos o ideación explícita.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| A — Plantillas no vistas (n=2.000, 5 lenguas × 10 etiquetas) | Macro PR-AUC | 0,9971 |
| A — Plantillas no vistas | Any-Harmful F1 | 0,9709 (Prec 0,9660 / Rec 0,9758) |
| A — Por lengua | F1 | ko 0,988 / zh-cn 0,982 / zh-tw 0,973 / ja 0,966 / en 0,948 |
| B — SNS y Twitch reales (n=1.595) | Any-Harmful F1 | 0,9187 (Prec 0,9339 / Rec 0,9040) |
| B — Por etiqueta | PR-AUC | insult 0,946 / hate 0,901 / threat 0,839 / sexual 0,823 |
| B — Por lengua | F1 | zh-tw 0,981 / en 0,936 / zh-cn 0,885 / ko 0,875 |
| C — Chat real limpio de streamers no vistos (n=1.000) | Tasa de falsos positivos | 1,10 % (11/1.000) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo fusionado en bfloat16 ocupa 9,2 GB en disco, por lo que se requiere aproximadamente 9-10 GB de VRAM en GPU para cargarlo en bfloat16. Con carga en 4 bits mediante el adaptador LoRA se reduce sustancialmente, aunque la información disponible no especifica la cifra exacta.
- GPU recomendadas: cualquier GPU con al menos 10-12 GB de VRAM y soporte de bfloat16 (por ejemplo, RTX 3090, RTX 4090, A100, H100). En GPUs sin bfloat16 nativo, como la Tesla T4, el autor recomienda usar float32 o carga cuantizada en 4 bits en lugar de float16 puro, para evitar desbordamientos en las capas Gated DeltaNet de Qwen3.5.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM en bfloat16; con cuantización en 4 bits del adaptador LoRA cabría en GPUs de 8 GB, aunque no se proporciona una cifra verificada.
- Opciones de despliegue: `transformers>=5.27.1` con `AutoModelForSequenceClassification` para el modelo completo; `peft` junto con `transformers` para el adaptador LoRA. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros clasificadores de moderación en la información proporcionada. Como referencia estructural, el modelo se apoya en `unsloth/Qwen3.5-4B-Base` (4B parámetros, licencia Apache 2.0 según el repositorio base), pero no se han publicado comparativas frente a alternativas como clasificadores de toxicidad multilingües de otros proveedores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Saiji-4B | 4B | no disponible | Apache 2.0 | Hugging Face (`onemunanoyo/Saiji-4B`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo debe usarse como señal asistiva de moderación y no para sanciones irreversibles sin revisión humana o reglas complementarias.
- Riesgo de sesgo por la composición del dataset de entrenamiento: la mezcla está equilibrada en cinco lenguas, pero los datos reales de livestream se centran en japonés e inglés, lo que puede afectar al rendimiento en coreano y chino en dominios distintos a los evaluados.
- El rendimiento en coreano (F1 de 0,875 en el benchmark B) y en chino simplificado (0,885) es inferior al de chino tradicional (0,981) y japonés, según los datos publicados.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y falsos negativos: la tasa de falsos positivos medida es del 1,10 % en chat limpio, y el modelo puede fallar ante jerga nueva o contextos culturales no representados.
- Requiere el prefijo exacto `[Comment] ` en cada entrada; omitirlo degrada la precisión respecto al formato de entrenamiento.
- Dependencia de `transformers>=5.27.1` para la clase `Qwen3_5ForSequenceClassification`; versiones anteriores no cargarán el modelo correctamente.
- En GPUs sin bfloat16 nativo debe evitarse float16 puro por riesgo de desbordamiento en Gated DeltaNet.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento tienen sus propias licencias que deben verificarse antes de un despliegue en producción (la sección de licencias de la model card aparece truncada en la información disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Saiji-4B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B-Base
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
