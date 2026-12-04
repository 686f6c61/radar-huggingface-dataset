# Qvisty/ordstriben-whisper-medium-no

## Resumen

ordstriben-whisper-medium-no es una conversión a formato sherpa-onnx con cuantización int8 del modelo NbAiLab/nb-whisper-medium, desarrollado por el National Library of Norway (Nasjonalbiblioteket) a partir de openai/whisper-medium y ajustado para noruego. La conversión la firma el usuario Qvisty y su objetivo es permitir el reconocimiento automático de voz en noruego bokmål de forma totalmente offline en un teléfono, sin conexión a internet. No se ha reentrenado ningún peso: el trabajo se limita a renombrar los tensores al layout de OpenAI Whisper, exportar a ONNX con el script de sherpa-onnx v1.13.8 y aplicar cuantización dinámica int8.

El modelo conserva la arquitectura encoder-decoder de Whisper con 80 bins mel, 24 capas de encoder y 24 de decoder, y procesa audio en ventanas de hasta 30 segundos. El repositorio pesa aproximadamente 946 MB (encoder int8 de 374 MB y decoder int8 de 571 MB) y se distribuye bajo licencia Apache 2.0. Se usa en la aplicación de dictado Ordstriben.

Su relevancia práctica es doble: por un lado, ofrece un ASR noruego de calidad notable (7,0 % WER en FLEURS nb_no) en un paquete que cabe en un dispositivo móvil y funciona sin red; por otro, sirve como ejemplo reproducible de cómo llevar un modelo Whisper fine-tuneado a sherpa-onnx para despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer), 80 mel bins, 24 capas encoder y 24 capas decoder |
| Parametros totales | no disponible (el modelo base es whisper-medium; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de hasta 30 segundos |
| Tipos de cuantizacion | int8 dinamica (solo se publican los ficheros int8) |
| Idiomas soportados | noruego (no, nb); en la practica bokmål |
| Licencia | Apache 2.0 (pesos del National Library of Norway); modelo base OpenAI Whisper bajo MIT |
| Formato de pesos | ONNX (encoder y decoder int8) + tokens.txt para sherpa-onnx |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper: un encoder transformer que procesa espectrogramas mel de 80 bins y un decoder autorregresivo que genera tokens de texto, con atención cruzada entre ambos. El modelo parte de openai/whisper-medium y fue ajustado por el National Library of Norway sobre datos noruegos (NST, discursos del Parlamento noruego NPSC, subtítulos de NRK y audiolibros de la biblioteca nacional, según la model card de origen). La conversión aquí publicada no introduce entrenamiento adicional: únicamente renombra los pesos al layout de OpenAI Whisper, los carga con openai-whisper 20250625 en modo estricto (sin tensores faltantes ni inesperados) y los exporta con el exportador TorchScript legacy (dynamo=False) de sherpa-onnx v1.13.8, aplicando cuantización dinámica int8. Las versiones empleadas fueron torch 2.15.0 (CPU), onnx 1.23.2, onnxruntime 1.32.0 y Python 3.13.

No se documentan detalles sobre RLHF, DPO ni composición exacta del dataset de ajuste más allá de las fuentes citadas. La innovación técnica relevante no está en el modelo sino en el pipeline de exportación: un Whisper fine-tuneado convertido a ONNX int8 ejecutable con sherpa-onnx en CPU y en dispositivos móviles.

## Capacidades

- Reconocimiento automático de voz (transcripción) en noruego bokmål.
- Funcionamiento totalmente offline: no requiere conexión a internet ni servicios en la nube.
- Procesamiento de audio en ventanas de hasta 30 segundos por segmento.
- Decodificación greedy con sherpa-onnx; tarea configurable como "transcribe".
- Integración mediante la API `OfflineRecognizer.from_whisper` de sherpa-onnx.
- Ejecución en CPU (medido con 4 hilos) y potencial despliegue en teléfono.
- No soporta tool calling, agentes, visión, audio generation ni modo thinking.
- Capacidad multilingüe muy limitada: solo se ha verificado noruego; nynorsk y otros idiomas no se comprobaron.

## Casos de uso

- Dictado offline en aplicaciones móviles: es exactamente el uso para el que se creó (app Ordstriben); el modelo cabe en ~946 MB y corre en CPU sin red, lo que permite dictado en dispositivos sin conectividad.
- Subtitulado de contenido audiovisual noruego: la model card de origen sugiere marcar los subtítulos como "Undertekster generert av NB-Whisper"; el modelo transcribe audio en bokmål con un WER del 7,0 % en FLEURS.
- Transcripción de reuniones y entrevistas en noruego: con ventanas de 30 segundos se pueden segmentar grabaciones largas y procesarlas por lotes en un servidor CPU.
- Servicios de accesibilidad en kioscos o terminales sin internet: al ser ONNX int8 y ejecutable con sherpa-onnx, se puede empotrar en dispositivos de bajo consumo.
- Preprocesado de corpus de voz para investigación en noruego: permite generar transcripciones automáticas de grabaciones y revisarlas después manualmente.
- Prototipado rápido de pipelines ASR: la API de sherpa-onnx permite integrar el reconocedor en Python con pocas líneas y sin GPU.
- Aplicaciones de notas de voz en el ámbito educativo o sanitario en Noruega, donde la transcripción debe quedarse en el dispositivo por privacidad.

## Benchmarks y rendimiento

Resultados medidos con sherpa-onnx 2.0.3 (Python), decodificación greedy, sobre las 357 grabaciones (75 minutos, 7618 palabras) del split de test FLEURS `nb_no`, en minúsculas y sin puntuación antes de puntuar:

| Modelo (int8, sherpa-onnx) | Tamano | WER | CER | Segundos por clip |
|---|---:|---:|---:|---:|
| Generic csukuangfj/sherpa-onnx-whisper-small | 375 MB | 25,5 % | 7,7 % | 3,9 |
| NB-Whisper small, convertido igual | 375 MB | 8,3 % | 3,2 % | 3,9 |
| NB-Whisper large distil turbo beta, convertido igual | 983 MB | 8,2 % | 2,8 % | 2,2 |
| NB-Whisper medium (este repositorio) | 946 MB | 7,0 % | 2,8 % | 15,7 |

La velocidad se midió con 4 hilos en una CPU cloud de 4 núcleos, con clips de 12,6 segundos de media; el modelo corrió a unas 1,25 veces el tiempo real en ese entorno. La velocidad y el consumo de memoria en teléfono no se han medido. El autor advierte que FLEURS no forma parte del entrenamiento (solo se usan clips de train como ejemplos en el widget), que NB-Whisper está entrenado para escribir frases limpias más que texto literal (lo que puede elevar el WER) y que la normalización de texto es simple y no maneja numerales, por lo que las cifras son indicativas.

## Requisitos de hardware

- VRAM: no aplica en el escenario previsto; el modelo está pensado para CPU. En GPU, el tamaño de los pesos int8 ronda los 946 MB, por lo que cabría en cualquier GPU con más de 1-2 GB de memoria libre, aunque no se han publicado mediciones.
- GPU recomendadas: no hay datos específicos; al ser ONNX int8 y ejecutarse con sherpa-onnx, el objetivo es CPU (se midió en una CPU cloud de 4 núcleos).
- Cabe en GPU de consumo: sí, por tamaño, pero no es el caso de uso documentado.
- Despliegue: sherpa-onnx (API `OfflineRecognizer.from_whisper`), en Python o en las integraciones móviles de sherpa-onnx. No se publican pesos en formato GGUF ni safetensors en este repositorio; para vLLM, llama.cpp o TGI habría que usar el modelo base NbAiLab/nb-whisper-medium.
- Latencia y throughput: ~1,25x tiempo real con 4 hilos en CPU de 4 núcleos y clips de 12,6 s; 15,7 s por clip en ese entorno. Sin datos en teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS nb_no | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ordstriben-whisper-medium-no (este) | whisper-medium (no disponible el recuento) | audio 30 s | 7,0 % | Apache 2.0 | ONNX int8, sherpa-onnx |
| NB-Whisper small (convertido) | whisper-small | audio 30 s | 8,3 % | Apache 2.0 | ONNX int8, sherpa-onnx |
| NB-Whisper large distil turbo beta (convertido) | whisper-large destilado turbo | audio 30 s | 8,2 % | Apache 2.0 | ONNX int8, sherpa-onnx |
| Generic sherpa-onnx-whisper-small | whisper-small | audio 30 s | 25,5 % | MIT/Apache según origen | ONNX int8, sherpa-onnx |

El modelo medium ofrece el mejor WER de la comparativa a costa de ser el más lento (15,7 s por clip frente a 2,2 s del distil turbo). El distil turbo es una alternativa atractiva cuando la latencia importa más que la precisión.

## Limitaciones y advertencias

- Solo noruego bokmål en la práctica; nynorsk y otros idiomas no se comprobaron.
- El audio se procesa en ventanas de hasta 30 segundos, lo que obliga a segmentar grabaciones largas.
- El silencio, el ruido y los nombres poco frecuentes pueden generar texto erróneo; la model card de origen advierte de que los modelos, especialmente los pequeños, pueden alucinar u omitir partes de la transcripción.
- La cuantización int8 puede costar algo de precisión frente a los pesos originales.
- NB-Whisper está entrenado para escribir frases limpias en lugar de transcripción literal, lo que puede inflar el WER frente a referencias literales.
- La licencia Apache 2.0 cubre los pesos, pero no describe los términos de los datos de entrenamiento (NST, NPSC, subtítulos de NRK, audiolibros); para uso comercial o redistribución conviene revisar esos términos.
- La model card de origen pide atribución en subtítulos ("Undertekster generert av NB-Whisper" o "Subtitles generated by NB-Whisper") y señala que en Noruega aplican las reglas de atribución de la ley de derechos de autor.
- No se han medido velocidad ni memoria en teléfono; el rendimiento en dispositivos móviles es una incógnita.
- No es asesoramiento legal: el autor recomienda verificar los términos antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qvisty/ordstriben-whisper-medium-no
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-medium
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Scripts de conversión: https://github.com/qvisty/Ordstriben/tree/main/tools/whisper-no
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Dataset de referencia FLEURS (usado en la evaluación): no disponible enlace en la información proporcionada.
