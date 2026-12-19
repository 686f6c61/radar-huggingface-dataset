# Pentode/cohere-transcribe-2.0-coreml

## Resumen

Pentode/cohere-transcribe-2.0-coreml es una conversión no oficial a Core ML de los modelos de reconocimiento automático del habla Cohere Transcribe 2 (2B parámetros) y Cohere Transcribe 2 Nano (456M parámetros) de Cohere Labs. El objetivo es ejecutar transcripción de voz completamente en dispositivo en iPhone, iPad y Mac con Apple Silicon, aprovechando el Neural Engine y sin depender de servicios en la nube. El repositorio incluye siete variantes compiladas (`.mlmodelc`) con distintos niveles de precisión (fp32, fp16 y pesos fp16 almacenados en 8 bits) y se usa a través del paquete Swift TranscribeKit.

La relevancia práctica está en el rendimiento: la variante `nano-8bit` (473 MB) alcanza 200 veces tiempo real en un Mac con M5 Pro y unas 70 veces tiempo real en un iPhone 16 Pro Max, con una tasa de error de palabra (WER) de 3,70 % sobre 1.817 enunciados, prácticamente idéntica a la del modelo original en PyTorch. Soporta 14 idiomas (árabe, chino, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español y vietnamita), transcripción literal o limpia y detección opcional de idioma.

Al tratarse de una conversión comunitaria, no está respaldada por Cohere ni por Cohere Labs, y la licencia Apache 2.0 se hereda del modelo base. Requiere iOS 18 o superior y macOS 15 o superior sobre Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automático del habla (encoder-decoder transformer) convertido a Core ML; no se detalla la arquitectura interna en la información disponible |
| Parametros totales | 2B (variante 2b) y 456M (variante nano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Float32, float16 y pesos float16 almacenados en 8 bits (`-8bit`) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`) con tokenizer y fichero de configuración; tamaño del repo 20,1 GB |

## Arquitectura y entrenamiento

La ficha describe una conversión de pesos sin reentrenamiento: los pesos son los de Cohere Transcribe 2 y Cohere Transcribe 2 Nano, convertidos a Core ML en distintas precisiones. Cada carpeta del repositorio es una variante que corresponde a un modelo fuente y una precisión: `-fp32`, `-fp16` o `-8bit` (este último es el build float16 con los pesos almacenados en 8 bits, la mitad de tamaño; `2b-8bit-ne` es el build de 8 bits del modelo de 2B optimizado para el Neural Engine).

El paquete Swift TranscribeKit reproduce el front-end de audio original, el prompt y la decodificación greedy del modelo de referencia. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en los modelos originales. La innovación destacable de esta conversión es la ejecución íntegra en el Neural Engine de Apple, con un modo de bajo consumo de memoria (0,07 GB en `nano-8bit` cuando todo se ejecuta en el Neural Engine) y decodificación en lotes de 16 fragmentos a partir de la versión 0.3 de TranscribeKit.

## Capacidades

- Transcripción de voz a texto en 14 idiomas, con transcripción literal (verbatim) o limpia.
- Detección automática de idioma opcional.
- Ejecución completamente en dispositivo (on-device) en iPhone, iPad y Mac con Apple Silicon, sin llamadas a red.
- Aceleración por Neural Engine y GPU en Core ML, con selección de unidades de cómputo por variante.
- Procesamiento por lotes: una llamada puede decodificar 16 fragmentos simultáneamente.
- Integración nativa en Swift mediante TranscribeKit, con verificación SHA-256 de cada fichero descargado.
- No se mencionan capacidades de tool calling, agentes, visión ni audio generativo; el modelo es exclusivamente de reconocimiento del habla.

## Casos de uso

- Transcripción de reuniones y notas de voz en el propio dispositivo: la variante `nano-8bit` (473 MB) permite transcribir grabaciones largas en un iPhone 16 Pro Max a unas 70 veces tiempo real, sin enviar audio a servidores externos, lo que simplifica el cumplimiento de privacidad.
- Subtitulado y accesibilidad en apps iOS y macOS: con 14 idiomas y detección automática de idioma, la app puede generar subtítulos en tiempo casi real para contenido en vídeo o audio en directo.
- Dictado por voz en aplicaciones de productividad: el modo de bajo consumo de memoria (0,07 GB en `nano-8bit` con todo en el Neural Engine) permite integrar el dictado en apps con presupuesto de memoria ajustado.
- Procesamiento por lotes de archivos de audio en Mac: la decodificación en lotes de 16 fragmentos alcanza 469 veces tiempo real en `nano-8bit` sobre un M5 Pro, adecuada para transcribir archivos de entrevistas o podcasts de forma masiva.
- Transcripción con máxima fidelidad al modelo original: la variante `nano-fp32` o `2b-fp32` reproduce la salida del modelo de referencia y se usaría en pipelines de evaluación o en casos donde la exactitud de tokens sea crítica.
- Integración en apps de atención al cliente o call centers en dispositivo: la variante `2b-8bit-ne` (2,18 GB) ofrece la mejor precisión para teléfonos con 8 GB de memoria, a 27 veces tiempo real, lo que permite transcribir llamadas sin salir del dispositivo.
- Pipelines de investigación en macOS: el paquete permite comparar variantes y precisiones con el modelo PyTorch de referencia, útil para validar conversiones y medir WER en conjuntos propios.

## Benchmarks y rendimiento

| Variante | Modelo fuente | Tamano | WER (1.817 enunciados) | Velocidad M5 Pro | Velocidad iPhone 16 Pro Max | Memoria pico |
|---|---|---|---|---|---|---|
| `nano-8bit` | cohere-transcribe-2.0-nano | 473 MB | 3,70 % | 200x tiempo real (llamada por archivo); 469x en lote de 16 | 70x tiempo real (0.2.0, Neural Engine) | 0,4 GB (0,07 GB modo bajo consumo) |
| `nano-fp16` | cohere-transcribe-2.0-nano | 896 MB | 3,72 % | No medido en 0.2.0; 108-115x en 0.1.0 | 41x tiempo real (0.1.0) | 0,3-0,4 GB (1,2 GB en iPhone) |
| `nano-fp32` | cohere-transcribe-2.0-nano | 1,77 GB | No disponible | 44-54x tiempo real | No disponible | No disponible |
| `2b-8bit-ne` | cohere-transcribe-2.0 | 2,18 GB | No disponible | 91-95x tiempo real; 120-140x en lote | 27x tiempo real (0.1.0) | No disponible |
| `2b-fp32` | cohere-transcribe-2.0 | 8,51 GB | No disponible | 22-23x tiempo real | No disponible | No disponible |

Además, la ficha indica que `nano-8bit` produce los mismos tokens que la referencia PyTorch en 55 de 57 casos (las diferencias están en empates cercanos) y `nano-fp16` en 56 de 57 casos, con una diferencia de logits de 0,00059 en el caso restante. El WER se mantiene dentro de 0,05 puntos respecto al modelo original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: desde 0,07 GB (modo bajo consumo de `nano-8bit` en Neural Engine) hasta 8,51 GB para `2b-fp32`.
- Hardware objetivo: iPhone, iPad y Mac con Apple Silicon; requisitos de sistema iOS 18 o superior y macOS 15 o superior.
- Aceleración: Neural Engine y GPU mediante Core ML; en Mac se recomienda encoder en GPU y CrossKV y decoder en Neural Engine para `nano-fp16`.
- Cabe en iPhone 16 Pro Max con `nano-8bit` (0,8 GB medidos en 0.1.0) y con `2b-8bit-ne` en teléfonos con 8 GB de memoria.
- Opciones de despliegue: paquete Swift TranscribeKit (https://github.com/zlichtman/TranscribeKit) sobre Core ML; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a Core ML.
- Latencia y throughput: 200x tiempo real en M5 Pro con `nano-8bit` (llamada por archivo) y 469x en lote de 16; 70x tiempo real en iPhone 16 Pro Max con `nano-8bit` y 27x con `2b-8bit-ne`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pentode/cohere-transcribe-2.0-coreml (`nano-8bit`) | 456M | No disponible | WER 3,70 %; 200x tiempo real en M5 Pro | Apache 2.0 | Hugging Face, conversión no oficial |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 456M | No disponible | Referencia PyTorch; WER de referencia | Apache 2.0 | Hugging Face, oficial |
| CohereLabs/cohere-transcribe-2.0 (original) | 2B | No disponible | No disponible en la información | Apache 2.0 | Hugging Face, oficial |

No se dispone en la información proporcionada de datos de benchmarks de otros modelos comparables (por ejemplo, Whisper) para incluir en la comparativa.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, revisada ni respaldada por Cohere o Cohere Labs; "Cohere" es marca registrada de Cohere Inc. y se usa solo para identificar los modelos originales.
- Restricción de plataforma: requiere iOS 18 o superior y macOS 15 o superior sobre Apple Silicon; no funciona en Windows, Linux ni Android.
- Riesgo de alucinación y errores de transcripción: aunque el WER es bajo (3,70 % en la variante `nano-8bit`), existen diferencias de tokens frente a la referencia en empates cercanos, y no se han publicado métricas por idioma.
- Limitaciones de idioma: solo 14 idiomas; no se especifica cobertura de acentos, dialectos ni audio con ruido.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión comunitaria conviene revisar los términos del modelo base y de TranscribeKit antes de producción.
- Tamaño del repositorio: 20,1 GB, aunque cada variante descargada es mucho menor (473 MB a 8,51 GB).
- Sin datos publicados sobre sesgos, contexto máximo, composición del entrenamiento ni latencias en dispositivos distintos de los medidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentode/cohere-transcribe-2.0-coreml
- Paquete Swift TranscribeKit: https://github.com/zlichtman/TranscribeKit
- Modelo base Cohere Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Cohere Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
