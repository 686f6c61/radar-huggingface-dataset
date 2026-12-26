# tahadhiab/ara-reason-qwen3-1.7b-grpo

## Resumen

`ara-reason-qwen3-1.7b-grpo` es un ajuste fino del modelo Qwen3-1.7B de Alibaba (distribuido en formato Unsloth) especializado en razonamiento matematico en arabe mediante Group Relative Policy Optimization (GRPO). Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab bajo el identificador `tahadhiab`, y resuelve un problema concreto: que un modelo de 1.7 mil millones de parametros genere cadenas de razonamiento en arabe estandar moderno (MSA) sin contaminacion de ingles, algo que los modelos base multilingues raramente garantizan en idiomas de baja representacion.

El modelo se entrena sobre `IFM/Arabic-gsm8k_verified`, un corpus de 7.473 ejemplos de entrenamiento y 1.306 de test con verificacion de no solapamiento via SHA-256. Su relevancia actual reside en la combinacion de tres factores: es desplegable en CPU y dispositivos Android con la cuantizacion `Q4_K_M` (~1.11 GB de RAM), alcanza un 98,85% de cumplimiento de formato y un 98,61% de pureza linguistica arabe en la etiqueta think, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones.

La arquitectura es la de Qwen3-1.7B, un transformer denso con modo de razonamiento estructurado, y la longitud de contexto del modelo base no se detalla en la ficha del autor, por lo que se reporta como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) con modo de razonamiento estructurado |
| Parametros totales | 1.700 millones (modelo base; recuento sin verificar) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` y `Q8_0` (ademas de adaptador LoRA PEFT en safetensors) |
| Idiomas soportados | Arabe (ar); el modelo base es multilingue pero el ajuste esta orientado a arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT), GGUF (`Q4_K_M`, `Q8_0`) |

Tamano del repositorio: 12.8 GB. Descargas historicas: 1.612. Fecha de creacion: 2026-12-14. Ultima actualizacion: 2026-12-26.

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-1.7B`, una version optimizada del Qwen3-1.7B de Alibaba. Sobre esa base se aplica un ajuste fino con Group Relative Policy Optimization (GRPO), una variante de optimizacion de politica que agrupa muestras y compara recompensas relativas dentro del grupo en lugar de usar un modelo critico independiente. La autoria reporta un regimen de entrenamiento en tres variantes: baseline `v0.2.0` (Qwen3-1.7B), GRPO-only `v1.0.0` y SFT mas Arabic-GRPO `v1.1.0`, con un ablation de tres vias cuyo diagrama se publica en el repositorio.

El conjunto de datos es `IFM/Arabic-gsm8k_verified`, con 7.473 ejemplos de entrenamiento y 1.306 de test; la verificacion de ausencia de fuga train/test se realizo con SHA-256. El artefacto distribuido corresponde a la version `v1.1.0` (SFT + Arabic-GRPO), que prioriza pureza linguistica y cumplimiento de formato sobre precision maxima de respuesta: la variante `v1.0.0` (GRPO-only) alcanza 53,06% de precision pero con cadenas think en ingles, mientras que `v1.1.0` obtiene 38,97% de precision con 98,61% de pureza arabe.

El formato de salida entrenado es explicito: una etiqueta think que contiene el razonamiento paso a paso en arabe estandar moderno y una etiqueta answer que contiene unicamente la respuesta numerica final. La longitud media de la cadena think es de 199,4 caracteres en `v1.1.0`, frente a 231,5 del baseline y 637,0 de `v1.0.0`.

## Capacidades

- Generacion de cadenas de razonamiento matematico paso a paso en arabe estandar moderno dentro de etiquetas think.
- Emision de respuesta final numerica aislada dentro de etiquetas answer, con 98,85% de cumplimiento de formato en el test set.
- Razonamiento aritmetico y de problemas verbales al estilo GSM8K en ingles estrechamente ligado a la formulacion arabe.
- Conversacion multi-turno (pipeline `text-generation`, etiqueta conversacional) con plantilla de chat estilo Qwen (`<|im_start|>system` / `<|im_start|>user` / `<|im_start|>assistant`).
- Capacidad multilingue heredada del modelo base Qwen3, aunque el ajuste esta optimizado para arabe y penaliza la fuga de ingles en el razonamiento.
- Inferencia offline en CPU y Android mediante GGUF `Q4_K_M`, integrable en `llama.cpp` y Ollama.
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente multi-paso en la informacion disponible.

## Casos de uso

- Tutoria matematica en arabe para educacion secundaria: el modelo emite el razonamiento en MSA paso a paso antes de la respuesta, lo que permite mostrar el proceso al alumnado con un 98,61% de pureza linguistica arabe y sin fugas de ingles.
- Inferencia en dispositivo movil sin conexion: con `ara-reason-qwen3-1.7b-grpo-Q4_K_M.gguf` (~1.11 GB) se ejecuta en Android via `llama.cpp` (por ejemplo, la integracion de la app SilentExec), util en entornos con conectividad intermitente o requisitos de privacidad.
- Asistente de ejercicios en aplicaciones educativas de mercado arabofono: el cumplimiento de formato del 98,85% permite parsear de forma fiable la etiqueta answer y validar la respuesta del usuario de forma automatica.
- Generacion de datasets sinteticos de razonamiento arabe: la salida estructurada (razonamiento en MSA mas respuesta aislada) sirve como material de entrenamiento para modelos mayores o para SFT posterior.
- Correccion automatica de soluciones numericas: el modelo puede comparar la respuesta del estudiante con su propio resultado y exponer el paso discrepante dentro de la cadena think.
- Investigacion en RL para idiomas de baja representacion: el repositorio publica curvas de recompensa, ablation de tres vias y ficheros de procedencia de evaluacion (`eval_results/*.jsonl`, `eval_manifest.json`), lo que lo convierte en una referencia reproducible para experimentos GRPO en arabe.
- Despliegue en servidores modestos o contenedores: con 1.7B de parametros y cuantizacion de 8 bits cabe en una GPU consumer, lo que permite servir un modelo de razonamiento arabe dedicado sin infraestructura de gran escala.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `IFM/Arabic-gsm8k_verified` (split `test`, N = 1.306). La metrica principal del model-index (accuracy, 38,97%, `verified: false`) corresponde a la version `v1.1.0` (SFT + Arabic-GRPO).

| Metrica | Baseline `v0.2.0` | GRPO-only `v1.0.0` | SFT+Arabic-GRPO `v1.1.0` | Delta `v1.1` vs `v0.2` |
|---|---|---|---|---|
| Precision (IC 95%) | 37,83% [35,07%, 40,51%] | 53,06% [50,54%, 55,59%] | 38,97% [36,22%, 41,65%] | +1,15 pp |
| Cumplimiento de formato | 19,91% | 70,29% | 98,85% | +78,94 pp |
| Pureza arabe (think) | 0,19% | 0,94% | 98,61% | +98,42 pp |
| Fuga de ingles (think) | 19,91% | 70,29% | 0,92% | -18,99 pp |
| Fuga CJK (think) | 0,00% | 0,00% | 0,08% | +0,08 pp |
| Longitud media think (chars) | 231,5 | 637,0 | 199,4 | -32,1 |
| Consistencia arabe media | 0,0007 | no disponible | 0,3941 | +0,3934 |

Los intervalos de confianza al 95% se calculan por bootstrap. La variante `v1.0.0` obtiene una precision notablemente superior (53,06%) a costa de un razonamiento en ingles (70,29% de fuga), mientras que `v1.1.0` sacrifica precision por coherencia linguistica. No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de GSM8K arabe (MMLU, HumanEval, GSM8K ingles, etc.).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,11 GB de RAM con `Q4_K_M` segun la model card; no se reporta cifra para `Q8_0` ni para el adaptador LoRA en precision nativa (fp16/bf16).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano (1.7B), una RTX 4090, A100 o H100 ejecutarian el modelo con holgura, pero no hay datos oficiales de latencia ni throughput.
- GPU consumer: si cabe; el autor menciona explicitamente ejecucion en CPU de consumo y dispositivos Android con el GGUF de 4 bits.
- Opciones de despliegue: Ollama (Modelfile incluido), `llama.cpp` (`llama-cli -hf tahadhiab/ara-reason-qwen3-1.7b-grpo:Q4_K_M`), interfaz Gradio local (`space/app.py`, dependencias en `space/requirements.txt`) y despliegue mediante adaptador PEFT sobre `unsloth/Qwen3-1.7B`.
- Latencia y throughput: no disponibles.
- Suite de pruebas: `pytest -v` para reproducir la evaluacion.
- Plataformas objetivo declaradas: Desktop, Termux en Android y la app SilentExec con catologo `llama.cpp` en el dispositivo.

## Comparativa con modelos similares

No hay datos publicados en la informacion disponible sobre modelos comparables con cifras propias; la tabla siguiente recoge solo lo declarado en este repositorio y marca como no disponible el resto.

| Modelo | Parametros | Contexto | Precision en Arabic GSM8K (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ara-reason-qwen3-1.7b-grpo` v1.1.0 | 1,7B | no disponible | 38,97% (IC 95%: 36,22%-41,65%) | Apache 2.0 | Hugging Face (safetensors, GGUF, Modelfile) |
| `ara-reason-qwen3-1.7b-grpo` v1.0.0 | 1,7B | no disponible | 53,06% (IC 95%: 50,54%-55,59%) | Apache 2.0 | Variante del mismo repositorio |
| Baseline Qwen3-1.7B (v0.2.0) | 1,7B | no disponible | 37,83% (IC 95%: 35,07%-40,51%) | Apache 2.0 | `unsloth/Qwen3-1.7B` |
| Otros modelos de razonamiento arabe de ~1-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La precision de respuesta (`v1.1.0`) es solo 1,15 puntos porcentuales superior al baseline, con intervalos de confianza al 95% que se solapan ampliamente (35,07-40,51 frente a 36,22-41,65); la mejora estadisticamente clara esta en formato y pureza linguistica, no en exactitud matematica.
- Las metricas son declaradas por el autor con `verified: false` en el model-index; no hay evaluacion independiente.
- Especializacion estrecha: el entrenamiento se limita a GSM8K arabe verificado, por lo que no hay evidencia de generalizacion a otros dominios matematicos, a otras tareas de razonamiento ni a otros idiomas.
- Riesgo de alucinacion: como modelo de 1.7B, la tasa de error en problemas de varios pasos puede ser sustancial; el 38,97% de precision implica que casi dos de cada tres respuestas seran incorrectas en el test set oficial.
- Fuga residual de ingles (0,92%) y de caracteres CJK (0,08%) en la cadena think, pequena pero no nula.
- El modelo esta entrenado para devolver solo una respuesta numerica dentro de la etiqueta answer; peticiones abiertas en formato libre pueden no seguir esa plantilla sin un prompt de sistema explicito.
- Idiomas: optimizado para arabe estandar moderno; no hay garantia de calidad en dialectos arabes.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales de copyleft, pero debe conservarse el aviso de licencia.
- Contexto: la longitud maxima de contexto del modelo base no se documenta en la ficha, por lo que no debe asumirse un valor concreto en produccion sin verificarlo.
- El recuento de parametros indicado por la plataforma esta sin verificar; no se deben inferir tamanos de pesos o requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo
- Demo interactiva (Space): https://huggingface.co/spaces/tahadhiab/ara-reason-qwen3-1.7b-demo
- Repositorio GitHub: https://github.com/tahadeab-ai/ara-reason-grpo
- Registro OTA centralizado: https://github.com/tahadeab-ai/edge-modelops-registry
- App Android SilentExec: https://github.com/tahadeab-ai/silent-exec
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/IFM/Arabic-gsm8k_verified
- Perfil del autor en GitHub: https://github.com/tahadeab-ai
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/taha-dhiab
- Perfil del autor en Kaggle: https://www.kaggle.com/tahadhiab
- Correo de contacto: tahadeab60@gmail.com
