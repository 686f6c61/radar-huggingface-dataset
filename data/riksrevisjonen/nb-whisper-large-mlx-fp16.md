# Riksrevisjonen/nb-whisper-large-mlx-fp16

## Resumen

NB-Whisper Large MLX fp16 es una conversión al formato MLX (Apple Silicon) del modelo NbAiLab/nb-whisper-large, un sistema de reconocimiento automático del habla (ASR) especializado en noruego. El modelo original lo desarrolla la Biblioteca Nacional de Noruega (National Library of Norway) dentro del proyecto NoSTram, y esta conversión la publica el organismo Riksrevisjonen (Auditoría General de Noruega), que no está afiliado al equipo original. El objetivo de la conversión es permitir una inferencia más rápida en hardware Apple Silicon sin alterar los pesos entrenados.

Se trata de un transformer encoder-decoder de tipo Whisper con 1,55 mil millones de parámetros, derivado de openai/whisper-large-v3 y afinado sobre aproximadamente 66.000 horas de habla noruega. Mantiene la arquitectura original intacta: `d_model` de 1280, 32 capas de encoder y 32 de decoder, 20 cabezas de atención, FFN de 5120, 128 bins mel, ventana de audio de 30 segundos y vocabulario multilingüe de 51.866 tokens.

Su relevancia actual radica en que ofrece una alternativa de despliegue local en Mac para transcripción de alta calidad en noruego (bokmål y nynorsk), con una tasa de error de palabra reportada de 6,6 en bokmål frente al 10,4 de whisper-large. Al ser una conversión de formato, no introduce cambios en el comportamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parámetros totales | 1,55 mil millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio; 448 tokens de texto |
| Tipos de cuantización | fp16 (este repositorio); el formato MLX admite otras cuantizaciones, no disponibles en este repo |
| Idiomas soportados | noruego (no), bokmål (nb), nynorsk (nn), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (fp16); no incluye safetensors ni GGUF |
| Tamaño del repositorio | 6,2 GB |
| Biblioteca | mlx |
| Modelo base | NbAiLab/nb-whisper-large |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3 sin modificaciones: un encoder que procesa ventanas de 30 segundos de audio convertidas a 128 bins mel, y un decoder autorregresivo con contexto de texto de 448 tokens y vocabulario de 51.866 tokens. El modelo base se afinó desde openai/whisper-large-v3 sobre unas 66.000 horas de habla noruega procedente de NST, discursos del Stortinget, subtítulos de NRK y audiolibros de NLN, según la model card.

Esta publicación concreta no entrena ni modifica pesos: es únicamente una conversión de formato a MLX en precisión fp16, realizada con la herramienta mlx-beamwhisper, cuyo conversor deriva de mlx-examples de Apple. El pipeline de entrenamiento original (datos, ajuste fino y evaluación) corresponde al proyecto NbAiLab/nb-whisper y se documenta en arXiv:2402.01917. La conversión permite decodificación greedy con `mlx-whisper` y búsqueda por haces (beam search) con `mlx-beamwhisper`, opción que según la model card mejora la precisión en noruego, especialmente en audio largo, a costa de mayor tiempo de procesamiento.

## Capacidades

- Transcripción de voz a texto (ASR) en noruego bokmål, nynorsk e inglés.
- Detección automática de idioma si no se especifica el parámetro `language`.
- Procesamiento de audio en ventanas de 30 segundos con contexto de texto de 448 tokens.
- Decodificación greedy mediante `mlx-whisper` y decodificación con beam search mediante `mlx-beamwhisper`.
- Ejecución local en Apple Silicon gracias al backend MLX.
- Interfaz de línea de comandos y API de Python.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y actas administrativas en noruego: el modelo procesa audio de hasta 30 segundos por ventana y mantiene buena calidad en bokmål, adecuado para digitalizar documentación interna de organismos públicos.
- Subtitulado de contenido audiovisual noruego: con beam search activado se reduce el error en audio largo, útil para generar subtítulos de vídeos de NRK u otras fuentes.
- Accesibilidad y dictado local en Mac: al ejecutarse con MLX en Apple Silicon, permite dictado por voz sin enviar audio a la nube, relevante para entornos con requisitos de privacidad.
- Investigación lingüística en nynorsk: el soporte explícito de nynorsk permite crear corpus transcritos de esta variante, menos cubierta por modelos ASR generalistas.
- Archivado y búsqueda de fondos sonoros: transcripción por lotes de archivos de audio históricos para indexación y búsqueda textual posterior.
- Prototipado rápido en equipos con portátiles Apple: la conversión MLX evita depender de GPU NVIDIA, lo que facilita pruebas de concepto de ASR noruego en estaciones de trabajo locales.
- Evaluación comparativa de ASR: sirve como referencia para medir la calidad de otros sistemas en noruego usando WER y CER sobre los mismos conjuntos de datos.

## Benchmarks y rendimiento

La model card reporta únicamente la tasa de error de palabra (WER) en bokmål para el modelo base, sin tabla completa de benchmarks en esta conversión.

| Métrica | nb-whisper-large | whisper-large (referencia) |
|---|---|---|
| WER bokmål | 6,6 | 10,4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio pesa 6,2 GB en fp16, por lo que se necesita al menos ese espacio de memoria unificada para cargar los pesos.
- Hardware objetivo: Apple Silicon (M1, M2, M3 y posteriores) con memoria unificada suficiente; no está pensado para GPU NVIDIA.
- En Mac con 16 GB de memoria unificada debería caber con margen; en equipos de 8 GB el margen es ajustado.
- Opciones de despliegue: `mlx-whisper` (decodificación greedy) y `mlx-beamwhisper` (beam search), ambas con API de Python y CLI.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX específico para ASR.
- Latencia y throughput: no disponibles en la información proporcionada; el beam search incrementa el tiempo de procesamiento respecto a la decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Riksrevisjonen/nb-whisper-large-mlx-fp16 | 1,55 B | 30 s | no, nb, nn, en | Apache 2.0 | MLX fp16 |
| NbAiLab/nb-whisper-large | 1,55 B | 30 s | no, nb, nn, en | Apache 2.0 | safetensors (transformers) |
| openai/whisper-large-v3 | 1,55 B | 30 s | multilingüe (99 idiomas) | Apache 2.0 | safetensors, GGUF, etc. |

La diferencia principal frente a NbAiLab/nb-whisper-large es el formato: este último usa pesos en safetensors para transformers, mientras que la conversión MLX está optimizada para Apple Silicon. Frente a whisper-large-v3, el modelo noruego ofrece mejor WER en bokmål (6,6 frente a 10,4) pero menor cobertura de idiomas.

## Limitaciones y advertencias

- Los modelos Whisper pueden alucinar o perder fragmentos de la transcripción, según advierte la propia model card.
- Los sesgos del modelo base se heredan sin cambios; el despliegue requiere evaluación de riesgos y cumplimiento de la normativa de IA aplicable.
- Cobertura lingüística limitada a noruego (bokmål y nynorsk) e inglés; no es un modelo multilingüe general.
- Ventana de audio fija de 30 segundos; audios más largos requieren segmentación.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a otras plataformas sin reconversión.
- Es una conversión de formato no oficial respecto al equipo original: el autor de la conversión no está afiliado a NB AI-Lab.
- Aunque la licencia es Apache 2.0 y permite uso comercial, los derechos del modelo original pertenecen a la Biblioteca Nacional de Noruega.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Riksrevisjonen/nb-whisper-large-mlx-fp16
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-large
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Paper: https://arxiv.org/abs/2402.01917
- Repositorio del proyecto NbAiLab: https://github.com/NbAiLab/nb-whisper
- Herramienta de conversión mlx-beamwhisper: https://github.com/benediktgoodman/mlx-beamwhisper
- mlx-examples de Apple: https://github.com/ml-explore/mlx-examples
- Licencia del modelo base: https://huggingface.co/NbAiLab/nb-whisper-large/blob/main/LICENSE
