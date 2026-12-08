# writethenrewrite/nb-whisper-large-mlx-fp32

## Resumen

NB-Whisper Large es un modelo de reconocimiento automatico del habla (ASR) desarrollado por NB AI-Lab, el laboratorio de inteligencia artificial de la Biblioteca Nacional de Noruega. Se trata de un ajuste fino de `openai/whisper-large-v3` sobre aproximadamente 66.000 horas de audio noruego (bokmal, nynorsk y muestras de ingles), con el objetivo de reducir drasticamente la tasa de error de palabras en noruego respecto al Whisper original. Segun el paper asociado, la tasa de error en bokmal baja de 10,4 a 6,6 puntos.

La ficha que nos ocupa, `writethenrewrite/nb-whisper-large-mlx-fp32`, no es el modelo original sino una conversion no oficial al formato MLX (Apple silicon) en precision float32, realizada por el usuario writethenrewrite para usarse con la libreria `mlx-beamwhisper`. No hay reentrenamiento ni cuantizacion: los pesos son los originales de NB AI-Lab, simplemente remapeados al layout de MLX. Es, por tanto, una opcion practica para ejecutar NB-Whisper Large en Macs con chip Apple Silicon sin pasar por PyTorch.

Arquitectonicamente es un transformer encoder-decoder de tipo Whisper, con 1.550 millones de parametros, contexto de audio de 30 segundos y un vocabulario multilingue de 51.866 tokens. Su relevancia actual radica en que cubre un nicho muy concreto (ASR de alta calidad para noruego) y lo hace con licencia Apache 2.0, lo que facilita su uso comercial. La conversion a MLX amplia el abanico de hardware donde puede desplegarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (`WhisperForConditionalGeneration`) |
| Parametros totales | 1,55 mil millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio (`n_audio_ctx` 1500); 448 tokens de texto |
| Tipos de cuantizacion | float32 en este repositorio; el modelo original admite otras conversiones (no especificadas aqui) |
| Idiomas soportados | Noruego bokmal (`nb`), noruego nynorsk (`nn`), noruego (`no`), ingles (`en`); como Whisper multilingue, tambien los otros 98 idiomas de Whisper y traduccion de voz a ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, float32, ~6,2 GB de pesos; 12,3 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder con 32 capas en encoder y 32 en decoder, dimension de modelo 1280, 20 cabezas de atencion y dimension de FFN 5120. Procesa audio en ventanas de 30 segundos con 128 bins mel. El ajuste fino parte de `openai/whisper-large-v3` y se entreno durante 250.000 pasos sobre aproximadamente 8 millones de clips alineados de 30 segundos (unas 66.000 horas de habla).

Los datos de entrenamiento provienen de la Biblioteca Nacional de Noruega: el NST Norwegian ASR Database, discursos del Stortinget (parlamento noruego), subtitulos de NRK TV y audiolibros de la coleccion digital de la institucion (Sprakbanken / NLN), publicados como `NbAiLab/NST`, `NbAiLab/NPSC` y `NbAiLab/ncc_speech`. La model card no detalla si hubo RLHF o DPO; el paper (arXiv:2402.01917) es la referencia para la metodologia completa.

La conversion a MLX que nos ocupa se realizo con la herramienta `mlx-beamwhisper-convert`, que carga los safetensors originales, remapea los nombres de parametros al layout de MLX y escribe `config.json` y `weights.safetensors` en float32. No hay cuantizacion ni reentrenamiento, por lo que el checkpoint deberia coincidir con el modelo PyTorch salvo diferencias numericas normales de MLX.

## Capacidades

- Transcripcion de voz a texto (ASR) en noruego bokmal, nynorsk, noruego generico e ingles.
- Traduccion de voz a ingles, heredada del Whisper multilingue subyacente.
- Soporte de los 99 idiomas de Whisper, aunque el rendimiento fuera del noruego y el ingles no esta optimizado.
- Decodificacion con busqueda por haces (beam search), recomendada para noruego segun la model card.
- Marcas de tiempo a nivel de palabra (`word_timestamps=True`).
- Procesamiento automatico de audio de mas de 30 segundos mediante ventaneo y modo `long_form="chunked"` con `chunk_length_s=28`.
- Deteccion automatica de idioma si no se especifica.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en noruego: el modelo gestiona audio largo mediante chunking con `chunk_length_s=28` y beam search, lo que lo hace adecuado para actas y notas de voz en entornos corporativos noruegos.
- Subtitulado automatico de contenido audiovisual: con marcas de tiempo a nivel de palabra se pueden generar subtitulos sincronizados para video en bokmal o nynorsk, un caso frecuente en medios publicos como NRK.
- Archivo y digitalizacion de patrimonio oral: bibliotecas y archivos pueden transcribir colecciones de audio historico en noruego, aprovechando el entrenamiento especifico sobre audiolibros y discursos parlamentarios.
- Atencion al cliente en noruego: transcripcion de llamadas o mensajes de voz para su analisis posterior, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones a gran escala de habla noruega para estudios de linguistica de corpus, con la salvedad de que el modelo produce noruego escrito gramaticalmente correcto, no necesariamente verbatim.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos de habla noruega, integrado en aplicaciones de escritorio o moviles via MLX en Apple Silicon.
- Despliegue local en Mac: al estar en formato MLX float32, permite ejecutar ASR de calidad en un Mac con chip Apple Silicon sin GPU dedicada ni conexion a la nube, util para periodistas o investigadores que manejan audio sensible.

## Benchmarks y rendimiento

La model card del modelo base reporta una mejora en la tasa de error de palabras (WER) en bokmal de 10,4 (whisper-large) a 6,6. No se ofrecen en la informacion disponible resultados detallados de MMLU, HumanEval ni otros benchmarks, ni tablas comparativas completas con CER u otras metricas por conjunto de datos.

| Benchmark | NB-Whisper Large | Whisper Large (referencia) |
|---|---|---|
| WER bokmal | 6,6 | 10,4 |

Para la evaluacion completa (por subconjuntos, nynorsk, ingles, etc.) debe consultarse el paper arXiv:2402.01917.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser float32 con 1,55 mil millones de parametros, los pesos ocupan unos 6,2 GB; el pico de memoria durante la inferencia puede acercarse a 7-8 GB.
- GPU recomendadas: en el ecosistema MLX, chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). En el ecosistema PyTorch original, cualquier GPU con al menos 8 GB de VRAM (RTX 3070/4060 en adelante, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para la version PyTorch; en Apple Silicon con 8 GB unificados o mas para esta version MLX.
- Opciones de despliegue: la libreria `mlx-beamwhisper` (Python y CLI) para MLX; para el modelo original, Transformers, faster-whisper, whisper.cpp, vLLM (con soporte ASR) y otros runners compatibles con Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependen del chip Apple Silicon y del tamano del audio; el modo chunked con beam search es mas lento que la decodificacion voraz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NB-Whisper Large (este, via MLX) | 1,55 B | 30 s | Noruego (nb/nn/no), ingles, +98 | Apache 2.0 | Hugging Face (conversion MLX) |
| openai/whisper-large-v3 | 1,55 B | 30 s | 99 idiomas | Apache 2.0 | Hugging Face, multiples runners |
| NB-Whisper Large (original PyTorch) | 1,55 B | 30 s | Noruego, ingles, +98 | Apache 2.0 | Hugging Face |
| NB-Whisper Large Semantic (verbatim) | 1,55 B | 30 s | Noruego, ingles, +98 | Apache 2.0 | Hugging Face |

La diferencia clave frente a whisper-large-v3 es el rendimiento en noruego (WER 6,6 frente a 10,4 en bokmal). Frente al original de NB AI-Lab, esta version solo cambia el formato (MLX float32) y la libreria de ejecucion, no los pesos. La variante Semantic produce transcripciones mas literales (verbatim) en lugar de noruego escrito gramaticalmente normalizado.

## Limitaciones y advertencias

- Puede alucinar o perder fragmentos de la transcripcion, especialmente en audio de mas de 30 segundos si no se aplica chunking.
- Esta disenado para producir noruego escrito gramaticalmente correcto, no una transcripcion literal palabra por palabra; para verbatim existe la variante `NbAiLab/nb-whisper-large-semantic`.
- Puede contener sesgos o distorsiones indeseables heredados de los datos de entrenamiento y del modelo base; el despliegue exige evaluacion de riesgos y cumplimiento normativo de IA por parte del usuario.
- El rendimiento fuera de noruego e ingles no esta optimizado, aunque el vocabulario cubra 99 idiomas.
- La licencia Apache 2.0 permite uso comercial, pero la Biblioteca Nacional de Noruega declina responsabilidad por los resultados derivados de uso de terceros.
- Esta conversion MLX es no oficial y no esta afiliada a NB AI-Lab; para produccion critica conviene validar la equivalencia numerica frente al checkpoint PyTorch original.
- El repositorio pesa 12,3 GB (pesos float32 de 6,2 GB mas artefactos); no hay version cuantizada en este repositorio, lo que limita su uso en equipos con poca memoria.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/writethenrewrite/nb-whisper-large-mlx-fp32
- Modelo base original: https://huggingface.co/NbAiLab/nb-whisper-large
- Variante semantica (verbatim): https://huggingface.co/NbAiLab/nb-whisper-large-semantic
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Paper (Interspeech 2024): https://arxiv.org/abs/2402.01917
- Codigo del proyecto: https://github.com/NbAiLab/nb-whisper
- Libreria de inferencia MLX: https://github.com/benediktgoodman/mlx-beamwhisper
- NB AI-Lab: https://ai.nb.no/
- Dataset NST: https://huggingface.co/datasets/NbAiLab/NST
- Dataset NPSC: https://huggingface.co/datasets/NbAiLab/NPSC
- Dataset ncc_speech: https://huggingface.co/datasets/NbAiLab/ncc_speech
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
