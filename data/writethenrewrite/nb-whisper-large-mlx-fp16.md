# writethenrewrite/nb-whisper-large-mlx-fp16

## Resumen

NB-Whisper Large es un modelo de reconocimiento automatico del habla (ASR) desarrollado por NB AI-Lab, el laboratorio de inteligencia artificial de la Biblioteca Nacional de Noruega, dentro del proyecto NoSTram. Se trata de un ajuste fino de `openai/whisper-large-v3` sobre aproximadamente 66.000 horas de audio noruego alineado, con el objetivo de reducir de forma sustancial la tasa de error de palabra en noruego bokmal y nynorsk, idiomas infrarepresentados en los modelos ASR genericos. El resultado reportado por sus autores es una bajada del WER en bokmal del 10,4 al 6,6 respecto a whisper-large.

La ficha que nos ocupa, `writethenrewrite/nb-whisper-large-mlx-fp16`, no es el modelo original sino una conversion de formato a MLX en precision float16 realizada por un tercero no afiliado a NB AI-Lab. El objetivo de esta conversion es permitir la inferencia del modelo en Apple Silicon mediante la libreria `mlx-beamwhisper`, que anade busqueda por haz (beam search) y procesamiento por ventanas para audio largo. No hay reentrenamiento ni cuantizacion: es un casteo de tipos y un remapeo de nombres de parametros.

Arquitectonicamente es un transformer encoder-decoder de tipo Whisper con 1.550 millones de parametros, contexto de audio de 30 segundos y contexto de texto de 448 tokens. Su relevancia actual radica en que cubre una necesidad concreta (ASR de alta calidad para noruego) y en que esta conversion facilita su despliegue local en Macs sin GPU dedicada, algo poco habitual en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (WhisperForConditionalGeneration) |
| Parametros totales | 1,55 mil millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio (n_audio_ctx 1500); 448 tokens de texto |
| Tipos de cuantizacion | float16 (este checkpoint); el modelo base admite otras conversiones no incluidas aqui |
| Idiomas soportados | Noruego bokmal (nb), noruego nynorsk (nn), noruego (no), ingles (en); como Whisper multilingue cubre los otros 98 idiomas de Whisper y traduccion a ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, float16, ~3,1 GB) |
| d_model | 1280 |
| Capas encoder / decoder | 32 / 32 |
| Cabezas de atencion | 20 |
| Dimension FFN | 5120 |
| Mel bins | 128 |
| Vocabulario | 51.866 tokens (multilingue) |
| Modelo base | NbAiLab/nb-whisper-large (ajustado desde openai/whisper-large-v3) |
| Libreria | mlx |
| Tamano del repo | 9,3 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3 sin modificaciones estructurales: un encoder que procesa espectrogramas mel de 128 bandas sobre ventanas de 30 segundos y un decoder autoregresivo con atencion cruzada al encoder. El ajuste fino lo realizo NB AI-Lab durante 250.000 pasos sobre aproximadamente 8 millones de clips alineados de 30 segundos, lo que equivale a unas 66.000 horas de habla. Los datos proceden de la base de datos ASR NST, discursos del Stortinget (parlamento noruego), subtitulos de NRK TV y audiolibros de la coleccion digital de la Biblioteca Nacional, publicados como `NbAiLab/NST`, `NbAiLab/NPSC` y `NbAiLab/ncc_speech`.

La conversion a MLX que nos ocupa se limita a cargar los safetensors originales, remapear los nombres de parametros al esquema de MLX, castear todos los pesos a float16 y escribir un `config.json` y un `weights.safetensors`. No hay cuantizacion ni modificacion de los pesos mas alla de la perdida de precision inherente al float16, por lo que las diferencias numericas respecto al checkpoint original son pequenas. La libreria de inferencia, `mlx-beamwhisper`, anade busqueda por haz (beam size configurable) y troceado automatico para audio de mas de 30 segundos, con `chunk_length_s=28` como valor por defecto en CLI.

## Capacidades

- Transcripcion de voz a texto en noruego bokmal, nynorsk, noruego generico e ingles.
- Traduccion de voz a texto en ingles para el resto de idiomas soportados por Whisper.
- Deteccion automatica del idioma cuando no se especifica.
- Busqueda por haz configurable (beam size), recomendada para noruego y audio largo.
- Procesamiento por ventanas de audio superior a 30 segundos mediante troceado automatico.
- Marcas de tiempo a nivel de palabra (`word_timestamps`).
- Ejecucion nativa en Apple Silicon a traves de MLX, sin necesidad de CUDA.
- Capacidad multilingue heredada de Whisper large-v3 (99 idiomas en total).

## Casos de uso

- Transcripcion de reuniones y entrevistas en noruego: el modelo maneja audio largo mediante troceado con `chunk_length_s=28` y beam search, lo que permite procesar sesiones completas con buena precision en bokmal y nynorsk.
- Subtitulado de contenido audiovisual noruego: las marcas de tiempo a nivel de palabra facilitan la generacion de subtitulos sincronizados para video de NRK u otras fuentes.
- Investigacion linguistica y corpus orales: la disponibilidad de pesos en MLX permite transcribir grandes volumenes de audio en estaciones de trabajo Mac sin infraestructura GPU dedicada.
- Prototipado local en Apple Silicon: desarrolladores que quieran validar un pipeline ASR noruego en un MacBook pueden usar `mlx-beamwhisper` con este checkpoint sin configurar CUDA ni servidores.
- Accesibilidad: transcripcion de contenido hablado a texto para personas con discapacidad auditiva en entornos noruegos, con soporte de los dos estandares escritos del idioma.
- Traduccion de voz a ingles: uso del modelo como paso previo de traduccion para contenido noruego destinado a audiencias internacionales.
- Archivado y busqueda de material audiovisual: transcripcion de archivos de la Biblioteca Nacional o de emisoras para indexacion y busqueda textual.

## Benchmarks y rendimiento

Los autores del modelo base reportan una mejora del WER en noruego bokmal del 10,4 (whisper-large) al 6,6 con nb-whisper-large, segun el paper arXiv:2402.01917. No se han publicado en la informacion disponible resultados detallados por benchmark (MMLU, HumanEval, GSM8K no aplican a un modelo ASR) ni tablas de WER/CER desglosadas para esta conversion MLX concreta.

| Metrica | nb-whisper-large | whisper-large (referencia) |
|---|---|---|
| WER noruego bokmal | 6,6 | 10,4 |

## Requisitos de hardware

- VRAM estimada: unos 3,1 GB para los pesos en float16; el consumo real en MLX depende del buffer de inferencia y del troceado, pero se mantiene en el orden de pocos GB.
- GPU recomendadas: cualquier chip Apple Silicon (serie M1 en adelante); no requiere GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon con memoria unificada suficiente (8 GB o mas).
- Opciones de despliegue: `mlx-beamwhisper` (Python y CLI), que es la libreria para la que se preparo este checkpoint; el modelo base puede desplegarse con Transformers, vLLM o whisper.cpp en otros formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| nb-whisper-large-mlx-fp16 (esta ficha) | 1,55B | 30 s | Noruego (nb, nn, no) e ingles, mas 98 heredados | Apache 2.0 | MLX safetensors fp16 |
| NbAiLab/nb-whisper-large (original) | 1,55B | 30 s | Noruego (nb, nn, no) e ingles, mas 98 heredados | Apache 2.0 | PyTorch safetensors |
| openai/whisper-large-v3 | 1,55B | 30 s | 99 idiomas | MIT (pesos) | PyTorch safetensors |
| NbAiLab/nb-whisper-large-semantic | 1,55B | 30 s | Noruego (nb, nn, no) e ingles | Apache 2.0 | PyTorch safetensors |

La diferencia principal frente al original es el formato (MLX frente a PyTorch) y la precision (float16), no el rendimiento esperado, que deberia ser practicamente identico. Frente a whisper-large-v3, la ventaja es el WER notablemente menor en noruego; frente a la variante semantic, esta conversion produce una salida mas literal.

## Limitaciones y advertencias

- Puede alucinar o perder fragmentos de la transcripcion, especialmente en audio de mas de 30 segundos si no se trocea correctamente.
- Esta disenado para producir noruego escrito gramaticalmente correcto, no una transcripcion literal palabra por palabra; para uso verbatim existe la variante `NbAiLab/nb-whisper-large-semantic`.
- Puede contener sesgos o distorsiones indeseadas heredadas del modelo base y de los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el propietario del modelo (Biblioteca Nacional de Noruega) declina responsabilidad por los resultados derivados de uso de terceros; el despliegue exige evaluacion de riesgos y cumplimiento de la normativa de IA aplicable.
- Esta conversion concreta no esta afiliada a NB AI-Lab ni a la Biblioteca Nacional; los derechos sobre los pesos siguen siendo de los autores originales.
- El checkpoint solo incluye `config.json` y `weights.safetensors`; el tokenizer y los filtros mel los aporta la libreria `mlx-beamwhisper`.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable directamente a CUDA sin reconvertir.
- El rendimiento en idiomas distintos del noruego e ingles no esta validado en esta conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/writethenrewrite/nb-whisper-large-mlx-fp16
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-large
- Variante semantica: https://huggingface.co/NbAiLab/nb-whisper-large-semantic
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Paper: https://arxiv.org/abs/2402.01917
- Codigo de NB AI-Lab: https://github.com/NbAiLab/nb-whisper
- Libreria de inferencia: https://github.com/benediktgoodman/mlx-beamwhisper
- NB AI-Lab: https://ai.nb.no/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset NST: https://huggingface.co/datasets/NbAiLab/NST
- Dataset NPSC: https://huggingface.co/datasets/NbAiLab/NPSC
- Dataset ncc_speech: https://huggingface.co/datasets/NbAiLab/ncc_speech
