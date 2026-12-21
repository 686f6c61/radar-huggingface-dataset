# OpenVoiceOS-Model-Exports/mossformer2-ss-onnx

## Resumen

mossformer2-ss-onnx es la exportación a formato ONNX del modelo MossFormer2_SS_16K de Alibaba Speech Lab, un sistema de separación de fuentes de voz (speech separation) que divide una mezcla de dos hablantes en dos señales independientes a 16 kHz. La exportación la mantiene el proyecto OpenVoiceOS-Model-Exports y está pensada para ser consumida por el motor `mossformer2ss` de la librería audiosronnx.

El modelo original forma parte de ClearerVoice-Studio y está entrenado con datasets a gran escala, tanto públicos como privados. La versión ONNX conserva únicamente la red neuronal: la normalización de pico previa y el escalado RMS posterior los realiza la librería audiosronnx, replicando el comportamiento del pipeline original de PyTorch.

Su relevancia práctica radica en que permite ejecutar separación de voz de dos hablantes en entornos sin PyTorch, con un único fichero de 231 MB, una ventana fija de 32000 muestras (2 segundos a 16 kHz) y una paridad numérica muy alta frente al modelo original (SI-SDR entre 84,7 y 118,5 dB según la entrada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MossFormer2 (red neuronal de separación de voz, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 32000 muestras (2 s a 16 kHz) |
| Tipos de cuantizacion | no disponible (fichero ONNX único de 231 MB) |
| Idiomas soportados | no disponible (procesa señal de audio, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`mossformer2_ss_16k.onnx`, 231 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MossFormer2, el modelo de separación de voz de Alibaba Speech Lab incluido en ClearerVoice-Studio. La exportación a ONNX se realizó con torch 2.9.1 sobre CPU mediante el script `conversion/export_mossformer2ss.py` del repositorio audiosronnx, en la ejecución de GitHub Actions 50668667599 (commit `9ba2e3f0d612554225dd68f01e48430ad4b9d184`).

El grafo ONNX tiene una ventana de tiempo fija de 32000 muestras porque una traza con eje temporal dinámico degrada la paridad hasta -11,5 dB SI-SDR frente a PyTorch con 48000 muestras. Para procesar audio más largo, audiosronnx desliza la ventana con un solapamiento con crossfade de 0,5 s, rellena con ceros la última ventana y alinea el orden de las fuentes entre ventanas consecutivas. Además, la exportación sustituye cada `GroupNorm(1, C)` por una implementación `StableGroupNorm` de reducción en dos pasadas y dos etapas, de modo que ONNX Runtime calcule las estadísticas en fp32 sin el error grande que produce la exportación estándar de GroupNorm (48-62 dB SI-SDR frente a PyTorch).

El modelo original está entrenado con datasets a gran escala que incluyen datos de código abierto y privados, según indica la model card de Alibaba Speech Lab. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a una tarea de separación de audio).

## Capacidades

- Separación de una mezcla de dos voces en dos señales independientes a 16 kHz (`mix[1, 32000] -> sources[1, 2, 32000]`).
- Procesamiento de audio de duración arbitraria mediante ventana deslizante con crossfade de 0,5 s y relleno con ceros de la última ventana.
- Alineación del orden de las fuentes entre ventanas consecutivas para mantener coherencia en la salida.
- Ejecución en ONNX Runtime sin dependencia de PyTorch.
- Normalización de pico previa y escalado RMS posterior delegados en audiosronnx, replicando el pipeline upstream.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni multilingüismo textual: es exclusivamente un modelo de audio-a-audio.

## Casos de uso

- Transcripción de reuniones y entrevistas con dos hablantes: se separa la mezcla en dos pistas antes de pasarlas a un ASR, lo que reduce errores de reconocimiento cuando las voces se solapan. La ventana de 2 s con crossfade de 0,5 s permite procesar grabaciones largas de forma continua.
- Diarización previa en pipelines de atención al cliente: al separar las dos fuentes se obtiene una señal por hablante que simplifica la asignación de turnos y la extracción de métricas por agente.
- Limpieza de audio para podcasts y grabaciones domésticas: si dos personas hablan a la vez, el modelo devuelve dos pistas separadas que después se pueden mezclar o editar de forma independiente.
- Preprocesado en sistemas de reconocimiento de voz embebidos: al ser un único fichero ONNX de 231 MB y no requerir PyTorch, se puede integrar en dispositivos con recursos limitados que ya usan ONNX Runtime.
- Evaluación y benchmarking de modelos ASR: generar mezclas sintéticas de dos hablantes, separarlas con este modelo y medir la degradación del ASR frente al audio limpio, usando la paridad SI-SDR documentada como referencia de calidad de la separación.
- Investigación en procesamiento de audio: servir como línea base reproducible (con SHA-256 del fichero y script de exportación públicos) para comparar algoritmos de separación de voz en el mismo formato ONNX.

## Benchmarks y rendimiento

La model card documenta la paridad numérica entre la salida de ONNX Runtime y la del modelo PyTorch original:

| Entrada | SI-SDR (ONNX vs PyTorch) | Error máximo / pico |
|---|---:|---:|
| Ruido, 32000 muestras | 114,4 dB | 3,1e-6 |
| Dos voces armónicas, 32000 muestras | 118,5 dB | 2,5e-6 |
| 12000 muestras, relleno con ceros | 84,7 dB | 7,7e-5 |
| 24000 muestras, relleno con ceros | 104,6 dB | 1,2e-5 |

El script de exportación falla si el error supera 1e-3 del pico o si el SI-SDR baja de 70 dB. No se han publicado en la información disponible resultados de benchmarks de separación (por ejemplo, SI-SDR frente a mezclas de referencia como WSJ0-2mix) para el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero ONNX ocupa 231 MB, por lo que la huella en memoria es del orden de cientos de MB más las activaciones de la ventana de 32000 muestras.
- GPU recomendadas: no disponible; al ejecutarse con ONNX Runtime puede correr en CPU o en GPU compatibles con los execution providers de ONNX Runtime (CUDA, DirectML, CoreML, etc.).
- Cabe en GPU de consumo: sí, por el tamaño del modelo (231 MB) es apto para GPUs de consumo, aunque la información disponible no especifica modelos concretos.
- Opciones de despliegue: ONNX Runtime a través de la librería audiosronnx (`load_separate("mossformer2ss")`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de separación de voz en formato ONNX (parámetros, contexto, rendimiento o licencia). La única referencia conocida es el modelo original `alibabasglab/MossFormer2_SS_16K` en PyTorch, del que esta exportación es una conversión con paridad documentada (SI-SDR de 84,7 a 118,5 dB frente a PyTorch según la entrada).

## Limitaciones y advertencias

- La model card advierte de que fue escrita por un modelo de lenguaje (Claude Opus 5.5) y no ha sido revisada por humanos; conviene verificar los datos antes de usarla en producción.
- La ventana es fija de 32000 muestras (2 s): no se admite eje temporal dinámico sin degradar la paridad (-11,5 dB SI-SDR con 48000 muestras). El manejo de audio más largo depende del crossfade y la alineación de fuentes que implementa audiosronnx.
- El grafo contiene solo la red: si se usa fuera de audiosronnx hay que replicar la normalización de pico previa y el escalado RMS posterior para obtener resultados equivalentes al upstream.
- Está diseñado para mezclas de dos voces a 16 kHz; no se documenta comportamiento con más hablantes, otras frecuencias de muestreo o audio musical.
- La exportación sustituye `GroupNorm` por `StableGroupNorm`; la exportación estándar de GroupNorm produce errores de 48-62 dB SI-SDR frente a PyTorch, por lo que no debe regenerarse el ONNX sin mantener esa sustitución.
- Licencia Apache-2.0 en pesos y código, permisiva para uso comercial, pero los pesos originales se entrenaron con datos privados cuyo detalle no se publica.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo opera sobre señal de audio y no genera texto.
- El repositorio de la exportación registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/mossformer2-ss-onnx
- Modelo base: https://huggingface.co/alibabasglab/MossFormer2_SS_16K
- Repositorio ClearerVoice-Studio: https://github.com/modelscope/ClearerVoice-Studio
- Librería audiosronnx: https://github.com/TigreGotico/audiosronnx
- Script de exportación: https://github.com/TigreGotico/audiosronnx/blob/dev/conversion/export_mossformer2ss.py
- Ejecución de exportación en GitHub Actions: https://github.com/TigreGotico/audiosronnx/actions/runs/50668667599
