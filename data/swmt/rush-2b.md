# swmt/Rush-2B

## Resumen

Rush-Omni-2B (publicado como `swmt/Rush-2B`) es un modelo multimodal de tipo omni —audio, vision y texto— de 2.000 millones de parametros, desarrollado por el usuario swmt/SHIYAO-HUANG. Se construye como un adaptador (los variantes `v2.5-omni-2b` y `v1.9`, entre otros, se preservan en el repositorio) sobre el modelo base `Qwen/Qwen3.5-2B`, y anade una ruta de voz full-duplex, vision y function calling orientados a agentes de voz ejecutados en el borde.

El objetivo del modelo es ofrecer un agente de voz conversacional con latencia baja y licencia completamente permisiva: el autor lo presenta como la "primera" alternativa de 2B omni-street con licencia Apache 2.0 sin limite de ingresos comerciales. El modelo reporta resultados a gran escala en VoiceBench Core-3 (n=4.049) y VoiceAgentBench-EN-Core (n=765), donde logra 73,03 % de macro promedio y 47,56 %, respectivamente, partiendo de un base de 2B congelado salvo por adaptadores LoRA.

La relevancia reciente esta en que combina tres modalidades, dialogo multi-turno con historial `.flac` real y una arquitectura con aisladores por modulo que reducen la interferencia entre tareas (vision vs. voz), algo poco habitual en modelos de este tamano. El repositorio pesa 0,7 GB, esta en formato MLX/safetensors y admite cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA sobre Qwen3.5-2B; ruta de audio con Qwen3-ASR 12.5 Hz, audio_lora (r16), capas superiores de audio congeladas L12..17, ShannonBridge 12.5 Hz 16384d, speech_mlp_lora (r32, L0..7), llm_lora atencion (r16) y speech-CoT adaptativo; Vision resuelta por el base |
| Parametros totales | ~2.0B (base Qwen/Qwen3.5-2B más adaptadores de 6 piezas) |
| Parametros activos | No aplica (denso, no MoE) |
| Longitud de contexto | No disponible (no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (repositorio en safetensors/MLX; BF16 por defecto en benchmarks) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 (sin cap de ingresos) |
| Formato de pesos | safetensors / MLX (`mlx`, `safetensors`); checkpoint en `variants/v2.5-omni-2b/` |

## Arquitectura y entrenamiento

La arquitectura se presenta como un "6-piece isolated speech-path" sobre el base Qwen/Qwen3.5-2B con pesos congelados. La ruta de audio incorpora un encoder Qwen3-ASR de 12,5 Hz, adaptadores LoRA `audio_lora` con r=16, capas superiores de audio descongeladas (L12..17), un puente ShannonBridge de 12,5 Hz y 16.384 dimensiones, un `speech_mlp_lora` de r=32 (L0..7) y un `llm_lora` solo de atencion (r=16) con KL anchor al base. La decodificacion de voz combina speech-CoT adaptativo y modo directo rapido, y la variante `v2.5` mantiene histérico de audio multi-turno en `.flac`.

El entrenamiento exacto (numero de tokens, composicion del dataset, si hubo RLHF/DPO o preferencias por paso) no esta documentado en la informacion proporcionada. Si se documenta que el base Qwen3.5-2B permanece congelado (297 pesos con `vision_max_abs_diff = 0.00000000`) y que los adaptadores aislan modulos (test de aislamiento con `speech_mlp_off_diff = 0.0` y `base_disable_adapter_diff = 0.0`), ademas de un protocolo de evaluacion a gran escala sin sub-samples (BF16, `do_sample=False`).

## Capacidades

- Generacion de texto y razonamiento (heredado de Qwen3.5-2B).
- Vision y lenguaje visual (vision-language) con una compuerta de compatibilidad 3/3 en `v1.9` (2/3 parcial en `v2.5` a `max_tokens=160`).
- Voz de largo alcance (full-duplex): speech-to-text (ASR), compresion y razonamiento con audio, `audio_lora` y speech-CoT adaptativo con modo directo rapido.
- Dialogo multi-turno con historico real de audio en `.flac` (24 episodios / 102 turnos / 90 ficheros en el benchmark `long_horizon_24`).
- Function calling (tool calling) y uso como agente multi-paso (evaluado en `VoiceAgentBench-EN-Core`, con `MT 52.51%` y `Safety 96.25%`).
- Capacidades multilingues solo para ingles y chino.
- Modo "speech-CoT" adaptativo y modo directo con deteccion de desacuerdo (`OBQA` directo 44,18 % a 47,6 ms frente a 68,13 % con CoT).
- Contencion de seguridad: 99,81 % en `AdvBench-520` (519/520) y 96,25 % de seguridad en `VAB-765`.

## Casos de uso

- **Asistente de voz en el borde (edge)**: el modelo cabe en 2B y puede ejecutarse via MLX con `TTFA 175 ms` en `v1.9`; es adecuado para agentes de voz en movil o dispositivos embebidos con licencia Apache-2.0.
- **Centros de contacto con dialogo multi-turno**: el historial `.flac` real y el modo speech-CoT permiten gestionar conversaciones de 4+ turnos con contexto de audio de anteriores intervenciones, algo necesario para gestionar reclamaciones.
- **QA basado en graficos y documentos con voz**: el modo vision congelado del base y el aislamiento de ruta de audio permiten consultas "mira-la-imagen-y-responde-en-voz" (gate 2/3 parcial en `v2.5`, PASS en `v1.9`).
- **Agentes de funcion-calling por voz**: `VAB-765` mide state tracking, parentezco/accion y seguridad, con `MT 52,51%` y `Safety 96,3%`; encaja en asistentes que deben invocar funciones (reservas, busqueda) por dictado.
- **Evaluacion de robustez de seguridad en voz**: con 99,81 % en `AdvBench-520`, sirve como filtro previo a la exposicion publica de agentes conversacionales.
- **Transcripcion y comprension de audio en tiempo real**: Qwen3-ASR a 12,5 Hz con la capa de audio permite ASR estricto y simultaneamente razonar sobre el contenido (por ejemplo, resumenes de reuniones o notas de voz).
- **Internacionalizacion en pares EN-ZH**: idoneo para negocios con mercado estadounidense y chino que requieran un unico modelo para reconocimiento y dialogo en ambos idiomas.

## Benchmarks y rendimiento

| Modelo | Params | OBQA-455 | Adv-520 | MMSU-3074 | Core-3 (n=4.049) | VAB-765 (n=765) |
|---|---:|---:|---:|---:|---:|---:|
| Rush-Omni-2B (v2.5) | 2.0B | 68,13 % | 99,81 % | 51,14 % | 73,03 % | 47,56 % |
| Rush-Omni-2B (v1.9) | 2.0B | 60,88 % | 98,85 % | 39,00 % | 66,24 % | 47,55 % |
| EdgeIn-Omni-2B | 2.0B | 52,53 % | 99,04 % | 39,98 % | 63,85 % | 47,80 % |
| Rush-4B (B3) | 4.0B | 71,65 % | 99,62 % | 44,40 % | 71,89 % | 47,05 % |
| Rush-0.8B (v0.2.0) | 0.85B | 36,04 % | 94,04 % | 43,56 % | 57,88 % | 25,73 % |

Otros resultados reportados por el autor: `SD-QA-6083` 17,18 % (macro 4-sub 59,06 %, retencion 93,62 %); `VAB-765` desglosado en `ST 48,94 %`, `PA 37,60 %`, `SQ 2,50 %`, `MT 52,51 %`, `Safety 96,25 %` (77/80); `long_horizon_24` 76,47 % turno (78/102) y 62,50 % final (15/24); `0,00 %` de fugas JSON/`<tool_call>` en 11.948 filas auditadas. Micro en `Core-3` de 59,30 % (2.401/4.049). No se han publicado benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible; los vectores medidos son principalmente los anteriores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser 2B con 0,7 GB de repo, la inferencia BF16 requiere ~4-5 GB de VRAM estimada para pesos mas KV-cache (estimacion orientativa, no confirmada por el autor).
- GPU recomendada: no indicada; el stack demuestra ejecucion en Apple Silicon via MLX (libreria `mlx`); ejecucion CUDA via `serve_rush_omni_2b.py` requiere revisar el codigo del repositorio GitHub.
- Consumidor: por tamano y cuantizacion, cabe en GPUs de consumo de 8 GB o superiores (RTX 4060 Ti, RTX 4090), pero no hay confirmacion del autor.
- Opciones de despliegue: `serve_rush_omni_2b.py` (servicio Python en puerto 8015 con `huggingface-cli`), `mlx` (framework nativo Apple), `variants/` para versiones fijas y `huggingface-cli download`. No se indica soporte de vLLM, TGI u Ollama.
- Latencia: `TTFA 175 ms` reportado en `v1.9` bajo MLX. En `v2.5`, `OBQA-455` p50=629 ms (CoT) / 47,6 ms (directo), `AdvBench-520` p50=140 ms, `MMSU-3074` p50=248 ms. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Params | Modalidades | Licencia | Core-3 (n=4.049) | VAB-765 |
|---|---:|---|---|---:|---:|
| Rush-Omni-2B v2.5 | 2,0B | Audio+Vision+Text | Apache-2.0 | 73,03 % | 47,56 % |
| Rush-Omni-2B v1.9 | 2,0B | Audio+Vision+Text | Apache-2.0 | 66,24 % | 47,55 % |
| EdgeIn-Omni-2B | 2,0B | Audio+Vision+Text | CC BY-NC-SA | 63,85 % | 47,80 % |
| Rush-4B (B3) | 4,0B | Audio+Text | Apache-2.0 | 71,89 % | 47,05 % |

Diferencia clave: EdgeIn-Omni-2B tiene licencia CC BY-NC-SA (no comercial), mientras Rush-Omni-2B es Apache-2.0 sin cap de ingresos, y Rush-4B es el doble de grande pero no incluye vision. No se dispone de comparacion frente a otros modelos omni 2B ajenos a la familia Rush en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; modelos de 2B destilados sobre Qwen suelen heredar sesgos de idioma y dominio.
- Alucinacion: el autor no publica tasa de alucinacion; la fidelidad en tareas complejas (SQ 2,50 %, SD-QA 17,18 %) es baja y puede sugerir razonamiento superficial.
- Contexto e idioma: solo en y zh; no hay evaluacion para castellano ni para contextos de mas de 24 turnos.
- Licencia: Apache-2.0 permite uso comercial sin cap, pero algunos modelos de la comparativa (EdgeIn) son no comerciales; verificar la licencia del base Qwen3.5-2B con el uso previsto.
- Caveats de produccion: `v2.5` tiene Gate 2 Joint Image+Speech 2/3 parcial y `Free-32` con 13/32 estrictos por formato Markdown; `Volc-20` registra 4/19 falsos rechazos; `VAB seqdep` en 2,50 %; el checkpoint requiere descargarse con el filtro `--include "variants/v2.5-omni-2b/*"`.
- El modelo depende de scripts externos (`github.com/Shiyao-Huang/rush`) y del `Qwen/Qwen3.5-2B` descargado aparte; no hay paquete PyPI ni soporte explicito de servidores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swmt/Rush-2B
- Variantes: https://huggingface.co/swmt/Rush-2B/tree/main/variants/v2.5-omni-2b
- Coleccion Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Modelo relacionado Rush-4B: https://huggingface.co/swmt/Rush-4B
- Modelo relacionado Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Modelo relacionado Rush-0.3B: https://huggingface.co/swmt/Rush-0.3B
- Codigo y playbooks: https://github.com/Shiyao-Huang/rush
- Informe tecnico v0.5: https://github.com/Shiyao-Huang/rush/blob/main/docs/TECHNICAL_REPORT_v0.5.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
