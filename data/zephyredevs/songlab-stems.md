# zephyredevs/songlab-stems

## Resumen

songlab-stems es un paquete de inferencia en formato ONNX del modelo HTDemucs 6-source de Meta, publicado por el usuario zephyredevs bajo el identificador `zephyredevs/songlab-stems`. No es un modelo propio: se trata de una copia byte a byte del export ONNX `demucs_htdemucs_6s_s39_fp16w_ca.onnx` del repositorio `Andremi/audioweb-models`, renombrado para su uso en el proyecto Song Lab. El modelo original es HTDemucs (Hybrid Transformer Demucs), una arquitectura híbrida de espectrograma y forma de onda para separación de fuentes musicales, presentada por Rouard, Massa y Défossez en ICASSP 2023.

El objetivo del modelo es separar una mezcla musical estéreo en seis pistas: batería, bajo, otros, voz, guitarra y piano. La versión distribuida está pensada para inferencia en dispositivo (on-device), con pesos en fp16, atención por bloques y ventanas de 3,9 segundos, lo que reduce el consumo de memoria frente al modelo original. Es relevante para desarrolladores que necesitan separación de fuentes en aplicaciones móviles o de escritorio sin depender de un servicio en la nube, aunque debe tenerse en cuenta que el dataset de entrenamiento incluye MUSDB18, cuya licencia es solo para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (Hybrid Transformer Demucs), híbrida espectrograma + forma de onda |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 3,9 s (171 990 muestras a 44,1 kHz) |
| Tipos de cuantizacion | pesos en fp16 (export fp16w) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT (autores originales); datos de entrenamiento con MUSDB18, solo investigación |
| Formato de pesos | ONNX (opset 20), fichero `htdemucs-6s-s39-r1.onnx` de 56 835 345 bytes |

## Arquitectura y entrenamiento

HTDemucs combina un codificador/decodificador sobre espectrograma con un procesamiento en el dominio temporal, uniendo ambos mediante un transformer híbrido que modela dependencias de largo alcance entre frames. El export incluido usa atención por bloques (`ca`, chunked attention) y ventanas de 3,9 segundos, con la STFT calculada fuera del modelo (n_fft 4096, hop 1024) y la iSTFT también fuera. La entrada son dos tensores: `mix` float32 [1, 2, 171990] y `spec` float32 [1, 2, 2048, 168, 2]; la salida son `freq` [1, 6, 4, 2048, 168] y `time` [1, 6, 2, 171990], y cada fuente se reconstruye como iSTFT(freq) + time. El orden de fuentes es drums, bass, other, vocals, guitar, piano.

No se dispone de detalles sobre el número de tokens de entrenamiento ni sobre el proceso de ajuste (RLHF/DPO no aplica a un modelo de separación de audio). El modelo original se entrenó con datos que incluyen MUSDB18, según indica la propia model card. La innovación técnica destacable es precisamente la hibridación espectrograma/forma de onda del transformer, que permite capturar tanto estructura armónica como transitorios con un coste computacional menor que un transformer puro sobre audio.

## Capacidades

- Separación de fuentes musicales en seis pistas: batería, bajo, otros, voz, guitarra y piano.
- Procesamiento de audio estéreo a 44,1 kHz en ventanas de 3,9 segundos.
- Inferencia en dispositivo mediante ONNX Runtime (opset 20, requiere ONNX Runtime ≥ 1.17).
- Pesos en fp16 para reducir el tamaño del fichero (56,8 MB) y el uso de memoria.
- No soporta generación de texto, razonamiento, código, visión ni tool calling.
- No dispone de modo de razonamiento ni capacidades multilingües (es un modelo de audio).

## Casos de uso

- Aplicación móvil de karaoke o eliminación de voz: el modelo separa la pista de voz del resto de instrumentos en ventanas de 3,9 s, lo que permite procesar canciones en un smartphone con ONNX Runtime sin enviar el audio a un servidor.
- Edición de audio en escritorio: integración en un DAW o herramienta de postproducción para extraer stems de batería, bajo, guitarra y piano de una mezcla y remezclarlos por separado.
- Creación de bases instrumentales: generar versiones sin voz de canciones para ensayos, covers o vídeos, usando la pista `vocals` como máscara para atenuarla.
- Análisis musical y musicología computacional: obtener pistas separadas para estudiar patrones rítmicos (batería), líneas de bajo o armonía (guitarra, piano) sin necesidad de anotación manual.
- Muestreo y producción musical: extraer fragmentos de batería o bajo de grabaciones propias para reutilizarlos en nuevas composiciones, con la ventaja de que todo el procesamiento ocurre localmente.
- Pipeline de accesibilidad o subtitulado: aislar la voz para mejorar la inteligibilidad en transcripción automática o para generar pistas de voz limpias en audiolibros y podcasts.
- Prototipado de investigación en separación de fuentes: usar el export ONNX como línea base reproducible (hash sha256 fijado) para comparar con otros modelos sin depender de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas SDR, SIR ni SAR del export ONNX; solo referencia los papers originales de HTDemucs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 56,8 MB en fp16 y el modelo procesa ventanas de 3,9 s, por lo que el pico de memoria debería ser moderado (del orden de cientos de MB a pocos GB según el runtime y el tamaño de lote), pero no se ha publicado una cifra concreta.
- GPU recomendadas: no disponible. Al ser un export ONNX con atención por bloques y ventanas cortas, es apto para GPUs de consumo, aunque no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del fichero (56,8 MB) y la ventana de 3,9 s, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: ONNX Runtime (≥ 1.17, opset 20); también podría ejecutarse con otros runtimes compatibles con ONNX, pero no se mencionan en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| songlab-stems (HTDemucs 6s ONNX) | no disponible | 3,9 s (171 990 muestras) | MIT (datos MUSDB18 solo investigación) | ONNX fp16 | Hugging Face |
| HTDemucs original (htdemucs_6s) | no disponible | variable (modelo completo) | MIT | PyTorch | GitHub facebookresearch/demucs |
| Export Audioweb (demucs_htdemucs_6s_s39_fp16w_ca.onnx) | no disponible | 3,9 s | MIT | ONNX fp16 | Hugging Face Andremi/audioweb-models |

La comparativa se limita a las variantes del mismo modelo, ya que la información disponible no incluye otros modelos de separación de fuentes (por ejemplo, Spleeter o Demucs v3) con datos verificables en esta ficha.

## Limitaciones y advertencias

- No es un modelo propio del publicador: es una copia byte a byte de un export de terceros; los créditos corresponden a Meta (autores originales) y a AudioWeb (export ONNX).
- Los datos de entrenamiento incluyen MUSDB18, cuya licencia es solo para investigación; aunque el código y los pesos se distribuyen bajo MIT, el uso comercial puede requerir revisar las condiciones de MUSDB18.
- Ventana fija de 3,9 segundos: las canciones deben trocearse y recomponerse, lo que puede introducir artefactos en los bordes si no se aplica solapamiento.
- La STFT y la iSTFT se calculan fuera del modelo, por lo que el integrador debe implementar correctamente el preprocesado (n_fft 4096, hop 1024) y el postprocesado.
- Requiere ONNX Runtime ≥ 1.17 (opset 20); versiones anteriores no son compatibles.
- No hay métricas de calidad publicadas para este export concreto, por lo que el rendimiento real frente al modelo PyTorch original no está verificado en la información disponible.
- Riesgo de alucinación no aplica (modelo de audio), pero sí puede haber confusión entre fuentes en mezclas densas o con instrumentos poco representados en el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; conviene validar el fichero con el sha256 publicado antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zephyredevs/songlab-stems
- Repositorio original de Demucs: https://github.com/facebookresearch/demucs
- Export ONNX de origen: https://huggingface.co/Andremi/audioweb-models (commit 953d0a9e46fd364860c9413ee4c7a9aa4fbcae4b)
- Paper HTDemucs (ICASSP 2023): Rouard, Massa, Défossez, "Hybrid Transformers for Music Source Separation"
- Paper Hybrid Spectrogram and Waveform Source Separation (ISMIR 2021 MDX workshop): Défossez
