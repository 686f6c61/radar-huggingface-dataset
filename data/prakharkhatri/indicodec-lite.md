# prakharkhatri/IndiCodec-Lite

## Resumen

IndiCodec-Lite es un códec de voz neuronal (speech codec) desarrollado por prakharkhatri como versión destilada y ligera de su modelo predecesor IndiCodec. Convierte audio de voz en dos flujos de tokens discretos (uno de contenido a 25 Hz y otro acústico a 50 Hz) y los reconstruye a audio, manteniendo exactamente los mismos tokens que IndiCodec pero con una reducción de tamaño de 11x: 58 millones de parámetros frente a los 624 millones del original. Está pensado para alimentar modelos de lenguaje de voz y sistemas TTS que operan sobre el vocabulario de tokens de IndiCodec.

La relevancia del modelo está en su eficiencia: con 57,8 millones de parámetros ocupa 75 MB en INT8 y 232 MB en fp32, lo que permite ejecutarlo en CPU, en teléfonos ARM y en Apple Silicon sin GPU. Funciona a 1,09 kbps y cubre inglés y diez lenguas indias (hindi, bengalí, gujarati, canarés, malabar, maratí, odia, panyabí, tamil y telugu). La compatibilidad de tokens con IndiCodec significa que cualquier LM de voz o TTS entrenado sobre los tokens del modelo grande puede decodificar con la versión Lite y viceversa.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors (PyTorch) y en ONNX (INT8 y fp32), e incluye una implementación en ONNX Runtime que no requiere PyTorch. Es una pieza de infraestructura para pipelines de voz multilingües con restricciones de cómputo y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal con dos flujos: encoder de contenido Conformer 6 x 384 (inicializado desde w2v-BERT 2.0), encoder acústico CNN y decoder transformer 8 x 384 con cabeza ISTFT; cuantización FSQ |
| Parametros totales | 57.830.774 (encoder de contenido 21,8 M; encoder acústico 14,8 M; decoder 21,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa audio por tramas) |
| Tipos de cuantizacion | fp32 (PyTorch y ONNX), INT8 (ONNX), fp16 (componente acústico ONNX) |
| Idiomas soportados | inglés, hindi, bengalí, gujarati, canarés, malabar, maratí, odia, panyabí, tamil y telugu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, PyTorch) y ONNX (INT8 y fp32) |

## Arquitectura y entrenamiento

IndiCodec-Lite es un códec de voz con dos flujos de tokens cuantizados mediante FSQ (finite scalar quantization): un flujo de contenido a 25 Hz con rejilla de 8 x 3 niveles (6.561 identificadores, 317 bps) y un flujo acústico a 50 Hz con rejilla de 6 x 6 niveles (46.656 identificadores, 775 bps), para un total de 1,09 kbps. La arquitectura consta de tres redes: un encoder de contenido Conformer de 6 capas y dimensión 384 inicializado desde w2v-BERT 2.0, un encoder acústico basado en CNN y un decoder transformer de 8 capas y dimensión 384 con cabeza ISTFT que reconstruye audio a 24 kHz.

El entrenamiento es de destilación desde IndiCodec con sus cuantizadores congelados: el encoder de contenido se entrena para reproducir los identificadores de contenido del modelo original añadiendo ruido a la entrada; el encoder acústico para reproducir sus características acústicas; y el decoder para regenerar el audio a partir de los mismos identificadores. Los datos de entrenamiento provienen de Emilia-Dataset, LibriTTS, LibriTTS-R, VCTK, Rasa, IndicVoices-R e IndicVoices, cubriendo inglés y diez lenguas indias. La entrada es a 16 kHz y cualquier frecuencia de muestreo se remuestrea; la salida es a 24 kHz.

## Capacidades

- Codificación y decodificación de voz extremo a extremo a 1,09 kbps con dos flujos de tokens discretos (contenido a 25 Hz y acústico a 50 Hz).
- Compatibilidad de tokens con IndiCodec: los tokens son intercambiables entre ambos modelos, lo que permite entrenar un LM de voz o TTS con uno y decodificar con el otro.
- Funcionamiento sin GPU mediante ONNX Runtime (numpy + onnxruntime, sin PyTorch), con ejecución en CPU x86 y ARM.
- Ejecución en ARM (teléfonos, Apple Silicon) con los ficheros INT8 a 0,064x tiempo real sobre 4 hilos de CPU.
- Multilingüe: inglés y diez lenguas indias, con mejor retención de palabras que Mimi, SNAC y NeuCodec en las diez lenguas evaluadas.
- Remuestreo automático de cualquier frecuencia de entrada a 16 kHz y salida a 24 kHz.
- No incluye tool calling, capacidades de agente, visión ni audio-texto; es un componente de tokenización y reconstrucción de audio.

## Casos de uso

- Tokenización para modelos de lenguaje de voz: el códec convierte audio en secuencias de tokens discretos que un LM puede modelar; su compatibilidad con IndiCodec permite reutilizar vocabularios y modelos ya entrenados sin reentrenar el tokenizador.
- TTS de baja latencia en producción: un sistema TTS que genere tokens de IndiCodec puede decodificar con IndiCodec-Lite en CPU, reduciendo el coste de infraestructura frente al modelo de 624 M.
- Procesamiento de voz en dispositivos móviles: los ficheros INT8 de 75 MB caben en un teléfono y se ejecutan en ARM a 0,064x tiempo real sobre 4 hilos, habilitando aplicaciones offline de codificación y reproducción de voz.
- Compresión de archivos de voz: a 1,09 kbps, una hora de audio ocupa aproximadamente 0,49 MB, útil para archivos de llamadas, notas de voz o transmisión con ancho de banda muy limitado.
- Pipelines multilingües para el mercado indio: cubre diez lenguas indias con CER de 6,7 % en FLEURS (frente a 14,3 % de Mimi y 13,3 % de SNAC), adecuado para asistentes de voz y transcripción en esos idiomas.
- Investigación en modelos de voz: al ser un códec ligero y de licencia permisiva, sirve como base para experimentos de representación discreta de voz, evaluación de tokenizadores y ablaciones de arquitectura sin requerir GPU.
- Integración en sistemas de comunicación de bajo consumo: el bitrate de 1,09 kbps y la ejecución en CPU lo hacen apto para transmisión de voz en redes de bajo ancho de banda o entornos embebidos.

## Benchmarks y rendimiento

PESQ-WB (mayor es mejor):

| Conjunto de prueba | IndiCodec-Lite 1,09 kbps | IndiCodec 1,09 kbps | Mimi, 8 codebooks 1,10 kbps | SNAC 24 kHz 0,98 kbps | NeuCodec 0,80 kbps |
|---|---|---|---|---|---|
| LibriTTS-R test (inglés) | 2,35 | 2,41 | 2,32 | 2,29 | 2,19 |
| CMU-Arctic (inglés) | 2,28 | 2,30 | 2,28 | 2,17 | 2,06 |
| Seed-TTS eval (inglés) | 1,97 | 1,99 | 2,07 | 1,82 | 1,81 |
| FLEURS, 10 lenguas indias | 1,87 | 1,90 | 1,84 | 1,69 | 1,69 |

Inteligibilidad y voz (mayor es mejor):

| Métrica | IndiCodec-Lite | IndiCodec | Mimi | SNAC | NeuCodec |
|---|---|---|---|---|---|
| ESTOI, CMU-Arctic (inglés) | 0,850 | 0,855 | 0,848 | 0,835 | 0,824 |
| ESTOI, Seed-TTS eval (inglés) | 0,782 | 0,786 | 0,794 | 0,762 | 0,758 |
| ESTOI, FLEURS, 10 lenguas indias | 0,640 | 0,640 | 0,613 | 0,595 | 0,591 |
| Similitud de hablante, Seed-TTS eval (inglés) | 0,961 | 0,964 | 0,964 | 0,946 | 0,957 |

Palabras tras ida y vuelta (menor es mejor):

| Métrica | IndiCodec-Lite | IndiCodec | Mimi | SNAC | NeuCodec |
|---|---|---|---|---|---|
| WER inglés, Seed-TTS eval | 3,1 % | 2,5 % | 3,6 % | 4,9 % | 3,5 % |
| WER inglés, CMU-Arctic | 2,4 % | 2,3 % | 3,2 % | 3,8 % | 2,8 % |
| CER lenguas indias, FLEURS, 10 lenguas | 6,7 % | 6,3 % | 14,3 % | 13,3 % | 8,9 % |
| Tokens por segundo | 75 | 75 | 100 | 82 | 50 |

El WER en inglés se mide con Whisper large-v3 y el CER en lenguas indias con IndicConformer 600M. Las filas de IndiCodec-Lite corresponden a pesos fp32; los ficheros INT8 en ARM quedan a 0,004 PESQ de esos valores.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el modelo fp32 ocupa aproximadamente 232 MB de memoria y el INT8 unos 75 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el modelo es viable en RTX 3060, RTX 4090, A100 y H100, aunque su tamaño no exige aceleradores de gama alta.
- CPU: ejecución en x86 con ONNX Runtime fp32 (233 MB) y en ARM con INT8 (75 MB); en ARM alcanza 0,064x tiempo real sobre 4 hilos.
- Cabe en GPU consumer: sí, en cualquier modelo actual; también en teléfonos y Apple Silicon.
- Opciones de despliegue: PyTorch (GPU o CPU) con safetensors, y ONNX Runtime (numpy + onnxruntime, sin PyTorch) con selección automática de precisión (INT8 en ARM, fp32 en x86).
- Latencia y throughput: 0,064x tiempo real en ARM con INT8 y 4 hilos de CPU; no se publican cifras de latencia para GPU ni para x86.

## Comparativa con modelos similares

| Modelo | Parámetros | Bitrate | Tokens/s | CER indio (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IndiCodec-Lite | 58 M | 1,09 kbps | 75 | 6,7 % | Apache 2.0 | safetensors y ONNX |
| IndiCodec | 624 M | 1,09 kbps | 75 | 6,3 % | Apache 2.0 | safetensors |
| Mimi | no disponible | 1,10 kbps | 100 | 14,3 % | no disponible en la información | no disponible en la información |
| SNAC 24 kHz | no disponible | 0,98 kbps | 82 | 13,3 % | no disponible en la información | no disponible en la información |
| NeuCodec | no disponible | 0,80 kbps | 50 | 8,9 % | no disponible en la información | no disponible en la información |

IndiCodec-Lite ofrece la misma tasa de tokens que IndiCodec con 11x menos parámetros y una pérdida mínima de calidad (PESQ 2,35 frente a 2,41 en LibriTTS-R; CER 6,7 % frente a 6,3 % en FLEURS). Frente a Mimi, SNAC y NeuCodec, mantiene mejor inteligibilidad en lenguas indias y menor WER en inglés en la mayoría de conjuntos, con la excepción de Seed-TTS eval, donde Mimi obtiene mejor PESQ y ESTOI.

## Limitaciones y advertencias

- Es un códec de voz, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La calidad en inglés es ligeramente inferior a la de IndiCodec en todos los conjuntos evaluados (PESQ 2,35 frente a 2,41 en LibriTTS-R; WER 3,1 % frente a 2,5 % en Seed-TTS eval).
- En Seed-TTS eval, Mimi supera a IndiCodec-Lite en PESQ (2,07 frente a 1,97) y ESTOI (0,794 frente a 0,782), por lo que la ventaja no es uniforme en todos los dominios.
- Los benchmarks se han realizado sobre hablantes no vistos en entrenamiento y con conjuntos concretos; el rendimiento en dominios acústicos distintos (ruido, música, voces superpuestas) no está documentado.
- La cobertura lingüística se limita al inglés y diez lenguas indias; no hay datos sobre otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de IndiCodec y de inicializaciones desde w2v-BERT 2.0; conviene revisar las condiciones de los artefactos upstream antes de un despliegue comercial.
- El repositorio tiene un tamaño de 0,5 GB y depende de un entorno específico de PyTorch (torch 2.6.0, torchaudio 2.6.0, transformers 4.51.*) y de una dependencia instalada desde un commit concreto de neucodec; la reproducibilidad puede verse afectada por cambios en esas dependencias.
- No se han publicado datos de sesgo, alucinación (no aplica a un códec) ni robustez frente a audio adversario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prakharkhatri/IndiCodec-Lite
- Modelo base IndiCodec: https://huggingface.co/prakharkhatri/IndiCodec
- Muestras de audio: https://codeprakhar25.github.io/IndiCodec/#samples
- Repositorio neucodec (dependencia): https://github.com/neuphonic/neucodec
