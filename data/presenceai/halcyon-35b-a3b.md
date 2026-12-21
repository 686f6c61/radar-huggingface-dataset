# PresenceAI/Halcyon-35B-A3B

## Resumen

Halcyon-35B-A3B es un ajuste fino conversacional de pesos completos (BF16, `safetensors`) desarrollado por PresenceAI sobre `Gryphe/Qwen4-35B-A3B-StyleTune`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. El modelo base es un MoE disperso de 35.000 millones de parametros totales y 3.000 millones activos, con arquitectura hibrida que combina Gated DeltaNet con Sparse Attention. Halcyon hereda esa arquitectura y anade una optimizacion de preferencias orientada a conversacion calida, natural y con baja agresividad verbal.

La innovacion principal es el metodo Expert-Frozen On-Policy DPO: solo se actualizan 130 proyecciones lineales de atencion y Gated DeltaNet (14,25 millones de parametros entrenables, el 0,04 % del total), manteniendo congelados los 256 expertos enrutados, los 40 expertos compartidos, los routers, los embeddings, el `lm_head`, el codificador de vision y los pesos MTP. Segun el autor, esto evita el deterioro de memoria a largo plazo que se observa al actualizar los expertos MoE durante la optimizacion de preferencias.

Es relevante ahora porque demuestra que es posible mejorar cualitativamente el tono conversacional de un MoE grande sin sacrificar instrucciones generales ni razonamiento, y porque publica adaptadores LoRA de 55 MB para quien ya aloja el modelo base. La ficha se publica con fecha de creacion 2026-12-21 y, en el momento de la consulta, el repositorio registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso hibrido: Gated DeltaNet + Sparse Attention |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el autor indica 35B totales |
| Parametros activos | 3B (segun nomenclatura A3B del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio BF16; el autor menciona GGUF, FP8 y AWQ como opciones de despliegue externas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE disperso con atencion hibrida: 10 capas de atencion completa y 30 capas de Gated DeltaNet, con 256 expertos enrutados y 40 expertos compartidos. El ajuste se realizo con On-Policy DPO con anclaje RPO/NLL (`beta=0.10`, `rpo_alpha=0.08`), actualizando unicamente 130 proyecciones lineales: `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 10 capas de atencion completa, e `in_proj_qkv`, `in_proj_z` y `out_proj` en las 30 capas de Gated DeltaNet. Esto supone 14,25 millones de parametros entrenables, el 0,04 % del total.

La linea de ascendencia es `Qwen/Qwen4-35B-A3B` → `OpenUncensored/Qwen4-35B-A3B-Uncensored` → `Gryphe/Qwen4-35B-A3B-StyleTune` → `PresenceAI/Halcyon-35B-A3B`. El autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset, pero si documenta que se congelaron todos los expertos para preservar la memoria factual a largo plazo (mas de 20 turnos). Se mantienen intactos el codificador de vision y los pesos MTP.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino, con enfasis en tono calido y baja agresividad verbal.
- Modo de razonamiento activable mediante `enable_thinking=True` (etiquetas think).
- Soporte de function calling y tool calling compatible con la API de OpenAI.
- Capacidad multimodal de entrada imagen-texto (`image-text-to-text`), ya que el codificador de vision se conserva sin cambios.
- Razonamiento multi-paso y seguimiento de instrucciones complejas (IFEval).
- Inteligencia emocional medida con EQ-Bench v2.1.
- Estabilidad en rollouts largos: el autor reporta 0 % de fugas de tokens especiales y 0 % de bucles de repeticion intra-frase en pruebas de 2.000 turnos.
- No se documenta soporte de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con un tono calido y sin respuestas cortantes, y mantiene la memoria factual mas alla de 20 turnos gracias al congelado de expertos MoE.
- Asistentes de compania y roleplay: el ajuste esta orientado explicitamente a conversacion companion y roleplay, con reduccion documentada del 0 % de snark abrasivo en pruebas internas.
- Agentes con herramientas: la tasa de protocolo valido de tool calling en primera pasada es del 99,70 % (99,95 % con un reintento), lo que lo hace apto para pipelines de automatizacion con function calling.
- Razonamiento asistido: el modo `enable_thinking=True` permite usarlo en tareas que requieren cadena de pensamiento, como analisis de documentos o resolucion de problemas tecnicos.
- Analisis de imagenes en flujos conversacionales: al conservar el codificador de vision, puede recibir imagenes y mantener un dialogo sobre ellas en ingles o chino.
- Evaluacion de sistemas conversacionales: su buena puntuacion en EQ-Bench v2.1 (81,46) y su comportamiento estable en rollouts de 20 turnos lo hacen util como linea base para comparar otros asistentes.
- Despliegue ligero mediante LoRA: quien ya sirva `Gryphe/Qwen4-35B-A3B-StyleTune` puede aplicar el adaptador de 55 MB en lugar de cargar el repositorio BF16 completo de 113,7 GB.

## Benchmarks y rendimiento

Evaluacion determinista con decodificacion greedy (`temperature=0.0`), sin modo thinking (`enable_thinking=False`, `max_tokens=2048`), frente al modelo base `Gryphe/Qwen4-35B-A3B-StyleTune`:

| Benchmark | Metrica | Base | Halcyon-35B-A3B | Delta |
|---|---|---:|---:|---:|
| IFEval (`n=541`, 834 instr.) | Prompt-level Strict | 76,89 % | 79,11 % | +2,22 pp |
| IFEval (`n=541`, 834 instr.) | Instruction-level Strict | 84,05 % | 85,49 % | +1,44 pp |
| IFEval (`n=541`, 834 instr.) | Prompt-level Loose | 80,78 % | 82,26 % | +1,48 pp |
| IFEval (`n=541`, 834 instr.) | Instruction-level Loose | 86,93 % | 87,77 % | +0,84 pp |
| EQ-Bench v2.1 (`n=171`) | Final Score (0-100) | 82,47 | 81,46 | -1,01 |

Resultados internos reportados por el autor:
- Evaluacion ciega de preferencia (`n=840` escenarios multi-turno): tasa de victoria del 59,2 %-60,0 % en validacion y 59,1 %-60,3 % en conversaciones diarias retenidas frente al modelo base; 55,8 %-55,9 % frente a una linea base conversacional de produccion.
- Snark abrasivo reducido al 0,0 %; violaciones de limites de seguridad y persona reducidas un 21,1 % respecto al base.
- Prueba de estres de 2.000 turnos y rollout autorregresivo de 80 x 20 turnos: 99,70 % de tool calling valido en primera pasada, 0 fugas de tokens especiales, 0,0 % de bucles de repeticion intra-frase y 11,99 % de repeticion de 3-gramas entre turnos.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de tamano, el repositorio BF16 ocupa 113,7 GB, con 56.823.261.843 parametros en disco.
- GPU recomendadas: no disponible. El autor menciona SGLang y opciones de cuantizacion GGUF, FP8 y AWQ para despliegue, pero no especifica modelos de GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada), SGLang, y cuantizaciones GGUF, FP8 y AWQ mencionadas por el autor. El adaptador LoRA de 55 MB permite servir el modelo base con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PresenceAI/Halcyon-35B-A3B | 56.823.261.843 (35B totales / 3B activos segun el autor) | no disponible | apache-2.0 | Hugging Face, BF16 safetensors + LoRA de 55 MB |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face |

Las tres alternativas comparten arquitectura y licencia, y se diferencian por el ajuste aplicado: el modelo original de Qwen, la variante sin censura y el style tune de Gryphe. Frente al style tune, Halcyon mejora IFEval en las cuatro metricas y baja 1,01 puntos en EQ-Bench v2.1. No se dispone de datos comparativos con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se aportan metricas de factualidad; el autor afirma que el congelado de expertos preserva la memoria factual a largo plazo, pero no hay evaluacion publica de alucinacion.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Licencia: apache-2.0, permisiva para uso comercial, pero conviene revisar las condiciones de los modelos de la cadena de ascendencia (`OpenUncensored/Qwen4-35B-A3B-Uncensored`, `Gryphe/Qwen4-35B-A3B-StyleTune`), todos declarados apache-2.0.
- La mayoria de las metricas de calidad conversacional (tasas de victoria del 59-60 %, reduccion de snark, pruebas de 2.000 turnos) son evaluaciones internas del autor y no han sido replicadas de forma independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion nula y ausencia de validacion comunitaria.
- El modelo esta orientado a conversacion companion y roleplay, lo que puede implicar un comportamiento menos formal en contextos profesionales.
- No se especifica la longitud de contexto soportada, dato critico para planificar despliegues con ventanas largas.

## Enlaces

- Repositorio principal: https://huggingface.co/PresenceAI/Halcyon-35B-A3B
- Adaptador LoRA: https://huggingface.co/PresenceAI/Halcyon-35B-A3B-LoRA
- Modelo base (style tune): https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin censura intermedia: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Evaluador IFEval: https://github.com/google-research/instruction_following_eval
- Evaluador EQ-Bench: https://github.com/EQ-bench/EQ-Bench
