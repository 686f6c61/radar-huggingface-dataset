# onemunanoyo/Saiji-0.8B

## Resumen

Saiji-0.8B es un clasificador multilingüe de moderación de contenido con 10 etiquetas, desarrollado por el usuario onemunanoyo y publicado en Hugging Face. Está construido sobre el modelo base `unsloth/Qwen3.5-0.8B-Base` mediante ajuste fino supervisado con LoRA y fusión posterior a 16 bits, y emplea la clase `Qwen3_5ForSequenceClassification` de la librería `transformers` (versión 5.27.1 o superior).

El modelo resuelve un problema muy concreto: la moderación automática de comentarios en redes sociales y chats de directos (livestream) en cinco variantes de idioma o escritura (japonés, inglés, coreano, chino simplificado y chino tradicional). En lugar de generar texto, devuelve diez probabilidades independientes (sigmoid, rango 0,00 a 1,00) correspondientes a categorías de infracción como insultos, acoso, discurso de odio, amenazas, doxxing o spam, con umbrales por etiqueta calibrados y guardados en `label_config.json`.

Su relevancia radica en la combinación de tamaño reducido (0,8B parámetros), velocidad de inferencia (138,5 muestras por segundo en una GPU Tesla T4, según el autor) y cobertura multilingüe específica para comunidades de habla japonesa, coreana y china, un nicho habitualmente desatendido por los clasificadores de toxicidad en inglés. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de moderación existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (con capas Gated DeltaNet), tarea de clasificación de secuencias multi-etiqueta |
| Parametros totales | 0,8B (según el nombre del modelo y el modelo base; recuento no verificado por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el script de ejemplo trunca a `label_cfg["max_seq_length"]` |
| Tipos de cuantizacion | El modelo raíz se distribuye en bfloat16; el adaptador LoRA permite carga en 4 bits; no se publican GGUF ni otras cuantizaciones |
| Idiomas soportados | Japonés (ja), inglés (en), coreano (ko), chino simplificado (zh-Hans), chino tradicional (zh-Hant) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado en raíz) y adaptador LoRA en subcarpeta `lora/` |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-0.8B-Base`, un transformer de 0,8B parámetros que incorpora capas Gated DeltaNet en su arquitectura. Sobre esa base se aplicó un ajuste fino con LoRA de rango 16 (`r=16`) que afecta a las capas de atención, MLP y Gated DeltaNet, añadiendo además una cabeza de clasificación entrenada (`score`) para 10 etiquetas con `problem_type="multi_label_classification"`. El repositorio incluye tanto el modelo fusionado en bfloat16 (carga directa con `AutoModelForSequenceClassification`) como el adaptador LoRA original para inferencia en 4 bits o ajuste continuado.

El entrenamiento utilizó una mezcla equilibrada de 53.967 ejemplos en cinco idiomas, la misma que el modelo hermano `onemunanoyo/Saiji-4B`. La composición incluye datos sintéticos para las 10 etiquetas, 43 tipos de negativos difíciles (hard negatives), datos reales de toxicidad de redes sociales y Twitch, chats reales limpios de directos en japonés e inglés, y 2.000 ejemplos compuestos multi-etiqueta. No se menciona uso de RLHF ni DPO; el ajuste parece ser supervisado puro sobre clasificación. Un detalle operativo importante es que todas las entradas deben ir prefijadas con el literal `[Comment] `, formato empleado durante el entrenamiento.

## Capacidades

- Clasificación multi-etiqueta de contenido con 10 categorías independientes: `insult_harassment`, `comparison_flame`, `hate_discrimination`, `threat_violence`, `sexual_harassment`, `privacy_doxxing`, `pigeon`, `backseating_spoiler`, `spam_troll` y `self_harm`.
- Salida de probabilidades sigmoid en rango 0,00 a 1,00 por etiqueta, con umbrales por defecto ajustados en validación y personalizables por canal o comunidad (`label_config.json`).
- Detección de ofuscaciones y jerga específica de cada comunidad: insultos enmascarados (`56せ`, `ﾀﾋね`, `kys`, `ㅅㅂ`, `nmsl`), flameos de comparación (`sup gap`, `jg diff`, `정글 차이`, `戦犯`) y términos de acoso a VTubers (`前世`, `中の人`, `中之人`, `전생`).
- Soporte multilingüe y multi-escritura: japonés, inglés, coreano, chino simplificado y chino tradicional.
- Capacidad de detectar múltiples infracciones simultáneas en un mismo comentario (ejemplos compuestos multi-etiqueta en el entrenamiento).
- No es un modelo generativo: no produce texto, no soporta tool calling, ni razonamiento multi-paso, ni visión, ni audio.

## Casos de uso

- Moderación en tiempo real de chats de directos en Twitch, YouTube Live o plataformas similares: el modelo procesa lotes de comentarios a 138,5 muestras por segundo en una T4, lo que permite filtrar el chat al vuelo con latencia baja y umbrales ajustados por canal.
- Protección de VTubers frente a acoso y doxxing: las etiquetas `privacy_doxxing` y `sexual_harassment` están entrenadas específicamente con términos como `前世` o `中の人`, lo que permite detectar intentos de revelar la identidad real o la identidad anterior del avatar.
- Moderación de comunidades de videojuegos en japonés y coreano: la etiqueta `comparison_flame` captura flameos del tipo `sup gap`, `jg diff` o `戦犯`, habituales en chats de juegos competitivos, y `backseating_spoiler` detecta instrucciones no solicitadas o spoilers.
- Filtrado de spam y enlaces fraudulentos en redes sociales: `spam_troll` permite bloquear enlaces de estafa, flooding y disrupciones evidentes del chat antes de que lleguen a los moderadores humanos.
- Sistema de alertas para equipos de confianza y seguridad: el modelo actúa como señal asistiva que prioriza comentarios con alta probabilidad en `threat_violence` o `self_harm` para revisión humana, reduciendo el volumen que deben examinar los moderadores.
- Investigación sobre toxicidad multilingüe en asiático oriental: la combinación de cinco variantes de idioma y diez etiquetas con umbrales documentados facilita estudios comparativos de toxicidad entre comunidades japonesas, coreanas y chinas.
- Pre-filtrado en pipelines de anotación: los scores por etiqueta pueden usarse para seleccionar automáticamente ejemplos candidatos a etiquetar por humanos, acelerando la construcción de datasets de moderación.

## Benchmarks y rendimiento

El autor publica tres evaluaciones independientes en la model card:

| Benchmark | Metrica | Resultado |
|---|---|---|
| A — Plantillas no vistas (n=2.000, 5 idiomas × 10 etiquetas) | Macro PR-AUC | 0,9813 |
| A — Plantillas no vistas | Any-Harmful F1 | 0,9453 (Prec 0,9401 / Rec 0,9505) |
| A — Por idioma | F1 | ko 0,985 / zh-cn 0,950 / ja 0,937 / en 0,932 / zh-tw 0,922 |
| B — SNS y Twitch reales (n=1.595) | Any-Harmful F1 | 0,9085 (Prec 0,9227 / Rec 0,8947) |
| B — Por etiqueta | PR-AUC | insult 0,939 / hate 0,884 / threat 0,755 / sexual 0,790 |
| B — Por idioma | F1 | zh-tw 0,960 / en 0,939 / zh-cn 0,867 / ko 0,864 |
| C — Chat real de directos no vistos (n=1.000, limpio) | Tasa de falsos positivos | 1,30% (13/1.000) |
| Throughput en Tesla T4 | Muestras/segundo | 138,5 (3,7× más rápido que Saiji-4B) |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,6 GB de pesos más overhead de activaciones y tokenizador; en la práctica, menos de 2,5 GB en GPU.
- En 4 bits mediante el adaptador LoRA: alrededor de 0,5-0,7 GB de pesos, apto para GPUs de gama baja.
- GPU recomendadas: cualquier GPU con soporte nativo de bfloat16 (A100, H100, RTX 4090, RTX 3090, L4, etc.). En GPUs sin bfloat16 nativo, como la Tesla T4, el autor recomienda usar `dtype=torch.float32` o carga en 4 bits en lugar de `float16` puro, para evitar desbordamientos en las capas Gated DeltaNet de Qwen3.5.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4070 y superiores, e incluso en Apple Silicon vía MPS.
- Opciones de despliegue: `transformers` (versión 5.27.1 o superior) con `AutoModelForSequenceClassification`; el adaptador LoRA requiere `peft`. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Throughput estimado: 138,5 muestras por segundo en Tesla T4 según el autor; en GPUs más potentes el rendimiento será mayor, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Idiomas | Licencia |
|---|---|---|---|---|---|
| Saiji-0.8B | 0,8B | No disponible | Clasificación multi-etiqueta (10 etiquetas) | ja, en, ko, zh-Hans, zh-Hant | Apache 2.0 |
| Saiji-4B (mismo autor) | 4B | No disponible | Clasificación multi-etiqueta (10 etiquetas) | ja, en, ko, zh-Hans, zh-Hant | No disponible en la información proporcionada |
| Modelos de toxicidad basados en BERT (p. ej. multilingual BERT) | ~110M-180M | 512 tokens típicamente | Clasificación binaria o multi-clase | Multilingüe | Varía (MIT, Apache, etc.) |

La comparación con Saiji-4B es la más directa: comparten esquema de 10 etiquetas y mezcla de entrenamiento, pero Saiji-0.8B es 3,7× más rápido en T4 según el autor, a costa de menor capacidad de representación. Frente a clasificadores basados en BERT multilingüe, Saiji-0.8B ofrece un esquema de etiquetas mucho más granular (10 categorías frente a las habituales 1-3) y está especializado en jerga de livestream y VTubers, aunque es más grande y probablemente más lento que un BERT-base.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo está pensado como señal asistiva de moderación y no debe usarse para enforcement irreversible sin supervisión humana.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos; la tasa de falsos positivos reportada en chat limpio es del 1,30%, lo que implica que en volúmenes grandes habrá bloqueos erróneos.
- El rendimiento en `threat_violence` (PR-AUC 0,755) y `sexual_harassment` (0,790) en el benchmark B es notablemente inferior al de `insult_harassment` (0,939), por lo que estas categorías requieren umbrales más conservadores o revisión humana adicional.
- El rendimiento en coreano (F1 0,864 en benchmark B) y chino simplificado (0,867) es inferior al de chino tradicional (0,960) e inglés (0,939), lo que refleja posibles sesgos por composición del dataset.
- Requiere prefijar todas las entradas con `[Comment] `; omitir este prefijo degrada la calidad de la clasificación.
- Requiere `transformers>=5.27.1` para la clase `Qwen3_5ForSequenceClassification`; versiones anteriores no cargan el modelo.
- En GPUs sin bfloat16 nativo, usar `float16` puede provocar desbordamientos en Gated DeltaNet; hay que usar `float32` o cuantización 4 bits.
- La longitud máxima de secuencia no se documenta explícitamente; se lee de `label_config.json` en tiempo de ejecución, por lo que comentarios muy largos pueden truncarse.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero el modelo base Qwen3.5 puede tener sus propios términos que conviene verificar.
- El recuento de parámetros no está verificado por el autor; el tamaño del repo (1,8 GB) es coherente con un modelo de 0,8B en bfloat16 más el adaptador LoRA, pero no debe inferirse VRAM exacta a partir de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Saiji-0.8B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B-Base
- Modelo hermano de mayor tamaño: https://huggingface.co/onemunanoyo/Saiji-4B
