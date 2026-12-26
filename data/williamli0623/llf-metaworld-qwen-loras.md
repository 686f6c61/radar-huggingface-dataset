# williamli0623/llf-metaworld-qwen-loras

## Resumen

llf-metaworld-qwen-loras es un repositorio de adaptadores LoRA (PEFT) publicados por el usuario williamli0623 dentro del proyecto "One Feedback Program, Three Uses: Action-Withholding Guidance, Distillation, and RL in Meta-World" (CommE5069-Team19). No es un modelo base, sino diez adaptadores de rango 16 (alpha 32) que se aplican sobre tres modelos de la familia Qwen3: Qwen3.5-9B, Qwen3-14B y Qwen3.8-27B-FP8.

El contenido es en su totalidad para el entorno de control robotico Meta-World y la tarea de razonamiento con retroalimentacion LLF-Bench. Seis adaptadores provienen de etapa SFT (destilacion o demostraciones expertas por tarea) y cuatro de etapa RL con GRPO. El interes para desarrolladores e investigadores es que documenta un flujo completo de teaching con retroalimentacion programatica: destilacion supervisada, guiado con accion retenida y refuerzo, todo con verificacion bit a bit frente al modelo base.

El repo ocupa 1.8 GB totales (920,7 MB de pesos LoRA declarados en la model card), con licencia Apache-2.0 y sin metricas de descargas ni likes. Es un artefacto de investigacion reciente (23 de diciembre de 2026), de interes acotado a quienes trabajan en agentes robotico-ambientales y reutilizacion de programas de retroalimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformers Qwen (modelos base de la serie Qwen3) |
| Parametros totales | No aplica (adaptadores): rango 16, alpha 32; tamanos por adaptador de 74,0 MB a 200,4 MB |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; el adaptador `mt3-q9b-grpo-s42-facts` se entreno con ctx 24576 |
| Tipos de cuantizacion | Los adaptadores se exportan en BF16; el base `Qwen3.8-27B-FP8` usa FP8 con dequantizacion por bloques 128x128; no se indican cuantizaciones GGUF/INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (los modelos base tienen su propia licencia; el repo gemma companion usa licencia Gemma) |
| Formato de pesos | safetensors en formato PEFT; exportacion exacta desde `lora_state.pt` (BF16) para GRPO y SVD de rango 16 para SFT |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre modelos causales de la familia Qwen3 en tres tamanos: Qwen3.5-9B, Qwen3-14B y Qwen3.8-27B-FP8. La model card advierte que Qwen3.5-9B requiere `AutoModelForImageTextToText` en transformers 5.x. Todos los LoRA tienen rango 16 y alpha 32.

El entrenamiento se organiza en dos bloques. Por un lado, seis adaptadores SFT: expertos por tarea con 315 demos (8 tareas, 21,0M tokens), expertos con 32 tareas y 555 demos (10,1M tokens), maestros por programa con 395, 640 o 640 demos (hasta 7,8M tokens), y un maestro destilado de Qwen3.8-27B + Gen-1 (395 demos, 19,7M tokens). Por otro, cuatro adaptadores GRPO (RL) sobre Meta-World MT3 con tres modalidades de retroalimentacion: `none` (sin guia), `facts` y `hn` (hard negative). Los checkpoints SFT se recuperaron mediante SVD de rango 16 lossless frente a su snapshot base exacto, con dequantizacion FP8 blockwise 128x128 para el modelo de 27B; todos los tensores no objetivo se verificaron identicos (`nz=0`). Los adaptadores GRPO se exportaron directamente desde `lora_state.pt`.

## Capacidades

- Generacion de texto y razonamiento sobre tareas de Meta-World (control de brazo robotico de 32 tareas).
- Aprendizaje por refuerzo con GRPO para politicas de accion en tareas MT3, con y sin retroalimentacion.
- Destilacion de maestros expertos (expertos por tarea y por programa) a modelos Qwen mas pequenos.
- Uso de retroalimentacion programatica LLF-Bench como senal de aprendizaje.
- Soporte de tool calling: no disponible explicitamente; hereda las capacidades del modelo base Qwen3, no documentadas en el repo.
- Capacidades multilingues: no disponible.
- Carga via PEFT (`PeftModel.from_pretrained`) con `subfolder` por adaptador.

## Casos de uso

- Evaluacion de politicas GRPO en Meta-World: cargar `rl/mt3-q9b-grpo-s42-facts` sobre Qwen3.5-9B para reproducir la puntuacion 60/60 (AUC 98,5%) en la tarea MT3 con retroalimentacion `facts` a contexto 24576.
- Comparativa de senales de feedback: usar los tres adaptadores `grpo-s42-none`, `facts` y `hn` para medir el impacto de la guia de retroalimentacion en el rendimiento de MT3 (22/60 frente a 60/60).
- Distilacion de maestros: aplicar `sft/qwen3.5-9b-matched32` (433/540, 80,2%) para obtener una politica de tarea con rendimiento cercano al maestro de programa usando 640 demos.
- Experimentos de expertos multi-tarea: reutilizar `sft/qwen3.5-9b-expert32` (390/540, 72,2%) en lugar de entrenar desde cero un modelo de 9B.
- Investigacion sobre recuperacion de LoRA desde checkpoints fusionados: reproducir el metodo de SVD de rango 16 con metricas `cliff` 7,1x-10,3x y `max_abs` <= 9,77e-04 para integrarlo en pipelines propios de versionado de adaptadores.
- Ensamble y evaluacion en `Qwen3.8-27B-FP8`: usar `sft/qwen3.8-27b-m32` (200,4 MB) para pruebas en GPU de 80 GB con memoria reducida.
- Reproducibilidad de tareas de la competicion CommE5069-Team19: los 10 adaptadores permiten recomponer los puntos de la tabla de resultados del paper.

## Benchmarks y rendimiento

Resultados declarados en la model card (tareas contables sobre el total y AUC donde el autor lo indica). No se proporcionan tablas comparativas con modelos externos.

| Adaptador | Base | Etapa | Puntuacion | AUC |
|---|---|---|---|---|
| `rl/mt3-q14b-grpo-s42-none` | Qwen3-14B | GRPO | 22/60 | 31,7% |
| `rl/mt3-q9b-grpo-s42-facts` | Qwen3.5-9B | GRPO | 60/60 | 98,5% |
| `rl/mt3-q9b-grpo-s42-hn` | Qwen3.5-9B | GRPO | 60/60 | 75,2% |
| `rl/mt3-q9b-grpo-s42-none` | Qwen3.5-9B | GRPO | 20/60 | 52,9% |
| `sft/qwen3.5-9b-expert32` | Qwen3.5-9B | SFT | 390/540 (72,2%) | no disponible |
| `sft/qwen3.5-9b-m32-match27b` | Qwen3.5-9B | SFT | 356/540 (65,9%) | no disponible |
| `sft/qwen3.5-9b-matched32` | Qwen3.5-9B | SFT | 433/540 (80,2%) | no disponible |
| `sft/qwen3.5-9b-mt` | Qwen3.5-9B | SFT | 227/540 (42,0%) | no disponible |
| `sft/qwen3.5-9b-teacher27b` | Qwen3.5-9B | SFT | 259/540 (48,0%) | no disponible |
| `sft/qwen3.8-27b-m32` | Qwen3.8-27B-FP8 | SFT | consultar `adapter_metadata.json` | no disponible |

## Requisitos de hardware

- VRAM de los adaptadores: 74,0 MB (adaptadores con base Qwen3.5-9B) y 200,4 MB (base Qwen3.8-27B-FP8), en BF16.
- La VRAM real la determina el modelo base: ~18-20 GB en BF16 para Qwen3-14B, ~18 GB en BF16 para Qwen3.5-9B, y ~27-30 GB para Qwen3.8-27B-FP8 (pesos FP8). Por adaptador solo se anade ~74-200 MB.
- GPU recomendadas: A100 40/80 GB para los tres bases; H100 tambien valida segun el proyecto original (se menciona ejecucion en Google Colab A100 para los GRPO de Qwen3-14B MT3 `facts`/`hn`).
- Consumo ciudadano: Qwen3.5-9B en BF16 necesita ~18 GB, cabe en RTX 4090 con cuantizacion en caso de aplicarse; los adaptadores LoRA se pueden fusionar sobre versiones cuantizadas del base solo si el tooling lo soporta (no documentado aqui).
- Despliegue: `transformers` + `peft` es la via documentada; `AutoModelForCausalLM` (o `AutoModelForImageTextToText` para Qwen3.5-9B en transformers 5.x) junto con `PeftModel.from_pretrained` indicando `subfolder`. Soporte de vLLM, TGI, llama.cpp u Ollama no documentado; vLLM admite LoRA en general pero este repo no lo indica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MT3 / 540) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llf-metaworld-qwen-loras | Adaptadores sobre Qwen3.5-9B, Qwen3-14B y Qwen3.8-27B-FP8 | No disponible (entreno hasta 24576) | 20-60/60 (GRPO), 227-433/540 (SFT) | Apache-2.0 | HF |
| williamli0623/llf-metaworld-gemma4-e4b-loras | Adaptadores sobre Gemma-4-E4B-it | No disponible | No disponible | Gemma | HF |
| Qwen3.5-9B base | ~9B | No disponible en este repo | No evaluado aqui | Licencia Qwen | HF |
| Qwen3-14B base | ~14B | No disponible en este repo | 22/60 tras GRPO con adaptador | Licencia Qwen | HF |

No se han localizado en la informacion proporcionada otros adaptadores LoRA comparables de Meta-World sobre modelos Qwen; la referencia mas cercana es el repositorio companion de Gemma-4-E4B-it.

## Limitaciones y advertencias

- No es un modelo generalista: los adaptadores estan entrenados para Meta-World MT3 y LLF-Bench; no hay evidencia de generalizacion fuera de esos entornos.
- Limites del export: los adaptadores SFT se reconstruyeron por SVD de rango 16 con un ruido de redondeo de `±0,5 ULP` introducido por checkpoints BF16; el error maximo observado es `9,77e-04`, pero los pesos no son identicos bit a bit a los originales.
- Faltan checkpoints: los GRPO de Qwen3-14B MT3 `facts` y `hn` ejecutados en Colab A100 no estan en este export, y los checkpoints destilados de Claude Opus 5.5 y los probes cancelados de Qwen3-4B-Instruct-2507 se excluyeron explicitamente.
- El adaptador `Qwen3.5-9B` requiere transformers 5.x y `AutoModelForImageTextToText`; en versiones anteriores puede fallar la carga.
- Licencia Apache-2.0 del repo de adaptadores; el uso agregado puede estar condicionado por la licencia del modelo base (Qwen y, en el companion, Gemma), a revisar antes de produccion.
- No se documentan sesgos, tasas de alucinacion, idiomas soportados ni comportamiento fuera de distribucion.
- Repo con 0 descargas y 0 likes en el momento de la consulta; la model card es el unico material de referencia.

## Enlaces

- [Hugging Face: williamli0623/llf-metaworld-qwen-loras](https://huggingface.co/williamli0623/llf-metaworld-qwen-loras)
- Archivo: se menciona `adapter_metadata.json` en el repositorio (resultado del adaptador `sft/qwen3.8-27b-m32`)
- [Repositorio companion Gemma: williamli0623/llf-metaworld-gemma4-e4b-loras](https://huggingface.co/williamli0623/llf-metaworld-gemma4-e4b-loras)
- Modelos base: [Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B), [Qwen/Qwen3-14B](https://huggingface.co/Qwen/Qwen3-14B), [Qwen/Qwen3.8-27B-FP8](https://huggingface.co/Qwen/Qwen3.8-27B-FP8)
- No se han proporcionado enlaces a paper arxiv, blog del autor ni repositorio GitHub; no disponibles.
