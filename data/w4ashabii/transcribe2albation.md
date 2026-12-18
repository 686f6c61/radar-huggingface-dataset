# W4ashabii/transcribe2Albation

## Resumen

Transcribe 2 Nano - Nepali ablation es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario W4ashabii como proyecto independiente. Se trata de un fine-tuning de Cohere Transcribe 2 Nano (456M parámetros) especializado en nepalí, cuyo objetivo principal es estudiar qué componentes del modelo deben entrenarse para que la adaptación a un idioma de bajos recursos funcione.

El trabajo compara tres variantes de ajuste: entrenar solo el decoder (90,0M parámetros), entrenar proyector y decoder (90,8M) o hacer un fine-tuning completo (448,6M). El hallazgo principal es que congelar el encoder e intentar aprender el mapeo audio-texto únicamente en el decoder no funciona: la transcripción en nepalí solo alcanza calidad razonable cuando se ajusta el encoder de extremo a extremo.

Es relevante porque documenta de forma empírica un resultado útil para la comunidad que adapta modelos ASR a idiomas de bajos recursos: la congelación del encoder no es una estrategia viable en este caso. El modelo se publica bajo licencia Apache 2.0 con pesos en formato safetensors y un repositorio de 3,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tuning de Cohere Transcribe 2 Nano, encoder-decoder) |
| Parametros totales | 456M (modelo base); 448,6M entrenables en la variante full fine-tune |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Nepalí (ne_np); idiomas del modelo base no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Cohere Transcribe 2 Nano, un modelo ASR de 456M parámetros con arquitectura encoder-decoder. El tokenizer se amplió desde el vocabulario original de 16.384 tokens de Cohere añadiendo 6.000 piezas de nepalí procedentes de `himalaya-ai/nepali-tokenizer-bpe-128k-5b` (añadidas con `lstrip=False`, con round-trip exacto), dando un total de 22.384 tokens.

Los datos de entrenamiento son FLEURS `ne_np` train (3.332 clips) y `ManojRoka/nepalivoice-asr-clean` (97.979 clips, aproximadamente 88 horas en caché; el fine-tuning completo se limitó a 30k filas por restricciones de tiempo). Se evaluó en FLEURS `ne_np` test (726 clips) con decodificación greedy y un prefijo de decoder fijo (`<|startofcontext|> <|startoftranscript|> <|pnc|> <|verbatim|> <|ne|>`). La innovación técnica destacable es el propio diseño de ablación: comparar decoder-only, proyector+decoder y full fine-tune sobre features de encoder congeladas frente a entrenamiento end-to-end.

## Capacidades

- Reconocimiento automático del habla (ASR) en nepalí.
- Transcripción con puntuación y mayúsculas controlada mediante tokens de prefijo (`<|pnc|>`, `<|verbatim|>`).
- Decodificación greedy con prefijo de idioma explícito (`<|ne|>`).
- Soporte multilingüe heredado del modelo base: no disponible en detalle.
- Tool calling, agentes, visión, audio más allá de ASR, modo thinking: no disponibles.

## Casos de uso

- Transcripción de audio en nepalí para archivos y medios: el modelo convierte grabaciones en texto con un WER de 0,458 en FLEURS `ne_np` test, adecuado para indexación y búsqueda de contenido en nepalí.
- Subtitulado y accesibilidad: generación de transcripciones para vídeo o podcast en nepalí, con la ventaja de que el modelo es pequeño (456M) y puede desplegarse en hardware modesto.
- Investigación en ASR de bajos recursos: sirve como referencia reproducible para estudiar el efecto de congelar el encoder frente a fine-tuning completo en idiomas con pocos datos.
- Evaluación de estrategias de adaptación: las cuatro carpetas del repo (`nano_nepali_init`, `decoder_only`, `proj_decoder`, `all_components`) permiten comparar directamente cada variante en experimentos propios.
- Procesamiento de corpus de voz para entrenamiento de otros modelos: transcripción masiva de audio en nepalí para generar datos etiquetados.
- Integración en pipelines de transcripción con Whisper como alternativa: el modelo supera a Whisper large-v3-turbo zero-shot en WER (0,458 frente a 0,920) y CER (0,203 frente a 0,291) en el benchmark indicado.

## Benchmarks y rendimiento

Evaluación en FLEURS `ne_np` test (726 clips, decodificación greedy, prefijo fijo):

| Variante | Entrenables | WER | CER |
|---|---|---|---|
| decoder only | 90,0M | 1,033 | 0,821 |
| projector + decoder | 90,8M | 1,040 | 0,818 |
| all components (full FT) | 448,6M | 0,458 | 0,203 |
| Whisper large-v3-turbo (zero-shot) | - | 0,920 | 0,291 |

Hallazgo clave del autor: entrenar solo el decoder (o decoder + proyector) sobre features de encoder congeladas no aprende el mapeo audio-texto; el fine-tuning del encoder de extremo a extremo es lo que hace funcionar la transcripción en nepalí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 456M parámetros en safetensors, la inferencia en fp16 requeriría aproximadamente 1 GB de pesos más overhead, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí por tamaño (456M), pero no hay confirmación en la información disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (FLEURS ne_np) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transcribe 2 Nano - Nepali (full FT) | 456M | no disponible | 0,458 | Apache 2.0 | Hugging Face |
| Whisper large-v3-turbo (zero-shot) | no disponible | no disponible | 0,920 | no disponible | no disponible |
| Cohere Transcribe 2 Nano (base) | 456M | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en nepalí; su rendimiento en otros idiomas no está documentado.
- Las variantes decoder-only y proyector+decoder tienen WER superior a 1,0, lo que las hace inutilizables en producción; solo la variante full fine-tune es viable.
- El fine-tuning completo se limitó a 30k filas de las 97.979 disponibles por restricciones de tiempo, por lo que el rendimiento podría mejorar con más datos.
- Los datos de entrenamiento provienen de un mirror (`ManojRoka/nepalivoice-asr-clean`) sin licencia separada, derivado de OpenSLR-54 (CC BY-SA 4.0); aplican los términos del corpus original.
- No hay información sobre sesgos, riesgo de alucinación ni latencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto de investigación sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/W4ashabii/transcribe2Albation
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset: https://huggingface.co/datasets/ManojRoka/nepalivoice-asr-clean
- Tokenizer: https://huggingface.co/himalaya-ai/nepali-tokenizer-bpe-128k-5b
- Código: https://github.com/W4ashabii/transcribe2Nano-ablation
