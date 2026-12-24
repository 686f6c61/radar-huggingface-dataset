# tanp21/zac2026-lifemate-phamily-models

## Resumen

LifeMate es un conjunto de pesos fine-tuneados para un agente de voz 100 % offline en vietnamita, desarrollado por el usuario tanp21 para el Zalo AI Challenge 2026 ("LifeMate — Agentic AI That Turns Your Voice Into Action"). El sistema transcribe una peticion hablada mediante dos modelos ASR (PhoWhisper-large con LoRA y gipformer1.5-68M-rnnt fine-tuneado) y la procesa con un LLM agente de 4,21B parametros basado en Qwen/Qwen3.5-4B, que ejecuta llamadas a herramientas (tool calling) de las apps instaladas hasta completar la tarea, pedir informacion faltante o rechazar la peticion.

La relevancia actual del modelo radica en su enfoque de despliegue totalmente offline (decodificacion greedy, seed 0, una sola GPU de 24 GB) y en el uso de una "sopa ponderada" de adaptadores LoRA (W7) que combina cuatro mezclas SFT entrenadas desde la misma base. El conjunto completo suma 5.815.624.007 parametros y se distribuye bajo licencia Apache-2.0, con contextos de 16.384 tokens para el LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer denso con proyecciones Gated-DeltaNet (Qwen3.5-4B) + adaptadores LoRA r32/α64; ASR 1 basado en Whisper (PhoWhisper-large) con LoRA; ASR 2 RNN-T (gipformer 68M) fine-tuneado y exportado a ONNX |
| Parametros totales | 5.815.624.007 en el sistema completo (LLM 4.205.751.296, ASR 1 1.543.304.960, ASR 2 66.567.751) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (LLM) |
| Tipos de cuantizacion | no disponible (pesos en bf16 para el LLM y fp16 para el ASR; sin variantes cuantizadas publicadas) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT y pesos mergeados), ONNX (encoder, decoder, joiner y tokens.txt del gipformer) |

## Arquitectura y entrenamiento

El pipeline combina tres modelos. El LLM es Qwen/Qwen3.5-4B (revision 851bf6e) con cuatro adaptadores LoRA r32/α64 entrenados sobre las proyecciones de atencion, MLP y Gated-DeltaNet. Los deltas LoRA se combinan en fp32 con pesos 0.2, 0.5, 0.15 y 0.15 respectivamente (sopa ponderada W7) y se fusionan con la base en bf16; el resultado es un unico modelo sin ensamblado en inferencia. El ASR 1 es PhoWhisper-large (revision b9136a4) con LoRA r32/α64 en q, k, v, out_proj, fc1 y fc2. El ASR 2 es gipformer1.5-68M-rnnt (revision dd9227d) fine-tuneado de extremo a extremo.

El LLM se entreno con cuatro mezclas SFT de entre 10.400 y 12.100 conversaciones y 59-70 millones de tokens cada una, combinando muestras train del organizador (texto gold mas transcripciones ASR cross-fit) y escenarios sinteticos etiquetados por codigo con ruido ASR y round trip de VieNeu-TTS. Receta: bf16, 1 epoca, learning rate 1e-4, batch global 16, seed 0 y 650-754 actualizaciones en 1 GPU. El LoRA de PhoWhisper uso todos los turnos de usuario reales del train, fp16, 2 epocas, lr 2e-4, batch 8. El gipformer se entreno con los turnos de usuario x3 mas 27.707 clips sinteticos de VieNeu-TTS (41,8 h), AdamW a 5e-5, 3 epocas, fp16, seed 43. El sistema obtuvo 70.22 en el leaderboard publico.

## Capacidades

- Transcripcion de voz en vietnamita con doble ASR (PhoWhisper-large con LoRA y gipformer 68M) y re-decodificacion en vivo con prompt de contexto consciente del historial.
- Generacion de texto y razonamiento en vietnamita mediante Qwen3.5-4B.
- Tool calling y function calling: el agente invoca las herramientas JSON-schema de las apps instaladas hasta completar la tarea.
- Gestion de informacion faltante mediante la herramienta `sys.ask_missing_info`.
- Razonamiento multi-paso orientado a agentes, con prompt v4, historial y contexto de usuario.
- Despliegue offline completo (sin llamadas externas) en una GPU de 24 GB.
- Combinacion determinista de adaptadores mediante model soup (W7).

## Casos de uso

- Asistente de voz offline en movil o dispositivos edge: el pipeline ASR + LLM se ejecuta en una GPU de 24 GB sin red, adecuado para escenarios de privacidad donde la peticion hablada no puede salir del dispositivo.
- Atencion al cliente en vietnamita: el agente mantiene conversaciones multi-turno con 16.384 tokens de contexto y llama a herramientas de las apps instaladas para resolver peticiones reales.
- Automatizacion de tareas personales por voz: el LLM invoca funciones de apps instaladas (calendario, mensajeria, reservas) hasta completar el flujo, o solicita datos faltantes con `sys.ask_missing_info`.
- Integracion en entornos de agentes empresariales: el soporte de function calling con esquemas JSON permite conectarlo a APIs internas mediante el entorno de herramientas `zaic_tools`.
- Sistemas de dictado y transcripcion vietnamita: PhoWhisper-large con LoRA y gipformer 68M ofrecen dos transcripciones que se contrastan cuando las palabras difieren, util para entornos ruidosos.
- Evaluacion y reproduccion de resultados del Zalo AI Challenge 2026: el repositorio incluye scripts de merge y checksums SHA256 que permiten reconstruir exactamente el modelo enviado en el Docker (verificado en dos maquinas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato publico es la posicion en el leaderboard del Zalo AI Challenge 2026: **70.22** con la sopa ponderada W7.

## Requisitos de hardware

- VRAM estimada: el sistema se ejecuta en una GPU de 24 GB con pesos en bf16 (LLM) y fp16 (ASR); el repositorio ocupa 6,7 GB.
- GPU recomendadas: una GPU de 24 GB (clase RTX 4090 o A10G) es el entorno de referencia; para el LLM de 4,21B en bf16 se estiman ~9-10 GB de VRAM solo para pesos mas overhead de contexto.
- Cabe en GPU consumer: si, en GPUs de 24 GB; el sistema completo (5,82B) requiere gestion de memoria combinada.
- Opciones de despliegue: merge de adaptadores LoRA con los scripts del autor (`merge_lora.py`, `stream_soup.py`, `merge_whisper_lora.py`), exportacion ONNX del gipformer compatible con sherpa-onnx, y despliegue en Docker (imagen del autor).
- Latencia y throughput: no disponible; el pipeline usa decodificacion greedy, seed 0 y re-decodificacion en vivo del ASR, lo que implica coste adicional por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LifeMate (este) | 5,82B totales (LLM 4,21B + ASR) | 16.384 tokens | Agente de voz offline en vietnamita con tool calling | Apache-2.0 | Hugging Face + Docker |
| Qwen/Qwen3.5-4B (base) | 4,21B | 16.384 tokens (segun model card) | LLM general multilingue | Apache-2.0 | Hugging Face |
| vinai/PhoWhisper-large | 1,54B | no aplica | ASR vietnamita | BSD-3-Clause | Hugging Face |
| g-group-ai-lab/gipformer1.5-68M-rnnt | 66,6M | no aplica | ASR RNN-T ligero | MIT | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado exclusivamente con datos del Zalo AI Challenge 2026, el dominio cubierto puede ser limitado.
- Riesgo de alucinacion: como cualquier LLM de 4B, el agente puede generar llamadas a herramientas incorrectas o respuestas erroneas; el uso de decodificacion greedy mitiga la variabilidad pero no elimina el error.
- Limitacion de idioma: el modelo solo soporta vietnamita (vi); no se garantiza rendimiento en otros idiomas.
- Limite de contexto: 16.384 tokens en el LLM; historiales largos de conversacion o multiples apps pueden agotar el contexto.
- Licencia: el conjunto esta bajo Apache-2.0, pero cada componente base tiene su propia licencia (BSD-3-Clause para PhoWhisper, MIT para gipformer); el uso comercial debe respetar todas.
- Caveat de produccion: los pesos son byte-identicos a los de entrenamiento; solo `adapter_config.json` y la card PEFT fueron editados para la subida, por lo que la reproducibilidad depende de usar las revisiones exactas de los modelos base.
- Despliegue: requiere scripts propios de merge para reconstruir los pesos finales; no hay variantes cuantizadas publicadas que reduzcan los requisitos de 24 GB.

## Enlaces

- Hugging Face: https://huggingface.co/tanp21/zac2026-lifemate-phamily-models
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base ASR 1: https://huggingface.co/vinai/PhoWhisper-large
- Modelo base ASR 2: https://huggingface.co/g-group-ai-lab/gipformer1.5-68M-rnnt
- Dataset SFT: https://huggingface.co/datasets/tanp21/zac2026-lifemate-sft
