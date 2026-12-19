# verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF

## Resumen

`verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF` es un paquete de adaptadores LoRA en formato GGUF listos para usar con `llama.cpp` (`--lora`) sobre el modelo base Qwen4-35B-A3B, un modelo MoE de la familia Qwen4. Lo publica el usuario verycoololiver y recopila las conversiones de los siete adaptadores de RL para agentes de programación publicados por harness-hub para Qwen4-35B-A3B, cada uno orientado a un harness o CLI de agente concreto: OpenCode, Codex CLI, Hermes Agent, Pi, Oh My Pi (`omp`) y DeepSeek Harness (`dsh`).

El valor del paquete es operativo: en lugar de descargar un modelo fusionado de 20-35 GB por cada adaptador, basta con aplicar un fichero LoRA de unos 13 MiB sobre cualquier GGUF de Qwen4-35B-A3B (unsloth, ggml-org, ISTA-DASLab GSQ-RCO, strata-engine o gr0010/TableFree). Los adaptadores se han convertido con `convert_lora_to_gguf.py` (commit `e985837fb173`, arquitectura `qwen4exp`, precisión F16) y verificados tensor a tensor frente al `adapter_model.safetensors` original con paridad numérica exacta.

Es relevante ahora porque los harnesses de agentes de código (OpenCode, Codex CLI, etc.) tienen formatos de tool calling, plantillas de chat y presupuestos de esfuerzo de razonamiento distintos, y estos LoRA reducen de forma medible el consumo de tokens de salida (hasta un 57 % en SWE-bench Pro y un 54 % en Terminal-Bench en el caso de `omp`) manteniendo o mejorando la precisión. El paquete está publicado bajo licencia Apache-2.0 y solo declara inglés como idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre Qwen4-35B-A3B, arquitectura `qwen4exp` (MoE según tags del repo) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño) |
| Parametros activos | No disponible (el nombre del modelo base indica 35B totales y A3B activos, dato no verificado en la información proporcionada) |
| Longitud de contexto | No disponible (los ejemplos de uso emplean `--ctx-size 65536`) |
| Tipos de cuantizacion | Los adaptadores se distribuyen en F16; el modelo base admite cuantizaciones GGUF como UD-Q4_K_XL (referenciada en los ejemplos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA para `llama.cpp --lora`) |
| Rango y alpha del LoRA | `r=32`, `alpha=64` (`adapter.lora.alpha=64.0`) |
| Tamaño del repo | 0,1 GB (7 ficheros de 13,13 MiB cada uno) |
| Tensores adaptados | 80 tensores de atención (`blk.{3,7,...,39}.attn_{q,k,v,output}.weight.lora_{a,b}`) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: convierte a GGUF los adaptadores LoRA de RL publicados por harness-hub para el modelo base Qwen4-35B-A3B, que es un transformer MoE (según los tags `moe`, `qwen4_moe` y `qwen4exp`). Cada adaptador se ha entrenado con refuerzo (RL) para un harness de agente de programación específico y un nivel de esfuerzo de razonamiento (`low`, `high`, `xhigh`), con el objetivo de alinear el formato de tool calling, la plantilla de chat y la política de uso de herramientas con el harness destino.

La conversión se realizó con el script upstream `llama.cpp/convert_lora_to_gguf.py` (commit `e985837fb173`) en F16, y cada fichero se verificó con `gguf.GGUFReader` comprobando `general.type=adapter`, `adapter.type=lora`, `general.architecture=qwen4exp`, `adapter.lora.alpha=64.0` y la forma exacta y paridad numérica F16 de los 80 tensores LoRA frente al safetensors PEFT original, sin NaN ni Inf. Los adaptadores no solapan con los expertos enrutados, la tabla n-gram PLE ni `lm_head`, por lo que pueden apilarse con otros LoRA (por ejemplo, `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`) mediante múltiples flags `--lora`.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable (`enable_thinking`) y control de esfuerzo de razonamiento (`reasoning_effort`).
- Agentes de programación de múltiples pasos: uso de herramientas, edición de código y ejecución en terminal, con adaptaciones específicas por harness (OpenCode, Codex CLI, Hermes Agent, Pi, omp, dsh).
- Reducción del consumo de tokens de salida en tareas agénticas: entre un 19 % y un 57 % en SWE-bench Pro y entre un 9 % y un 54 % en Terminal-Bench según el adaptador.
- Mejora de precisión en algunos adaptadores: Codex CLI sube SWE-bench Pro `avg@3` de 57,5 % a 60,1 % y `pass@3` de 82,4 % a 86,3 %; omp sube Terminal-Bench `pass@3` de 71,9 % a 78,7 %.
- Soporte de tool calling y function calling a través de la plantilla Jinja (`--jinja`) y los `chat-template-kwargs` de `llama.cpp`.
- Capacidades multilingües: no disponibles (el paquete declara solo inglés; existe un LoRA separado de corrección multilingüe compatible).
- Visión y audio: no disponibles.

## Casos de uso

- Agente de programación en terminal con Codex CLI: aplicar `qwen4-35b-a3b-codex-xhigh-f16.gguf` sobre un GGUF Q4_K_XL de Qwen4-35B-A3B con `--ctx-size 65536` para obtener un agente local que mejora `pass@3` en SWE-bench Pro y Terminal-Bench respecto al modelo base sin reentrenar.
- Automatización de tareas SWE-bench-style en CI/CD: usar el adaptador `omp` para reducir un 57 % los tokens de salida en SWE-bench Pro y un 54 % en Terminal-Bench, lo que abarata y acelera ejecuciones repetidas de agentes sobre repositorios.
- Despliegue en entornos con ancho de banda limitado: al ser ficheros de 13 MiB, se puede cambiar de harness (OpenCode, Hermes, Pi, dsh) sin descargar modelos fusionados de 20-35 GB, aplicando el LoRA adecuado en cada `llama-server`.
- Integración con OpenCode: cargar `qwen4-35b-a3b-opencode-xhigh-f16.gguf` para obtener SWE-bench `pass@3` del 94,1 % con un 36 % menos de tokens en SWE-bench Pro y un 35 % menos en Terminal-Bench.
- Agentes de razonamiento con presupuesto de esfuerzo ajustable: el adaptador `pi-all-efforts-f16.gguf` cubre `low`, `high` y `xhigh` en un único fichero, útil para equilibrar coste y precisión según la tarea.
- Apilado con LoRA multilingüe: combinar estos adaptadores con `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` mediante varios `--lora` para añadir soporte multilingüe sin perder la adaptación al harness, ya que los tensores no se solapan.
- Evaluación comparativa de harnesses: servir el mismo modelo base con distintos adaptadores para medir el impacto del harness en tokens y precisión antes de elegir uno en producción.

## Benchmarks y rendimiento

Resultados citados en la model card (procedentes de las model cards upstream de harness-hub, Apache-2.0). SWE-bench Pro hard-51 y Terminal-Bench 2.1:

| Adaptador | SWE-bench Pro | Terminal-Bench 2.1 | Reducción de tokens |
|---|---|---|---|
| OpenCode `xhigh` | `pass@3` 94,1 % | No disponible | -36 % SWE-bench Pro, -35 % Terminal-Bench (63,2k→41,7k / 42,3k→27,5k) |
| Codex CLI `xhigh` | `avg@3` 57,5 %→60,1 %, `pass@3` 82,4 %→86,3 % | `pass@3` 76,4 %→80,9 % | -7 % Terminal-Bench |
| Hermes Agent `xhigh` | No disponible | No disponible | -19 % SWE-bench Pro (60,5k→50,4k), -22 % Terminal-Bench (39,7k→32,1k), 7-9 % menos llamadas a herramientas |
| Pi (low/high/xhigh) | No disponible | No disponible | -19 % a -33 % SWE-bench Pro, -9 % a -11 % Terminal-Bench a igual precisión |
| Pi `xhigh` preview | No disponible | No disponible | -36 % SWE-bench Pro (48,3k→30,1k), -47 % Terminal-Bench (38,3k→22,1k), ~2× más rápido en Terminal-Bench |
| omp `xhigh` | `avg@3` 64,7 %→68,0 % | `pass@3` 71,9 %→78,7 % | -57 % SWE-bench Pro, -54 % Terminal-Bench |
| dsh `xhigh` | No disponible | No disponible | -41 % SWE-bench Pro (65,3k→42,0k), -44 % Terminal-Bench (51,3k→30,0k) |

Nota de los autores upstream: si el único objetivo es reducir tokens en `xhigh`, probar primero el Qwen4-35B-A3B original con `reasoning_effort="low"` o `"high"`.

## Requisitos de hardware

- VRAM: no disponible en la información proporcionada (depende del GGUF base elegido; los adaptadores suman solo ~13 MiB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (el modelo base Qwen4-35B-A3B con cuantización Q4_K_XL se usa en los ejemplos de la model card, pero no se especifican requisitos de VRAM).
- Opciones de despliegue: `llama.cpp` (`llama-server` / `llama-cli`) con soporte `qwen4exp` (PR #33626 o posterior), flag `--lora`, `--jinja` y `--ctx-size 65536` en los ejemplos; el modelo base se referencia desde `unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_XL`.
- Latencia y throughput: no disponibles; se cita un ~2× de mejora en tiempo de ejecución de Terminal-Bench con el adaptador Pi `xhigh` preview.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF | LoRA GGUF para agentes de código | 13,13 MiB por adaptador | No disponible | Apache-2.0 | 7 adaptadores de harness-hub para Qwen4-35B-A3B; reducción de tokens del 19-57 % |
| harness-hub/Qwen4-35B-A3B-*-adapted-* | Adaptadores LoRA PEFT originales | No disponible | No disponible | Apache-2.0 | Versión fuente en safetensors; requieren fusión o conversión a GGUF |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA de corrección multilingüe | No disponible | No disponible | No disponible | Solo actúa sobre `output.weight`; compatible con este paquete vía `--lora` múltiple |

No se dispone de datos comparativos de otros paquetes de adaptadores LoRA GGUF para Qwen4-35B-A3B en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara inglés; para otros idiomas se requiere un LoRA adicional como el de corrección multilingüe.
- Los adaptadores están entrenados para un harness concreto: aplicar el LoRA de OpenCode en Codex CLI o viceversa puede degradar el formato de tool calling.
- Requiere una compilación de `llama.cpp` con soporte `qwen4exp` (PR #33626 o posterior); versiones anteriores no cargan la arquitectura.
- El recuento de parámetros del repo no está verificado y no debe usarse para estimar tamaño de pesos ni VRAM.
- Los benchmarks citados provienen de las model cards upstream de harness-hub y no se han reproducido de forma independiente en esta ficha.
- Riesgo de alucinación y sesgos: no disponibles (no se documentan en la información proporcionada).
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los adaptadores upstream.
- La model card recomienda probar primero el modelo base con `reasoning_effort="low"` o `"high"` antes de usar los adaptadores si el objetivo es solo reducir tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organización harness-hub: https://huggingface.co/harness-hub
- OpenCode: https://opencode.ai
- Codex CLI: https://github.com/openai/codex
- Pi: https://github.com/earendil-works/pi
- DeepSeek Harness (`dsh`): https://www.npmjs.com/package/@deepseek-ai/dsh
- Blog de adaptadores Qwen4 harness: https://huggingface.co/blog/qwen4-harness-adapters
- LoRA multilingüe compatible: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- GGUF base de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
