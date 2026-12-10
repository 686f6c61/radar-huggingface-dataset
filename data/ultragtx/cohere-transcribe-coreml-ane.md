# ultragtx/cohere-transcribe-coreml-ane

## Resumen

Cohere Transcribe 2 para Apple Neural Engine es una exportación a Core ML de los modelos de reconocimiento automático del habla (ASR) Cohere Transcribe 2 (2B) y Cohere Transcribe 2 Nano, publicados originalmente por Cohere Labs. La conversión la mantiene el usuario ultragtx y su objetivo es ejecutar la inferencia sobre la Neural Engine de los chips Apple, evitando la GPU y la CPU, para conseguir transcripciones en tiempo real con latencia muy baja.

El paquete no es un modelo nuevo: es una versión cuantizada a int8 por canal de salida, con cómputo en fp16, del modelo base. La innovación principal es el esquema de decodificación por refrescos: cada refresco vuelve a reconocer la frase abierta (hasta 12 segundos de audio) y valida los tokens del refresco anterior en bloques de 16, en lugar de decodificarlos de nuevo, lo que reduce el coste por token en streaming.

El proyecto está en estado de trabajo en curso. Se ha verificado en un único M1 Max con macOS 27, donde la salida greedy coincide token a token con la referencia fp32 de transformers en la mayoría de clips de prueba. Los resultados de precisión sobre conjuntos de datos públicos están pendientes y el comportamiento de la Neural Engine varía entre chips.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (exportado a Core ML) |
| Parámetros totales | 2B (variante 2b-int8) y tamaño Nano (no disponible el número exacto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 4, 8 y 12 s (Nano); 12 s (2B). Caché de decodificación de 128 posiciones y cross-attention de 150 frames |
| Tipos de cuantización | Pesos int8 por canal de salida; cómputo fp16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquetes .mlpackage); incluye config.json, processor_config.json, tokenizer y vocab.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder-decoder típico de ASR: un encoder que procesa características log-mel en orden temporal (entrada `input_features` de forma [1, T, 128] en fp32) y produce las claves y valores de cross-attention para cada capa del decoder, y un decoder autorregresivo con caché de auto-atención de 128 posiciones. El encoder del modelo 2B se divide en seis partes de 8 capas (`encoder_1200_p0of6` … `p5of6`) porque un único programa Core ML de aproximadamente 1 GB o más no carga en la Neural Engine del M1 Max y Core ML cae silenciosamente a CPU; las seis partes int8, 1,9 GB en total, permanecen residentes a la vez.

No se detallan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO). La exportación sí incorpora varias salvaguardas numéricas para fp16: RMSNorm normaliza cada fila por su magnitud máxima antes de elevar al cuadrado, las tablas cos/sin de RoPE se calculan en fp32 como constantes, y el flujo residual del encoder 2B se escala por 1/8 (exacto porque cada rama lo lee mediante una RMSNorm libre de escala). La decodificación especulativa se implementa con el decoder de 16 tokens que valida los tokens del refresco anterior y el decoder de 1 token para continuar hasta `<|endoftext|>` (id 3).

## Capacidades

- Reconocimiento automático del habla en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Transcripción en tiempo real con ventanas de audio de 4, 8 y 12 segundos (Nano) y 12 segundos (2B).
- Decodificación greedy con verificación especulativa de tokens en bloques de 16.
- Control mediante prompt con etiquetas especiales: `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, `<|verbatim|>`, `<|lang|>`.
- Modo verbatim (transcripción literal) y control de puntuación y mayúsculas mediante `<|pnc|>`.
- Ejecución íntegra en la Neural Engine de Apple, sin GPU ni CPU en el camino crítico.
- No incluye detección automática de idioma: hay que pasar el idioma en el prompt.

## Casos de uso

- Subtitulado en directo en macOS: el modelo procesa ventanas de 12 s con el encoder en 26-28 ms (Nano) o unos 118 ms (2B) y refresca la frase abierta, lo que permite generar subtítulos con latencia inferior al segundo en un Mac con chip Apple.
- Transcripción de reuniones y notas de voz: la ventana de 12 s y la caché de 128 posiciones permiten transcribir audio continuo por segmentos sin recargar el modelo entre frases.
- Dictado por voz en aplicaciones nativas de macOS: al ejecutarse en la Neural Engine, libera la GPU y la CPU para la interfaz, lo que resulta adecuado para asistentes de escritura en tiempo real.
- Indexación y búsqueda de archivos de audio: la transcripción multilingüe en 14 idiomas permite generar índices de texto sobre grabaciones en distintos idiomas para búsqueda posterior.
- Accesibilidad: generación de subtítulos para vídeos y llamadas en el propio dispositivo, sin enviar audio a servidores externos, lo que reduce el riesgo de privacidad.
- Procesamiento por lotes en equipos Apple: el paquete Nano de 1,2 GB y el 2B de 2,1 GB caben en memoria unificada de un Mac, lo que permite transcribir archivos completos por segmentos en local.
- Integración en pipelines de transcripción con control de idioma explícito: al no haber detección automática, encaja en flujos donde el idioma se conoce de antemano (por ejemplo, atención al cliente en un idioma fijo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (WER, MMLU u otros) en la información disponible. Los únicos datos publicados son de velocidad en un M1 Max con Neural Engine:

| Modelo | Encoder (12 s) | Decoder, llamada de 16 tokens | Decoder, llamada de 1 token |
|---|---|---|---|
| Nano | 26-28 ms | ~6 ms | ~5 ms |
| 2B (6 partes) | ~118 ms | 11-15 ms | 8-10 ms |

## Requisitos de hardware

- Ejecución exclusiva en hardware Apple con Neural Engine; el paquete está exportado para Core ML con objetivo de despliegue macOS 14.
- Tamaño en disco: 1,2 GB (nano-int8) y 2,1 GB (2b-int8).
- El encoder 2B debe ejecutarse en seis partes; un único programa de ~1 GB o más no carga en la Neural Engine del M1 Max y Core ML cae a CPU.
- Verificado únicamente en un M1 Max con macOS 27; otros chips están en pruebas y los límites de la Neural Engine difieren entre generaciones.
- No se dispone de datos de VRAM ni de latencia para GPUs dedicadas (A100, H100, RTX 4090), ya que el paquete no está pensado para ese hardware.
- Despliegue mediante Core ML; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Core ML ANE (este) | 2B y Nano | 4, 8 y 12 s de audio | 14 | Apache-2.0 | Core ML, Neural Engine |
| Cohere Transcribe 2 (original) | 2B y Nano | no disponible | 14 | Apache-2.0 | Hugging Face, transformers |
| Whisper large-v3 | ~1,55B | 30 s de audio | ~99 | MIT | Múltiples formatos (incl. Core ML) |

No se dispone de datos de rendimiento comparativo (WER) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Estado de trabajo en curso: verificado en un solo M1 Max con macOS 27; la precisión sobre conjuntos de datos públicos está pendiente.
- Los límites de la Neural Engine varían entre chips; el comportamiento en otros modelos de Apple no está confirmado.
- No hay detección automática de idioma: es obligatorio indicar el idioma en el prompt.
- La salida puede diferir de la referencia fp32 de transformers en algunos clips, aunque en la mayoría coincide token a token.
- El encoder 2B requiere dividirse en seis partes; un único programa grande provoca caída silenciosa a CPU y pérdida de rendimiento.
- Riesgo de alucinación y errores de transcripción inherentes al modelo base, no evaluados en esta exportación.
- Licencia Apache-2.0, que permite uso comercial; el repositorio no está afiliado a Cohere.
- No se han publicado sesgos conocidos ni evaluaciones de robustez en la información disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ultragtx/cohere-transcribe-coreml-ane)
- [Código de exportación, mediciones y notas (GitHub)](https://github.com/ultragtx/cohere-transcribe-coreml-ane)
- [Cohere Transcribe 2 (modelo base)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
