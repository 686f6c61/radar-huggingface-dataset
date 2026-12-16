# vsourirajan03/gemma-4-26B-A4B-it-halo-mixrl

## Resumen

`vsourirajan03/gemma-4-26B-A4B-it-halo-mixrl` es un ajuste fino completo (full fine-tune, sin LoRA) del modelo `google/gemma-4-26B-A4B-it`, desarrollado por el equipo liderado por `@vsourirajan` para la competicion White Circle Halo, en la pista de post-entrenamiento `ft-gemma`. El modelo parte de una arquitectura Mixture-of-Experts (MoE) de 26B parametros totales con 4B activos y se ha entrenado durante 100 pasos con GRPO asincrono (variante CISPO) sobre una mezcla de tres entornos: preguntas de quimica de LitmusBench, tareas multi-turno de descubrimiento de farmacos sobre SMILES de ChEMBL y RDKit, y tareas ancla de razonamiento general verificable.

El objetivo del ajuste es mejorar el rendimiento en razonamiento cientifico y tareas de quimica computacional sin degradar las capacidades generales del modelo base. Segun la evaluacion publicada por el autor sobre 842 filas de test, el modelo post-entrenado alcanza 0,754 ± 0,006 frente a 0,639 ± 0,017 del base, una mejora de +0,116 puntos. Es relevante ahora porque demuestra que un ajuste RL corto (100 pasos) sobre un MoE grande con infraestructura de rollout vLLM y sincronizacion de pesos puede producir ganancias medibles en dominios cientificos especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de Gemma-4 |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | 4B (segun el sufijo A4B del modelo base) |
| Longitud de contexto | Hasta 65.536 tokens (`--max-model-len 65536` en vLLM); 32.768 tokens por episodio en entrenamiento |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (segun la model card; el enlace apunta a la Gemma 4 License) |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `google/gemma-4-26B-A4B-it`: 25,8B parametros totales con 4B activos por token, lo que permite inferencia con coste computacional de un modelo de ~4B manteniendo la capacidad de uno de ~26B. El ajuste es un full fine-tune sin LoRA sobre 3.163 filas de entrenamiento del dataset `vsourirajan03/halo-mixrl-litmus-drug-discovery`, con una validacion de 64 filas cada 5 pasos.

El entrenamiento usa GRPO asincrono en su variante CISPO (`epsilon=0.2`, `epsilon_high=5.0`, `beta=0.0`), con 8 generaciones por prompt y ventajas escaladas por grupo (suelo de desviacion estandar de 0,1). La programacion es de 100 pasos, semilla 43, LR constante de 2e-6 tras 5 pasos de warmup y gradient clip de 20,0. El batch efectivo es de 32 (batch 1 por dispositivo x 32 pasos de acumulacion) sobre 8 GPUs con `expert_parallel_size=8`. Los rollouts se generan en modo thinking (`preserve_thinking=true`), con `temperature=1.0` y `top_k=64`, hasta 7.168 tokens de razonamiento y 2.048 de respuesta por turno (32.768 por episodio), con hasta 16 turnos. Para estabilidad off-policy se emplean tecnicas de routing replay de vLLM, sampling-mask replay, score centering top-K (64), token carry y full-history reasoning carry. La infraestructura combina dos nodos de 8 GPUs (8 servidores vLLM de rollout de GPU unica y un entrenador EP8) y Modal (4x H100) para validacion independiente.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (etiquetas think).
- Razonamiento cientifico especializado en quimica: preguntas de libro cerrado (LitmusBench) y tareas de descubrimiento de farmacos.
- Tool calling y function calling, con parser `gemma4` en vLLM (`--enable-auto-tool-choice --tool-call-parser gemma4`).
- Razonamiento multi-paso y agentes: tareas de workbench de hasta 16 turnos con 5 herramientas en proceso.
- Manipulacion de moleculas: SMILES, descriptores RDKit, optimizacion de leads, induccion de SAR de farmacoforos, farmacoforos 3D de bolsillo de union, diseno de epistasis proteica y eficiencia ADMET.
- Razonamiento general verificable: STEM de opcion multiple, matematicas, seguimiento de instrucciones y esquemas JSON (tareas ancla).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad de vision: el pipeline tag de la model card es `text-generation`, aunque los tags del Hub incluyen `image-text-to-text`; no se detalla soporte multimodal en la model card.

## Casos de uso

- Descubrimiento de farmacos asistido por agente: el modelo puede ejecutar flujos multi-turno de hasta 16 turnos con herramientas RDKit para optimizar leads sobre SMILES reales de ChEMBL, evaluando propiedades ADMET y proponiendo modificaciones estructurales.
- Induccion de relaciones estructura-actividad (SAR): dado un conjunto de moleculas con actividad conocida, el modelo razona sobre farmacoforos y propone hipotesis de SAR verificables.
- Diseno de farmacoforos 3D de bolsillo de union: el modelo puede analizar descriptores de bolsillo de union y proponer farmacoforos compatibles, util en fases tempranas de hit-to-lead.
- Diseno de epistasis proteica: para ingenieria de proteinas, el modelo puede razonar sobre combinaciones de mutaciones y su efecto conjunto, apoyandose en el modo thinking para justificar cada propuesta.
- Evaluacion de eficiencia ADMET en SMILES: el modelo puede puntuar y comparar moleculas candidatas segun criterios ADMET, integrándose en pipelines de filtrado previo a sintesis.
- Atencion al cliente tecnica en dominio quimico: con 65.536 tokens de contexto y tool calling, el modelo puede gestionar conversaciones multi-turno con historial largo y consultar herramientas externas de quimica.
- Generacion de codigo y pipelines de datos cientificos: el soporte de tool calling y esquemas JSON permite integrarlo en pipelines de CI/CD para validacion de datos quimicos y generacion de scripts de analisis.
- Razonamiento general en produccion: las tareas ancla (matematicas, STEM, JSON schema) indican que el modelo conserva capacidades generales utiles para asistentes tecnicos.

## Benchmarks y rendimiento

Evaluacion sobre las 842 filas de test de `vsourirajan03/halo-mixrl-litmus-drug-discovery` (`config=test`, `split=test`), semillas 42, 43 y 44, con `temperature=1.0`, `top_p=0.95`, `top_k=64`, `max_thinking_tokens=7168`, `max_answer_tokens=2048`, `max_episode_tokens=32768`, `preserve_thinking=true` y `rollout_token_carry=true`. Las filas de descubrimiento de farmacos solo cuentan como resueltas con credito completo (`reward >= 1.0`).

| Conjunto de test | Filas | Base (`google/gemma-4-26B-A4B-it`) | Post-entrenado (100 pasos RL) | Cambio |
|---|---:|---:|---:|---:|
| **ALL** | 842 | 0,639 ± 0,017 | **0,754 ± 0,006** | **+0,116** |
| **Litmus** (test oficial v0.1) | 482 | 0,638 ± 0,013 | **0,752 ± 0,008** | **+0,114** |
| **Drug discovery** (5 familias) | 200 | 0,673 ± 0,034 | **0,802 ± 0,021** | **+0,128** |
| **Anchors** (4 tipos) | 160 | 0,598 ± 0,019 | **0,702 ± 0,010** | **+0,104** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 25,8B parametros en safetensors (repo de 51,6 GB), la inferencia en BF16 requiere aproximadamente 52 GB de VRAM mas overhead de activaciones y KV cache; con cuantizacion a 8 bits o 4 bits (no documentada por el autor) se reduciria a ~26 GB o ~13-15 GB respectivamente.
- GPU recomendadas: el autor uso 8 GPUs por nodo en entrenamiento (EP8) y 4x H100 en Modal para validacion. Para inferencia en BF16 se necesitan GPUs de 80 GB (A100 80GB, H100) o multiples GPUs.
- Cabe en consumer GPU: no en BF16 con una sola GPU consumer; solo seria viable con cuantizacion agresiva no documentada.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--reasoning-parser gemma4 --enable-auto-tool-choice --tool-call-parser gemma4 --max-model-len 65536`), `transformers` con `AutoModelForCausalLM` y `device_map="auto"`. La imagen de evaluacion es `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test Halo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vsourirajan03/gemma-4-26B-A4B-it-halo-mixrl` | 25,8B totales / 4B activos (MoE) | Hasta 65.536 tokens | 0,754 ± 0,006 (ALL, 842 filas) | Apache-2.0 | Hugging Face, 63 descargas, 1 like |
| `google/gemma-4-26B-A4B-it` (base) | 25,8B totales / 4B activos (MoE) | No disponible | 0,639 ± 0,017 (ALL, 842 filas) | Gemma 4 License | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos publicados en la informacion disponible es frente al modelo base, sobre el que el ajuste gana +0,116 puntos en el conjunto completo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma-4 hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: el modelo se entrena con recompensas verificables en quimica y razonamiento, pero no se documentan tasas de alucinacion; en tareas abiertas de quimica puede generar SMILES o propiedades plausibles pero incorrectas.
- Limitaciones de contexto o idioma: el contexto maximo documentado es de 65.536 tokens en vLLM; los idiomas soportados no estan disponibles. Las evaluaciones se centran en ingles (LitmusBench) y no se reportan resultados multilingues.
- Restricciones de licencia: la model card declara Apache-2.0, pero el campo `license_link` apunta a la Gemma 4 License de Google; conviene verificar la compatibilidad de la licencia efectiva antes de uso comercial, ya que el modelo base puede imponer terminos adicionales.
- Caveat importante para produccion: el ajuste se hizo con solo 100 pasos de RL sobre 3.163 filas, lo que puede limitar la generalizacion fuera de la distribucion de entrenamiento; el rendimiento en tareas de quimica fuera de ChEMBL/Litmus no esta medido.
- El modelo requiere modo thinking y configuracion especifica de vLLM (routing replay, score centering) para reproducir los resultados; sin esa configuracion el rendimiento puede diferir.
- El repo ocupa 51,6 GB en safetensors, lo que supone un coste de almacenamiento y descarga considerable.
- Los datos de descargas (63) y likes (1) indican una adopcion muy baja; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vsourirajan03/gemma-4-26B-A4B-it-halo-mixrl
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/vsourirajan03/halo-mixrl-litmus-drug-discovery
- Writeup de la competicion: https://huggingface.co/spaces/vsourirajan03/halo-gemma4-ft
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de codigo y receta (fork publico `vsourirajan/halo`): no se proporciona URL directa en la informacion disponible; la model card menciona `examples/grpo/environmental/gemma4/vllm/gemma4-26b-a4b-mixture-grpo.yaml` y `competition/train_mixrl.sh`.
