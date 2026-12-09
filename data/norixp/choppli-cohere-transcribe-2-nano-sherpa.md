# Norixp/choppli-cohere-transcribe-2-nano-sherpa

## Resumen

Cohere Transcribe 2.0 Nano (sherpa-onnx, int4) es un paquete en formato sherpa-onnx del modelo de reconocimiento automático de voz `CohereLabs/cohere-transcribe-2.0-nano` de Cohere Labs. El modelo original tiene 450 millones de parámetros, licencia Apache 2.0 y soporte para 14 idiomas. Este repositorio, publicado por el usuario Norixp, no modifica los pesos: solo reempaqueta la exportación ONNX cuantizada a int4 para que funcione en ONNX Runtime 1.28.2, la versión que incluyen sherpa-onnx 1.13.x y 2.0.x.

El problema que resuelve es concreto: la exportación original en formato sherpa provocaba un SIGSEGV al crear la sesión del decodificador en ONNX Runtime 1.28.2, reproducido en macOS arm64 y Android arm64. La causa era que los subgrafos `If` (prefill/step) del decodificador referenciaban inicializadores `MatMulNBits` (int4) del grafo padre. La corrección copia esos inicializadores en cada rama del `If`, sin alterar ningún valor de tensor, solo la disposición del grafo.

Es relevante para desarrolladores que despliegan ASR en dispositivos con runtimes que incluyen ORT 1.28.2 (por ejemplo, aplicaciones Android o macOS con sherpa-onnx 2.0.x) y que necesitan una alternativa ligera a Whisper con soporte multilingüe y cuantización int4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de transcripción de voz; exportación ONNX con encoder y decoder) |
| Parametros totales | 450M (modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio limitado a ~35 s por llamada) |
| Tipos de cuantizacion | int4 (MatMulNBits) en el decoder; encoder en el paquete de 358 MB |
| Idiomas soportados | 14 idiomas (vocabulario de 16384 entradas); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx + encoder.onnx.data, decoder.onnx + decoder.onnx.data, tokens.txt) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de que es un modelo de transcripción de voz de 450M parámetros. La exportación a ONNX separa el modelo en dos componentes: un encoder que recibe mel-espectrogramas de forma `[1, 128, T]` y produce `cross_k`/`cross_v` (358 MB), y un decoder con interfaz sherpa en int4 (297 MB, con `decoder.onnx.data` de 297 MB tras la corrección, frente a los 99 MB originales). El vocabulario tiene 16384 entradas para 14 idiomas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica de este repositorio es exclusivamente de empaquetado: la duplicación de inicializadores int4 en las ramas del subgrafo `If` del decodificador para evitar el fallo de ORT 1.28.2, a costa de triplicar el tamaño del fichero de datos del decoder.

## Capacidades

- Transcripción de voz a texto en 14 idiomas, con el idioma especificado de forma obligatoria (sin autodetección a través de la interfaz sherpa).
- Modo de transcripción limpia (`use_itn=true`) o verbatim (`use_itn=false`).
- Procesamiento de audio de hasta ~35 s por llamada; para audio más largo es necesario segmentar con VAD.
- Ejecución en CPU con hilos configurables (`num_threads`), validada en Android arm64 y macOS arm64.
- Sin marcas de tiempo por palabra a través de la interfaz sherpa.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Casos de uso

- Transcripción de reuniones en dispositivos móviles: con VAD para segmentar en fragmentos de ≤20 s, el modelo procesa audio largo en Android con un RTF de 0.108 y CER del 14,9 % en una reunión real de 4 minutos en japonés, comparable a Whisper large-v3-turbo (15,4 %).
- Subtitulado y actas automáticas en aplicaciones de escritorio macOS: el paquete carga en sherpa-onnx 2.0.3 sobre ONNX Runtime 1.28.2, evitando el SIGSEGV de la exportación original.
- Procesamiento por lotes de audio de larga duración: el modelo mantiene RTF 0.137 y pico de PSS de 1,65 GB en un audio de 61 minutos, sin pérdida ni duplicación en los límites de segmento, lo que lo hace apto para pipelines de transcripción masiva en servidores modestos.
- Aplicaciones de notas de voz offline: al ejecutarse en CPU con 4 hilos y un paquete de ~655 MB, puede integrarse en apps móviles sin conexión.
- Transcripción multilingüe en atención al cliente: con 14 idiomas y 16384 entradas de vocabulario, permite transcribir conversaciones en distintos idiomas especificando el idioma por llamada.
- Integración en herramientas de accesibilidad: transcripción en tiempo real de audio corto con latencia baja (RTF ~0,1 en Pixel 6) para subtítulos en vivo.

## Benchmarks y rendimiento

| Prueba | Métrica | Cohere Transcribe 2.0 Nano (int4, sherpa) | Whisper large-v3-turbo |
|---|---|---|---|
| Reunión real en japonés (4 min, Pixel 6, 4 hilos, VAD ≤20 s) | RTF | 0.108 | no disponible |
| Reunión real en japonés (4 min, Pixel 6, 4 hilos, VAD ≤20 s) | CER | 14,9 % | 15,4 % |
| Audio de 61 min (Pixel 6, 4 hilos) | RTF | 0.137 | no disponible |
| Audio de 61 min (Pixel 6, 4 hilos) | Pico de PSS | 1,65 GB | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER en LibriSpeech, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño total del paquete: ~655 MB (encoder 358 MB, decoder 297 MB, tokens 203 KB).
- Inferencia en CPU: validada en Pixel 6 (Android arm64) con 4 hilos y RTF 0.108–0.137.
- VRAM estimada: no aplica para despliegue en CPU; no se dispone de datos de inferencia en GPU.
- GPU recomendadas: no disponible.
- Cabe en cualquier dispositivo con ~2 GB de memoria libre (pico de PSS medido de 1,65 GB en audio de 61 min).
- Opciones de despliegue: sherpa-onnx 2.0.3 (o 1.13.x) con ONNX Runtime 1.28.2; también carga en ORT 1.29, aunque en ese caso el paquete original sin la corrección también funciona.
- Latencia y throughput: RTF 0.108 en audio de 4 min y RTF 0.137 en audio de 61 min, ambos en Pixel 6 con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (este repo) | 450M | ~35 s por llamada | 14 | Apache 2.0 | ONNX int4 (sherpa) |
| Whisper large-v3-turbo | no disponible | no disponible | no disponible | no disponible | no disponible |
| Exportación original sherpa-onnx (Sporer) | 450M | ~35 s por llamada | 14 | Apache 2.0 | ONNX int4 (sherpa) |

La comparación con Whisper large-v3-turbo solo está respaldada por el CER del 15,4 % citado en la model card para la misma reunión en japonés; no se dispone de parámetros, contexto ni licencia de ese modelo en la información proporcionada. No se dispone de otras alternativas comparables documentadas.

## Limitaciones y advertencias

- El audio se limita a ~35 s por llamada; sin segmentación previa con VAD el modelo pierde contenido.
- El idioma es obligatorio: no hay autodetección a través de la interfaz sherpa.
- No se proporcionan marcas de tiempo por palabra.
- El decoder ocupa 297 MB en lugar de 99 MB por la duplicación de inicializadores int4 en las ramas del `If`; es un coste de espacio asumido para compatibilidad con ORT 1.28.2.
- La corrección solo cambia la disposición del grafo; no se han modificado los pesos, pero el reempaquetado no está afiliado ni respaldado por Cohere.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; deben conservarse `NOTICE.md` y `LICENSE`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Norixp/choppli-cohere-transcribe-2-nano-sherpa
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Exportación sherpa original de Sporer: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4
- Exportación ONNX de melser: https://huggingface.co/melser/cohere-transcribe-2.0-nano-onnx
- Exportación ONNX de whisperian: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
