# verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF

## Resumen

Qwen4-35B-A3B-Agent-LoRA-GGUF es un paquete de adaptadores LoRA convertidos a formato GGUF para `llama.cpp`, publicados por el usuario verycoololiver, que se aplican sobre el modelo base Qwen/Qwen4-35B-A3B. No es un modelo completo, sino un conjunto de siete adaptadores de bajo rango (r=32, alpha=64) entrenados por harness-hub mediante RL para especializar el modelo base en el uso de arneses de agentes de programación concretos: OpenCode, Codex CLI, Hermes Agent, Pi, Oh My Pi (omp) y DeepSeek Harness (dsh).

El objetivo es reducir el consumo de tokens de salida y mejorar las métricas en tareas de ingeniería de software (SWE-bench Pro, Terminal-Bench) sin necesidad de volver a descargar un modelo fusionado de 20-35 GB. Cada adaptador ocupa aproximadamente 13,8 MiB y se carga dinámicamente con el flag `--lora` de `llama.cpp`, permitiendo incluso apilar varios adaptadores (por ejemplo, junto al LoRA Multilingual Fix de LPFchan) porque no solapan con los expertos enrutados, la tabla PLE n-gram ni `lm_head`.

Es relevante ahora porque el ecosistema de agentes de código (OpenCode, Codex, Hermes) requiere formatos de interacción muy específicos, y estos adaptadores permiten ajustar un modelo MoE de 35B/3B activos sobre hardware de consumo con una huella mínima de almacenamiento. La conversión está verificada tensor a tensor contra los PEFT originales, con paridad numérica F16 exacta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MoE (Qwen4-35B-A3B, `qwen4exp` en `llama.cpp`) |
| Parametros totales | Adapter LoRA: ~13,8 MiB en F16 por fichero (base 35B) |
| Parametros activos | No disponible para el adaptador (base A3B, 3B activos) |
| Longitud de contexto | No disponible (se recomienda `--ctx-size 65536` en los ejemplos) |
| Tipos de cuantizacion | F16 (adaptador); el modelo base admite GGUF cuantizado (`UD-Q4_K_XL`, etc.) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); origen PEFT `adapter_model.safetensors` |

## Arquitectura y entrenamiento

Los adaptadores son LoRAs de rango 32 con alpha 64 aplicados sobre las capas de atención del modelo base (`blk.{3,7,...,39}.attn_{q,k,v,output}`, 80 tensores de atención en total). El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos, etiquetado en el repo como `qwen4_moe` / `qwen4exp`. Los LoRAs fueron entrenados por harness-hub mediante refuerzo (RL) específicamente para cada arnés de agente (OpenCode, Codex CLI, Hermes, Pi, omp, dsh) y distintos niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`).

La conversión a GGUF se realizó con el `convert_lora_to_gguf.py` de `llama.cpp` (commit `e985837fb173`), en arquitectura `qwen4exp` y precisión F16. La verificación se hizo con `gguf.GGUFReader`, comprobando `general.type=adapter`, `adapter.type=lora`, `adapter.lora.alpha=64.0`, la forma y paridad numérica F16 de los 80 tensores de atención frente al PEFT de origen y ausencia de NaNs/Infs. Se reporta una delta máxima de 0.0000 en la mayoría de los ficheros y 8e-6 en el de Pi (bit-exact F16). Los adaptadores no interfieren con los expertos enrutados, la tabla PLE n-gram ni `lm_head`, lo que permite combinarlos con otros LoRAs.

## Capacidades

- Uso como adaptador drop-in sobre cualquier GGUF del modelo base Qwen4-35B-A3B (unsloth, ggml-org, ISTA-DASLab GSQ-RCO, strata-engine, gr0010/TableFree).
- Especialización en arneses de agentes de código: OpenCode, Codex CLI, Hermes Agent, Pi (low/high/xhigh), Oh My Pi (omp) y DeepSeek Harness (dsh).
- Reducción de tokens de salida en tareas de agente SWE-bench Pro y Terminal-Bench 2.1 (hasta -57% en SWE-bench Pro con el adaptador omp).
- Soporte de `reasoning_effort` (`low`, `high`, `xhigh`) vía `--chat-template-kwargs` en `llama-server`.
- Compatible con modo thinking (etiquetas think) del modelo base, activado con `"enable_thinking": true`.
- Carga con `llama.cpp` mediante `--lora`; permite apilar varios adaptadores simultáneamente.
- Capacidad multilingüe del modelo base no cubierta por estos adaptadores (la model card declara solo inglés); existe un LoRA Multilingual Fix separado.

## Casos de uso

- Ejecución de agentes de programación autónomos en local: cargando, por ejemplo, el LoRA de OpenCode sobre Qwen4-35B-A3B GGUF, el modelo consume menos tokens de salida (-36% en SWE-bench Pro) al resolver tareas en el arnés OpenCode, ideal para entornos con coste por token.
- Integración con Codex CLI: el adaptador codex-xhigh mejora pass@3 en SWE-bench Pro de 82,4% a 86,3% y en Terminal-Bench de 76,4% a 80,9%, útil para pipelines que ya usan el CLI de Codex y necesitan un modelo local.
- Automatización de terminal con Terminal-Bench: el adaptador Pi xhigh reduce ~47% los tokens de salida y, según la model card, acelera ~2× el tiempo de pared en Terminal-Bench, adecuado para tareas de terminal de varios pasos.
- Uso en Oh My Pi (`omp`): con reducción del -57% de tokens en SWE-bench Pro y mejora de avg@3 de 64,7% a 68,0%, útil para equipos que emplean ese arnés y quieren un modelo local afín.
- DeepSeek Harness (`dsh`): -41% en SWE-bench Pro y -44% en Terminal-Bench en tokens de salida, para pipelines de agentes sobre `@deepseek-ai/dsh`.
- Combinación con el LoRA Multilingual Fix: al no solapar con `output.weight` ni con el resto de tensores relevantes, se puede cargar un adaptador de arnés y el Multilingual Fix con múltiples `--lora`, cubriendo escenarios bilingües con un único GGUF base.
- Prototipado con presupuesto de VRAM: al añadir solo ~14 MiB de almacenamiento, permite ajustar el comportamiento del agente sin fusionar modelos de 20-35 GB, útil en entornos de desarrollo con ancho de banda limitado.

## Benchmarks y rendimiento

Los resultados proceden de las model cards de los repositorios harness-hub (Apache-2.0) y se refieren al modelo base con cada LoRA aplicado. SWE-bench Pro hard-51 y Terminal-Bench 2.1:

| Adaptador | Arnés | SWE-bench Pro avg@3 | SWE-bench Pro pass@3 | Terminal-Bench pass@3 | Tokens de salida |
|---|---|---|---|---|---|
| opencode-xhigh | OpenCode | no disponible | 94,1% | no disponible | -36% SWE-bench Pro / -35% Terminal-Bench (63,2k→41,7k / 42,3k→27,5k) |
| codex-xhigh | Codex CLI | 57,5%→60,1% | 82,4%→86,3% | 76,4%→80,9% | -7% |
| hermes-xhigh | Hermes Agent | no disponible | no disponible | no disponible | -19% SWE-bench Pro / -22% Terminal-Bench; 7–9% menos llamadas a herramientas |
| pi (low/high/xhigh) | Pi | no disponible | no disponible | no disponible | -19% a -33% SWE-bench Pro / -9% a -11% Terminal-Bench |
| pi-xhigh | Pi | no disponible | no disponible | no disponible | -36% SWE-bench Pro / -47% Terminal-Bench (48,3k→30,1k / 38,3k→22,1k); ~2× tiempo de pared |
| omp-xhigh | Oh My Pi | 64,7%→68,0% | no disponible | 71,9%→78,7% | -57% SWE-bench Pro / -54% Terminal-Bench |
| dsh-xhigh | DeepSeek Harness | no disponible | no disponible | no disponible | -41% SWE-bench Pro / -44% Terminal-Bench (65,3k→42,0k / 51,3k→30,0k) |

No hay benchmarks del adaptador en sí (es un LoRA); las cifras corresponden al modelo base con el LoRA aplicado. La model card advierte que, si el único objetivo es reducir tokens en `xhigh`, se pruebe primero el modelo base con `reasoning_effort="low"` o `"high"`.

## Requisitos de hardware

- VRAM para inferencia: no disponible como cifra concreta en la información proporcionada. La model card indica que se puede usar cualquier GGUF del modelo base (por ejemplo `unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_XL`) y que no hace falta descargar un modelo fusionado de 20-35 GB; el adaptador añade solo ~13,8 MiB.
- GPU recomendadas: no disponible en la información. El ejemplo de uso muestra `llama-server` con `--ctx-size 65536` y cuantización `UD-Q4_K_XL`, lo que sugiere presupuestos de VRAM propios de un MoE de 35B cuantizado a 4 bits; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: no disponible como dato explícito; depende del GGUF elegido del modelo base.
- Opciones de despliegue: `llama-server` y `llama-cli` de `llama.cpp` (se requiere build con soporte `qwen4exp`, PR `#33626` o posterior). No se mencionan vLLM, TGI, Ollama ni otros.
- Latencia y throughput: no se ofrecen cifras absolutas; la model card de Pi reporta ~2× de mejora en tiempo de pared en Terminal-Bench para el adaptador pi-xhigh.

## Comparativa con modelos similares

No hay comparativas directas del adaptador con otros adaptadores LoRA en la información disponible. Como referencia, la model card menciona la posibilidad de combinar con el LoRA Multilingual Fix de LPFchan:

| Elemento | Tipo | Licencia | Tamaño | Uso |
|---|---|---|---|---|
| Qwen4-35B-A3B-Agent-LoRA-GGUF (este repo) | 7 LoRAs GGUF para arneses | Apache-2.0 | ~13,8 MiB por fichero | Aplicar sobre GGUF de Qwen4-35B-A3B con `--lora` |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA multilingüe | no disponible | no disponible | Carga con múltiples `--lora` (solo afecta `output.weight`) |
| Base Qwen/Qwen4-35B-A3B | Modelo base MoE | no disponible | 35B totales, 3B activos | Inferencia general sin adaptador |

No se dispone de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Los adaptadores solo están orientados a arneses concretos (OpenCode, Codex, Hermes, Pi, omp, dsh) y a tareas de agente de programación; el uso fuera de esos arneses puede no aportar las mejoras reportadas.
- La model card advierte que, si solo se busca reducir tokens en `xhigh`, puede ser más sencillo usar el modelo base con `reasoning_effort="low"` o `"high"`.
- Idioma declarado: inglés. El uso en castellano u otros idiomas no está cubierto por estos adaptadores; requiere añadir el LoRA Multilingual Fix de LPFchan.
- Licencia Apache-2.0 aplicada al repositorio; no se especifica la licencia del modelo base dentro de la información disponible, por lo que conviene verificarla antes de uso comercial en producción.
- Es un adaptador LoRA, no un modelo autónomo: requiere descargar el GGUF del modelo base y un `llama.cpp` con soporte `qwen4exp` (PR `#33626` o posterior); versiones antiguas no cargarán estos ficheros.
- Riesgo de alucinación y sesgos: no se ha reportado información específica sobre sesgos ni evaluaciones de seguridad en la documentación disponible; al ser un modelo base de 35B cuantizado a 4 bits en uso común, el rendimiento numérico puede variar respecto a F16/BF16.
- Precaución de recuento de parámetros: el dato de 35B/3B proviene del nombre del modelo base y de las etiquetas, no de la verificación en este repositorio.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organización harness-hub: https://huggingface.co/harness-hub
- Blog de adaptadores harness: https://huggingface.co/blog/qwen4-harness-adapters
- LoRA Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- OpenCode: https://opencode.ai
- Codex CLI: https://github.com/openai/codex
- Pi: https://github.com/earendil-works/pi
- DeepSeek Harness (`dsh`): https://www.npmjs.com/package/@deepseek-ai/dsh
- Adaptadores upstream (ejemplos): https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview, https://huggingface.co/harness-hub/Qwen4-35B-A3B-codex-adapted-xhigh-preview, https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview, https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted, https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview, https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-xhigh-preview, https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted-xhigh-preview
