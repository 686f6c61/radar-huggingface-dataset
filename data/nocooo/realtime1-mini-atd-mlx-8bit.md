# nocooo/realtime1-mini-atd-mlx-8bit

## Resumen

Realtime1-Mini-ATD es el modelo de deteccion automatica de turno (Automatic Turn Detection, ATD) de la suite de agentes de voz full-duplex Realtime1-Mini de Fish Audio. No es un modelo generativo de texto: consume audio en streaming en trozos de 320 ms y predice 8 clases de turno (fin de turno, continuacion, etc.) para decidir cuando el asistente debe ceder o tomar la palabra en una conversacion de voz. Su backbone es un hibrido Qwen3.5-4B de 32 capas (24 Gated DeltaNet + 8 GQA) acoplado a un encoder de audio causal de 32 capas, con 1.653.387.136 parametros totales.

Esta ficha cubre la conversion no oficial a MLX 8-bit de `nocooo`, pensada para Apple Silicon. El autor aplica dos optimizaciones sobre el checkpoint original en PyTorch: poda del vocabulario (elimina la matriz `embed_tokens`/`lm_head` de 252.288 filas, ya que el modelo solo usa 14 embeddings especiales fijos y una cabeza de 8 clases) y cuantizacion mixta `lm8-enc16` (backbone en 8 bits afines con `group_size=64`, encoder de audio en BF16). El resultado reduce el uso de memoria un 76 % (de ~19,6 GiB a 5,20 GiB de pico) y la latencia 4,3x (de ~126 ms a 28,9 ms por chunk de 320 ms), manteniendo paridad 133/133 chunks frente a las fixtures de referencia del modelo original.

Es relevante ahora porque los agentes de voz en tiempo real necesitan detectar el fin de turno con latencia muy baja y en hardware de consumo; esta conversion permite co-alojar el detector ATD junto a Thinker y TTS en Macs de 32-64 GB de RAM, algo inviable con el checkpoint PyTorch en MPS FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Qwen3.5-4B de 32 capas (24 Gated DeltaNet + 8 GQA) + encoder de audio causal de 32 capas |
| Parametros totales | 1.653.387.136 (metadatos del Hub); tras poda de vocabulario, el repo ocupa 5,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de texto; procesa audio en streaming en chunks fijos de 320 ms (39 tokens de audio por chunk, `preroll_chunks=4`) |
| Tipos de cuantizacion | 8-bit afin (`group_size=64`) en el backbone LM; encoder de audio en BF16 (`lm8-enc16`). El script de conversion soporta tambien `lm4-enc8` y `lm8-enc8` |
| Idiomas soportados | No disponibles (el modelo opera sobre audio, no sobre texto; los tags no declaran idiomas) |
| Licencia | Fish Audio Community License v1.1 (`fish-audio-community-license-v1.1`) |
| Formato de pesos | MLX safetensors (`model.safetensors`, 4,74 GiB) |

## Arquitectura y entrenamiento

El modelo es un detector de turno en streaming, no un LLM generativo. El backbone es un hibrido Qwen3.5-4B de 32 capas compuesto por 24 capas Gated DeltaNet y 8 capas de atencion GQA, acoplado a un encoder de audio causal de 32 capas que procesa una secuencia fija de 39 tokens por chunk de 320 ms. La entrada de audio se extrae con un log-mel Slaney de 128 bins a 16 kHz con `center=False` (extraccion continua, sin solapamiento de ventana), implementado en `audio_mel.py`.

La innovacion clave de esta conversion es la poda de vocabulario: como ATD nunca genera texto y solo consume 14 embeddings especiales fijos, se elimina la matriz `embed_tokens`/`lm_head` de 252.288 filas y se sustituye por `special_embeddings` (`[14, 2560]` en BF16, 71 KB) y una `turn_head` de 8 clases (`[8, 2560]`). Esto reduce un 99,997 % de FLOPs en `lm_head` sin perdida de precision. La cuantizacion mixta mantiene el encoder en BF16 porque en Apple Silicon el coste de de-cuantizacion de 8 bits supera el ahorro de ancho de banda en una secuencia fija de 39 tokens, resultando ~2x mas rapido (28,9 ms frente a 61,9 ms). No se dispone de datos sobre el entrenamiento original (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Deteccion automatica de turno (ATD) en streaming sobre audio a 16 kHz mono.
- Prediccion de 8 clases de turno con probabilidad de fin de turno (`p_eot`).
- Procesamiento en chunks de 320 ms con `preroll_chunks=4` para arranque en caliente.
- Soporte de ventana de reproduccion del asistente (`--reply 2.0-5.5`) para simular cuando el asistente esta hablando.
- Politica de reseteo de sesion (`soft-reset-chunks`, `hard-reset-chunks`) para conversaciones multiturno.
- Maquina de estados de turno (`TurnStateMachine`) y agregador de dos chunks (`TwoChunkAggregator`) en `decode_chain.py`.
- API Python de streaming (`MlxAtdSession.feed_pcm`) que acepta slices arbitrarios de PCM float32 en `[-1, 1]`.
- Sin dependencia de PyTorch: solo `mlx`, `mlx-lm`, `numpy` y `soundfile`.
- No es un modelo de generacion de texto, codigo, matematicas ni vision.

## Casos de uso

- Agentes de voz full-duplex en Mac: el detector decide cuando el usuario ha terminado de hablar para que el TTS del asistente responda; con 28,9 ms por chunk de 320 ms, la latencia de deteccion es inferior al 10 % del chunk, lo que permite una conversacion fluida.
- Atencion al cliente automatizada: gestiona conversaciones multiturno con reseteos de sesion (`soft-reset-chunks=45`, `hard-reset-chunks=50`) para mantener el estado de turno a lo largo de llamadas largas.
- Co-alojamiento con Thinker y TTS en Macs de 32-64 GB: al ocupar 5,20 GiB de pico frente a 19,6 GiB del checkpoint PyTorch, cabe junto a otros componentes del pipeline de voz en hardware de consumo.
- Simulacion de ventanas de reproduccion del asistente: la opcion `--reply 2.0-5.5` permite evaluar como reacciona el detector mientras el asistente habla, util para ajustar politicas de interrupcion (barge-in).
- Verificacion de paridad en pipelines de integracion: `infer.py --verify-fixture` compara las predicciones contra las fixtures de referencia del modelo original (133 chunks), util como test de regresion al actualizar pesos o cuantizacion.
- Deteccion de fin de turno en entornos de investigacion: la licencia comunitaria permite uso gratuito en investigacion, y la API de streaming facilita integrar el detector en prototipos de agentes de voz.
- Conversion y re-cuantizacion: `convert.py` permite generar variantes `lm4-enc8` (2,51 GiB, 27,5 ms/chunk) para entornos con menos RAM, a costa de mayor error de logit (1,214 frente a 0,165).

## Benchmarks y rendimiento

Datos de la model card, evaluados en Apple M5 Max de 128 GB contra las fixtures de referencia de `fishaudio/realtime1-mini-atd` (133 chunks totales, `preroll_chunks=4`):

| Variante | RAM activa / pico | Tamano en disco | Mediana por paso (chunk 320 ms) | RTF | Paridad (raw y decodificada) | Error max. de logit |
|---|---:|---:|---:|---:|---:|---:|
| PyTorch MPS FP32 (referencia upstream) | ~19,6 GiB | 9,09 GiB | ~126,0 ms | 0,394 | 26/26 (speech) | — |
| MLX BF16 (poda de vocabulario) | 7,86 / 9,06 GiB | 7,85 GiB | 62,3 ms | 0,195 | 133 / 133 | 0,139 |
| MLX `lm8-enc16` (este repo) | 4,74 / 5,20 GiB | 4,74 GiB | 28,9 ms (p95 29,8 ms) | 0,090 | 133 / 133 | 0,165 |
| MLX `lm8-enc8` | 4,18 / 4,58 GiB | 4,17 GiB | 61,9 ms | 0,193 | 133 / 133 | 0,415 |
| MLX `lm4-enc8` | 2,52 / 2,92 GiB | 2,51 GiB | 27,5 ms | 0,086 | 133 / 133 | 1,214 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un LLM generativo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 4,74 GiB activa y 5,20 GiB de pico en la variante `lm8-enc16`; 2,52 / 2,92 GiB en `lm4-enc8`; 4,18 / 4,58 GiB en `lm8-enc8`.
- GPU recomendadas: Apple Silicon con MLX (el autor reporta mediciones en Apple M5 Max de 128 GB). No se dispone de datos para GPU NVIDIA porque la conversion es exclusiva de MLX.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon y al menos ~6 GB de RAM libre para `lm8-enc16` (o ~3 GB para `lm4-enc8`).
- Opciones de despliegue: MLX (`mlx`, `mlx-lm`) mediante `atd_mlx.py`; CLI `infer.py`; API Python `MlxAtdSession`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 28,9 ms de mediana por chunk de 320 ms (p95 29,8 ms), RTF 0,090 en `lm8-enc16`; 27,5 ms y RTF 0,086 en `lm4-enc8`; 62,3 ms y RTF 0,195 en BF16. El checkpoint PyTorch original tarda ~126 ms y RTF 0,394.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nocooo/realtime1-mini-atd-mlx-8bit` (este) | 1.653.387.136 | 320 ms por chunk | 28,9 ms/chunk, RTF 0,090, paridad 133/133 | Fish Audio Community License v1.1 | Hugging Face, MLX |
| `fishaudio/realtime1-mini-atd` (upstream) | No disponible | 320 ms por chunk | ~126 ms/chunk en MPS FP32, RTF 0,394 | Fish Audio Community License v1.1 | Hugging Face, PyTorch |
| Variante MLX BF16 con poda de vocabulario | No disponible | 320 ms por chunk | 62,3 ms/chunk, RTF 0,195, paridad 133/133 | Fish Audio Community License v1.1 | Generada por `convert.py` |
| Variante MLX `lm4-enc8` | No disponible | 320 ms por chunk | 27,5 ms/chunk, RTF 0,086, error de logit 1,214 | Fish Audio Community License v1.1 | Generada por `convert.py` |

No se dispone de informacion sobre otros detectores de turno comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no es un lanzamiento de Fish Audio; el autor declara explicitamente "Not an official Fish Audio release".
- Licencia: Fish Audio Community License v1.1. La model card indica uso gratuito para investigacion y uso no comercial; las restricciones completas para uso comercial deben consultarse en `LICENSE` y `NOTICE`, que no se detallan en la informacion disponible.
- Especifico de Apple Silicon: depende de MLX y no funciona en GPU NVIDIA ni en CPU convencional sin re-conversion.
- No es un modelo generativo: solo predice clases de turno; no genera texto, codigo ni respuestas.
- Riesgo de alucinacion en el sentido de falsos positivos/negativos de fin de turno: el error maximo de logit de 0,165 en `lm8-enc16` y 1,214 en `lm4-enc8` puede traducirse en decisiones de turno erroneas en audio ruidoso o con solapamiento de hablantes.
- Dependencia de la calibracion mel: `mel_calibration.json` contiene los parametros STFT/log-mel; cambios en la extraccion de caracteristicas rompen la paridad.
- Contexto limitado a chunks de 320 ms con `preroll_chunks=4`; no se especifica una ventana de contexto mayor.
- Idiomas soportados no declarados: no hay garantia de comportamiento multilingue.
- Sin datos de sesgos conocidos ni de composicion del dataset de entrenamiento en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nocooo/realtime1-mini-atd-mlx-8bit
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-atd
- Licencia: `LICENSE` y `NOTICE` dentro del repositorio de Hugging Face
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
