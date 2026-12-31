# SlowGuess/ABForge-Qwen3-8B-RL

## Resumen

ABForge-Qwen3-8B-RL es un ajuste fino por refuerzo (RL) de Qwen3-8B desarrollado por SlowGuess como parte del proyecto ABForge, orientado al razonamiento experimental cientifico. El modelo resuelve un problema concreto: dada la metodologia de un articulo cientifico con su seccion de ablaciones eliminada, propone los objetivos de ablacion que el trabajo deberia investigar y diseña un plan experimental riguroso para cada uno, ambas tareas desde un unico checkpoint.

Se trata de la variante "solo RL" del estudio de ablacion de post-entrenamiento del paper: aplica GRPO guiado por rubrica directamente sobre Qwen3-8B, sin fase previa de SFT, sobre una mezcla 1:1 de las dos tareas. Con 8.190.735.360 parametros y pesos en safetensors (16,4 GB en el repositorio), es relevante porque permite aislar la contribucion del RL frente al pipeline completo SFT seguido de GRPO, y porque mejora a la base en ambas tareas de evaluacion sin necesidad de datos de calibracion supervisada. Su uso esta pensado para investigacion y evaluacion con plantillas de prompt especificas del codigo del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino por RL de Qwen/Qwen3-8B |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de evaluacion usa bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con text-generation-inference y endpoints) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parametros. Sobre ese checkpoint se aplica un post-entrenamiento exclusivamente por RL con GRPO guiado por rubrica, sin warm start de SFT. El entrenamiento utiliza una mezcla 1:1 de las dos tareas del benchmark: identificacion de objetivos de ablacion (Task 1) y sintesis de experimentos de ablacion (Task 2), enrutando cada rollout a la recompensa correspondiente a su tarea mediante el campo `data_source`.

Los datos provienen del split de RL del dataset SlowGuess/abforge-data, con una fila por articulo cientifico. La evaluacion se realiza con Ablation-Eval, un evaluador automatizado de tipo LLM-as-a-Judge basado en rubricas (conjunto `eval/ablationbench_200.jsonl`, 200 articulos, juez Qwen4-35B-A3B con modo de razonamiento activado). El modelo esta entrenado con las plantillas de prompt del repositorio de codigo, y el evaluador espera la estructura de salida correspondiente (marcadores de cierre `</Result>` en Task 1 y `</Proposed_Plan>` en Task 2).

## Capacidades

- Identificacion de objetivos de ablacion cientifica a partir de la metodologia de un articulo (Task 1).
- Sintesis de planes experimentales de ablacion controlados y rigorosos (Task 2).
- Generacion de texto conversacional en ingles mediante transformers y text-generation-inference.
- Razonamiento cientifico estructurado en formato de plantilla con marcadores de control de parada.
- Compatibilidad con endpoints y TGI segun los metadatos del Hub.
- Soporte de decodificacion greedy reproducible (`temperature: 0.0`) en el flujo de evaluacion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni soporte multilingue mas alla del ingles.

## Casos de uso

- Revision de articulos cientificos: dado el texto de metodologia de un paper, el modelo propone que ablaciones faltan y genera un plan experimental para validarlas, facilitando una comprobacion rapida antes del envio a revision.
- Asistencia a autores en fase de escritura: el modelo puede usarse para identificar debilidades experimentales en un borrador y sugerir variantes de ablacion concretas con controles definidos.
- Evaluacion automatizada de literatura: integrar el modelo en un pipeline que procese lotes de articulos y extraiga objetivos de ablacion candidatos para revision humana.
- Investigacion sobre post-entrenamiento: al ser un checkpoint solo-RL, sirve para estudiar la contribucion aislada del GRPO frente a pipelines con SFT previo, reutilizando el codigo de evaluacion del proyecto.
- Formacion de doctorandos: generar planes experimentales de referencia que luego se discuten y contrastan con los diseños humanos.
- Benchmarking reproducible: emplear el checkpoint como baseline en Ablation-Eval con las plantillas oficiales y decodificacion greedy para comparar metodologias de post-entrenamiento.

## Benchmarks y rendimiento

Evaluacion Ablation-Eval (200 articulos, juez Qwen4-35B-A3B con modo de razonamiento activado). Task 1 es identificacion de objetivos de ablacion (`paper_score`); Task 2 es sintesis de experimentos de ablacion (`design_score` multiplicado por 100).

| Modelo | Task 1 | Task 2 |
|---|---|---|
| Qwen3-8B (base) | 45,8 | 51,8 |
| ABForge-Qwen3-8B-SFT (solo SFT) | 40,5 | 57,6 |
| ABForge-Qwen3-8B-RL (este modelo, solo RL) | 53,8 | 61,3 |
| ABForge-Qwen3-8B (SFT -> GRPO) | 59,2 | 67,8 |

El modelo solo-RL supera a la base en ambas tareas (+8,0 en Task 1 y +9,5 en Task 2) y rinde por debajo de la variante completa SFT -> GRPO, especialmente en Task 1. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 16,4 GB solo para pesos, mas memoria de activaciones y KV cache; el repositorio ocupa 16,4 GB.
- GPU recomendadas: A100 40/80 GB, H100, o cualquier GPU con al menos 24 GB de VRAM para decodificacion en bf16.
- Consumidores: cabe en RTX 4090 (24 GB) en bf16 con margen ajustado; en GPUs de 16 GB o menos seria necesario cuantizar (no se documentan checkpoints cuantizados en la informacion disponible).
- Despliegue: transformers (ejemplo oficial con `--dtype bf16 --device-map auto`), text-generation-inference y endpoints compatibles segun metadatos del Hub; llama.cpp, Ollama y vLLM no aparecen documentados en la informacion disponible.
- Latencia y throughput: no disponibles. El flujo de referencia genera hasta 5120 tokens nuevos con decodificacion greedy y parada en marcador de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task 1 | Task 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B | 8,19 B (dense) | no disponible | 45,8 | 51,8 | Apache 2.0 (segun metadata) | Hub de Hugging Face |
| ABForge-Qwen3-8B-SFT | 8,19 B (dense) | no disponible | 40,5 | 57,6 | Apache 2.0 | Hub de Hugging Face |
| ABForge-Qwen3-8B-RL | 8,19 B (dense) | no disponible | 53,8 | 61,3 | Apache 2.0 | Hub de Hugging Face |
| ABForge-Qwen3-8B (SFT -> GRPO) | 8,19 B (dense) | no disponible | 59,2 | 67,8 | Apache 2.0 | Hub de Hugging Face |

Todos comparten base y familia; la comparativa se centra en el efecto de las etapas de post-entrenamiento. No se dispone de comparaciones con modelos de otros proyectos sobre Ablation-Eval en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado solo en ingles, el rendimiento fuera de ese idioma no esta caracterizado.
- Riesgo de alucinacion: relativamente alto en tareas de razonamiento cientifico generativo; los planes de ablacion deben revisarse por expertos antes de su uso.
- Limites de idioma y contexto: solo ingles y sin longitud de contexto documentada para este ajuste.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales explicitas en la informacion disponible, aunque el modulo base Qwen3-8B debe respetar su propia licencia.
- Caveats de produccion: el modelo depende de las plantillas de prompt oficiales del repositorio de codigo y de la estructura de salida esperada por el evaluador (marcadores `</Result>` y `</Proposed_Plan>`); fuera de ese flujo su comportamiento no esta validado.
- Es un checkpoint de investigacion (61 descargas, 0 likes): no hay garantias de soporte ni de mantenimiento.
- No se documentan checkpoints cuantizados (GGUF, AWQ, etc.) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: https://huggingface.co/datasets/SlowGuess/abforge-data
- Coleccion ABForge: https://huggingface.co/collections/SlowGuess/abforge-6a2ac561d0e97f11e409dd75
- Modelo completo (SFT -> GRPO): https://huggingface.co/SlowGuess/ABForge-Qwen3-8B
- Checkpoint SFT: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-SFT
- Codigo: https://github.com/SlowGuess/Abforge
- Paper (enlace pendiente en la model card, placeholder `https://arxiv.org/abs/XXXX.XXXXX`): no disponible definitivamente
- Cita BibTeX: Xu, Yang y Zhao (2026), "ABForge: Advancing Experimental Reasoning in LLMs from Verification Targets to Controlled Ablation Design"
