# verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF

## Resumen

Qwen4-35B-A3B-Agent-LoRA-GGUF es un paquete de adaptadores LoRA convertidos a formato GGUF para su uso directo con `llama.cpp` mediante el flag `--lora`, pensados para el modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario verycoololiver y recoge las conversiones de los siete adaptadores de RL para agentes de codigo publicados por harness-hub bajo licencia Apache-2.0. Cada archivo pesa aproximadamente 13,13 MiB en F16, con rango 32 y alpha 64, lo que permite aplicar el adaptador sobre cualquier GGUF existente del modelo base sin necesidad de descargar un modelo fusionado de 20-35 GB.

El problema que resuelve es practico: los adaptadores originales estan en formato PEFT (safetensors) y no son directamente utilizables por `llama.cpp`. Esta publicacion ofrece la conversion a GGUF verificada numericamente (paridad F16 exacta, sin NaN ni Inf) y apilable con otros LoRA que no solapen tensores, como el Multilingual-Fix-LoRA. El objetivo declarado de los adaptadores es reducir el consumo de tokens y mejorar las tasas de exito en tareas de agente de codigo (SWE-bench Pro, Terminal-Bench 2.1) sobre el modelo base sin adaptar.

Los adaptadores estan especializados por harness (OpenCode, Codex CLI, Hermes, Pi, Oh My Pi y DeepSeek Harness) y por nivel de esfuerzo de razonamiento (`low`, `high`, `xhigh`). El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el modelo base Qwen4-35B-A3B es un MoE con 35B parametros totales y 3B activos segun la nomenclatura del identificador, aunque el dato de parametros reales del safetensors del adaptador es de 6.881.280.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre base MoE Qwen4-35B-A3B; arquitectura GGUF `qwen4exp` |
| Parametros totales | 6.881.280 (dato real del safetensors del adaptador); modelo base: 35B segun nomenclatura |
| Parametros activos | 3B segun nomenclatura del modelo base (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `--ctx-size 65536`) |
| Tipos de cuantizacion | LoRA en F16; el modelo base admite GGUF cuantizados (ej. UD-Q4_K_XL de unsloth) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); origen PEFT safetensors |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA de rango 32 y alpha 64 sobre las capas de atencion del modelo base. La verificacion realizada con `gguf.GGUFReader` confirma `general.type=adapter`, `adapter.type=lora`, `general.architecture=qwen4exp` y `adapter.lora.alpha=64.0`, con los 80 tensores de atencion (`blk.{3,7,...,39}.attn_{q,k,v,output}.weight.lora_{a,b}`) comprobados en forma y paridad numerica F16 contra el `adapter_model.safetensors` PEFT de origen, sin NaN ni Inf. Los adaptadores no tocan los expertos enrutados, la tabla n-gram PLE ni `lm_head`, lo que permite apilarlos con otros LoRA que solo modifiquen `output.weight`.

El entrenamiento de los adaptadores originales es de RL para agentes de codigo, realizado por harness-hub por separado para cada harness y nivel de esfuerzo. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni el algoritmo exacto de RL empleado. La conversion a GGUF se hizo con `llama.cpp/convert_lora_to_gguf.py` (commit `e985837fb173`, F16).

## Capacidades

- Mejora del comportamiento agentico en tareas de codigo: reduccion del consumo de tokens de salida y aumento de tasas de exito en SWE-bench Pro y Terminal-Bench 2.1 segun los resultados reportados por harness-hub.
- Especializacion por harness: cada adaptador esta afinado para un entorno concreto (OpenCode, Codex CLI, Hermes Agent, Pi, Oh My Pi, DeepSeek Harness).
- Control del esfuerzo de razonamiento: variantes para `low`, `high` y `xhigh` (Pi incluye un modelo "soup" con todos los esfuerzos).
- Compatibilidad con tool calling y flujos multi-paso heredada del modelo base Qwen4-35B-A3B.
- Apilable con otros LoRA que no solapen tensores (por ejemplo, correccion multilingue sobre `output.weight`).
- Solo idioma ingles declarado en la model card.

## Casos de uso

- Reduccion de coste en pipelines de agente de codigo: aplicar el adaptador OpenCode `xhigh` sobre un GGUF Q4_K_XL para recortar el gasto de tokens de salida en torno al 35-36 % en SWE-bench Pro y Terminal-Bench, segun los datos citados de harness-hub.
- Despliegue local con `llama-server`: cargar el LoRA con `--lora` junto a un GGUF cuantizado del modelo base y `--ctx-size 65536` para servir un agente de terminal en una maquina propia sin re-descargar el modelo fusionado.
- Integracion con Codex CLI: usar el adaptador codex-xhigh para elevar las tasas `avg@3` y `pass@3` en SWE-bench Pro y Terminal-Bench manteniendo el mismo binario de `llama.cpp`.
- Agente de terminal de bajo consumo: el adaptador omp-xhigh reporta reducciones de hasta el 57 % en tokens de salida en SWE-bench Pro, util para entornos con presupuesto de contexto o coste por token ajustado.
- Evaluacion comparativa de harnesses: al disponer de un adaptador por harness, permite medir el mismo modelo base bajo distintos entornos de agente sin cambiar de pesos.
- Correccion de sesgos multilingues en produccion: apilar este LoRA con el Multilingual-Fix-LoRA de LPFchan (que solo modifica `output.weight`) para combinar mejora agentica y cobertura de idiomas.

## Benchmarks y rendimiento

Resultados reportados por harness-hub y citados en la model card del repositorio (SWE-bench Pro hard-51 / Terminal-Bench 2.1):

| Adaptador | SWE-bench Pro | Terminal-Bench 2.1 | Tokens de salida |
|---|---|---|---|
| opencode-xhigh | pass@3 94,1 %; -36 % tokens | -35 % tokens (42,3k → 27,5k) | 63,2k → 41,7k |
| codex-xhigh | avg@3 57,5 % → 60,1 %; pass@3 82,4 % → 86,3 % | pass@3 76,4 % → 80,9 % (-7 % tokens) | no disponible |
| hermes-xhigh | -19 % tokens (60,5k → 50,4k); 7-9 % menos llamadas a herramientas | -22 % tokens (39,7k → 32,1k) | no disponible |
| pi-all-efforts | avg@3 low 69,3 % → 74,5 %; high 68,6 % → 71,2 % | pass^3 xhigh 58,2 % → 64,6 % | 2-13 % menos |
| pi-xhigh | -36 % tokens (48,3k → 30,1k) | -47 % tokens (38,3k → 22,1k); ~2x mas rapido en tiempo real | no disponible |
| omp-xhigh | avg@3 64,7 % → 68,0 %; -57 % tokens | pass@3 71,9 % → 78,7 %; -54 % tokens | no disponible |
| dsh-xhigh | -41 % tokens (65,3k → 42,0k) | -44 % tokens (51,3k → 30,0k) | no disponible |

Nota de harness-hub recogida en la model card: si el unico objetivo es reducir tokens en `xhigh`, conviene probar primero el modelo base sin adaptar con `reasoning_effort="low"` o `"high"`.

## Requisitos de hardware

- Los LoRA ocupan unos 13,13 MiB cada uno en F16, por lo que el requisito de VRAM lo determina el GGUF del modelo base, no el adaptador.
- El modelo base Qwen4-35B-A3B es un MoE de 35B totales y 3B activos; en cuantizacion Q4_K_XL el peso ronda los 18-20 GB, por lo que cabe en GPU de 24 GB (RTX 4090, A6000) con contexto moderado.
- Para `--ctx-size 65536` conviene disponer de 48 GB o mas de VRAM (A100 80 GB, H100, RTX 6000 Ada) o recurrir a offload parcial a CPU.
- Despliegue mediante `llama.cpp` (`llama-server`, `llama-cli`) con soporte de arquitectura `qwen4exp` (PR #33626 o posterior); es el unico runtime indicado en la informacion disponible.
- No se proporcionan datos de latencia ni throughput absolutos; el unico dato de rendimiento temporal es el "~2x mas rapido en tiempo real" reportado para pi-xhigh en Terminal-Bench.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Agent-LoRA-GGUF (este) | LoRA sobre 35B/3B | no disponible | Apache-2.0 | GGUF LoRA | Adaptadores de agente apilables |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache-2.0 | safetensors, GGUF | Sin adaptador; referencia de partida |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre 35B/3B | no disponible | no disponible | LoRA | Solo modifica `output.weight`; apilable con este |
| Adaptadores harness-hub originales (PEFT) | LoRA sobre 35B/3B | no disponible | Apache-2.0 | safetensors | Origen de las conversiones; requieren fusion o runtime PEFT |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el uso en castellano u otros idiomas no esta validado para estos adaptadores.
- Los benchmarks citados provienen de las model cards de harness-hub y no han sido reproducidos de forma independiente en este repositorio.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso en produccion ni validacion de la comunidad.
- Requiere una version de `llama.cpp` con soporte de `qwen4exp` (PR #33626 o posterior); versiones anteriores no cargaran el adaptador.
- El apilado con otros LoRA solo es seguro si no solapan tensores; el autor indica que este adaptador no toca expertos enrutados, tabla PLE ni `lm_head`, pero conviene verificar antes de combinar.
- Riesgo de alucinacion y sesgos heredado del modelo base Qwen4-35B-A3B; no se documentan mitigaciones especificas en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base y de los adaptadores de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion harness-hub: https://huggingface.co/harness-hub
- Adaptador OpenCode: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Adaptador Codex CLI: https://huggingface.co/harness-hub/Qwen4-35B-A3B-codex-adapted-xhigh-preview
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Adaptador Pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Adaptador Pi xhigh: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Adaptador Oh My Pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-xhigh-preview
- Adaptador DeepSeek Harness: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted-xhigh-preview
- LoRA multilingue apilable: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- OpenCode: https://opencode.ai
- Codex CLI: https://github.com/openai/codex
- Pi: https://github.com/earendil-works/pi
- DeepSeek Harness (npm): https://www.npmjs.com/package/@deepseek-ai/dsh
