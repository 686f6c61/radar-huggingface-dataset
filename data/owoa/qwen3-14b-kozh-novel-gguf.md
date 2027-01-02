# owoa/Qwen3-14B-KoZh-Novel-GGUF

## Resumen

Qwen3-14B-KoZh-Novel-GGUF es un modelo de traducción especializado en la dirección coreano a chino (ko→zh) para novelas ligeras y novelas web, publicado por el usuario owoa. Se trata de un ajuste fino mediante QLoRA de 4 bits sobre `mlabonne/Qwen3-14B-abliterated`, que a su vez deriva de la arquitectura Qwen3-14B con 14.768.307.200 parámetros totales. El modelo está distribuido en formato GGUF con dos cuantizaciones (Q4_K_M e IQ4_XS) y una LoRA incremental (r=32, alpha=64) para desarrolladores que quieran continuar el entrenamiento.

El ajuste está orientado a los problemas habituales de la traducción de novelas coreanas: sujetos omitidos, frases largas con dependencias lejanas, vocabulario propio de novelas web y normalización de puntuación. Para ello se desactiva el modo de razonamiento del modelo base mediante plantillas ChatML con cierre vacío de etiquetas think, de forma que la salida sea directamente traducción en chino sin preámbulos ni razonamiento intermedio. También se preservan sin alterar las marcas de imágenes e ilustraciones (Markdown, etiquetas img y marcadores como [插图], [일러스트] o [이미지]).

El modelo es relevante para el ecosistema de traducción de novelas asiáticas porque provide una alternativa ligera (7,55–8,38 GB en GGUF) ejecutable en GPUs de consumo de 10–12 GB de VRAM, con soporte de frontends tipo Sakura, GalTransl o LunaTranslator. La licencia declarada es Apache 2.0, si bien la model card incluye una cláusula de restricción a uso no comercial que debe revisarse antes de un despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (base `mlabonne/Qwen3-14B-abliterated`), ajuste fino con QLoRA 4 bits |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 en entrenamiento; 4096 recomendado en inferencia (`n_ctx`) |
| Tipos de cuantizacion | Q4_K_M (~8,38 GB) e IQ4_XS calibrada con imatrix sobre corpus de novelas coreanas (~7,55 GB); LoRA en `lora_weights.zip` (~100 MB) |
| Idiomas soportados | coreano (ko) como entrada, chino (zh) como salida |
| Licencia | Apache 2.0 (con cláusula de no uso comercial en la model card del autor) |
| Formato de pesos | GGUF (safetensors de la LoRA en `lora_weights.zip`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-14B a través de `mlabonne/Qwen3-14B-abliterated`, un derivado abliterado del modelo base. Sobre esa base se aplicó un ajuste fino con QLoRA de 4 bits configurado con r=32, lora_alpha=64 y lora_dropout=0, apuntando a todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se llevó a cabo con `max_seq_length=2048`, `per_device_train_batch_size=2`, `gradient_accumulation_steps=8`, tasa de aprendizaje 2e-4 con decaimiento coseno y 2 épocas.

La innovación principal no es arquitectónica sino de formato y datos: cada ejemplo de entrenamiento incluye el bloque ChatML de assistant con un cierre de etiquetas think vacío, de modo que el modelo aprende a ignorar la fase de razonamiento y emitir solo la traducción. El corpus de entrenamiento no se detalla en número de tokens ni composición, pero el ajuste está orientado a novelas web y novelas ligeras en coreano, y la cuantización IQ4_XS se calibró con un imatrix sobre corpus de novelas coreanas. No se han publicado resultados de benchmarks.

## Capacidades

- Traducción coreano → chino de texto narrativo (novelas ligeras, novelas web) con especial atención a sujetos omitidos y frases largas.
- Traducción de glosarios y listas de nombres propios mediante instrucciones específicas (`将以下韩文专有名词翻译为中文：`).
- Salida directa en chino sin bloques de razonamiento previos, gracias al cierre vacío de etiquetas think durante el ajuste.
- Preservación sin alterar de marcadores de imagen: Markdown, etiquetas `<img>`, marcadores `[插图]`, `[일러스트]`, `[이미지]` y URLs de imagen.
- Compatible con frontends de traducción con autocompletado de glosario (Sakura, GalTransl, LunaTranslator) mediante plantilla ChatML y stop token `<|im_end|>`.
- Inferencia con sampling recomendado: temperatura 0,1, top_p 0,3, `repeat_penalty` 1,05.
- No se describe soporte de tool calling, visión, audio ni capacidades multimodales adicionales.

## Casos de uso

- Traducción automática de novelas ligeras coreanas a chino en un pipeline de publicación: el modelo traduce fragmentos de 500–800 caracteres coreanos (15–20 líneas) por petición, con `n_ctx=4096` para absorber el contexto de párrafo y un glosario en el prompt para mantener la traducción de nombres y términos coherente en toda la obra.
- Localización de novelas web de gran extensión: dividiendo el capítulo en fragmentos y usando un glosario externo en GalTransl o LunaTranslator, se mantiene la coherencia terminológica; el modelo preserva marcadores de ilustración y URLs sin reescribirlos.
- Traducción de texto con ilustraciones embebidas: el modelo reenvía sin cambios etiquetas `<img>`, imágenes Markdown y marcadores `[插图]`/`[일러스트]`/`[이미지]`, lo que encaja con pipelines que procesan HTML o EPUB con imágenes intercaladas.
- Extracción y traducción de glosarios de personajes y términos propios: con la instrucción de nombres propios, se puede construir y actualizar un diccionario coreano-chino de términos de la obra antes de traducir el cuerpo.
- Ejecución local en un portátil o sobremesa con GPU de 12 GB: la cuantización IQ4_XS de 7,55 GB permite traducir por lotes en una RTX 3060 12G / RTX 4070 con llama.cpp o Sakura, sin necesidad de servidores dedicados.
- Integración en un asistente personal de lectura de novelas coreanas: el modelo sirve como traductor de capítulos bajo demanda por línea o párrafo, usando el script de demostración con reintento escalonado (temperatura 0,1 → 0,4 → 0,7 y `frequency_penalty=0.3`) para recuperar traducciones con repetición o texto coreano residual.
- Investigación sobre ajuste fino con QLoRA para traducción especializada: el paquete `lora_weights.zip` (r=32, alpha=64) permite continuar el entrenamiento sobre el mismo base con ejemplos adicionales, manteniendo el formato ChatML y el cierre vacío de etiquetas think.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas BLEU, chrF, COMET u otras sobre conjuntos de traducción, ni comparativas con modelos de traducción coreano-chino.

## Requisitos de hardware

- `Q4_K_M` (~8,38 GB): recomendado 12 GB o más de VRAM (RTX 3060 12G, RTX 4070, RTX 4080, RTX 5080).
- `IQ4_XS` (~7,55 GB): recomendado 10–12 GB o más de VRAM.
- Cabe en GPU de consumo de 12 GB; con IQ4_XS y cuantizaciones más agresivas no descritas por el autor podría intentarse en GPUs de 8–10 GB, aunque no se aportan datos de latencia.
- Despliegue: llama.cpp (kernel con soporte de arquitectura Qwen3), Sakura, LM Studio, Ollama; los GGUF disponibles son de inferencia y no sirven para entrenamiento.
- Latencia y throughput: no disponible. La model card solo recomienda `n_ctx=4096` y fragmentos de 500–800 caracteres coreanos por petición para evitar漏译 y dispersión de atención.
- Almacenamiento: el repositorio ocupa 17,6 GB, incluyendo todas las cuantizaciones, la LoRA y los scripts auxiliares.

## Comparativa con modelos similares

No disponible en la información proporcionada. No se detallan modelos comparables de traducción coreano→chino ni métricas para confrontar Qwen3-14B-KoZh-Novel con ellos. Como referencia estructural, el base `mlabonne/Qwen3-14B-abliterated` tiene 14,7 mil millones de parámetros y es el mismo punto de partida, pero no se conocen cifras de comparación publicadas aquí.

## Limitaciones y advertencias

- La licencia declarada en el Hub es Apache 2.0, pero la model card incluye una cláusula explícita de uso limitado a estudio personal, investigación académica y intercambio técnico, con prohibición de uso comercial. Hay que resolver esa contradicción legal antes de explotación comercial.
- El modelo deriva de un base `abliterated`, lo que puede incrementar la probabilidad de respuestas menos filtradas que las del Qwen3-14B original; no se documenta el efecto sobre la traducción de contenido sensible.
- Riesgo de alucinación y omisiones: la model card advierte de posibles漏译, repeticiones, residuos en coreano y desviaciones semánticas, y prohíbe su uso en contextos sanitarios, legales, financieros o de seguridad.
- La ventana de contexto efectiva en entrenamiento es de 2048 tokens, aunque en inferencia se recomienda 4096; fragmentos largos de más de 500–800 caracteres coreanos tienden a perder el final del texto.
- El modelo está especializado en coreano → chino; no hay garantía de buen comportamiento para otras direcciones de traducción ni para texto no narrativo o formal.
- El modo de razonamiento está desactivado por diseño; si se entrena de nuevo con datos que no respeten el cierre vacío de etiquetas think, puede reaparecer la salida de razonamiento.
- Los archivos GGUF solo sirven para inferencia; para continuar el entrenamiento se debe usar `lora_weights.zip` junto con el base y respetar las licencias de Qwen3-14B y `mlabonne/Qwen3-14B-abliterated`.
- No se han publicado benchmarks ni evaluación objetiva; la recomendación de parámetros (`temperature=0.1`, `top_p=0.3`, `repeat_penalty=1.05`) procede del autor y no de una evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/owoa/Qwen3-14B-KoZh-Novel-GGUF
- Modelo base: https://huggingface.co/mlabonne/Qwen3-14B-abliterated
- Repositorio del base original Qwen3-14B: no disponible en la información proporcionada
