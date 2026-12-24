# PresenceAI/Halcyon-35B-A3B

## Resumen
Halcyon-35B-A3B es un ajuste fino conversacional de pesos completos (BF16, safetensors) desarrollado por PresenceAI sobre Gryphe/Qwen4-35B-A3B-StyleTune, derivado a su vez del Qwen/Qwen4-35B-A3B. Se trata de un modelo MoE disperso de 35.000 millones de parametros totales y 3.000 millones activos, con arquitectura hibrida Gated DeltaNet y atencion dispersa, orientado a conversacion multi-turno, compania (companion) y roleplay, manteniendo capacidades de razonamiento y llamada a herramientas.

El entrenamiento emplea DPO on-policy con congelacion de expertos: solo se actualizan 130 capas de proyeccion (atencion lineal y Gated DeltaNet), lo que supone 14,25 millones de parametros entrenables (0,04 % del total), mientras todos los expertos enrutados y compartidos, routers, embeddings, lm_head, codificador de vision y pesos MTP permanecen intactos. El objetivo es mejorar la naturalidad y calidez conversacional sin degradar el recuerdo factual a largo plazo, el razonamiento ni el uso de herramientas.

Es relevante porque propone un metodo de bajo coste (el adaptador LoRA asociado pesa 55 MB) para ajustar preferencias en modelos MoE de gran escala sin dañar los expertos, un problema documentado en ablaciones previas. La licencia Apache-2.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso hibrido Gated DeltaNet + atencion dispersa (qwen4_moe) |
| Parametros totales | 56.823.261.843 segun metadatos del Hub (la model card indica 35B totales) |
| Parametros activos | No disponible (la model card menciona 3B activos en el nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene BF16 safetensors; la card remite a GGUF/FP8/AWQ no incluidos) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16, pesos completos fusionados) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un MoE disperso con 35.000 millones de parametros totales y 3.000 millones activos, seguido de una cadena de ajustes: OpenUncensored/Qwen4-35B-A3B-Uncensored, Gryphe/Qwen4-35B-A3B-StyleTune (ajuste de estilo en lm_head) y, finalmente, Halcyon-35B-A3B. La arquitectura combina Gated DeltaNet y atencion dispersa en un diseno hibrido, con 256 expertos enrutados, 40 expertos compartidos, router, codificador de vision y pesos MTP.

El entrenamiento es DPO on-policy con anclaje RPO/NLL (beta=0,10, rpo_alpha=0,08) y actualizacion restringida a 130 proyecciones lineales: q/k/v/o_proj en 10 capas de atencion e in_proj_qkv, in_proj_z y out_proj en 30 capas de Gated DeltaNet. Los detalles sobre datos de entrenamiento (numero de tokens, composicion del dataset) no estan disponibles en la informacion proporcionada. La innovacion central es la congelacion de expertos: las ablaciones previas sobre Qwen4-35B-A3B indicaron que actualizar expertos durante optimizacion de preferencias degrada el recuerdo factual a largo plazo (mas de 20 turnos).

## Capacidades
- Generacion de texto conversacional multi-turno en ingles y chino, con enfasis en tono calido y sin respuesta abrasiva.
- Razonamiento mediante modo de pensamiento (enable_thinking=True) preservado tras el ajuste.
- Llamada a funciones/herramientas compatible con la interfaz OpenAI; la card reporta 99,70 % de exito en protocolo a la primera (99,95 % con un reintento).
- Capacidades multimodales de imagen a texto (tag image-text-to-text y codificador de vision presente en el modelo).
- Conversacion de rol y compania (companion, roleplay) con engagement en dialogos de 20+ turnos.
- Memoria conversacional a largo plazo preservada al mantener intactos los expertos.
- Cumplimiento de instrucciones: mejora de +2,22 pp en IFEval Strict Prompt Accuracy respecto al modelo base.
- Estabilidad en rollouts autoregresivos de 20 turnos: 0,0 % de bucles de repeticion intra-frase y 11,99 % de repeticion de 3-gramas entre turnos.

## Casos de uso
- Acompanamiento conversacional y aplicaciones de bienestar: el modelo esta optimizado para dialogos de compania con cadencia natural y sin respuestas cortantes, adecuado para bots de chat que requieren conversaciones de 20+ turnos sin perdida de coherencia.
- Atencion al cliente con matiz humano: su calidez conversacional y su tasa del 99,70 % de protocolo de herramientas valido permiten integrarlo en agentes de soporte que consultan APIs o bases de datos.
- Roleplay y entretenimiento interactivo: las pruebas internas reportan 0,0 % de snark abrasivo y reduccion del 21,1 % en violaciones de limites de persona, lo que encaja con plataformas de personajes interactivos.
- Asistente multilingue ingles-chino: para productos con usuarios en ambos idiomas sin necedad de modelos separados, dado el soporte nativo en en y zh.
- Generacion de codigo asistida con modo de pensamiento: al preservar reasoning y tool calling, puede usarse en entornos de desarrollo con la interfaz compatible con OpenAI.
- Evaluacion de tecnicas de ajuste de preferencias: el modelo y su LoRA de 55 MB sirven como caso de estudio reproducible de DPO on-policy con expertos congelados para investigadores de MoE.
- Despliegue de baja latencia en servidores con GPU de memoria limitada: el nombre indica 3B activos, de modo que la computo por token es reducido frente a modelos densos equivalentes en total de parametros (dato de contexto no verificado en las especificaciones).

## Benchmarks y rendimiento

Evaluados con decodificacion greedy (temperature=0,0), modo no-thinking (enable_thinking=False, max_tokens=2048), frente al modelo base Gryphe/Qwen4-35B-A3B-StyleTune:

| Benchmark | Metrica | StyleTune (base) | Halcyon-35B-A3B | Delta |
|---|---|---|---|---|
| IFEval (n=541, 834 instr.) | Prompt-level Strict | 76,89 % (416/541) | 79,11 % (428/541) | +2,22 pp |
| IFEval | Instruction-level Strict | 84,05 % (701/834) | 85,49 % (713/834) | +1,44 pp |
| IFEval | Prompt-level Loose | 80,78 % (437/541) | 82,26 % (445/541) | +1,48 pp |
| IFEval | Instruction-level Loose | 86,93 % (725/834) | 87,77 % (732/834) | +0,84 pp |
| EQ-Bench v2.1 (n=171) | Score final (0-100) | 82,47 (171/171) | 81,46 (171/171) | -1,01 |

Ademas, la card reporta una tasa de victoria del 59-60 % en evaluacion ciega por pares (n=840 escenarios held-out) frente a StyleTune y del 55,8-55,9 % frente a una linea base conversacional frontier no identificada. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con ~56,8B parametros en BF16 se requieren aproximadamente 114 GB de VRAM; en cuantizacion FP8 ~57 GB; en 4 bits ~29-32 GB (estimacion orientativa, no facilitada por el autor).
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para BF16; multiples GPUs con tensor parallelism para precision completa.
- Compatibilidad con GPU de consumo: no cabe en BF16 en RTX 4090 (24 GB); seria necesario cuantizacion de 4 bits, aunque con ~56,8B totales el margen es muy ajustado.
- Opciones de despliegue: la card orienta el repositorio fusionado BF16 a SGLang y menciona GGUF/FP8/AWQ como formatos adicionales no incluidos en este repo; transformers como libreria declarada.
- Latencia y throughput: no disponibles; el modelo activa 3B parametros segun el nombre, lo que reduce el coste por token frente a densos equivalentes, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PresenceAI/Halcyon-35B-A3B | 56,8B (Hub) / 3B (nombre) | No disponible | IFEval Prompt Strict 79,11 %; EQ-Bench v2.1 81,46 | Apache-2.0 | Hugging Face |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B / 3B | No disponible | IFEval Prompt Strict 76,89 %; EQ-Bench v2.1 82,47 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| PresenceAI/Halcyon-35B-A3B-LoRA | Adaptador PEFT de 55 MB (sobre base 35B) | No disponible | Equivalente funcional al modelo fusionado | Apache-2.0 | Hugging Face |

No se dispone de modelos comparables de la misma categoria con datos publicados en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; el ajuste de estilo se valida con pruebas internas del autor, no con evaluaciones externas independientes.
- Riesgo de alucinacion: no cuantificado en la card; como cualquier modelo base de 35B, puede generar contenido incorrecto en tareas factuales.
- Idiomas: solo se declaran en y zh; no hay evaluacion para castellano ni otros idiomas.
- Contexto: la longitud de ventana no se especifica en el repo, aunque la card menciona escenarios de 20+ turnos y 2.000 turnos de estres.
- Licencia: Apache-2.0 permite uso comercial y modificaciones con atribucion; no obstante, el cumple de la cadena base debe verificar las condiciones heredadas de Qwen y del ajuste uncensored.
- Caveat de origen: el modelo desciende de una variante "uncensored" (OpenUncensored/Qwen4-35B-A3B-Uncensored), lo que puede reducir los filtros de seguridad de fabrica; la card reporta una reduccion del 21,1 % en violaciones de limites de persona, pero no garantiza comportamiento seguro en produccion sin capas de moderacion adicionales.
- Discrepancia de datos: el Hub declara 56,8B parametros mientras que la model card indica 35B totales; conviene verificar el conteo real antes de planificar memoria de despliegue.
- Metricas internas: las tasas de victoria (59-60 %, 55,8-55,9 %) provienen de evaluaciones del propio autor y no de benchmarks publicos independientes.
- Uso en modo pensamiento: los resultados de IFEval y EQ-Bench se obtienen con enable_thinking=False, por lo que su comportamiento en modo razonamiento no esta cuantificado en esa comparativa.

## Enlaces
- Pagina de Hugging Face: https://huggingface.co/PresenceAI/Halcyon-35B-A3B
- Modelo base: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo intermedio: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Adaptador LoRA asociado: https://huggingface.co/PresenceAI/Halcyon-35B-A3B-LoRA
- Imagen de portada: https://huggingface.co/PresenceAI/Halcyon-35B-A3B/resolve/main/halcyon-banner.jpg
- Evaluador IFEval: https://github.com/google-research/google-research/tree/master/instruction_following_eval
- Benchmark EQ-Bench: https://github.com/EQ-bench/EQ-Bench
