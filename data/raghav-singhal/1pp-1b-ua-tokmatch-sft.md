# Raghav-Singhal/1pp-1b-ua-tokmatch-sft

## Resumen

1pp-1b-ua-tokmatch-sft es un modelo de lenguaje decoder-only de 981.545.472 parámetros (aproximadamente 0,98B) publicado por Raghav-Singhal como parte del proyecto de investigación One Persona Pretraining (1PP), ligado al laboratorio EPFL DLAB. Pertenece a una rama "token-matched" del estudio 3 × 3 que cruza tres tamaños (0,5B, 1B y 1,7B) con tres condiciones de preentrenamiento sobre los mismos 47,8 millones de documentos en el mismo orden: documentos originales, conversaciones reescritas con pérdida en turnos del asistente y conversaciones reescritas con pérdida en turnos de usuario y asistente.

El modelo se entrenó sobre conversaciones reescritas con pérdida en turnos de usuario y asistente, y después se sometió a un proceso de SFT sobre una mezcla de 400.000 conversaciones. Su particularidad es que la producción continuó desde el checkpoint de paso 12.000 de la rama `1pp-1b-ua-sft` con un schedule más corto, terminando en el paso 17.396 tras haber visto 33,745 miles de millones de tokens supervisados, exactamente los mismos que la condición de pérdida solo en asistente a lo largo de sus 31.777 pasos. El objetivo es aislar si la ventaja de la condición usuario+asistente es un efecto del recuento de tokens supervisados: a igual número de tokens supervisados, esta rama vio el 55% de los documentos y del cómputo de la ejecución solo-asistente.

Es relevante ahora porque forma parte de un artefacto de investigación controlado y reproducible, con logs de entrenamiento públicos y verificación cruzada de pesos entre Megatron y Hugging Face, útil para estudiar cómo el enmascarado de la función de pérdida en datos conversacionales afecta al rendimiento con presupuestos de cómputo igualados. No está pensado como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style decoder, 24 capas, hidden 1.536, FFN 6.144 (SwiGLU), RMSNorm, RoPE base 10.000, sin sesgos, sin QK-norm, embeddings no atados |
| Parametros totales | 981.545.472 (0,98B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos se publican en safetensors en bf16 según el entrenamiento); conversión a GGUF no documentada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,0 GB; librería transformers) |

Otros datos técnicos: heads/KV heads 12/4 con head dim 128; tokenizador con vocabulario SmolLM2 (49.152) más `<|pad|>`; `<|endoftext|>` como token de fin de documento.

## Arquitectura y entrenamiento

El modelo es un decoder transformer de tipo Llama con 24 capas, dimensión oculta de 1.536, FFN de 6.144 con activación SwiGLU, 12 cabezas de atención y 4 cabezas KV (head dim 128), normalización RMSNorm, RoPE con base 10.000, embeddings no atados, sin sesgos y sin QK-norm, con una longitud de secuencia de 4.096 tokens. El tokenizador parte del vocabulario de SmolLM2 (49.152 entradas) al que se añade el token `<|pad|>`.

El preentrenamiento consume una sola pasada sobre 47,8 millones de documentos (66,2B tokens de documentos originales, transformados en 63,0B tokens de conversaciones reescritas), con pérdida en turnos de usuario y asistente pero sin pérdida sobre `<|endoftext|>`. El schedule consta de 31.777 pasos con batch global de 512 × 4.096 tokens, máscara de atención cruzada entre documentos y empaquetado best-fit con asignación de documentos alineada al paso. El optimizador es Muon (con shape scaling y LR de matriz 0,005) para matrices y Adam para embeddings y normas, con 2.000 pasos de warmup, fase constante y decaimiento lineal en el último 10% hasta 1/100, weight decay 0,1 y precisión bf16. La pérdida de validación del checkpoint final sobre 2.433 documentos reservados es de 1,542 para texto del asistente, 1,435 para texto del usuario y 3,289 para texto de documento.

La rama token-matched continuó desde el paso 12.000 de `1pp-1b-ua-sft` con la misma semilla, estado del optimizador y orden de batches, y un decaimiento lineal del 10% que termina en el paso 17.396 con 33,745B tokens supervisados. El SFT se realizó con una época sobre 400.000 conversaciones compuestas por `jkminder/model-raising-pb-100k-3c-mt-sft` (98,5k multiturno), `dlab-spp/sp-sft-normal-300k` sin prompts duplicados del primero (271,6k) y una muestra de 30k de `dlab-spp/sp-sft-safety-180k`, usando el mismo stack (Megatron, Muon, ChatML sin turno de sistema, pérdida solo en turnos del asistente), LR de matriz 0,002 seleccionado por pérdida en held-out y batch global de 128 × 4.096 con warmup del 3% y decaimiento lineal a 1/10. La pérdida SFT en held-out sobre 1.998 conversaciones es 1,946. Los pesos de Hugging Face se verificaron contra el checkpoint de Megatron: diferencia absoluta de 0,0001 en la pérdida de validación SFT.

## Capacidades

- Generación de texto conversacional en formato ChatML sin turno de sistema.
- Conversación multiturno dentro de una ventana de contexto de 4.096 tokens.
- Respuestas en inglés; no se documenta soporte multilingüe más allá del inglés.
- Modelo de investigación entrenado con pérdida en turnos de usuario y asistente, orientado a estudiar dinámicas de preentrenamiento conversacional.
- No se documenta soporte de tool calling ni function calling.
- No se documenta comportamiento de agente, razonamiento multi-paso avanzado ni modo de razonamiento explícito.
- No se documentan capacidades de visión ni de audio.
- Se detiene la generación con `<|im_end|>` (id 2) o `<|endoftext|>` (id 0), ambos listados en `eos_token_id`, y la plantilla de chat incluida reproduce el formato ChatML sin sistema.

## Casos de uso

- Investigación sobre enmascarado de pérdida: reproducir la comparación entre condiciones (original, pérdida solo asistente, pérdida usuario+asistente) con presupuestos de tokens supervisados igualados, usando el modelo como sujeto controlado de ablación con los logs de wandb públicos.
- Experimentos de evaluación pareados: medir la pérdida en held-out por turno (asistente, usuario, documento) y comparar con la rama `1pp-1b-ua-sft` y el modelo de pérdida solo asistente con el mismo presupuesto de cómputo.
- Generación de prototipos de chatbots en inglés con ventanas modestas (4.096 tokens): el modelo puede mantener conversaciones multiturno con el formato ChatML incluido, útil para validar pipelines de SFT sin coste elevado.
- Docencia y estudios de escalado: al existir tres tamaños (0,5B, 1B, 1,7B) con datos idénticos y orden idéntico, sirve para ejercicios reproducibles de escalado y análisis de curves de pérdida.
- Verificación de conversiones de pesos: el modelo permite replicar la comprobación Megatron frente a Hugging Face con la diferencia absoluta documentada de 0,0001, sirviendo como referencia de pipeline de conversión.
- SFT comparativo de recetas: la receta de SFT (mezcla de 400k conversaciones, ChatML sin sistema, selección de LR por held-out) puede replicarse en modelos de tamaño similar para comparar calidad de plantillas de chat.
- Evaluación de inferencia en hardware consumer: por su tamaño de aproximadamente 1B, sirve como banco de pruebas ligero para medir latencia y throughput de despliegues locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni datos equivalentes). Los únicos números reportados son pérdidas:

| Conjunto | Métrica | Valor |
|---|---|---|
| Validación de preentrenamiento (2.433 documentos) | Pérdida texto del asistente | 1,542 |
| Validación de preentrenamiento (2.433 documentos) | Pérdida texto del usuario | 1,435 |
| Validación de preentrenamiento (2.433 documentos) | Pérdida texto de documento | 3,289 |
| SFT held-out (1.998 conversaciones, tokens del asistente) | Pérdida | 1,946 |
| SFT validación, segmentos [3, 4] | Pérdida HF frente a referencia Megatron | 1,9455 frente a 1,9456 (diferencia 0,0001) |

## Requisitos de hardware

- VRAM estimada: en bf16, el repo de 2,0 GB indica aproximadamente 2-2,2 GB de memoria para pesos; con overhead de activaciones y caché KV sobre 4.096 tokens, la inferencia cabe cómodamente en menos de 4 GB.
- GPU recomendadas: cualquier GPU consumer reciente con al menos 4-8 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores; también cabe en GPUs de datacenter (A100, H100) aunque resulta sobredimensionada para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en una RTX 3060 de 12 GB o incluso en tarjetas de 8 GB con overhead, dado el tamaño de 0,98B en bf16.
- Opciones de despliegue: compatible con transformers, text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No hay confirmación documentada de conversiones GGUF, llama.cpp ni Ollama; serían conversiones a realizar por el usuario.
- Latencia y throughput: no disponible en la información proporcionada; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1pp-1b-ua-tokmatch-sft | 0,98B | 4.096 | Decoder transformer, rama token-matched de estudio 1PP | Apache-2.0 | Hugging Face (20 descargas, 0 likes) |
| 1pp-1b-ua-sft (rama principal) | 0,98B | 4.096 | Misma condición usuario+asistente, schedule completo | No disponible (mencionado en la model card) | Hugging Face, mismo autor |
| 1pp-1b-* (condición solo asistente) | 0,98B | 4.096 | Pérdida solo en turnos del asistente | No disponible | Referenciado en la model card; parte de la colección 1pp |
| Resto de colección 1pp (0,5B y 1,7B) | 0,5B / 1,7B | 4.096 | Mismas condiciones en otros tamaños | No disponible | Colección 1pp en Hugging Face |

Los modelos comparables más naturales son las otras ramas del mismo estudio 1PP; no se dispone de datos de modelos externos con los que comparar en la información proporcionada (no hay benchmarks ni datos de referencia para modelos de la competencia con este tipo de preentrenamiento controlado).

## Limitaciones y advertencias

- La model card indica explícitamente que es un artefacto de investigación del proyecto 1PP (EPFL DLAB) y no un asistente de propósito general.
- Solo entrenado en inglés; no hay cobertura documentada de otros idiomas.
- Ventana de contexto corta (4.096 tokens) para aplicaciones que requieran documentos largos o historiales extensos.
- No vio turnos de sistema durante el entrenamiento, por lo que el formato ChatML sin sistema es el único esperable; introducir un turno de sistema podría degradar las respuestas.
- Riesgo de alucinación y de comportamiento inseguro en producción: el SFT incluyó una muestra de 30k conversaciones de seguridad, pero el modelo no está alineado para despliegues reales.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.
- La rama vio el 55% de los documentos y del cómputo de la rama solo-asistente a igual número de tokens supervisados; comparaciones directas de calidad requieren tener en cuenta esta diferencia de exposición a datos.
- Licencia Apache-2.0, permisiva para uso comercial, pero el estado de investigación del modelo aconseja no asumir calidad de producción.
- Estructura de pesos en safetensors; no se ha verificado ni documentado compatibilidad con cuantizaciones GGUF o despliegues en llama.cpp.
- El número de descargas y likes (20 y 0) refleja un uso mínimo y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-1b-ua-tokmatch-sft
- Rama principal 1pp-1b-ua-sft: https://huggingface.co/Raghav-Singhal/1pp-1b-ua-sft
- Colección 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (pretraining): https://wandb.ai/raghav_singhal/1pp-training
- Logs de entrenamiento (SFT): https://wandb.ai/raghav_singhal/1pp-sft
- Conjunto de SFT referenciado: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Conjunto de SFT referenciado: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Conjunto de SFT referenciado: https://huggingface.co/dlab-spp/sp-sft-safety-180k
