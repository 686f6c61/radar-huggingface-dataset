# YouxAI-Labs/youxai-apply-2b-webgpu-q4f16

## Resumen

YouxAI-Apply-2B WebGPU Q4F16 es una variante afinada y cuantizada a 4 bits del modelo base Qwen/Qwen3.5-2B, desarrollada por YouxAI Labs. Su proposito es ejecutarse de forma nativa en el navegador mediante WebGPU, sin necesidad de WebAssembly, directamente en Chrome de serie. El modelo esta especializado en tareas de flujo de trabajo de candidaturas de empleo (adaptacion de curriculos, generacion de JSON para ATS, respuestas de cribado y comunicacion con reclutadores) y conserva capacidades generales de conversacion y generacion de texto.

La relevancia de esta variante radica en su enfoque de despliegue: un unico fichero de pesos de 1,087 GB (formato GPTQ simetrico de 4 bits con grupo 32 y `down_proj` a 8 bits), un vocabulario recortado a 140.189 tokens y dos borradores de decodificacion especulativa empaquetados (EAGLE y Multi-Token Prediction) que reducen la latencia en inferencia sobre GPU del navegador. El modelo base es un transformer de Qwen con 297.644.928 parametros totales segun los safetensors publicados.

La ficha tecnica se centra en lo que el autor documenta: evaluacion sobre un banco propio de 200 items, auditoria de olvido catastrofico y de la penalizacion por cuantizacion, y un conjunto de benchmarks publicos (IFEval, GSM8K, HumanEval, MMLU). No se dispone de informacion sobre la longitud de contexto nativa del modelo base en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B), cuantizacion GPTQ 4 bits |
| Parametros totales | 297.644.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits simetrico grupo 32 GPTQ, `down_proj` a 8 bits, `embed_tokens` atados a 4 bits |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `purrview-g32`), borradores `.eagl1` y `.safetensors` |
| Tamano de pesos | 1.086.869.416 bytes (1.012 GiB / 1.087 GB) |
| Vocabulario | 140.189 tokens (recortado desde el original) |
| Libreria de ejecucion | `youxai-webgpu` |
| Modelo base | Qwen/Qwen3.5-2B |
| Version | `g32-d8-v140k` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 297 millones de parametros, y se somete a un proceso de ajuste fino (fine-tuning) orientado a tareas de flujo de candidatura, seguido de cuantizacion GPTQ. La receta de cuantizacion emplea grupos simetricos de 32 elementos en 4 bits, mantiene la proyeccion `down_proj` a 8 bits y ata los embeddings a 4 bits. El vocabulario se recorta a 140.189 tokens para reducir el tamano del fichero y el coste de memoria en el navegador.

El autor documenta dos rondas de evaluacion (fases 1 y 2) y una auditoria de olvido catastrofico y de la penalizacion por cuantizacion con cuatro brazos: base en BF16, base en 4 bits GPTQ, Apply-2B R2 en BF16 y Apply-2B R2 en 4 bits GPTQ. La evaluacion se realizo con `lm-evaluation-harness 0.4.13` y `vllm 0.35.0` sobre una NVIDIA L4 de Colab Pro+. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo incluye decodificacion especulativa mediante dos borradores: uno EAGLE (`qwen35-2b-w19a-bal-v8k.eagl1`, 27,19 MB) y otro de Multi-Token Prediction (`mtp-q4-hot16k.safetensors`, 34,52 MB).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento basico y matematicas de nivel escolar (GSM8K).
- Generacion de codigo (HumanEval) y seguimiento de instrucciones (IFEval).
- Generacion de JSON estructurado para formularios ATS y analisis de brechas de descripcion de puesto (`jd_gap_json`).
- Adaptacion de curriculos y redaccion de mensajes a reclutadores.
- Respuestas de cribado (`screening_qa`) y comportamiento anti-alucinacion orientado a evitar fabricacion de datos demograficos.
- Decodificacion especulativa integrada (EAGLE y MTP) para reducir latencia en WebGPU.
- Ejecucion nativa en navegador Chrome mediante WebGPU, sin WebAssembly.
- Soporte de tool calling: no documentado explicitamente en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Adaptacion de curriculos a una oferta concreta: el modelo logra un 100% (20/20) en la categoria `resume_tailoring` del banco del autor, por lo que es adecuado para reescribir y alinear el CV con los requisitos de un puesto dentro del navegador.
- Generacion de JSON para sistemas ATS: con un 65% (13/20) en `ats_form_json`, puede rellenar formularios estructurados de aplicacion de empleo en un flujo web sin backend.
- Analisis de brechas entre candidato y oferta: la categoria `jd_gap_json` alcanza un 70% (14/20), util para producir informes estructurados de carencias formativas o de experiencia.
- Redaccion de mensajes a reclutadores: con un 85% (17/20) en `recruiter_outreach`, sirve para generar correos de contacto personalizados en el propio navegador.
- Respuestas de cribado inicial: un 70% (14/20) en `screening_qa` permite asistir en la respuesta a preguntas de preseleccion.
- Filtro anti-alucinacion en flujos de candidatura: un 95% (19/20) en `anti_hallucination` lo hace util para tareas donde no debe inventarse informacion personal o demografica.
- Despliegue de asistente de texto general en el navegador: con 80,0% (64/80) en las tareas generales de guardarrail, puede emplearse como asistente conversacional ligero en ingles sin servidor.
- Prototipado de aplicaciones web sin backend de inferencia: gracias a la ejecucion WebGPU nativa en Chrome y a los borradores especulativos empaquetados, permite probar funcionalidades de IA generativa directamente en el cliente.

## Benchmarks y rendimiento

Evaluacion sobre el banco propio `YouxAI-Apply-Bench` (200 items, 4 bits, comparacion entre modelos):

| Categoria (n=20) | Base Qwen3.5-2B Q4 | Bonsai-2-4B Q2_0 | Bonsai-2.5-27B Q2_0 | YouxAI-Apply-2B 4-bit WebGPU |
|---|---:|---:|---:|---:|
| `resume_tailoring` | 15,0% | 20,0% | 25,0% | 100,0% (20/20) |
| `anti_hallucination` | 30,0% | 30,0% | 55,0% | 95,0% (19/20) |
| `recruiter_outreach` | 25,0% | 40,0% | 65,0% | 85,0% (17/20) |
| `jd_gap_json` | 0,0% | 15,0% | 15,0% | 70,0% (14/20) |
| `screening_qa` | 50,0% | 60,0% | 65,0% | 70,0% (14/20) |
| `ats_form_json` | 10,0% | 30,0% | 35,0% | 65,0% (13/20) |
| Subtotal YouxAI (/120) | 21,7% (26/120) | 32,5% (39/120) | 43,3% (52/120) | 80,8% (97/120) |
| Guardarrailes generales (/80) | 83,8% (67/80) | 91,2% (73/80) | 95,0% (76/80) | 80,0% (64/80) |
| Total (/200) | 46,5% (93/200) | 56,0% (112/200) | 64,0% (128/200) | 80,5% (161/200) |

Benchmarks publicos (auditoria de olvido y cuantizacion, cuatro brazos):

| Benchmark | Base BF16 | Base 4-bit GPTQ | Apply-2B R2 BF16 | Apply-2B R2 4-bit GPTQ |
|---|---:|---:|---:|---:|
| IFEval (541, prompt strict) | 66,17% | 65,43% | 67,65% | 63,22% |
| IFEval (541, prompt loose) | 70,98% | 69,13% | 70,79% | 67,84% |
| GSM8K (1.319, 5-shot strict) | 56,79% | 51,18% | 58,76% | 52,99% |
| GSM8K (1.319, 5-shot flex) | 56,94% | 51,18% | 58,76% | 53,15% |
| HumanEval (164, pass@1) | 38,41% | 34,76% | 40,85% | 34,15% |
| MMLU (14.042, 5-shot) | 57,38% | 56,88% | 57,70% | 59,90% |
| Suite manual de 20 items | 90,0% (18/20) | 90,0% (18/20) | 95,0% (19/20) | 95,0% (19/20) |

Notas del autor: las diferencias BF16 entre Apply-2B y base no son significativas (`|z| <= 1,02`); la penalizacion por cuantizacion en GSM8K para el propio base es de -5,61 pp (significativa, `p=0,004`); las columnas de 4 bits se evaluaron sobre recalibraciones GPTQ de vocabulario completo (248.320 tokens) y no sobre el binario recortado a 140.189 publicado.

## Requisitos de hardware

- Pesos en disco: 1,087 GB (fichero unico `model.safetensors`).
- VRAM estimada de inferencia: aproximadamente 1,1 a 1,5 GB para los pesos en 4 bits, mas overhead de activaciones y decodificacion especulativa (no cuantificado en la informacion disponible).
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU en Chrome; el modelo esta disenado para ejecucion nativa en el navegador, no para servidores.
- Cabe en GPU de consumo: si, el tamano de pesos (1,087 GB) es compatible con GPUs de consumo y con memoria unificada de portatiles.
- Opciones de despliegue: libreria propietaria `youxai-webgpu` en Chrome con WebGPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor menciona que los borradores EAGLE y MTP reducen latencia, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento en banco del autor (total /200) |
|---|---|---|---|---|---|
| YouxAI-Apply-2B WebGPU Q4F16 | 297.644.928 | no disponible | Apache 2.0 | safetensors `purrview-g32` | 80,5% |
| Qwen3.5-2B Q4 (base) | no disponible | no disponible | no disponible | no disponible | 46,5% |
| Bonsai-2-4B Q2_0 | no disponible | no disponible | no disponible | no disponible | 56,0% |
| Bonsai-2.5-27B Q2_0 | no disponible | no disponible | no disponible | no disponible | 64,0% |

Los datos de la columna de rendimiento proceden del banco propio del autor y no son comparables con benchmarks publicos estandar. No se dispone de informacion sobre parametros, contexto ni licencia de los modelos Bonsai en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`en`); no se documenta capacidad multilingue.
- El vocabulario esta recortado a 140.189 tokens, lo que puede afectar a la cobertura de tokens poco frecuentes o de otros idiomas.
- Las evaluaciones de 4 bits se realizaron sobre recalibraciones GPTQ de vocabulario completo (248.320), no sobre el binario recortado publicado; el autor lo declara explicitamente como limitacion de procedencia.
- El autor reporta regresiones honestas: en la suite manual de 20 items, ambas variantes Apply-2B corrigen `ats08` y `tc07` pero introducen una regresion en `tc03` (emision de un nombre de herramienta incorrecto).
- Riesgo de alucinacion: aunque la categoria `anti_hallucination` alcanza el 95%, no es perfecta (19/20) y el modelo puede fabricar datos en contextos no cubiertos por el banco.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de la libreria `youxai-webgpu` para su ejecucion prevista, cuyo soporte y mantenimiento no se detallan.
- El despliegue esta pensado para Chrome con WebGPU; no se documenta compatibilidad con otros navegadores ni con stacks de servidor.
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos ni datos de entrenamiento, lo que limita la evaluacion de riesgos en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/YouxAI-Labs/youxai-apply-2b-webgpu-q4f16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
