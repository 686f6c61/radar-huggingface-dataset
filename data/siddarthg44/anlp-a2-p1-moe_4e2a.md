# siddarthg44/anlp-a2-p1-moe_4e2a

## Resumen

`siddarthg44/anlp-a2-p1-moe_4e2a` es un modelo de traducción automática de tipo decoder-only con capas feed-forward de mezcla de expertos (MoE), desarrollado por el usuario siddarthg44 como parte de la asignación 2 de un curso de ANLP (Advanced Natural Language Processing). El modelo traduce de vietnamita y japonés a inglés y se entrenó sobre el conjunto de datos `belumind/en-vi-ja-curated-500k-triplets`, con un presupuesto de 150 millones de tokens.

Se trata de un modelo de escala reducida: 512 dimensiones de modelo, 8 capas, 8 cabezas de atención y una ventana de contexto de 256 tokens. La capa feed-forward usa la variante `moe_4e2a`, con 4 expertos, top-k igual a 2 y sin expertos compartidos. El tokenizador es un BPE a nivel de byte con 16.000 merges, entrenado conjuntamente en inglés, vietnamita y japonés.

Su relevancia es fundamentalmente académica y educativa: sirve como ejemplo reproducible de cómo se implementa una arquitectura MoE en un transformer decoder-only para una tarea seq2seq concreta, y de cómo se evalúa la especialización de expertos. No está pensado para producción: no tiene licencia declarada, no tiene descargas y su contexto es muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas FFN de mezcla de expertos (MoE) |
| Parametros totales | no disponible (d_model 512, 8 capas, d_ff 2048, 4 expertos) |
| Parametros activos | top-k 2 de 4 expertos por token (sin expertos compartidos) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), vietnamita (vi), japonés (ja) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt` con pesos y configuración) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 8 capas, dimensión de modelo 512 y 8 cabezas de atención. La innovación principal está en las capas feed-forward: en lugar de una FFN densa, cada capa usa un bloque MoE con 4 expertos, dimensión interna de 2048 y enrutamiento top-2, de modo que cada token activa dos expertos. No hay expertos compartidos (`n_shared: 0`) y el criterio de reparto es `match: total`. El tokenizador es un BPE a nivel de byte con 16.000 merges, entrenado conjuntamente sobre los tres idiomas.

El entrenamiento se realizó sobre `belumind/en-vi-ja-curated-500k-triplets`, con un presupuesto de 150 millones de tokens. La tarea es traducción de vietnamita y japonés a inglés. La model card no detalla la composición exacta del dataset, la presencia de RLHF/DPO ni técnicas de decodificación especulativa. El repositorio incluye `eval.json` con perplejidad de test, BLEU y métricas de especialización de expertos, aunque los valores no se reproducen en la información disponible.

## Capacidades

- Traducción de vietnamita a inglés y de japonés a inglés.
- Generación de texto autoregresiva en un transformer decoder-only.
- Enrutamiento MoE con top-2 sobre 4 expertos por capa, lo que permite analizar la especialización de expertos por idioma o token.
- Tokenización multilingüe conjunta para en, vi y ja con un vocabulario BPE de 16.000 merges.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada a los tres idiomas del tokenizador y del dataset.

## Casos de uso

- Prototipado académico de arquitecturas MoE: el modelo sirve para estudiar cómo se distribuye la carga entre expertos en una tarea de traducción concreta, usando las métricas de especialización incluidas en `eval.json`.
- Traducción de frases cortas vi→en y ja→en: con un contexto de 256 tokens, es adecuado para oraciones y párrafos breves en entornos de experimentación, no para documentos largos.
- Comparación de variantes FFN: al ser la variante `moe_4e2a` de una familia de experimentos, permite contrastar su BLEU y perplejidad frente a variantes densas del mismo assignment.
- Reproducción de experimentos docentes: el repositorio incluye pesos, configuración y tokenizador, lo que facilita repetir el entrenamiento y la evaluación en un curso de ANLP.
- Análisis de enrutamiento: los 4 expertos por capa permiten inspeccionar si se especializan por idioma de origen (vi frente a ja) o por tipo de token.
- Generación de datos sintéticos de traducción a pequeña escala: útil para aumentar corpus de validación en inglés a partir de frases vi y ja, siempre con revisión humana por la baja calidad esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el archivo `eval.json` contiene perplejidad de test, BLEU y métricas de especialización de expertos, pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,4 GB, por lo que los pesos en FP32 caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en FP32; una RTX 3060 o superior es más que suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el modelo se carga con PyTorch mediante `src/model.py` y `torch.load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no estar en formato GGUF ni safetensors, requeriría conversión manual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siddarthg44/anlp-a2-p1-moe_4e2a | d_model 512, 8 capas, 4 expertos | 256 | Traducción vi/ja→en | no disponible | Hugging Face, 0 descargas |
| Helsinki-NLP/opus-mt-vi-en | no disponible | 512 aprox. | Traducción vi→en | CC-BY-4.0 | Hugging Face, ampliamente usado |
| Helsinki-NLP/opus-mt-ja-en | no disponible | 512 aprox. | Traducción ja→en | CC-BY-4.0 | Hugging Face, ampliamente usado |
| NLLB-200 distilled 600M | 600M | 512 | Traducción multilingüe | CC-BY-NC-4.0 | Hugging Face |

La comparación es orientativa: los modelos OPUS-MT y NLLB están entrenados a mayor escala y con datasets mucho más amplios, mientras que este modelo es un experimento académico con 150 millones de tokens y contexto de 256. No se dispone de cifras de BLEU comparables en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado (256 tokens): no apto para documentos largos ni conversaciones multi-turno.
- Entrenado solo para vi→en y ja→en; no se documenta calidad en en→vi, en→ja ni otros pares.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; hay que contactar con el autor.
- Modelo académico con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad.
- Riesgo de alucinación y traducciones inexactas propio de un modelo pequeño entrenado con 150 millones de tokens.
- Sesgos potenciales heredados del dataset `belumind/en-vi-ja-curated-500k-triplets`, cuya composición y filtrado no se detallan.
- Pesos en `best.pt` (PyTorch pickle): requiere `weights_only=False` para cargar, lo que implica riesgos de seguridad si el archivo no es de confianza.
- No se documentan cuantizaciones ni formatos alternativos; el despliegue en producción exigiría trabajo adicional de conversión y empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siddarthg44/anlp-a2-p1-moe_4e2a
- Dataset de entrenamiento: https://huggingface.co/datasets/belumind/en-vi-ja-curated-500k-triplets
