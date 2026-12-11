# Riksrevisjonen/nb-whisper-large-mlx-fp16

## Resumen

NB-Whisper Large MLX (float16) es una conversión de formato del modelo `NbAiLab/nb-whisper-large` realizada por Riksrevisjonen (la Oficina del Auditor General de Noruega) para su ejecución eficiente en hardware Apple Silicon mediante el framework MLX. El modelo original es un Whisper large-v3 afinado por la Biblioteca Nacional de Noruega sobre aproximadamente 66.000 horas de audio en noruego, lo que reduce la tasa de error de palabras (WER) en bokmål del 10,4% de whisper-large al 6,6%.

La relevancia de esta ficha concreta reside en su formato: no aporta pesos nuevos ni cambios en el entrenamiento, sino una conversión a float16 compatible con las librerías `mlx-whisper` y `mlx-beamwhisper`, que permiten inferencia local en Macs con chip M-series sin depender de CUDA ni de servicios en la nube. Es, por tanto, una opción práctica para transcripción de audio noruego en entornos de desarrollo sobre macOS.

Arquitectónicamente hereda intacto el encoder-decoder de Whisper large-v3: 1.550 millones de parámetros, `d_model` de 1280, 32 capas de encoder y 32 de decoder, 20 cabezas de atención, ventana de audio de 30 segundos y vocabulario multilingüe de 51.866 tokens. Soporta bokmål, nynorsk y inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer) |
| Parametros totales | 1.550 millones (1.55B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio de entrada; 448 tokens de texto de salida |
| Tipos de cuantizacion | float16 (esta version); el modelo base admite otras conversiones no incluidas aqui |
| Idiomas soportados | noruego bokmål (no/nb), noruego nynorsk (nn), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (float16), libreria `mlx` |
| Tamano del repo | 6,2 GB |
| Dimension del modelo | d_model 1280, 32 + 32 capas, 20 cabezas, FFN 5120, 128 bins mel |
| Vocabulario | 51.866 tokens |
| Modelo base | NbAiLab/nb-whisper-large (a su vez fine-tune de openai/whisper-large-v3) |

## Arquitectura y entrenamiento

Esta publicacion no entrena ni modifica el modelo: es una conversion de pesos del checkpoint `NbAiLab/nb-whisper-large` al formato MLX en precision float16, realizada con la herramienta `mlx-beamwhisper`, cuyo conversor deriva de los ejemplos oficiales de Apple en `mlx-examples`. La arquitectura es la de Whisper large-v3 sin alteraciones: encoder-decoder transformer con atencion multi-cabeza, 128 bins mel de entrada y contexto de audio fijo de 30 segundos.

El entrenamiento original, documentado en arXiv:2402.01917, parte de `openai/whisper-large-v3` y lo afina sobre unas 66.000 horas de habla noruega procedente de los corpus NST, grabaciones del Stortinget (parlamento noruego), subtitulos de NRK y audiolibros de NLN. No se detalla en la informacion disponible si hubo etapas de RLHF o DPO; se trata de un fine-tune supervisado de ASR evaluado con WER y CER. La innovacion practica de esta version es exclusivamente de despliegue: permite decodificacion greedy con `mlx-whisper` o decodificacion por haz (beam search, `beam_size=3`) con `mlx-beamwhisper`, esta ultima con mayor precision en noruego a costa de mas tiempo de proceso.

## Capacidades

- Transcripcion de voz a texto (ASR) en noruego bokmål, noruego nynorsk e ingles.
- Deteccion automatica de idioma cuando no se especifica el parametro `language`.
- Manejo de audio en segmentos de 30 segundos con contexto de texto de 448 tokens.
- Decodificacion greedy (mlx-whisper) o beam search (mlx-beamwhisper) para mejorar precision en audio largo.
- Ejecucion local en Apple Silicon mediante MLX, sin GPU NVIDIA.
- Interfaz de linea de comandos y API Python.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de actas parlamentarias o reuniones institucionales: el afinado sobre el corpus del Stortinget lo hace especialmente adecuado para discurso formal noruego y sesiones largas divididas en segmentos de 30 s.
- Subtitulado de contenido audiovisual noruego: partiendo de subtitulos de NRK en el entrenamiento, encaja en pipelines de generacion de subtitulos para bokmål y nynorsk.
- Prototipado local en macOS: desarrolladores que trabajan en Mac pueden transcribir audio sin infraestructura CUDA usando `mlx-whisper`, reduciendo coste y dependencia de la nube.
- Investigacion en linguistica noruega: permite procesar corpus de audio a escala en una maquina de sobremesa para analisis lexico o fonetico.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en entornos noruegos, con la ventaja de ejecucion offline.
- Verificacion y auditoria de audio: al ser una conversion hecha por una institucion auditora, sirve como ejemplo reproducible de despliegue de ASR en entornos con requisitos de soberania de datos.
- Transcripcion bilingue noruego-ingles en contextos academicos o corporativos donde se mezclan ambos idiomas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al modelo base, no a esta conversion MLX (que deberia mantener cifras equivalentes en float16, aunque no se han medido formalmente aqui).

| Metrica | nb-whisper-large | whisper-large (referencia) |
|---|---|---|
| WER bokmål | 6,6 | 10,4 |
| WER nynorsk | no disponible | no disponible |
| CER | no disponible (metrica declarada, sin valor) | no disponible |

No se han publicado resultados de benchmarks especificos de la version MLX float16 en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 6,2 GB en float16; se recomienda al menos 8 GB de memoria unificada libre para inferencia comoda.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en Macs consumer con 16 GB de memoria unificada o superior; en equipos de 8 GB puede ser ajustado.
- Despliegue mediante `mlx-whisper` (greedy) o `mlx-beamwhisper` (beam search), ambas con CLI y API Python.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato MLX de Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada; el beam search incrementa el tiempo de proceso frente a la decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Riksrevisjonen/nb-whisper-large-mlx-fp16 | 1.55B | 30 s | no, nb, nn, en | Apache 2.0 | MLX fp16 |
| NbAiLab/nb-whisper-large | 1.55B | 30 s | no, nb, nn, en | Apache 2.0 | safetensors (PyTorch) |
| openai/whisper-large-v3 | 1.55B | 30 s | multilingue (99 idiomas) | Apache 2.0 | safetensors (PyTorch) |

La diferencia frente al modelo base es unicamente el formato y el runtime (MLX vs PyTorch); frente a whisper-large-v3, el afinado noruego mejora el WER en bokmål de 10,4 a 6,6 a costa de un soporte multilingue mucho mas reducido. No se dispone de datos para comparar con otros modelos ASR noruegos como NB-Whisper medium o variantes de wav2vec en la informacion proporcionada.

## Limitaciones y advertencias

- Los modelos Whisper pueden alucinar o perder fragmentos de la transcripcion, especialmente en audio ruidoso o silencios largos.
- Hereda los sesgos del modelo base y de los corpus de entrenamiento (NST, Stortinget, NRK, NLN), lo que puede infrarepresentar variedades dialectales o habla informal.
- Cobertura linguistica limitada a bokmål, nynorsk e ingles; no es un modelo multilingue general pese a derivar de whisper-large-v3.
- Contexto de audio fijo de 30 segundos: audios mas largos requieren segmentacion, con riesgo de cortes en fronteras.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue debe cumplir la normativa de IA aplicable; los autores delegan la evaluacion de riesgos en el desplegante.
- Esta conversion no esta afiliada a NB AI-Lab; para produccion conviene validar la equivalencia numerica frente al checkpoint original en PyTorch.
- Solo funciona en ecosistema MLX/Apple Silicon; no hay soporte para CUDA, ROCm ni CPU generica en este formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riksrevisjonen/nb-whisper-large-mlx-fp16
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-large
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Paper: https://arxiv.org/abs/2402.01917
- Repositorio NB-Whisper: https://github.com/NbAiLab/nb-whisper
- Herramienta de conversion mlx-beamwhisper: https://github.com/benediktgoodman/mlx-beamwhisper
- Ejemplos MLX de Apple: https://github.com/ml-explore/mlx-examples
- Licencia del modelo base: https://huggingface.co/NbAiLab/nb-whisper-large/blob/main/LICENSE
