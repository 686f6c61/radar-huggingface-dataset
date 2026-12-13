# superhands/go2-models

## Resumen

`superhands/go2-models` es un repositorio de artefactos de voz en estonio (sintesis y reconocimiento) empaquetados especificamente para los docks del robot cuadrupedo Unitree Go2 EDU que utiliza Meridein. No es un modelo entrenado desde cero por el autor: es una coleccion de tres derivados de modelos publicos, convertidos y cuantizados para ejecutarse en el hardware Jetson del dock. Incluye dos motores de sintesis (Pocket TTS y Piper/VITS) y un modelo de reconocimiento (Whisper large-v3-turbo).

La relevancia practica esta en el patron de despliegue: cada dock descarga los artefactos fijando un commit concreto y verifica el sha256 de cada fichero antes de usarlo, y los ficheros nunca se sobrescriben (una version nueva recibe un nombre nuevo). Esto permite releases reproducibles en flotas de robots sin romper instalaciones existentes. El repositorio pesa 1,1 GB y esta etiquetado con licencia CC BY-SA 4.0, si bien la licencia efectiva varia por artefacto.

El idioma soportado es unicamente estonio (codigo `et`). La libreria declarada es Piper, aunque el repositorio contiene tambien artefactos ONNX para PocketTTS.cpp y binarios ggml para whisper.cpp. No hay informacion sobre parametros totales de los modelos subyacentes en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper), difusion/flow matching (Pocket TTS, segun modelo base), transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (Pocket TTS ONNX); q5_0 (Whisper ggml); fp32 conservado junto al int8 en Pocket TTS |
| Idiomas soportados | estonio (`et`) |
| Licencia | CC BY-SA 4.0 (Pocket TTS); la del modelo de TalTechNLP para Whisper; dataset CC BY + espeak-ng GPL-3.0 para Piper |
| Formato de pesos | ONNX (Pocket TTS, Piper), ggml bin (Whisper) |

Artefactos incluidos:

| Fichero | Funcion | Tamano (bytes) |
|---|---|---|
| `pocket-cpp-et.tar.gz` | Pocket TTS estonio en ONNX para PocketTTS.cpp | 436 064 256 |
| `ggml-whisper-large-v3-turbo-et-verbatim-2604-q5_0.bin` | Whisper large-v3-turbo estonio q5_0 para whisper.cpp | 574 041 195 |
| `vits-piper-et_EE-news-medium.tar.gz` | Voz Piper estonia (cuatro hablantes) para sherpa-onnx | 80 299 072 |

## Arquitectura y entrenamiento

Los tres artefactos son derivados, no entrenamientos originales. El paquete Pocket TTS se construyo a partir de `cbentes/pocket-tts-estonian` (pesos y tokenizer en el commit `e8d2fd9cc01ae6e4e505269adcc1d9bdaecbea0f`, config y seis clips de voz en `b37e49dd65514fb79a05cff2ace696e24af15d66`), exportado con pocket-tts 2.1.0 y el `export_onnx.py` de PocketTTS.cpp en `e801e7d`. El token de inicio de secuencia previo a la voz queda dentro de `mimi_encoder.onnx`; un `export_info.json` interno registra la procedencia. Los pesos base se entrenaron sobre el TalTech Estonian Speech Dataset 1.0.

El modelo de reconocimiento deriva de `TalTechNLP/whisper-large-v3-turbo-et-verbatim-2604`, concretamente de su `ggml/ggml-model.bin` (sha256 `4e231f931f029850d7ca497efe4223f85c495a27d986d955f9a577ac1cd02edb`), cuantizado a `q5_0` con la herramienta de cuantizacion de whisper.cpp en el commit `60c0be6`; la cuantizacion reduce el consumo de memoria en aproximadamente 1 GB. La voz Piper se reconstruye desde `rhasspy/piper-voices` en `e7229f7d33a10e145e109b886d661984201ac3c4`, ruta `et/et_EE/news/medium/`, incorporando los metadatos de sherpa-onnx en el `.onnx`, generando `tokens.txt` desde el `.onnx.json` (se omiten las cinco vocales de dos letras, no usadas sin `vowel_clusters`) y anadiendo los datos de espeak-ng del paquete `vits-piper-en_US-lessac-medium` de sherpa-onnx, que incluye estonio. El script `tools/models/piper_et.sh` de `unitree-go2-dev` reproduce el paquete byte a byte.

## Capacidades

- Sintesis de voz en estonio con Pocket TTS, ejecutable mediante PocketTTS.cpp con `--precision int8` y seis clips de voz de referencia.
- Sintesis de voz en estonio con Piper/VITS mediante el motor VITS de sherpa-onnx, con cuatro hablantes identificados: Albert (0), Kalev (1), Mari (2) y Vesta (3).
- Reconocimiento automatico de voz en estonio con Whisper large-v3-turbo, ejecutable con `whisper-server` de whisper.cpp fijando el idioma `et`.
- Salida verbatim en el modelo Whisper (la variante se denomina `verbatim`), orientada a transcripcion literal.
- Verificacion de integridad de cada descarga mediante sha256 y fichero `SHA256SUMS`.
- Versionado inmutable: los ficheros no se sobrescriben, cada version recibe un nombre nuevo.
- No se declaran capacidades de tool calling, agentes, vision, audio de entrada distinto de voz ni modo de razonamiento.

## Casos de uso

- Interaccion vocal con el robot Unitree Go2 EDU: el dock sintetiza respuestas en estonio con Piper o Pocket TTS y transcribe ordenes del usuario con Whisper, todo en local sobre el Jetson.
- Transcripcion de comandos de voz en entornos con ruido: Whisper large-v3-turbo ofrece robustez de un modelo grande con la reduccion de memoria de la cuantizacion q5_0 (unos 1 GB menos), adecuada para el hardware limitado del dock.
- Anuncios y avisos hablados con multiples voces: los cuatro hablantes de Piper (Albert, Kalev, Mari, Vesta) permiten asignar voces distintas a tipos de mensaje o a estados del robot.
- Narracion de noticias o contenido leido en estonio: la voz `et_EE-news-medium` esta entrenada sobre el corpus de frases de noticias en estonio, por lo que encaja en lectura de texto informativo.
- Despliegue reproducible en flota de robots: fijar commit y sha256 por release permite que todos los docks ejecuten exactamente la misma version de cada modelo y detectar corrupciones en la descarga.
- Prototipado de asistentes de voz en estonio en hardware embebido: los formatos ONNX y ggml se ejecutan con runtimes ligeros (sherpa-onnx, whisper.cpp, PocketTTS.cpp) sin necesidad de GPU de datacenter.
- Integracion en pipelines de robotica con verificacion criptografica: el paso `sha256sum -c SHA256SUMS` puede incorporarse al arranque del dock como comprobacion previa a cargar los modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: el Jetson del dock del Unitree Go2 EDU, es decir, plataforma embebida con GPU integrada y memoria unificada limitada.
- VRAM/RAM estimada: el conjunto completo de artefactos ocupa 1,1 GB en disco; en ejecucion, Whisper q5_0 requiere aproximadamente 1 GB menos que su version sin cuantizar, y Pocket TTS se ejecuta en int8.
- GPU recomendadas: no disponible; el diseno apunta a Jetson, no a A100/H100.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con suficiente memoria unificada o dedicada, aunque no se proporcionan requisitos minimos explicitos.
- Opciones de despliegue: PocketTTS.cpp (`--precision int8`), whisper.cpp (`whisper-server`, idioma `et`), sherpa-onnx (motor VITS para Piper).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Funcion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `superhands/go2-models` (este repo) | Estonio | TTS + ASR empaquetados para robot | ONNX, ggml | Mixta (CC BY-SA 4.0, TalTechNLP, CC BY + GPL-3.0) | Hugging Face, 0 descargas |
| `cbentes/pocket-tts-estonian` | Estonio | TTS | Pesos originales | CC BY-SA 4.0 | Hugging Face |
| `TalTechNLP/whisper-large-v3-turbo-et-verbatim-2604` | Estonio | ASR | Pesos originales + ggml | La de TalTechNLP (consultar su model card) | Hugging Face |
| `rhasspy/piper-voices` | Multiples, incl. estonio | TTS | ONNX | Dataset CC BY; espeak-ng GPL-3.0 | Hugging Face |

La comparativa se limita a los modelos de origen, ya que la model card no cita alternativas de la misma categoria con las que se haya evaluado este empaquetado.

## Limitaciones y advertencias

- Cobertura linguistica exclusiva del estonio: no apto para castellano ni otros idiomas sin cambio de modelo.
- Licencia heterogenea: el tag del repositorio es CC BY-SA 4.0, pero la model card aclara que ese tag corresponde al modelo Pocket; Whisper hereda la licencia de TalTechNLP y Piper combina dataset CC BY con datos espeak-ng GPL-3.0. Verificar cada artefacto antes de uso comercial.
- Obligacion de share-alike en el derivado Pocket TTS (CC BY-SA 4.0): las obras derivadas deben distribuirse bajo la misma licencia y con atribucion a cbentes/pocket-tts-estonian y TalTech.
- Los ficheros no se sobrescriben: actualizar exige fijar un nombre de fichero nuevo y un sha256 nuevo; un pin antiguo no recibe correcciones.
- No hay datos publicados de calidad (WER, MOS) ni benchmarks en la informacion disponible.
- Riesgo de alucinacion en la transcripcion Whisper no cuantificado en esta ficha; la variante verbatim puede producir texto literal sin normalizacion.
- El modelo esta pensado para hardware Jetson; el rendimiento en otras plataformas no esta documentado.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superhands/go2-models
- Modelo base Pocket TTS estonio: https://huggingface.co/cbentes/pocket-tts-estonian
- Modelo base Whisper estonio: https://huggingface.co/TalTechNLP/whisper-large-v3-turbo-et-verbatim-2604
- Voces Piper: https://huggingface.co/rhasspy/piper-voices
- Runtime PocketTTS.cpp: https://github.com/VolgaGerm/PocketTTS.cpp
- Runtime whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
