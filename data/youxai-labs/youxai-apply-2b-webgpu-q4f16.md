# YouxAI-Labs/youxai-apply-2b-webgpu-q4f16

## Resumen
YouxAI-Apply-2B WebGPU Q4F16 (internamente `g32-d8-v140k`) es un ajuste fino de Qwen/Qwen3.5-2B realizado por YouxAI Labs, cuantizado a 4 bits con GPTQ y empaquetado en un formato propio (`purrview-g32`) para ejecutarse de forma nativa en WebGPU dentro de Chrome sin WASM. El modelo está especializado en tareas de flujo de trabajo de candidatura laboral: personalización de currículums, mensajes a reclutadores, análisis de brechas frente a una oferta (`jd_gap_json`), preguntas de cribado y generación de formularios ATS en JSON.

Su relevancia radica en combinar un modelo base de 2B con cuantización agresiva (grupo 32 simétrico, `down_proj` a 8 bits y vocabulario recortado a 140.189 tokens) y decodificación especulativa mediante dos borradores incluidos (EAGLE y MTP). El resultado es un artefacto de 1,087 GB de pesos que cabe en memoria de navegador y mantiene una calidad de referencia competitiva con el base en BF16 en benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B), con soporte de Multi-Token Prediction (MTP) |
| Parametros totales | Nombre comercial 2B; recuento exacto no disponible (el conteo de parametros del Hub esta sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit GPTQ simetrico grupo 32 (`g32`) con `down_proj` a 8 bits; `embed_tokens` a 4 bits con pesos atados; vocabulario recortado a 140.189 tokens |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (formato interno `purrview-g32`); borradores EAGLE (`.eagl1`) y MTP (`safetensors`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA sobre tareas de aplicacion laboral, segun la evaluacion de dominio `YouxAI-Apply-Bench` (120 tareas de flujo de trabajo y 80 de guardrails generales). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La innovacion tecnica principal es el pipeline de cuantizacion y despliegue: GPTQ de 4 bits con grupo 32, `down_proj` en 8 bits, vocabulario recortado y dos borradores de decodificacion especulativa empaquetados junto a los pesos (uno EAGLE de 27,19 MB y otro MTP de 34,52 MB). El autor documenta una auditoria de cuatro brazos (base BF16, base 4-bit, ajuste BF16 y ajuste 4-bit) para medir por separado el olvido del ajuste y el coste de cuantizacion; los pesos 4-bit evaluados en los benchmarks publicos son recalibraciones de vocabulario completo (248.320 tokens), no el binario recortado subido al Hub.

## Capacidades
- Generacion de texto en ingles con foco en tareas de candidatura laboral.
- Personalizacion de curriculums (`resume_tailoring`) y redaccion de mensajes a reclutadores (`recruiter_outreach`).
- Analisis de brechas entre curriculum y oferta de empleo con salida JSON (`jd_gap_json`).
- Generacion de formularios ATS en JSON (`ats_form_json`) y respuestas de cribado (`screening_qa`).
- Comportamiento orientado a evitar alucinaciones (`anti_hallucination`) como objetivo explicito del ajuste.
- Decodificacion especulativa nativa mediante EAGLE y MTP, pensada para acelerar la inferencia en WebGPU.
- Ejecucion en navegador con WebGPU sin WASM (`youxai-webgpu`).
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento en la informacion disponible.

## Casos de uso
- Personalizacion de curriculums en el navegador: el modelo reescribe un CV para alinearlo con una oferta concreta; el ajuste especifico y la ventana de ejecucion en cliente permiten procesar datos personales sin enviarlos a un servidor.
- Redaccion de mensajes a reclutadores: genera correos y mensajes breves adaptados al puesto, tarea en la que el ajuste obtiene 85% frente al 25% del base en la evaluacion del autor.
- Extraccion de brechas en JSON: dada una oferta y un CV, devuelve un JSON estructurado con requisitos cubiertos y ausentes, util para integrarlo en un ATS o en una extension de navegador.
- Relleno de formularios ATS: produce JSON compatible con formularios de aplicacion, lo que permite automatizar portales de empleo desde el propio navegador.
- Preguntas de cribado: responde cuestionarios de preseleccion de forma coherente con el perfil del candidato, con 70% de acierto en la evaluacion del autor.
- Asistente de guardrails en producto: con 80% en tareas generales de guardrail, puede usarse como filtro o asistente de bajo coste en cliente para validar respuestas antes de mostrarlas.
- Prototipado de extensiones Chrome: al ejecutarse en WebGPU sin WASM, sirve para demos y extensiones que necesiten inferencia local sin backend.

## Benchmarks y rendimiento
Evaluacion de dominio `YouxAI-Apply-Bench` (200 items, 4 bits, pesos `g32-v140k`):

| Categoria (n=20) | Base Qwen3.5-2B Q4 | Bonsai-2-4B Q2_0 | Bonsai-2.5-27B Q2_0 | YouxAI-Apply-2B 4-bit |
|---|---:|---:|---:|---:|
| `resume_tailoring` | 15,0% | 40,0% | 65,0% | 100,0% |
| `anti_hallucination` | 30,0% | 85,0% | 80,0% | 95,0% |
| `recruiter_outreach` | 25,0% | 30,0% | 20,0% | 85,0% |
| `jd_gap_json` | 0,0% | 0,0% | 5,0% | 70,0% |
| `screening_qa` | 50,0% | 25,0% | 30,0% | 70,0% |
| `ats_form_json` | 10,0% | 15,0% | 60,0% | 65,0% |
| Subtotal YouxAI (/120) | 21,7% | 32,5% | 43,3% | 80,8% |
| Guardrails generales (/80) | 83,8% | 91,2% | 95,0% | 80,0% |
| Total (/200) | 46,5% | 56,0% | 64,0% | 80,5% |

Benchmarks publicos (auditoria de cuatro brazos; las columnas 4-bit usan recalibraciones de vocabulario completo, no el binario recortado):

| Benchmark | Base BF16 | Base 4-bit GPTQ | Apply-2B R2 BF16 | Apply-2B R2 4-bit GPTQ |
|---|---:|---:|---:|---:|
| IFEval (strict) | 66,17% | 65,43% | 67,65% | 63,22% |
| IFEval (loose) | 70,98% | 69,13% | 70,79% | 67,84% |
| GSM8K (5-shot strict) | 56,79% | 51,18% | 58,76% | 52,99% |
| HumanEval (pass@1) | 38,41% | 34,76% | 40,85% | 34,15% |
| MMLU (5-shot exact 0-pad) | 57,38% | 56,88% | 57,70% | 59,90% |

Las diferencias BF16 frente al base quedan dentro del ruido de muestreo (`|z| <= 1,02`). El coste de cuantizacion en el propio base es de -5,61 pp en GSM8K strict (`z=-2,89`, `p=0,004`) y -3,66 pp no significativo en HumanEval.

## Requisitos de hardware
- Pesos: 1.086.869.416 bytes (1,012 GiB / 1,087 GB) en `model.safetensors`; borradores adicionales de 27,19 MB (EAGLE) y 34,52 MB (MTP).
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de pesos, el modelo cabe holgadamente en GPUs de consumo con 4 GB o mas, aunque el runtime objetivo es WebGPU en navegador.
- GPU recomendadas: no especificadas por el autor; el caso de uso declarado es Chrome con WebGPU, lo que incluye GPUs integradas y dedicadas compatibles con WebGPU.
- Opciones de despliegue: libreria `youxai-webgpu` en navegador; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa con EAGLE y MTP esta pensada para reducirlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YouxAI-Apply-2B WebGPU Q4F16 | 2B (nominal) | No disponible | Apache 2.0 | Hugging Face, runtime WebGPU | Ajuste de dominio laboral, 4-bit, 80,5% en YouxAI-Apply-Bench |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Apache 2.0 | Hugging Face | Base BF16; 46,5% en el mismo bench (4-bit) |
| Bonsai-2-4B Q2_0 | 4B | No disponible | No disponible | Referenciado en la model card | 56,0% en el mismo bench |
| Bonsai-2.5-27B Q2_0 | 27B | No disponible | No disponible | Referenciado en la model card | 64,0% en el mismo bench, con mucho mayor tamano |

## Limitaciones y advertencias
- Solo soporta ingles; no hay soporte multilingue documentado.
- El ajuste esta especializado en tareas de candidatura laboral; el rendimiento en guardrails generales (80%) es inferior al de los modelos Bonsai comparados (91,2% y 95,0%).
- El binario subido tiene vocabulario recortado (140.189 tokens) y los benchmarks publicos se midieron con recalibraciones de vocabulario completo (248.320), por lo que las cifras no son estrictamente transferibles al artefacto publicado.
- La model card reconoce regresiones honestas en la suite manual de 20 items; el texto proporcionado esta truncado en ese punto.
- Riesgo de alucinacion presente, aunque el ajuste lo mitiga en el dominio especifico (95% en `anti_hallucination`).
- La cuantizacion 4-bit introduce un coste medible en generacion abierta (GSM8K, HumanEval) respecto a BF16.
- Requiere un navegador con WebGPU y la libreria `youxai-webgpu`; no hay soporte documentado para servidores de inferencia habituales.
- El recuento de parametros del Hub esta sin verificar; no debe inferirse el tamano real de pesos a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/YouxAI-Labs/youxai-apply-2b-webgpu-q4f16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
