# wwewtech/russian-it-community-lora

## Resumen

Russian IT Community LoRA Model Zoo es un repositorio de adaptadores LoRA (PEFT) para modelos de la familia SmolLM2 de Hugging Face, entrenados mediante SFT sobre un corpus de 126.383 dialogos tecnicos en ruso orientados a TI. Lo publica el usuario wwewtech bajo licencia MIT y declara dos adaptadores "de produccion" verificados: uno sobre `SmolLM2-1.7B-Instruct` y otro sobre `SmolLM2-135M-Instruct`, ambos con 15.798 pasos de optimizador y cobertura del 100 % del corpus en una epoca completa.

El objetivo declarado es adaptar modelos pequenos al dominio de comunidad IT en ruso (por ejemplo, preguntas sobre configuracion de Nginx en Docker). Es relevante ahora principalmente como caso documentado de auditoria y provenance: el propio autor publica mediciones (16-12-2026) que muestran degradacion frente al modelo base en RuMMLU CS y HumanEval, y advierte de que ninguno de los adaptadores obtiene `quality_approved` ni se propone como opcion por defecto en produccion.

El repositorio incluye ademas 5 adaptadores piloto limitados por tiempo, 51 adaptadores legacy sin trazabilidad de entrenamiento y 3 checkpoints anidados bajo `models/`, todos marcados explicitamente como NO finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelos base Transformer de la familia SmolLM2 |
| Parametros totales | No disponible (el adaptador es delta sobre el modelo base; el repo pesa 5,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

Detalle de los dos adaptadores de produccion verificados:

| Subcarpeta | Modelo base | Revision base | Revision adaptador | Pasos | Cobertura |
|---|---|---|---|---|---|
| `smollm2_1.7b_instruct` | `HuggingFaceTB/SmolLM2-1.7B-Instruct` | `31b70e2e869a7173562077fd711b654946d38674` | `931233ce3e15ab3204c21c15e52b3d5ec853c25a` | 15.798 / 15.798 | 126.383 dialogos (100 %) |
| `smollm2_135m_instruct` | `HuggingFaceTB/SmolLM2-135M-Instruct` | `12fd25f77366fa6b3b4b768ec3050bf629380bac` | `931233ce3e15ab3204c21c15e52b3d5ec853c25a` | 15.798 / 15.798 | 126.383 dialogos (100 %) |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA (Low-Rank Adaptation) cargados con la libreria `peft` sobre modelos causales de la familia SmolLM2 (transformer decoder-only con RoPE y atencion por grupos, segun el modelo base; los detalles concretos de dimensiones y numero de capas no constan en la informacion disponible). El entrenamiento es SFT (supervised fine-tuning) sobre un corpus de dialogos tecnicos de comunidad IT en ruso e ingles.

La politica de entrenamiento del autor exige que un adaptador "de lanzamiento real" complete el corpus al menos una epoca completa; un presupuesto de tiempo, epoca parcial, pool de muestras limitado o provenance ausente lo descalifica. El repositorio expone una auditoria maquina-legible (`hf_hub_audit.json`) y exige que el SHA-256 de cada safetensors coincida con su registro local. No se menciona RLHF, DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional en ruso e ingles tecnicos (dominio IT).
- SFT sobre 126.383 dialogos tecnicos de comunidad; ajuste al estilo del dominio.
- Compatible con `apply_chat_template` y el formato de mensajes de los modelos base.
- Hereda las capacidades del modelo base (SmolLM2), no las amplia; el autor advierte que "no son mejoras de capacidad".
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes/multi-step reasoning: no documentado; los benchmarks muestran degradacion de razonamiento y codigo.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- **Prototipado rapido de asistente de preguntas tecnicas en ruso**: cargar el adaptador sobre `SmolLM2-1.7B-Instruct` en una maquina con poca memoria y responder preguntas estilo "como configurar Nginx reverse proxy en Docker". Adecuado solo como experimento dado el rendimiento medido.
- **Investigacion sobre degradacion por SFT**: el repositorio aporta un caso real con mediciones base vs adaptador (RuMMLU CS, HumanEval, perplejidad) y scripts de evaluacion; util para estudiar olvido catastrofico en modelos de 135M y 1,7B.
- **Demo de fine-tuning de bajo coste en CPU/GPU de consumo**: el adaptador de 135M permite ejecutar inferencia local sin GPU dedicada; util como material docente sobre PEFT y LoRA.
- **Pipeline de auditoria de modelos**: el patron de provenance (revisiones inmutables, SHA-256, `hf_hub_audit.json`) es reutilizable como plantilla para control de versiones de adaptadores en un registro interno.
- **Evaluacion comparativa de recetas de evaluacion**: los ficheros `eval_matrix_2026-12-16.json`, `ppl_recipe_2x2_2026-12-17.json` y `humaneval_cap_comparison_2026-12-16.json` sirven para reproducir el efecto del limite de 150 vs 512 tokens en HumanEval.
- **Ajuste de dominio como base experimental**: punto de partida para equipos que quieran adaptar modelos SmolLM2 al ruso tecnico, siempre partiendo de los adaptadores base y no asumiendo mejora de calidad.

## Benchmarks y rendimiento

Evaluaciones publicadas por el autor (16-12-2026):

| Modelo | Benchmark | Base | Adaptador |
|---|---|---|---|
| `smollm2_135m_instruct` | RuMMLU CS (50 preguntas) | 26,0 % | 0,0 % |
| `smollm2_135m_instruct` | HumanEval (40 tareas) | 0,0 % | 0,0 % |
| `smollm2_1.7b_instruct` | RuMMLU CS (50 preguntas) | 56,0 % | 6,0 % |
| `smollm2_1.7b_instruct` | HumanEval (40 tareas) | 20,0 % | 0,0 % |

Perplejidad (holdout, 1,7B):

| Receta | Base | Adaptador | Resultado |
|---|---|---|---|
| Chat-template de benchmark | 5,8058 | 6,804 | Peor |
| Texto sin placeholders | 7,3251 | 7,6905 | Peor |
| Join por saltos de linea (probe previo) | 6,9693 | 6,7253 | Mejor (depende de la receta) |

Nota sobre el limite de generacion de HumanEval: con el limite historico de 150 tokens, Qwen2.5-3B base pasa de 5,0 % a 150 tokens a 17,5 % a 512, y Coder-3B de 2,5 % a 22,5 %; SmolLM2-1.7B no cambia (20,0 % en ambos). Los adaptadores de 135M y 1,7B re-medidos con limite 512 siguen en 0/40, por lo que su cero no es artefacto del limite. Las comparativas entre modelos deben usar los resultados con limite 512 (`humaneval_cap_comparison_2026-12-16.json`).

## Requisitos de hardware

- VRAM estimada: el adaptador de 1,7B es ligero; la memoria la domina el modelo base (en `bf16`, del orden de 3,5-4 GB de pesos mas overhead de activaciones; no se publica cifra exacta). El de 135M cabe en CPU.
- GPU recomendadas: no hay recomendaciones publicadas; por tamano, cualquier GPU consumer reciente (RTX 3060/4060/4090) ejecuta el modelo de 1,7B, y el de 135M corre incluso en CPU.
- Cabe en GPU de consumo: si, ambos.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card). Para `vLLM`, `llama.cpp`, Ollama o TGI seria necesario fusionar el adaptador con el modelo base (`merge_and_unload`); no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Modelo base | Parametros base | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| wwewtech/russian-it-community-lora | SmolLM2-1.7B-Instruct / 135M-Instruct | 1,7B / 135M | No disponible | MIT | SFT LoRA ruso-IT; degrada RuMMLU y HumanEval frente al base |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | - | 1,7B | No disponible en esta ficha | Apache 2.0 (modelo base) | Referencia: 56,0 % RuMMLU CS y 20,0 % HumanEval segun la evaluacion del autor |
| HuggingFaceTB/SmolLM2-135M-Instruct | - | 135M | No disponible en esta ficha | Apache 2.0 (modelo base) | Referencia: 26,0 % RuMMLU CS y 0,0 % HumanEval |
| Qwen2.5-3B / Qwen2.5-Coder-3B | - | 3B | No disponible | No disponible en esta ficha | Incluidos en la comparativa de HumanEval con limite 512 (17,5 % y 22,5 %) |

## Limitaciones y advertencias

- Degradacion medida: el adaptador de 1,7B baja RuMMLU CS de 56,0 % a 6,0 % y HumanEval de 20,0 % a 0,0 %; el de 135M baja RuMMLU CS de 26,0 % a 0,0 %. Son artefactos de adaptacion al dominio, no mejoras de capacidad.
- `quality_approved` no esta activado para ningun adaptador y no hay opcion por defecto de produccion.
- La perplejidad mejora o empeora segun la receta de evaluacion; no es una mejora estable.
- Repositorio con ruido: 5 adaptadores piloto limitados por tiempo, 51 legacy sin provenance y 3 checkpoints anidados estan marcados como NO finales; hay que seleccionar `smollm2_1.7b_instruct` o `smollm2_135m_instruct` y fijar la revision `931233ce3e15ab3204c21c15e52b3d5ec853c25a`.
- Dependencia de revisiones inmutables del modelo base; cargar otra revision cambia el resultado.
- Riesgo de alucinacion propio de modelos muy pequenos (135M) y de SFT agresivo; no hay datos sobre sesgos.
- Cobertura linguistica limitada a ru/en; no se documenta el comportamiento en castellano.
- Licencia MIT en el adaptador; comprobar la licencia del modelo base (SmolLM2) antes de uso comercial.
- Descargas y validacion de la comunidad nulas (1 like, 0 descargas a la fecha de la ficha): ausencia de pruebas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/wwewtech/russian-it-community-lora
- Auditoria de ficheros: https://huggingface.co/wwewtech/russian-it-community-lora/blob/main/hf_hub_audit.json
- Modelo base 1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Modelo base 135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio fuente e informes: `reports/` (eval_matrix_2026-12-16.json, rummlu_raw_*.jsonl, ppl_recipe_2x2_2026-12-17.json, humaneval_cap_comparison_2026-12-16.json) segun la model card.
