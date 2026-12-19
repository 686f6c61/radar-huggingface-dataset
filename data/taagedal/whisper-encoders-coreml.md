# taagedal/whisper-encoders-coreml

## Resumen

`taagedal/whisper-encoders-coreml` es un repositorio de conversión de formatos que contiene el encoder de audio de Whisper compilado como Core ML (`.mlmodelc.zip`) para ejecutarse sobre la Apple Neural Engine (ANE) mediante `whisper.cpp`. El autor, taagedal, no entrena pesos nuevos: reconstruye el encoder de `NbAiLab/nb-whisper-large` en el layout 4D optimizado para ANE de `whisper.cpp` (`AudioEncoderANE`) y lo exporta como ML Program en float16.

El repositorio resuelve un problema de despliegue concreto: acelerar la inferencia de modelos Whisper ajustados para lenguas nórdicas (noruego bokmål, nynorsk, sueco e inglés) en hardware Apple (macOS 13+), sin necesidad de GPU dedicada. Se empareja con el archivo GGML `.bin` oficial del modelo base, y `whisper.cpp` resuelve automáticamente el encoder `.mlmodelc` situado junto al `.bin`.

Es relevante para desarrolladores que despliegan transcripción de voz local en Mac o dispositivos Apple, donde la ANE ofrece un consumo energético bajo y latencia reducida frente a la inferencia en CPU. El tamaño del repositorio es de 1,0 GB, coherente con un encoder large en float16 (960.234.996 bytes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder de audio transformer) en layout `AudioEncoderANE` de `whisper.cpp`; exportado como Core ML ML Program |
| Parametros totales | no disponible (encoder de un modelo Whisper large; el conteo exacto no se indica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s implícita en Whisper; entrada log-mel `[1, n_mels, 3000]`) |
| Tipos de cuantizacion | float16 (encoder Core ML); el decoder GGML se distribuye aparte en `q5_0` o sin cuantizar |
| Idiomas soportados | noruego (bokmål `nb`, nynorsk `nn`), sueco (`sv`), inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mlmodelc.zip` (Core ML compilado) para el encoder; GGML `.bin` para el resto del modelo |
| Libreria | coreml |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 1,0 GB |
| Precision | float16 |
| Requisito de plataforma | macOS 13+ |
| SHA-256 del archivo | `e18482a9205e07e0dbe3bcafcfb981aa55cc93fda6cdebeed5cc541692c8d0a9` |

## Arquitectura y entrenamiento

El componente es únicamente el encoder de audio de Whisper. Según la model card, se reconstruyó en el layout 4D optimizado para ANE de `whisper.cpp` (`AudioEncoderANE`), que emplea proyecciones `1x1 Conv2d`, `LayerNormANE` con canales primero y atención einsum con cabezas divididas. Antes de la exportación se verificó numéricamente frente a la referencia `WhisperEncoder` de Hugging Face.

La conversión se realizó a un Core ML ML Program con `compute_precision=FLOAT16` y `macOS 13+`, respetando el contrato de tensores esperado por `whisper.cpp`: entrada `logmel_data: [1, n_mels, 3000]` y salida `output: [1, 1500, d_model]`. El artefacto se compiló con `xcrun coremlcompiler compile` y se empaquetó como `<name>-encoder.mlmodelc.zip`.

No hubo reentrenamiento ni ajuste de pesos: es una conversión de formato del encoder de `NbAiLab/nb-whisper-large` (revisión `8c6249fd`). No se proporcionan datos sobre el corpus de entrenamiento original, número de tokens, ni si hubo RLHF o DPO; esa información corresponde al modelo upstream `NbAiLab/nb-whisper-large` y no está incluida en esta ficha.

## Capacidades

- Reconocimiento automático de voz (ASR) mediante el encoder de Whisper, emparejado con el decoder GGML correspondiente.
- Transcripción en noruego bokmål, noruego nynorsk, sueco e inglés.
- Aceleración por Apple Neural Engine en macOS 13 o superior a través de `whisper.cpp`.
- Integración automática: `whisper.cpp` localiza `-encoder.mlmodelc` junto a `.bin` o `-q5_0.bin`.
- No incluye decoder, tokenizador ni pesos de generación: esos componentes se obtienen del repositorio upstream en formato GGML.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción ASR estándar de Whisper.

## Casos de uso

- Transcripción local en macOS: ejecutar `whisper.cpp` con el encoder Core ML para transcribir audio en Mac sin GPU dedicada, aprovechando la ANE para reducir consumo y latencia.
- Subtitulado de contenido en lenguas nórdicas: generar subtítulos para vídeo en noruego, sueco o inglés usando el modelo `NB-Whisper` emparejado con este encoder.
- Actas y notas de reuniones: transcribir grabaciones de reuniones en entornos corporativos noruegos o suecos con procesamiento completamente local, sin enviar audio a la nube.
- Aplicaciones de accesibilidad: dictado por voz en aplicaciones de escritorio para macOS con requisitos de privacidad, integrando el encoder ANE en el pipeline de captura de micrófono.
- Investigación en ASR nórdico: evaluar y comparar el rendimiento de `NB-Whisper` en ANE frente a CPU o GPU como parte de estudios de eficiencia energética.
- Pipelines de archivado de audio: transcripción por lotes de archivos de audio históricos en bokmål, nynorsk y sueco, con el encoder acelerado y el decoder GGML en `q5_0` para reducir huella de memoria.
- Desarrollo de asistentes de voz embebidos: prototipar asistentes con reconocimiento de voz local en dispositivos Apple, donde la ANE permite inferencia continua con bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente indica que el encoder se verificó numéricamente frente a la referencia `WhisperEncoder` de Hugging Face antes de la exportación, sin cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/almacenamiento: el encoder Core ML ocupa aproximadamente 960 MB en float16 (960.234.996 bytes); el repositorio completo mide 1,0 GB. El decoder GGML adicional debe descargarse aparte (típicamente cientos de MB según cuantización `q5_0`).
- Hardware recomendado: Mac con Apple Silicon (M1 o posterior) con Neural Engine; el modelo requiere macOS 13 o superior.
- GPU dedicadas (NVIDIA/AMD): no aplica; este artefacto es específico de Core ML y la ANE. Para GPU dedicada se usaría el modelo GGML estándar con `whisper.cpp` sin el encoder Core ML.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPUs de consumo NVIDIA.
- Opciones de despliegue: `whisper.cpp` con soporte Core ML (resolución automática del `.mlmodelc` junto al `.bin`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `taagedal/whisper-encoders-coreml` (este) | encoder de Whisper large (conteo no disponible) | ventana de 30 s (Whisper) | nb, nn, sv, en | Apache-2.0 | Core ML `.mlmodelc` + GGML `.bin` | Solo encoder, optimizado para ANE |
| `NbAiLab/nb-whisper-large` | Whisper large (conteo no disponible) | ventana de 30 s | nb, nn, sv, en | Apache-2.0 | safetensors / GGML | Modelo upstream completo; sin optimización ANE |
| Whisper large oficial (OpenAI) | Whisper large (conteo no disponible) | ventana de 30 s | multilingüe (~99 idiomas) | MIT | safetensors / GGML | Cobertura multilingüe amplia; sin ajuste específico nórdico |
| `whisper.cpp` GGML estándar de `NB-Whisper` | Whisper large (conteo no disponible) | ventana de 30 s | nb, nn, sv, en | Apache-2.0 | GGML `.bin` | Inferencia en CPU/GPU sin aceleración ANE |

No se dispone de datos de rendimiento comparativo (WER, latencia) en la información proporcionada para cuantificar las diferencias.

## Limitaciones y advertencias

- El repositorio contiene únicamente el encoder: no es un modelo autónomo y requiere emparejarse con el decoder GGML oficial de `NbAiLab/nb-whisper-large` (o del modelo upstream correspondiente).
- Dependencia estricta de plataforma: requiere macOS 13+ y hardware Apple con Neural Engine; no funciona en Linux, Windows ni GPUs NVIDIA.
- Cobertura lingüística limitada a noruego (bokmål y nynorsk), sueco e inglés; no se documenta soporte para otras lenguas.
- Al ser una conversión de formato sin reentrenamiento, hereda los sesgos y errores de alucinación del modelo upstream `NB-Whisper`, no evaluados en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo upstream y de los pesos GGML emparejados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación en producción.
- No se proporcionan métricas de precisión numérica tras la conversión a float16 más allá de la verificación indicada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/taagedal/whisper-encoders-coreml
- Modelo upstream: https://huggingface.co/NbAiLab/nb-whisper-large
- `whisper.cpp` (repositorio del runtime): no disponible en la información proporcionada
- Paper de Whisper: no disponible en la información proporcionada
