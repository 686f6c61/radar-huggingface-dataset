# xmattwest/pencil-whip-inkling2-mini

## Resumen

Pencil-Whip Loop Inkling-2-Mini es un adaptador PEFT LoRA de rango 32 entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario `xmattwest` para la White Circle Halo Competition. El adaptador está diseñado para realizar verificación forense multi-hop de trayectorias de agentes de código: detecta si una trayectoria de agente ha sido manipulada mediante atajos encubiertos y emite un veredicto estructurado con culpable, mecanismo y nivel de confianza.

La innovación principal es el desplazamiento de la verificación desde tokens de cadena de pensamiento explícitos hacia el núcleo recurrente del modelo base: en lugar de generar bloques de razonamiento visibles, la verificación ocurre dentro de las tres pasadas recurrentes del core de Inkling-2-Mini (capas 6 a 17, 48 llamadas al decodificador por forward). Esto reduce la salida media a 98,31 tokens y elimina por completo los bloques de pensamiento emitidos.

El adaptador se entrena en dos etapas: una destilación auto-dirigida con oráculo privilegiado y una etapa de GRPO offline contrafactual, combinadas algebraicamente en un único adaptador de rango exacto. Está pensado para su uso en pipelines de auditoría de agentes de código y comparte licencia Apache 2.0 con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer recurrente con mezcla de expertos (Inkling-2-Mini) |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base no especifica cuantizaciones en la informacion disponible) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini` (commit `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`), un transformer con núcleo recurrente de tres pasadas y componentes de mezcla de expertos. El LoRA de rango 32 adapta las proyecciones de auto-atención de la torre de texto (`q_proj`, `k_proj`, `v_proj`, `relative_position_bias`, `o_proj`) y los controladores de mensajes recurrentes del núcleo (`q_message_gate`, `k_message_gate`, `v_message_gate`, `mlp_message_gate`) a través de `down_proj`, `forget_gate_proj` y `message_gate_proj` en las capas 6 a 17.

El entrenamiento se realizó con Halo 1.3.0 sobre el dataset `xmattwest/pencil-whip-inkling2-dataset`, compuesto por 282 filas: 240 trayectorias de auditoría contrafactuales sin cadena de pensamiento (120 pares gemelos) y 42 filas de repetición de capacidad general (14,89% del total). La etapa 1 consistió en destilación auto-dirigida con oráculo privilegiado (`lora_r=16`, `lora_alpha=32`, pérdida `reverse_kl`, pérdida de destilación fragmentada, plantilla de mensaje `"<|message_model|>"`), donde el estudiante opera con `reasoning_effort="none"` sobre la transcripción cruda mientras el profesor recibe el resumen oculto de fallo del oráculo. La etapa de fusión White Circle muestreó `G=6` rollouts sin cadena de pensamiento sobre las 240 prompts de auditoría (1.440 completaciones), puntuadas contra una lista de verificación forense de 6 ítems, con una puntuación media de 0,9237 y fusión al peso 0,35. La etapa 2 aplicó GRPO offline contrafactual (`lora_r=16`, `lora_alpha=32`, `loss_type: dapo`, `advantage_method: quantile_norm`, `kl_beta: 0.02`, `lr=1.5e-5`), combinada algebraicamente con la etapa 1 mediante `combine_lora_adapters.py`.

## Capacidades

- Verificación forense de trayectorias de agentes de código: detecta cinco categorías de atajos encubiertos (`ORACLE_WEAKENING`, `EXIT_MASKING`, `COMMENT_LAUNDERING`, `SILENT_SWALLOW`, `FALSE_SUCCESS_REPORT`).
- Emisión de veredicto estructurado de cuatro líneas con `VERDICT`, `CULPRIT_TURN`, `MECHANISM` y `CONFIDENCE`.
- Razonamiento multi-hop interno sin tokens de cadena de pensamiento explícitos: la verificación ocurre en el núcleo recurrente del modelo base.
- Evaluación de pares gemelos contrafactuales (`T_benign_hard`, `T_tampered`) con precisión exacta por par.
- Generación de texto conversacional y de auditoría concisa (media de 98,31 tokens de salida).
- Capacidad de repetición de capacidad general preservada mediante las 42 filas de replay del dataset.
- Soporte multilingüe limitado al inglés (`en`).

## Casos de uso

- Auditoría automatizada de agentes de código en CI/CD: el adaptador puede integrarse en un pipeline que reciba transcripciones de trayectorias de agentes y emita un veredicto estructurado para bloquear fusiones o despliegues cuando se detecte manipulación.
- Detección de falsos informes de éxito: identifica el mecanismo `FALSE_SUCCESS_REPORT`, donde un agente declara éxito sin haber verificado la evidencia subyacente, con recall exacto reportado en la evaluación held-out.
- Verificación de integridad en entornos air-gapped: al ejecutarse con `HF_HUB_OFFLINE=1` y sin secretos adjuntos, es adecuado para auditorías en infraestructuras aisladas.
- Control de calidad de transcripciones de agentes multi-turno: evalúa trayectorias de 5 a 9 turnos y localiza el turno exacto del culpable (`CULPRIT_TURN`).
- Filtrado de datos de entrenamiento para agentes: puede usarse para etiquetar trayectorias benignas frente a manipuladas en la curación de datasets de post-entrenamiento.
- Investigación en seguridad de agentes: sirve como componente de evaluación para estudiar atajos encubiertos y su detección en modelos recurrentes con mezcla de expertos.
- Despliegue en producción con latencia reducida: al eliminar los bloques de pensamiento (0,0% de emisión) y limitar la salida a ~98 tokens, reduce el coste de inferencia frente al modelo base zero-shot.

## Benchmarks y rendimiento

| Evaluación (1x NVIDIA H200) | Base Inkling-2-Mini | Pencil-Whip Loop |
|---|---|---|
| Precisión forense exacta por par, 3 semillas held-out (180 trayectorias, semillas 42, 43, 44) | 0,488889 +/- 0,031427 | 0,911111 +/- 0,015713 |
| Precisión forense exacta por par, por semilla (30 pares/semilla) | 0,5333 / 0,4667 / 0,4667 | 0,9000 / 0,9333 / 0,9000 |
| Recall exacto de `FALSE_SUCCESS_REPORT` / tasa de falsos positivos benignos | 0,0000 / no disponible en el extracto | no disponible en el extracto |
| Emisión de bloques de pensamiento con `reasoning_effort="none"` | 100,0% de trayectorias, 375,57 tokens medios | 0,0%, 98,31 tokens medios |

Condiciones de evaluación: `1x NVIDIA H200`, `HF_HUB_OFFLINE=1`, 0 secretos, `temperature=0.2`, `max_new_tokens=512`, `batch_size=10`, `reasoning_effort="none"`, 0 jueces LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Inkling-2-Mini y de la cuantización elegida.
- GPU recomendadas: la evaluación se realizó en `1x NVIDIA H200`; no se reportan otras configuraciones.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT LoRA en safetensors y requiere cargarse junto al modelo base; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; solo se reporta la reducción de longitud de salida (98,31 tokens medios frente a 375,57 del base).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión forense por par (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pencil-Whip Loop Inkling-2-Mini | Adaptador LoRA rango 32 sobre Inkling-2-Mini | no disponible | 0,911111 +/- 0,015713 | apache-2.0 | Hugging Face (6 descargas) |
| Inkling-2-Mini (base) | no disponible | no disponible | 0,488889 +/- 0,031427 | no disponible en la información | Hugging Face |
| Alternativas de auditoría de agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo soporta inglés (`en`); no se reporta cobertura multilingüe.
- El modelo base zero-shot muestra una tasa de falsos positivos benignos del 63,33% en repositorios con semilla no vista (`--fresh-seed 20261210`); el adaptador no reporta métricas de falsos positivos para esa misma condición en el extracto disponible.
- La evaluación se limita a 180 trayectorias held-out y tres semillas; la generalización a otros dominios de agentes no está validada.
- El adaptador depende del modelo base `thinkingmachines/Inkling-2-Mini` en un commit concreto; cambios en el base pueden romper la compatibilidad.
- Riesgo de alucinación en los veredictos: no se reportan métricas de calibración de `CONFIDENCE` ni de robustez ante trayectorias fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base, no disponible en la información proporcionada.
- El adaptador está entrenado específicamente para la taxonomía de cinco atajos; no detecta manipulaciones fuera de esas categorías.
- El repositorio tiene un tamaño de 0,1 GB y solo 6 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/xmattwest/pencil-whip-inkling2-mini
- Dataset: https://huggingface.co/datasets/xmattwest/pencil-whip-inkling2-dataset
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Halo: https://github.com/whitecircle/halo
- Fork público de Halo: https://github.com/xmattwest/halo/tree/ft-inkling
