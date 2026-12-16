# verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF

## Resumen

Qwen4-35B-A3B-Agent-LoRA-GGUF es un paquete de adaptadores LoRA en formato GGUF publicados por el usuario verycoololiver para el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos. El paquete convierte a GGUF siete adaptadores LoRA de la organizacion harness-hub, entrenados mediante RL para especializar el modelo en tareas de agente de programacion (coding-agent) sobre distintos harnesses: OpenCode, Codex CLI, Hermes Agent, Pi, Oh My Pi (omp) y DeepSeek Harness (dsh).

Cada adaptador pesa aproximadamente 13,13 MiB en precision F16, con rango r=32 y alpha=64, y se aplica dinamicamente sobre cualquier GGUF del modelo base Qwen4-35B-A3B mediante el flag `--lora` de llama.cpp, sin necesidad de fusionar pesos ni descargar de nuevo el modelo completo. El valor practico del paquete es que permite reducir el consumo de tokens de salida entre un 19% y un 57% en benchmarks de agentes (SWE-bench Pro y Terminal-Bench 2.1) y mejorar las tasas de exito en tareas de resolucion de issues y operaciones de terminal, manteniendo la licencia Apache-2.0.

La relevancia actual radica en que los flujos de trabajo con agentes de codigo consumen grandes cantidades de tokens por tarea; estos adaptadores ofrecen una via ligera (menos de 14 MiB por adaptador) para especializar un modelo MoE abierto en harnesses concretos sin reentrenar ni redistribuir el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura `qwen4exp` en llama.cpp), transformer con expertos enrutados |
| Parametros totales | 35.000 millones (indicado en el nombre del modelo base; no verificado) |
| Parametros activos | 3.000 millones (indicado en el nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean `--ctx-size 65536`) |
| Tipos de cuantizacion | Adaptadores en F16; el modelo base admite cuantizaciones GGUF como UD-Q4_K_XL |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA para llama.cpp); el modelo base se distribuye en GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Los adaptadores incluidos en este repositorio son LoRA de rango 32 y alpha 64, convertidos a GGUF con el script `convert_lora_to_gguf.py` de llama.cpp (commit `e985837fb173`) y verificados con `gguf.GGUFReader`: se comprobo `general.type=adapter`, `adapter.type=lora`, `adapter.lora.alpha=64.0` y la paridad numerica F16 de los 80 tensores de atencion (`blk.{3,7,...,39}.attn_{q,k,v,output}.weight.lora_{a,b}`) frente al `adapter_model.safetensors` original de PEFT, sin NaN ni Inf.

Los adaptadores fueron entrenados por harness-hub mediante aprendizaje por refuerzo (RL) para cada harness de agente de programacion, con variantes de esfuerzo de razonamiento (`low`, `high`, `xhigh`). Segun la model card, los LoRA no solapan con los expertos enrutados, la tabla PLE de n-gramas ni `lm_head`, por lo que pueden apilarse con otros adaptadores como `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` usando multiples flags `--lora`.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con control de esfuerzo de razonamiento (`reasoning_effort`: `low`, `high`, `xhigh`).
- Especializacion en tareas de agente de programacion: resolucion de issues (SWE-bench Pro) y operaciones de terminal (Terminal-Bench 2.1).
- Soporte de tool calling y uso de herramientas dentro de harnesses de agente (OpenCode, Codex CLI, Hermes Agent, Pi, omp, dsh).
- Razonamiento multi-paso y ejecucion de tareas agenticas con reduccion del numero de llamadas a herramientas (7-9% menos en el adaptador de Hermes).
- Capacidades multilingues: no disponibles en estos adaptadores (idioma declarado: ingles); existe un LoRA separado de correccion multilingue para el modelo base.
- Compatibilidad con llama.cpp (`llama-server` y `llama-cli`) mediante `--lora`, con soporte de plantilla Jinja (`--jinja`).

## Casos de uso

- Resolucion automatica de issues en repositorios: aplicar el adaptador de OpenCode o Codex sobre el modelo base y ejecutar el agente sobre un repositorio para generar parches; los datos de harness-hub reportan un `pass@3` de hasta el 94,1% en SWE-bench con el adaptador de OpenCode.
- Automatizacion de tareas de terminal y DevOps: el adaptador de omp reduce un 54% los tokens de salida en Terminal-Bench 2.1 y mejora el `pass@3` de 71,9% a 78,7%, lo que lo hace adecuado para agentes que ejecutan comandos y diagnostican fallos en entornos de servidor.
- Integracion en pipelines de CI/CD con Codex CLI: el adaptador de Codex mejora el `avg@3` en SWE-bench Pro de 57,5% a 60,1% y el `pass@3` en Terminal-Bench de 76,4% a 80,9%, con un 7% menos de tokens, util para revisiones y correcciones automaticas en integracion continua.
- Agentes de codigo de bajo coste en produccion: al reducir entre un 19% y un 57% los tokens de salida segun el harness, estos adaptadores permiten desplegar agentes con presupuesto de tokens ajustado usando un GGUF cuantizado del modelo base en llama-server.
- Despliegue local en estaciones de trabajo: al ser adaptadores de 13 MiB que se aplican sobre un GGUF existente, un equipo puede cambiar de harness (OpenCode, Pi, Hermes) sin descargar de nuevo el modelo de 20-35 GB fusionado.
- Evaluacion comparativa de harnesses: el paquete permite probar el mismo modelo base con distintos adaptadores de harness en un entorno controlado, lo que facilita medir el efecto del harness sobre el consumo de tokens y la tasa de exito.
- Combinacion con correcciones adicionales: al no solapar con expertos enrutados ni `lm_head`, los adaptadores pueden apilarse con otros LoRA (por ejemplo, el de correccion multilingue) mediante multiples flags `--lora` para agentes que necesiten varios idiomas.

## Benchmarks y rendimiento

Resultados citados por la model card, procedentes de las model cards de harness-hub (SWE-bench Pro hard-51 y Terminal-Bench 2.1):

| Adaptador | Harness / esfuerzo | Metrica | Base | Con adaptador | Cambio en tokens de salida |
|---|---|---|---|---|---|
| opencode-xhigh | OpenCode (`xhigh`) | SWE-bench Pro `pass@3` | no disponible | 94,1% | -36% SWE-bench Pro; -35% Terminal-Bench (63,2k a 41,7k / 42,3k a 27,5k) |
| codex-xhigh | Codex CLI (`xhigh`) | SWE-bench Pro `avg@3` / `pass@3` | 57,5% / 82,4% | 60,1% / 86,3% | -7% Terminal-Bench |
| codex-xhigh | Codex CLI (`xhigh`) | Terminal-Bench `pass@3` | 76,4% | 80,9% | -7% |
| hermes-xhigh | Hermes Agent (`xhigh`) | SWE-bench Pro / Terminal-Bench | no disponible | no disponible | -19% SWE-bench Pro (60,5k a 50,4k); -22% Terminal-Bench (39,7k a 32,1k); 7-9% menos llamadas a herramientas |
| pi-all-efforts | Pi (`low` / `high` / `xhigh`) | SWE-bench Pro `avg@3` low / high | 69,3% / 68,6% | 74,5% / 71,2% | 2-13% menos tokens |
| pi-all-efforts | Pi (`xhigh`) | Terminal-Bench `pass^3` | 58,2% | 64,6% | 2-13% menos tokens |
| pi-xhigh | Pi (`xhigh`) | SWE-bench Pro / Terminal-Bench | no disponible | no disponible | -36% SWE-bench Pro (48,3k a 30,1k); -47% Terminal-Bench (38,3k a 22,1k); ~2x mas rapido en tiempo de pared en Terminal-Bench |
| omp-xhigh | Oh My Pi (`xhigh`) | SWE-bench Pro `avg@3` | 64,7% | 68,0% | -57% SWE-bench Pro; -54% Terminal-Bench |
| omp-xhigh | Oh My Pi (`xhigh`) | Terminal-Bench `pass@3` | 71,9% | 78,7% | -54% Terminal-Bench |
| dsh-xhigh | DeepSeek Harness (`xhigh`) | SWE-bench Pro / Terminal-Bench | no disponible | no disponible | -41% SWE-bench Pro (65,3k a 42,0k); -44% Terminal-Bench (51,3k a 30,0k) |

Nota de harness-hub: si el unico objetivo es reducir el consumo de tokens en `xhigh`, conviene probar primero el modelo base Qwen/Qwen4-35B-A3B con `reasoning_effort="low"` o `"high"`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada para el modelo base; los adaptadores LoRA anaden solo ~13 MiB por adaptador en F16.
- GPU recomendadas: no disponible. Los ejemplos de la model card usan `unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_XL` con `--ctx-size 65536`, lo que implica un GGUF cuantizado en Q4; no se especifica GPU concreta.
- Cabe en GPU consumer: no disponible; depende de la cuantizacion del GGUF base y del contexto configurado.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`) con soporte para la arquitectura `qwen4exp` (PR `#33626` o posterior), flag `--lora`, `--jinja` y `--chat-template-kwargs` para activar thinking y `reasoning_effort`. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no se publican cifras absolutas; la model card cita un tiempo de pared aproximadamente 2x mas rapido en Terminal-Bench con el adaptador de Pi `xhigh` respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Agent-LoRA-GGUF (este) | 35B totales / 3B activos (modelo base) | no disponible | Adaptadores LoRA GGUF para agentes de codigo | Apache-2.0 | Hugging Face, 625 descargas, 1 like |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Modelo MoE generalista | no disponible | Hugging Face |
| harness-hub/Qwen4-35B-A3B-*-adapted (originales) | 35B totales / 3B activos | no disponible | Adaptadores PEFT originales antes de conversion a GGUF | Apache-2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35B totales / 3B activos | no disponible | LoRA de correccion multilingue | no disponible | Hugging Face |

La ventaja de este paquete frente a los adaptadores originales de harness-hub es el formato GGUF compatible con llama.cpp y su tamano reducido (13,13 MiB), que evita fusionar y redistribuir el modelo completo. Frente al modelo base, aporta especializacion en harnesses concretos con menor consumo de tokens.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; al tratarse de un modelo de codigo y agentes, los parches y comandos generados deben validarse en ejecucion (tests, revision).
- Limitaciones de contexto o idioma: los adaptadores estan orientados a ingles; el contexto maximo del modelo base no se especifica en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial; los resultados de benchmarks se citan de las model cards de harness-hub y deben verificarse en el uso concreto.
- Requiere una version de llama.cpp con soporte para la arquitectura `qwen4exp` (PR `#33626` o posterior); versiones anteriores no cargaran los adaptadores.
- Los datos de parametros (35B totales / 3B activos) provienen del nombre del modelo y no estan verificados; el recuento de parametros del repositorio no debe usarse para inferir tamano de pesos ni VRAM.
- Los adaptadores estan especializados por harness: aplicar el adaptador de un harness con otro distinto puede degradar el rendimiento.
- El repositorio tiene un tamano de 0,1 GB y solo 1 like; es un paquete de conversion de terceros, no oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion harness-hub: https://huggingface.co/harness-hub
- Adaptador OpenCode: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Adaptador Codex: https://huggingface.co/harness-hub/Qwen4-35B-A3B-codex-adapted-xhigh-preview
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Adaptador Pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Adaptador Pi xhigh: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Adaptador omp: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-xhigh-preview
- Adaptador dsh: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted-xhigh-preview
- LoRA multilingue compatible: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- OpenCode: https://opencode.ai
- Codex CLI: https://github.com/openai/codex
- Pi: https://github.com/earendil-works/pi
- DeepSeek Harness (dsh): https://www.npmjs.com/package/@deepseek-ai/dsh
