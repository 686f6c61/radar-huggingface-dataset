# OpenExplorer/Fun-CosyVoice3-0.5B

## Resumen

Fun-CosyVoice3-0.5B en Horizon Matrix6P es un paquete de despliegue listo para produccion del modelo de sintesis de voz Fun-CosyVoice3-0.5B (version 2512) de FunAudioLLM, compilado por OpenExplorer para el acelerador BPU Horizon Matrix6P de Horizon Robotics. No es un modelo nuevo: es una adaptacion de inferencia del TTS original con pesos preempaquetados, cuantizacion W8A8 y W4A8, KV en int8, fusion de capas y pipeline completo ejecutado en BPU con 0 operadores de respaldo en CPU.

El modelo resuelve el problema de desplegar TTS de ultima generacion con clonacion de voz zero-shot en hardware embebido de automocion, sin GPU y con latencia de streaming baja. El pipeline cubre el frontend de extraccion fria de hablante (CAM++ + SpeechTokenizerV3 de 12 capas), el backbone Speech LM Qwen2-0.5B de 24 capas con cabecera SpeechHead, un DiT de Flow Matching de 22 capas en configuracion dual-stream C50/C24 y un vocoder HiFT en 3 fases, con 25 kernels HBM compilados con hbdk4 4.16.1.

Es relevante porque demuestra RTF por debajo de 1 (0,206 en modo rapido) y primer paquete de streaming de 144,5 ms en caliente sobre un SoC, con un servidor compatible con la API `/v1/audio/speech` de OpenAI. El tamaÃ±o base es de 0,5B parametros y el repo ocupa 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS hibrido: Speech LM Qwen2-0.5B (24 capas) + DiT Flow Matching (22 capas, C50/C24) + vocoder HiFT 3 fases + frontend CAM++ / SpeechTokenizerV3 (12 capas) |
| Parametros totales | 0.5B (según nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | KV probada hasta kv_len=1024 tokens; máximo documentado no disponible |
| Tipos de cuantizacion | W8A8 (precisión), W4A8 (velocidad), KV en int8 |
| Idiomas soportados | zh, en, ja, ko, de, es, fr, it, ru (demos y benchmark solo en zh/en) |
| Licencia | OpenExplorer-LLM (licencia "other" personalizada) |
| Formato de pesos | Pesos preempaquetados compilados para BPU (hbdk4 4.16.1); formato estándar safetensors/GGUF no disponible en este repo |

## Arquitectura y entrenamiento

La arquitectura es un pipeline completo de TTS en cascada optimizado para el SoC Horizon Matrix6P. El frontend de extraccion fria de hablante combina un codificador de hablante CAM++ con un SpeechTokenizerV3 de 12 capas y operaciones CPU de Fbank/Mel/FSQ, con un coste total medido de 7,28 ms para un WAV de 3,48 s. El backbone Speech LM es un Qwen2-0.5B de 24 capas con prefase prefill, decodificacion y SpeechHead, empaquetado en dos configuraciones: 3 superbloques de 8 capas en W4A8 o 24 capas individuales en W8A8. El generador de acustica es un DiT de Flow Matching de 22 capas con dos flujos configurables, C50 (baseline) y C24 (baja latencia). El vocoder final es un HiFT en tres fases que convierte la representacion acustica a audio a 24 kHz.

Todo el pipeline se ejecuta en BPU: 25 kernels HBM compilados con hbdk4 4.16.1, los 25 en HBM con 111,4 MiB en total, de los cuales 7 (21,6 MiB) pertenecen al frontend de extraccion fria y 18 (89,8 MiB) a LM, Flow y HiFT. Se usa SRAM L2M compartida de 12 MiB en chip y KV en int8 para reducir huella. No se documentan datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada; este repo es de despliegue sobre el modelo base FunAudioLLM/Fun-CosyVoice3-0.5B-2512, no un entrenamiento desde cero.

Las innovaciones tecnicas destacables son: fusion de capas (merge-layer) con preempaquetado de pesos, KV en int8, pipeline fusionado con 0 operadores de respaldo en CPU, decodificacion especulativa con verificacion S=4 (4x6L) que alcanza 1.037,7 tok/s de pico, y doble flujo C24+C50 que reduce el primer paquete de streaming a 0,38 s. Se miden tambien comparativas heterogeneas: cabecera en NEAON A78AE FP16 (244,08 TPS) y Mali-G78AE OpenCL FP16 (1,11 ms), ambas por detras de la fusion completa en BPU.

## Capacidades

- Sintesis de voz (TTS) en streaming y no streaming con pipeline end-to-end en BPU.
- Clonacion de voz zero-shot a partir de un WAV de referencia (extraction fria de hablante).
- Offline TTS de alta fidelidad a 24 kHz (documentado W8A8 como modo de precision).
- Modos de velocidad: W8A8 "sin perdida" (logit cosine 0,9846 vs FP32) y W4A8 "velocidad" (logit cosine 0,9060, Top-1 100%).
- Configuraciones de flujo C50 y C24+C50 para ajustar latencia de primera emision.
- Decodificacion especulativa con verificacion batch-4 (S=4 Verify) para maximizar throughput.
- Soporte multilingue de 9 idiomas (zh, en, ja, ko, de, es, fr, it, ru) segun la model card; validacion medida solo en chino e ingles.
- Servidor web de demostracion con interfaz de audio y API compatible OpenAI `/v1/audio/speech`.
- Incluye 20 audios de demostracion a 24 kHz (zh y en) generados con la receta cuantizada.
- No se documentan capacidad de vision, audio-a-audio, tool calling ni agentes; este modelo es exclusivamente TTS.

## Casos de uso

- Asistentes de voz embebidos en vehiculo: el modelo ejecuta el pipeline completo en BPU con primer paquete de 144,5 ms (W4A8, C24+C50) y RTF 0,216, lo que permite respuestas habladas en tiempo real sin depender de nube ni GPU.
- Clonacion de voz de conductores o clientes: el frontend de extraccion fria procesa una referencia de 3,48 s en 7,28 ms y permite personalizar la voz del asistente sin reentrenamiento.
- Advertencias y navegacion en tiempo real: el streaming con C24 reduce el primer paquete a 0,38 s, adecuado para prompts dinamicos de navegacion o alertas de seguridad.
- Atencion al cliente automatizada en kioscos o terminales: el servidor OpenAI-compatible permite integrar el TTS en backends existentes que ya hablan con la API de OpenAI, con 9 idiomas configurados.
- Audiolibros y locucion multilingue: con 0,5B parametros y W8A8 se obtienen CER de 5,31% en chino y WER de 2,91% en ingles medidos con Whisper-large-v3, suficiente para narracion pregrabada de calidad aceptable en zarre de corcho.
- Sistemas de anuncios publicos y megafonia: el pipeline cabe en 111,4 MiB de HBM totales y puede ejecutarse en un SoC de bajo consumo, lo que reduce coste y huella energetica frente a soluciones con GPU.
- Investigacion en TTS embebido y cuantizacion: el repo expone benchmarks reproducibles (`sh bench.sh`) con comparativas W4A8/W8A8, heterogeneas con NEAON y Mali, y escalado por longitud de contexto (pos 33 a 900), utiles para evaluar compromisos precision-latencia.

## Benchmarks y rendimiento

Los datos proporcionados son mediciones en placa real del despliegue, no benchmarks academicos comparativos; no hay datos de MMLU, HumanEval ni GSM8K (no aplican a un modelo TTS).

| Configuracion (20 ejemplos zh/en) | Primer chunk | Duracion media | TTFT warm / cold (con CPU) | RTF warm / cold | Similitud de voz (spk_cos) | ASR Whisper-large-v3 |
|---|---:|---:|---:|---:|---:|---:|
| Baseline C50 (W8A8 sin perdida) | 0,90 s | 127,4 tok / 5,10 s | 230,8 / 238,4 ms | 0,233 / 0,234 | 0,7906 | CER 5,31% (zh, FP32 2,86%); WER 2,91% (en) |
| Doble flujo C24+C50 (W8A8) | 0,38 s | 5,10 s | 158,2 / 165,8 ms | 0,244 / 0,246 | 0,7906 | igual |
| Baseline C50 (W4A8 LM) | 0,90 s | 5,10 s | 204,0 / 211,6 ms | 0,206 / 0,207 | W4 LM Cos 0,906 | no medido |
| Doble flujo C24+C50 (W4A8 LM) | 0,38 s | 5,10 s | 144,5 / 152,2 ms | 0,216 / 0,217 | W4 LM Cos 0,906 | no medido |

| Backbone Speech LM | Precision | Logit cosine vs FP32 | Tamaño HBM | Prefill S=256 | BPU puro (24L+Head) | E2E Decode |
|---|---|---:|---:|---:|---:|---:|
| 3x8L Superblock + BPU Head | W4A8 | 0,9060 (Top-1 100%) | 4,17 + 6,22 MiB | 7,92 ms (32.320 tok/s) | 3,56 ms (280,8 TPS) | 274,89 TPS (3,64 ms/tok) |
| S=4 Verify (4x6L) | W4A8 | 0,9060 | 3,68 MiB | 7,92 ms | 3,85 ms / 4 tok | 1.037,7 tok/s (pico) |
| 24x1L Fused + BPU Head | W8A8 | 0,9846 (Top-1 100%) | 0,61 + 6,22 MiB | 7,92 ms | 4,59 ms (217,9 TPS) | 214,14 TPS (4,67 ms/tok) |
| 4x6L BPU + A78AE NEAON FP16 Head | W4A8+FP16 | 0,9060 | 3,16 MiB | 7,92 ms | 3,60 ms (24L) | 244,08 TPS (Head 0,30 ms) |
| Mali-G78AE OpenCL FP16 Head | FP16 | no disponible | no disponible | no disponible | no disponible | Head 1,11 ms (E2E 1,26 ms) |

| Escalado por contexto (W4A8 3x8L, kv_len=1024) | Prep (ms) | BPU puro 24L+Head (ms) | KV Shift (ms) | Argmax (ms) | E2E (ms/tok) | E2E TPS |
|---:|---:|---:|---:|---:|---:|---:|
| pos 33 (prompt zh) | 0,004 | 3,561 | 0,064 | 0,009 | 3,638 | 274,89 |
| pos 256 | 0,005 | 3,654 | 0,168 | 0,011 | 3,837 | 260,59 |
| pos 512 | 0,004 | 3,584 | 0,240 | 0,009 | 3,837 | 260,61 |
| pos 900 (casi ventana completa) | 0,004 | 3,585 | 0,388 | 0,010 | 3,987 | 250,79 |

Memoria: pesos preempaquetados del Speech LM ocupan 181,73 MB de DDR en W4A8 (3x8L) y 352,35 MB en W8A8 (24x1L); los 25 kernels HBM suman 111,4 MiB; SRAM L2M compartida de 12 MiB.

## Requisitos de hardware

- Hardware objetivo: SoC Horizon Matrix6P con acelerador BPU (Zenith/J6P), compilado con hbdk4 4.16.1; no se documenta ejecucion en GPU ni CPU en este repo.
- Huella de memoria en BPU: 111,4 MiB en 25 kernels HBM (21,6 MiB para el frontend de extraccion fria + 89,8 MiB para LM, Flow y HiFT), mas 181,73 MB (W4A8) o 352,35 MB (W8A8) de pesos DDR para el Speech LM y 12 MiB de SRAM L2M.
- GPU recomendadas: no disponible (el paquete es especifico para BPU Horizon Matrix6P; no hay version GPU en este repositorio).
- Compatibilidad con GPU de consumo: no disponible; en GPU consumer se deberia usar el modelo base FunAudioLLM/Fun-CosyVoice3-0.5B-2512, no estos pesos compilados.
- Opciones de despliegue: servidor web de demostracion integrado con API compatible OpenAI `/v1/audio/speech`; scripts `bench.sh` para reproduccion de benchmarks; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en este repo.
- Latencia y throughput estimados: RTF 0,206-0,246; TTFT 144,5-238,4 ms; primer chunk 0,38 s (C24+C50) o 0,90 s (C50); decodificacion del Speech LM 274,89 TPS en W4A8 y 214,14 TPS en W8A8; pico de 1.037,7 tok/s con S=4 Verify; prefill de 32.320 tok/s con S=256.

## Comparativa con modelos similares

No hay modelos comparables con despliegue BPU documentado en la informacion proporcionada. La unica referencia directa es el modelo base sin cuantizar, del que estos pesos derivan.

| Modelo | Parametros | Contexto | Primer paquete / RTF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenExplorer/Fun-CosyVoice3-0.5B (Matrix6P) | 0.5B | KV hasta 1024 | 144,5 ms / RTF 0,206 (W4A8) | openexplorer-llm | Repo Hugging Face, pesos preempaquetados BPU |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 | 0.5B (según nombre) | no disponible | no disponible (sin benchmarks en la info) | no disponible | Repo base en Hugging Face |
| Otras alternativas TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete esta compilado especificamente para Horizon Matrix6P (BPU, hbdk4 4.16.1); no es portable a GPU, CPU ni aceleradores de otros fabricantes.
- La validacion de calidad se limita a chino e ingles; los otros 7 idiomas declarados (ja, ko, de, es, fr, it, ru) no tienen metricas de CER/WER publicadas en esta ficha.
- El modo W4A8 tiene logit cosine de 0,9060 frente a FP32; para produccion sensible a calidad se recomienda W8A8 (logit cosine 0,9846).
- No se documenta el dataset de entrenamiento, datos de sesgo, tasas de alucinacion ni comportamiento ante texto fuera de dominio; el riesgo de artefactos acusticos o pronunciacion incorrecta no esta cuantificado.
- La licencia `openexplorer-llm` es "other" y no se detallan aqui sus terminos; hay que revisar el fichero LICENSE del repositorio antes de uso comercial.
- El repo indica 0 descargas y 1 like al momento de la ficha; se trata de una publicacion muy reciente (28-30 de diciembre de 2026) y poco validada por la comunidad.
- La clonacion de voz tiene implicaciones legales y eticas (suplantacion, consentimiento); el despliegue en produccion debe incorporar consentimiento explicito y medidas contra misuse.
- La longitud de contexto documentada llega a kv_len=1024; no se especifica el maximo real ni el comportamiento fuera de ese rango.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenExplorer/Fun-CosyVoice3-0.5B
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Audios de demostracion (rutas dentro del repo): `Matrix6P/demo_wavs/` (zh_01, zh_03, zh_04, en_01, en_03, en_05, entre otros)
- Script de benchmark: `Matrix6P/bench.sh` (dentro del repositorio)
- Licencia: `LICENSE` en el repositorio de Hugging Face
