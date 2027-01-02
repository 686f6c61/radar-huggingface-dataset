# Suarify/kuih-tts-yiklung-cantonese-1mb-v0.2

## Resumen

kuih-tts-yiklung-cantonese-1mb-v0.2 es un modelo de síntesis de voz (text-to-speech) en cantonés desarrollado por Suarify, distribuido como un único fichero ONNX de 985 KB que se ejecuta íntegramente en CPU. Convierte texto en caracteres chinos (tradicionales o simplificados) en audio mono a 24 kHz con una voz masculina concreta, la voz Yiklung. Es relevante porque demuestra que es viable empaquetar un TTS utilizable en menos de 1 MB mediante cuantización agresiva (8 bits en la parte de audio y mayoritariamente 4 bits en la de texto), descomprimiendo los pesos al cargar el fichero.

El modelo pertenece a la familia Kuih TTS y está especializado exclusivamente en cantonés (código de idioma `yue`). La arquitectura completa no está detallada en la model card: se describe como una parte de sonido (0,57 M de pesos) y una parte de texto (0,52 M de pesos) destiladas a partir de modelos mayores de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; dos componentes (sonido y texto) empaquetados en ONNX, sin más especificación del autor |
| Parametros totales | Aproximadamente 1,09 M (0,57 M en la parte de sonido + 0,52 M en la parte de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits en la parte de sonido y mayoritariamente 4 bits en la parte de texto; se descomprimen al cargar el fichero |
| Idiomas soportados | Cantonés (`yue`) únicamente |
| Licencia | CC-BY-4.0 (código de ejecución Apache-2.0) |
| Formato de pesos | ONNX (fichero único de 985 KB) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna más allá de la división entre parte de sonido y parte de texto. La parte de sonido (0,57 M de pesos) partió del modelo Yiklun 1 MB y se adaptó a esta voz con unas 600 líneas leídas por el modelo de 9 MB de la misma familia. La parte de texto (0,52 M de pesos) aprendió el timing, el tono (pitch) y las características del modelo de 9 MB a partir de 6.000 líneas. Los pesos se empaquetan a 8 bits (sonido) y mayoritariamente 4 bits (texto), y se descomprimen una sola vez en el momento de cargar el fichero.

La entrada es `input_ids` (int64, forma [1,T]) con los identificadores del vocabulario Kokoro v1.1 generados por el frontend incluido, junto con tres parámetros de control en float32: `speed` (1 normal, >1 más rápido), `pitch` (semitonos arriba o abajo, por defecto 0) y `range` (movimiento tonal: 1 normal, 0,5 más plano, 1,5 más vivo). El audio de profesor procede de OmniVoice (`k2-fsa/OmniVoice`), el texto de entrenamiento del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0), y se emplean ToJyutping para el jyutping y OpenCC para la conversión de escritura. La comprobación de calidad se realizó con SenseVoiceSmall (FunAudioLLM).

## Capacidades

- Síntesis de voz en cantonés a partir de texto en caracteres chinos, tanto tradicionales como simplificados.
- Voz masculina concreta (Yiklung), con control de velocidad, tono (en semitonos) y rango tonal.
- Salida de audio mono a 24 kHz.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Control de parámetros de prosodia a través de las entradas `speed`, `pitch` y `range`.
- No soporta tool calling, agentes ni razonamiento multietapa: es un modelo exclusivamente TTS.
- No dispone de capacidades de visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Aplicaciones de accesibilidad en cantonés: leer en voz alta notificaciones, mensajes o contenido de pantalla para usuarios que hablan cantonés, aprovechando que el modelo cabe en menos de 1 MB y funciona en CPU sin GPU.
- Asistentes de voz locales en dispositivos con recursos muy limitados: el fichero ONNX de 985 KB puede integrarse en sistemas embebidos o navegadores, donde un TTS de decenas de megas sería inviable.
- Generación de avisos y anuncios en comercios o transporte de zonas de habla cantonesa: frases cortas predefinidas convertidas a audio en tiempo de ejecución con control de velocidad y tono.
- Prototipado rápido de interfaces conversacionales en cantonés: la instalación con `onnxruntime`, `soundfile`, `opencc-python-reimplemented` y `ToJyutping` permite tener audio en pocos minutos.
- Do-blaje de contenido educativo o de divulgación en cantonés: con un throughput de 29x tiempo real en un único hilo de CPU (Ryzen 7 7730U), se pueden procesar guiones largos por lotes sin infraestructura especializada.
- Integración en pipelines de pruebas de software con voz: generar locuciones de prueba en cantonés de forma determinista y ligera en entornos de CI sin GPU.
- Aplicaciones de aprendizaje de idiomas: el control de `speed` permite ralentizar o acelerar la locución para prácticas de comprensión auditiva.

## Benchmarks y rendimiento

La model card publica métricas de calidad y velocidad evaluadas por máquina (no por escucha humana). Las cifras de "1 MB Fast 0.2" y "1 MB v0.2" corresponden al mismo conjunto de pesos; la comprobación de inteligibilidad se ejecutó sobre la variante Fast.

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,53 | 1,52 | 1,66 |
| Parecido de voz con el modelo de 9 MB (1 = idéntico) | 0,95 | 0,95 | 1 |
| Lineas inteligibles segun SenseVoice (error de caracteres <= 35%) | 108 de 125 | no ejecutado | 104 de 125 |
| Error medio de caracteres en esas lineas | 16% | no ejecutado | 19% |
| Velocidad con 1 hilo de CPU (Ryzen 7 7730U) | 67x tiempo real | 29x | 20x |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB |

La evaluación se realizó sobre 125 líneas en cantonés no usadas en el entrenamiento. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; el modelo no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, aunque no es necesario; el fichero ocupa 985 KB y la carga en memoria es mínima.
- Opciones de despliegue: ONNX Runtime (Python), con dependencias `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`. No se mencionan soportes de llama.cpp, vLLM, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: 29x tiempo real en un único hilo de CPU (Ryzen 7 7730U) para este fichero estándar; la variante Fast 0.2 alcanza 67x tiempo real con el mismo hardware. La velocidad en navegador no está medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tamano | Rendimiento |
|---|---|---|---|---|---|---|
| kuih-tts-yiklung-cantonese-1mb-v0.2 (este) | ~1,09 M | No disponible | Cantonés | CC-BY-4.0 | 985 KB | UTMOS 1,52; 29x tiempo real en 1 hilo CPU |
| kuih-tts-yiklung-cantonese-1mb-fast-0.2 | ~1,09 M (mismos pesos) | No disponible | Cantonés | CC-BY-4.0 | 992 KB | UTMOS 1,53; 67x tiempo real en 1 hilo CPU |
| kuih-tts-yiklung-cantonese-9mb-v0.1 | No disponible | No disponible | Cantonés | No disponible | 9,3 MB | UTMOS 1,66; 20x tiempo real en 1 hilo CPU |
| kuih-tts-yiklun-rojak-1mb-v0.2 | ~1,09 M (modelo origen de la parte de sonido) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a la familia Kuih TTS, dado que no se han proporcionado datos de modelos TTS comparables de otros autores.

## Limitaciones y advertencias

- Solo habla cantonés; no puede sintetizar otros idiomas ni mezclar idiomas.
- Las frases cortas y las palabras poco frecuentes pueden salir poco claras.
- Las métricas publicadas provienen de evaluación automática (UTMOS y SenseVoice), no de pruebas de escucha humana.
- El UTMOS es bajo incluso para el modelo de 9 MB de la misma voz, lo que indica una naturalidad limitada respecto a otros TTS.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o ininteligible en textos ambiguos, sin que el modelo lo detecte ni lo indique.
- Los datos de parecido de voz e inteligibilidad corresponden a 125 líneas de prueba; no hay garantía de generalización fuera de ese dominio.
- La licencia CC-BY-4.0 exige mantener la atribución al usar o compartir el modelo; el código de ejecución es Apache-2.0. No hay restricción explícita de uso comercial más allá de la atribución.
- No se ofrece garantía de ningún tipo; el modelo y sus salidas se proporcionan tal cual (AS IS).
- La velocidad en navegador y la longitud máxima de entrada no están documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-v0.2
- Variante Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.2
- Modelo de 9 MB de la misma voz: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1
- Modelo origen de la parte de sonido (Yiklun 1 MB): https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2
- Repositorio de código: https://github.com/suarify/kuih-tts
- Corpus de entrenamiento: https://huggingface.co/leeduckgo/cantonese-life-scenarios-corpus
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-v0.2/resolve/main/samples/01.wav (y sucesivas hasta 10.wav)
