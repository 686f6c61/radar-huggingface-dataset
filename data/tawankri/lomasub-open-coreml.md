# tawankri/lomasub-open-coreml

## Resumen

lomasub-open-coreml es una conversión no oficial a Core ML de lomasub/lomasub-open, un ajuste fino en tailandés del modelo de reconocimiento de voz Whisper-small de OpenAI. El modelo original lo desarrolla el usuario lomasub, mientras que esta conversión la firma tawankri. El objetivo es permitir la ejecución del modelo de transcripción de audio en tailandés sobre el ecosistema Apple, aprovechando el Neural Engine y la GPU de los chips M-series mediante el framework Core ML.

La arquitectura subyacente es la de Whisper-small: un transformer encoder-decoder con aproximadamente 244 millones de parámetros, diseñado para transcripción de audio en ventanas de hasta 30 segundos. Esta conversión mantiene los pesos del modelo original sin reentrenamiento, pero reorganiza el grafo computacional para Core ML: el encoder devuelve las claves y valores de atención cruzada de todas las capas del decoder (calculadas una vez por ventana), y el decoder se expone como un paso de un solo token con una caché de auto-atención fija de 448 posiciones.

El modelo es relevante para desarrolladores que necesiten transcripción de voz en tailandés en aplicaciones macOS o iOS con aceleración por hardware, sin depender de PyTorch ni de un servidor externo. Se ofrece en dos variantes (INT8 y FP16) con un rendimiento medido sobre FLEURS Thai que prácticamente iguala al modelo original en su framework nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small) |
| Parametros totales | no disponible (Whisper-small estándar: ~244 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio por ventana; decoder con caché de 448 posiciones |
| Tipos de cuantizacion | INT8 (linear symmetric, per output channel) y FP16 |
| Idiomas soportados | tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage) |
| Tamano de pesos | 168 MB (INT8) / 333 MB (FP16) |
| Libreria | coremltools 9.0, ML Program |
| Destino minimo | macOS 15 |
| Modelo base | lomasub/lomasub-open (fine-tune de openai/whisper-small) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint de Whisper-small ajustado en tailandés por lomasub. No hay reentrenamiento ni fine-tuning adicional: los pesos del modelo original se conservan sin cambios. La conversión, realizada con coremltools 9.0 en formato ML Program, reorganiza el grafo en dos partes. El encoder devuelve, además de sus activaciones, las claves y valores de atención cruzada de cada capa del decoder, calculadas una sola vez por cada ventana de 30 segundos. El decoder se implementa como un grafo de paso de un token con una caché de auto-atención fija de 448 posiciones que se pasa como entrada y salida.

La decodificación se realiza fuera de los grafos, replicando el comportamiento de `generate` de transformers: idioma tailandés, tarea transcribe, búsqueda greedy, máximo de 440 tokens nuevos y los tokens de supresión del checkpoint. Se añaden dos mecanismos: parada cuando un n-grama se repite durante 24 o más tokens, y supresión de tokens de byte que inicien caracteres Han, kana o hangul para forzar salida exclusivamente en tailandés. El front-end log-mel (80 bins, filtros Whisper) también queda fuera de los grafos. La cuantización INT8 se aplica con `linear_symmetric` por canal de salida y solo se conserva si su CER no empeora más de 0,3 respecto a FP16.

## Capacidades

- Transcripción de voz en tailandés con salida de texto.
- Procesamiento de audio en ventanas de hasta 30 segundos.
- Decodificación greedy sin marcas de tiempo.
- Ejecución acelerada en Neural Engine, GPU y CPU de Apple Silicon.
- Dos variantes de precisión (INT8 y FP16) con huella de memoria reducida.
- Normalización de texto tailandés mediante el normalizador VISAI (port a Swift) para el cálculo de CER.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en tailandés en aplicaciones macOS: el modelo procesa ventanas de 30 segundos con el encoder a 169 ms en Neural Engine, lo que permite transcripción casi en tiempo real en local.
- Subtitulado de contenido audiovisual en tailandés: integrado en un pipeline de postproducción, transcribe pistas de audio y genera subtítulos sin enviar datos a la nube.
- Dictado por voz en aplicaciones iOS/macOS: la variante INT8 (168 MB, 355 MB de pico en Neural Engine) cabe en dispositivos con memoria limitada y ofrece latencia baja.
- Análisis de llamadas de atención al cliente en tailandés: procesamiento por lotes de grabaciones con el modelo FP16 en GPU para extraer transcripciones y alimentar sistemas de análisis.
- Accesibilidad: conversión de voz a texto para usuarios con discapacidad auditiva en entornos de habla tailandesa, ejecutándose completamente en el dispositivo.
- Investigación en ASR de bajo recurso: base para experimentos con el modelo Whisper-small en tailandés sobre hardware Apple, con CER de referencia medido en FLEURS.

## Benchmarks y rendimiento

Resultados sobre 100 clips del split de test de FLEURS Thai (google/fleurs th_th), medidos como character error rate (CER) tras el normalizador VISAI. "Original" se refiere al modelo en PyTorch/NeMo sobre CPU Linux, con los mismos clips y scorer.

| Variante | Unidad de computo | CER original | CER Core ML | Encoder ms p50 | Memoria pico MB |
|---|---|---|---|---|---|
| w8 (INT8) | Neural Engine | 8,07 | 8,11 | 168,81 | 355 |
| w8 (INT8) | GPU | 8,07 | 8,09 | 561,96 | 290 |
| w8 (INT8) | CPU | 8,07 | 8,04 | 340,94 | 87 |
| fp16 | Neural Engine | 8,07 | 8,13 | 169,96 | 117 |
| fp16 | GPU | 8,07 | 8,07 | 305,97 | 185 |
| fp16 | CPU | 8,07 | 8,14 | 341,66 | 81 |

Unidad de computo recomendada: `.cpuAndNeuralEngine`. La primera carga del modelo INT8 tarda 36 s; con caché, 0,15 s.

## Requisitos de hardware

- Ejecución exclusiva sobre el ecosistema Apple con Core ML (macOS 15 o superior; iOS/iPadOS con soporte de ML Program).
- Memoria pico: 355 MB (INT8 en Neural Engine), 290 MB (INT8 en GPU), 87 MB (INT8 en CPU); 117 MB (FP16 en Neural Engine), 185 MB (FP16 en GPU), 81 MB (FP16 en CPU).
- Probado en un Apple M1 con 8 GB de RAM; cabe en cualquier Mac con Apple Silicon.
- No requiere GPU dedicada ni CUDA; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es Core ML.
- Despliegue mediante Core ML directamente o a través de frameworks Apple (Core ML API, Create ML, integración en apps Swift).
- Latencia del encoder: 169 ms por ventana de 30 s en Neural Engine con ambas variantes; 341 ms en CPU.
- No se dispone de datos de throughput del decoder ni de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| lomasub-open-coreml | ~244 M (Whisper-small) | 30 s por ventana | tailandés | Apache 2.0 | Core ML | Hugging Face |
| openai/whisper-small | ~244 M | 30 s por ventana | multilingüe (99 idiomas) | MIT | PyTorch, safetensors | Hugging Face, OpenAI |
| lomasub/lomasub-open | ~244 M | 30 s por ventana | tailandés | Apache 2.0 | PyTorch | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 30 s por ventana | multilingüe | MIT | PyTorch, safetensors | Hugging Face, OpenAI |

Frente a whisper-small original, esta conversión sacrifica el soporte multilingüe (solo tailandés) y la portabilidad a otros frameworks a cambio de aceleración nativa en Apple Silicon y una huella de memoria muy reducida. Frente a lomasub-open, ofrece el mismo rendimiento en CER (8,04–8,14 frente a 8,07) pero en formato Core ML. Frente a whisper-large-v3, es mucho más pequeño y rápido, aunque con menor precisión potencial en tailandés (no se dispone de CER comparable en la información proporcionada).

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por los autores del modelo original.
- Solo transcribe tailandés; el decoder suprime explícitamente tokens de byte de caracteres Han, kana y hangul.
- Sin marcas de tiempo en la salida y decodificación greedy únicamente.
- Ventanas de audio limitadas a 30 segundos; audios más largos requieren segmentación externa.
- Riesgo de alucinación inherente a Whisper, especialmente en audio con ruido o silencios.
- Sesgos del dataset de entrenamiento original (FLEURS y datos de lomasub) no documentados en esta conversión.
- Dependencia de macOS 15 o superior y del ecosistema Apple; no ejecutable en Linux ni Windows.
- El normalizador VISAI usado para el CER es un port a Swift; diferencias de normalización pueden afectar a la evaluación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper es MIT de OpenAI; conviene revisar ambas licencias en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tawankri/lomasub-open-coreml
- Modelo base: https://huggingface.co/lomasub/lomasub-open
- Whisper-small original: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
