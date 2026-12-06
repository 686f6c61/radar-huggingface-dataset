# nicebots-xyz/detoxify-multilingual-onnx

## Resumen

Detoxify multilingual ONNX int8 es una exportación optimizada del checkpoint `multilingual` del proyecto Detoxify de Unitary, un clasificador de toxicidad basado en la arquitectura XLM-RoBERTa base. El modelo original se ha convertido a ONNX Runtime con bloques transformer fusionados y cuantización int8 dinámica por canal, lo que reduce el peso del repositorio a 0,4 GB y permite inferencia de baja latencia en CPU sin necesidad de GPU. Resuelve la tarea de moderación de contenido multilingüe: dado un texto, devuelve siete probabilidades independientes (toxicidad, toxicidad severa, obscenidad, ataque a la identidad, insulto, amenaza y contenido sexual explícito).

La relevancia de esta ficha radica en que empaqueta un modelo de moderación ampliamente usado (Detoxify) en un formato desplegable en producción con ONNX Runtime, manteniendo siete idiomas (inglés, francés, español, italiano, portugués, turco y ruso) y una licencia Apache 2.0 permisiva para uso comercial. El modelo base subyacente es `FacebookAI/xlm-roberta-base`, con 12 capas de transformer y un límite de 512 tokens por ventana de entrada.

Al tratarse de una exportación de un checkpoint ya entrenado, no introduce entrenamiento nuevo: hereda el comportamiento del modelo `multilingual_debiased` de Detoxify v0.4-alpha, incluyendo su sesgo de calibración y sus limitaciones idiomáticas. Es una opción adecuada cuando se necesita moderación multilingüe en entornos con recursos limitados o sin acelerador hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) exportado a ONNX Runtime con bloques fusionados |
| Parametros totales | Aproximadamente 278 M (heredados de xlm-roberta-base; no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens por ventana; textos mas largos se dividen en ventanas con solapamiento de 64 tokens |
| Tipos de cuantizacion | int8 dinamica por canal, excepto la proyeccion de salida del feed forward de cada bloque, que se mantiene en fp32 |
| Idiomas soportados | en, fr, es, it, pt, tr, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con tokenizer.json de transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer XLM-RoBERTa base con 12 capas, adaptado como clasificador multi-etiqueta: la salida es un vector de 7 logits independientes a los que se aplica sigmoide, de modo que cada categoría se predice por separado (no es una softmax mutuamente excluyente). La exportación ONNX fusiona 12 nodos `Attention`, 12 `BiasGelu`, 1 `LayerNormalization` y 24 `SkipLayerNormalization`, y aplica cuantización int8 dinámica por canal salvo en la proyección de salida del feed forward de cada bloque, que se conserva en fp32 porque sus entradas contienen valores atípicos que sesgarían las puntuaciones a la baja si se cuantizaran.

El entrenamiento original corresponde al checkpoint `multilingual_debiased-0b549669.ckpt` publicado por Unitary en el release v0.4-alpha de Detoxify; la model card no detalla el volumen de tokens, la composición del dataset ni si se aplicó RLHF o DPO. El calificativo "debiased" del checkpoint indica que se aplicaron técnicas de mitigación de sesgo respecto al modelo multilingual original, aunque no se especifica el método. La fidelidad de la cuantización se midió sobre 15 frases de validación: la diferencia media de probabilidad respecto al modelo PyTorch fp32 es de 0,0075 y la máxima de 0,1471.

## Capacidades

- Clasificación multi-etiqueta de toxicidad en siete categorías: `toxicity`, `severe_toxicity`, `obscene`, `identity_attack`, `insult`, `threat` y `sexual_explicit`.
- Salida de probabilidades float32 de forma `[batch, 7]` mediante sigmoide, apta para umbrales configurables por categoría.
- Procesamiento por lotes (`batch`) con `input_ids` y `attention_mask` int64.
- Manejo de textos largos mediante ventanas de 512 tokens con solapamiento de 64 tokens, expuestas en `Encoding.overflowing`.
- Cobertura multilingüe en siete idiomas: inglés, francés, español, italiano, portugués, turco y ruso.
- Inferencia en CPU mediante ONNX Runtime, sin dependencia de GPU.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio: es exclusivamente un clasificador de texto.

## Casos de uso

- Moderación de comentarios en plataformas multilingües: el modelo permite filtrar en tiempo real comentarios en siete idiomas con un único clasificador, aplicando umbrales distintos por categoría (por ejemplo, uno más bajo para `threat` que para `insult`).
- Pre-filtrado en pipelines de UGC (contenido generado por usuarios): al ejecutarse en CPU con ONNX Runtime, puede desplegarse como microservicio delante de un sistema de revisión humana, marcando solo los textos que superan un umbral de toxicidad.
- Moderación de chats en atención al cliente: integrado en el backend de un sistema de mensajería, detecta insultos y amenazas en conversaciones multi-turno procesando cada mensaje como una clasificación independiente.
- Cumplimiento normativo y auditoría de contenido: permite etiquetar grandes volúmenes de texto almacenado (foros, reseñas, tickets) para informes de moderación, aprovechando el procesamiento por lotes y el bajo coste de inferencia en CPU.
- Detección de discurso de odio en redes sociales: la categoría `identity_attack` permite señalar ataques a colectivos protegidos, con la cautela de que el modelo no distingue el objetivo del ataque más allá de la etiqueta.
- Filtrado previo en datasets de entrenamiento: para limpiar corpus multilingües antes de entrenar otros modelos, descartando muestras con alta probabilidad de `toxicity` o `sexual_explicit`.
- Moderación en comunidades de habla hispana, francesa, italiana, portuguesa, turca y rusa: al cubrir esos idiomas de forma nativa, evita mantener un modelo separado por lengua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la fidelidad de la cuantización respecto al modelo fp32: diferencia media de 0,0075 y máxima de 0,1471 en probabilidad sobre 15 frases de validación. No hay datos de MMLU, HumanEval, GSM8K ni métricas de clasificación (F1, AUC, precision/recall) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta, ya que el modelo está pensado para ONNX Runtime en CPU; en GPU, el peso int8 del repositorio es de 0,4 GB, por lo que la huella es inferior a 1 GB con overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria disponible es suficiente; no requiere A100 ni H100. Una RTX 4090 o una T4 quedan sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, etc.) e incluso en CPU sin acelerador.
- Opciones de despliegue: ONNX Runtime (nativo), con posibles integraciones vía servidores de inferencia compatibles con ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Detoxify multilingual ONNX int8 (este) | ~278 M | 512 tokens por ventana | 7 idiomas | Apache 2.0 | ONNX int8 |
| Detoxify multilingual original (Unitary) | ~278 M | 512 tokens | 7 idiomas | Apache 2.0 | PyTorch (.ckpt) |
| Detoxify original (Unitary) | ~278 M (xlm-roberta-base) | 512 tokens | Principalmente inglés | Apache 2.0 | PyTorch |
| FacebookAI/xlm-roberta-base | ~278 M | 512 tokens | 100 idiomas | MIT | safetensors |

La comparativa se limita a las variantes del propio proyecto Detoxify y al modelo base, ya que la información disponible no incluye otros clasificadores de toxicidad comparables con datos verificables. No hay datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un clasificador de toxicidad, no un generador: no debe evaluarse con benchmarks de razonamiento o generación.
- Riesgo de falsos positivos y negativos: la clasificación multi-etiqueta con sigmoide requiere calibrar umbrales por categoría; los valores por defecto pueden no ser adecuados para todos los dominios.
- Sesgo de calibración heredado del checkpoint `multilingual_debiased`: no se documenta el método de mitigación ni su alcance, y el comportamiento puede variar entre idiomas.
- Cobertura limitada a siete idiomas; textos en otras lenguas (por ejemplo, alemán, árabe o chino) no están soportados y pueden producir predicciones poco fiables.
- Límite de 512 tokens por ventana: los textos largos se dividen con solapamiento de 64 tokens, lo que puede generar clasificaciones parciales o inconsistentes entre ventanas.
- La cuantización int8 introduce una desviación máxima de 0,1471 en probabilidad respecto al modelo fp32, relevante si se usan umbrales ajustados.
- El modelo no distingue entre toxicidad dirigida a una persona y toxicidad general, ni identifica el objetivo del ataque.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del proyecto Detoxify original y citar a Unitary.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria.
- No hay información sobre el dataset de entrenamiento ni sobre posibles sesgos demográficos más allá de la etiqueta `identity_attack`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicebots-xyz/detoxify-multilingual-onnx
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Repositorio Detoxify (Unitary): https://github.com/unitaryai/detoxify
- Checkpoint original: https://github.com/unitaryai/detoxify/releases/download/v0.4-alpha/multilingual_debiased-0b549669.ckpt
- Web de Unitary: https://www.unitary.ai/
