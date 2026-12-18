# prithivMLmods/realtime1-mini-thinker-GGUF

## Resumen

realtime1-mini-thinker-GGUF es la distribucion en formato GGUF de Fish Audio Realtime1-Mini-Thinker, un modelo de razonamiento de audio a texto (speech-in, text-out) de 35.521.504.384 parametros (35B) con arquitectura Mixture-of-Experts y 3B parametros activos por token. Lo desarrolla Fish Audio y esta pensado como el nucleo de inteligencia de un agente de voz full-duplex (Realtime1-Mini), combinando un backbone de lenguaje hibrido Qwen3.5-35B-A3B con un codificador de audio causal en streaming de 32 capas derivado de Qwen3-Omni-30B-A3B-Captioner.

La relevancia de esta publicacion reside en que permite ejecutar localmente un modelo de razonamiento de audio de 35B con decodificacion especulativa integrada (Multi-Token Prediction, MTP) mediante llama.cpp. El modelo razona en bloques de etiquetas think antes de emitir respuestas habladas o llamadas a herramientas estructuradas, y alcanza un S2S Index de 84.9 en Artificial Analysis Speech-to-Speech v2.1 segun la model card. La ventana de contexto es de 262.144 tokens y los idiomas soportados son ingles y chino.

El repositorio ocupa 292,1 GB e incluye cuantizaciones desde BF16 (71,1 GB) hasta Q3_K_M (17,2 GB), ademas de una variante NVFP4 (24,2 GB) orientada a hardware NVIDIA Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con 40 capas (30 capas Gated DeltaNet de atencion lineal + 10 capas de atencion completa con gating), 256 expertos enrutados top-8 + 1 experto compartido, y cabeza MTP de 1 capa y 3 tokens; codificador de audio causal en streaming de 32 capas |
| Parametros totales | 35.521.504.384 (35B); 36B con el codificador de audio |
| Parametros activos | 3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, NVFP4, Q3_K_L, Q3_K_M, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Fish Audio Community License 1.1 |
| Formato de pesos | GGUF (distribucion de este repo) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

El backbone de lenguaje es Qwen/Qwen3.5-35B-A3B, un transformer hibrido que intercala 30 capas Gated DeltaNet de atencion lineal con 10 capas de atencion completa con gating. El bloque MoE emplea 256 expertos enrutados con seleccion top-8 mas un experto compartido, lo que reduce los parametros activos a 3B por token. El codificador de audio es causal y de 32 capas, convertido desde Qwen/Qwen3-Omni-30B-A3B-Captioner: procesa tramas log-mel a 16 kHz sobre una ventana pasada de aproximadamente 20 segundos a 13 tokens por segundo, sin transcripciones ASR intermedias. La cabeza Multi-Token Prediction (1 capa, 3 tokens) actua como mecanismo de decodificacion especulativa integrado en los pesos, de modo que no hace falta un modelo draft separado.

El entrenamiento segun la model card se estructuro en alineamiento causal del codificador, mid-training de audio-texto, SFT en dos etapas y GRPO sin KL en tres etapas sobre llamadas telefonicas simuladas con ruido a 8 kHz. El modelo razona dentro de bloques de etiquetas think antes de emitir respuestas habladas o llamadas a herramientas, y descarta los bloques de pensamiento de turnos previos para mantener compactas las sesiones largas. En produccion se combina con fishaudio/realtime1-mini-atd para deteccion de turno de 320 ms y un motor TTS en streaming.

## Capacidades

- Generacion de texto y razonamiento sobre entradas de audio (speech-in, text-out).
- Razonamiento explicito en bloques de etiquetas think antes de responder.
- Llamadas a herramientas y function calling estructurado.
- Agentes de voz full-duplex en combinacion con deteccion de turno y TTS en streaming.
- Comprension de audio en streaming causal con ventana pasada de ~20 s y 13 tokens/s.
- Razonamiento sobre audio (audio-reasoning) y tareas de transcripcion implicitas.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa integrada via Multi-Token Prediction (3 tokens por pasada).
- Soporte de cuantizacion NVFP4 para aceleradores NVIDIA Blackwell.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens y razonamiento previo a la respuesta, integrándose con deteccion de turno de 320 ms y TTS en streaming para una experiencia full-duplex.
- Telefonia y call centers: entrenado con GRPO sobre llamadas telefonicas simuladas a 8 kHz con ruido, es adecuado para entornos de audio degradado donde otros modelos de audio fallan.
- Asistentes locales con privacidad: la distribucion GGUF permite ejecutar el modelo en hardware propio via llama.cpp, manteniendo el audio del usuario en local.
- Automatizacion de tareas con tool calling: el modelo emite llamadas a herramientas estructuradas tras razonar, lo que permite integrarlo en flujos de reserva, consulta de datos o gestion de incidencias por voz.
- Transcripcion y resumen de reuniones: el codificador causal procesa audio en streaming y el modelo puede generar resumenes o extraer acciones sin pasar por un ASR intermedio.
- Evaluacion de investigacion en modelos de audio-lenguaje: util como baseline abierto para estudiar razonamiento sobre audio, MTP y cuantizacion en Blackwell.
- Despliegue en estaciones de trabajo con GPU Blackwell: la variante NVFP4 (24,2 GB) permite inferencia local de un modelo de 35B en RTX Pro 6000, RTX 50-series, B200 o B300.

## Benchmarks y rendimiento

Datos reportados en la model card (no se han publicado resultados adicionales en la informacion disponible):

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Speech-to-Speech v2.1 (S2S Index) | 84.9 |
| Big Bench Audio | 99.7 |
| tau-Voice 2.0 | 80.7 |
| Telecom | 95.3 |
| MMSU | 84.3 |
| MMAR | 72.0 |

Rendimiento de inferencia reportado: 77-85 ms de TTFT y 367 tokens/s con MTP en NVIDIA B200 usando SGLang-Omni.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: BF16 71,1 GB; Q8_0 37,8 GB; Q6_K 29,2 GB; Q5_K_M 25,4 GB; Q5_K_S 24,6 GB; NVFP4 24,2 GB; Q4_K_M 21,7 GB; Q4_K_S 20,4 GB; Q3_K_L 18,6 GB; Q3_K_M 17,2 GB. Hay que anadir overhead de contexto y del codificador de audio.
- GPU recomendadas: NVIDIA B200/B300 para el mejor rendimiento (367 tokens/s con MTP); RTX Pro 6000 y RTX 50-series para la variante NVFP4; A100/H100 para BF16 o cuantizaciones Q8/Q6.
- Cabe en GPU consumer: si, con cuantizaciones Q3/Q4 en GPUs de 24 GB (por ejemplo RTX 4090) siempre que se acepte la perdida de calidad y se gestione el contexto.
- Opciones de despliegue: llama.cpp (soporte en mainline), llama-cli, SGLang-Omni, runtime fish_omni (FishOmniModel) para el modelo base; no es compatible con transformers.AutoModel estandar.
- Latencia y throughput: 77-85 ms TTFT y 367 tokens/s con MTP en B200 segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Fish Audio Realtime1-Mini-Thinker (este) | 35B (3B activos) | 262.144 | Fish Audio Community License 1.1 | Audio-in/text-out, MTP, full-duplex |
| Qwen3.5-35B-A3B (backbone) | 35B (3B activos) | no disponible | no disponible | Solo texto, sin codificador de audio |
| Qwen3-Omni-30B-A3B-Captioner | 30B (3B activos) | no disponible | no disponible | Fuente del codificador de audio; multimodal |
| Modelos de voz abiertos comparables | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La model card indica que el modelo lidera frente a modelos abiertos comparables en MMSU (84.3) y MMAR (72.0), pero no se detallan los modelos concretos de la comparacion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el entrenamiento se realizo sobre llamadas telefonicas simuladas, lo que puede sesgar el dominio hacia ese tipo de audio.
- Riesgo de alucinacion: como todo modelo generativo con razonamiento en bloques think, puede producir contenido plausible pero incorrecto, especialmente en audio degradado o fuera de dominio.
- Limitaciones de contexto e idioma: solo ingles y chino; el codificador de audio usa una ventana pasada de ~20 s, por lo que no hay acceso a audio futuro en streaming.
- Restricciones de licencia: Fish Audio Community License 1.1 permite uso gratuito para investigacion, uso no comercial y entidades comerciales con ingresos anuales inferiores a 500.000 USD, excluyendo servicios alojados de terceros. Revisar el texto completo antes de uso comercial.
- Compatibilidad de runtime: requiere fish_omni (FishOmniModel) o SGLang-Omni para el modelo base; no funciona con transformers.AutoModel estandar. La distribucion GGUF esta soportada en llama.cpp mainline.
- Calidad de cuantizaciones bajas: Q3_K_M y Q3_K_L sacrifican calidad de forma apreciable; la model card recomienda Q4_K_M o superiores para uso general.
- NVFP4 solo es eficiente en hardware NVIDIA Blackwell (RTX Pro 6000, RTX 50-series, B200, B300); en otras GPUs puede no estar soportado por el motor de inferencia.
- El modelo descarta los bloques think de turnos previos, por lo que no conserva razonamiento historico completo en sesiones largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/realtime1-mini-thinker-GGUF
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-thinker/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo de deteccion de turno: fishaudio/realtime1-mini-atd (referenciado en la model card, sin URL directa proporcionada)
- Backbone de lenguaje: Qwen/Qwen3.5-35B-A3B (referenciado, sin URL directa proporcionada)
- Codificador de audio: Qwen/Qwen3-Omni-30B-A3B-Captioner (referenciado, sin URL directa proporcionada)
