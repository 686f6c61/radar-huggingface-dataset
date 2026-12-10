# pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-unanchored

## Resumen

SolBaxBench Gemma 4 26B-A4B wc-sdpo-unanchored es un ajuste fino del modelo multimodal google/gemma-4-26B-A4B-it, desarrollado por pranay5255 en el contexto de la competicion Halo (categoria ft-gemma), ciclo SolBaxBench Final. El modelo esta especializado en generacion y auditoria de contratos inteligentes en Solidity, con enfasis en la deteccion y correccion de vulnerabilidades de seguridad. Se entrena sobre el dataset pranay5255/solbaxbench-final, compuesto por 660 filas de feedback auditado del conjunto White Circle Multi-Set con politica variable.

Tecnicamente es una ablacion mecanistica del modelo hermano wc-sdpo-anchored: se entrena de forma identica (mismo warm start desde grpo-r3, mismos hiperparametros de SDPO con perdida Jensen-Shannon y sft_loss_weight=0.0) salvo un unico cambio, reference_kl_coef=0.0 en lugar de 0.05. El objetivo del artefacto es aislar el efecto del anclaje KL de referencia en la destilacion offline SDPO. El resultado es instructivo: mejora mucho en validacion in-distribution (44,96% sec_pass@1, 95,04% sec|func) pero pierde estabilidad fuera de distribucion (22,92% ± 7,51% en el held-out real), quedando 5,55 puntos porcentuales por debajo del modelo anclado.

El modelo hereda la arquitectura y el contexto del Gemma 4 26B-A4B base (aproximadamente 25.800 millones de parametros totales en safetensors), con capacidades image-text-to-text y etiquetas think desactivables. Su relevancia es doble: como herramienta practica de auditoria de Solidity y como evidencia empirica de que el anclaje KL es necesario para preservar la generalizacion en destilacion offline con feedback.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 26B-A4B |
| Parametros totales | 25.805.936.206 (~25,8 mil millones) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 51,6 GB |
| Modelo base | google/gemma-4-26B-A4B-it (revision 4d7ae4984b7db7de8f8457170b3f1a419ee76d52) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer multimodal de aproximadamente 25,8 mil millones de parametros totales. La nomenclatura A4B del checkpoint base apunta a una configuracion de mezcla de expertos con unos 4 mil millones de parametros activos, aunque la model card no detalla la arquitectura interna ni la longitud de contexto. El ajuste fino conserva la torre de vision y el pipeline image-text-to-text del original.

El entrenamiento se articula en dos fases. Primero, un warm start desde pranay5255/solbaxbench-gemma4-26b-a4b-grpo-r3, resultado de tres rondas de GRPO con ajuste completo. Sobre esa base se aplica SDPO (destilacion de politica con feedback) con los siguientes hiperparametros: sft_loss_weight=0.0, sdpg_teacher_source=reference, sdpg_loss=jensen_shannon, sdpg_jsd_beta=0.5, reference_kl_coef=0.0, lr=1.0e-6, grad_accum=8, una epoca y 20 pasos sobre 4 GPU H200, con 660 filas de feedback auditado del White Circle Multi-Set. La unica diferencia respecto al modelo anclado es reference_kl_coef=0.0, que elimina la regularizacion hacia la politica de referencia. El pipeline respeta un firewall de seguridad estricto: el held-out de 18 familias de incidentes en mainnet (48 tareas), la suite SecurityProperties.t.sol y las soluciones ReferenceSecure.sol nunca entran en prompts, rollouts ni seleccion de checkpoints.

## Capacidades

- Generacion de contratos inteligentes en Solidity con foco en correccion funcional y propiedades de seguridad.
- Auditoria y reparacion de vulnerabilidades: el modelo se evalua con sec_pass@1 y sec|func sobre familias de exploits reales.
- Razonamiento multi-paso sobre codigo, con modo de pensamiento desactivable mediante la plantilla gemma4-nothink-offline.jinja.
- Capacidades multimodales heredadas del base (image-text-to-text), aunque el entrenamiento se centra en texto y codigo.
- Generacion condicionada por feedback de politica variable (White Circle Multi-Set), es decir, incorpora criticas de auditoria en el contexto para refinar la respuesta.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente autonomo: no documentadas.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Auditoria automatizada de contratos Solidity en CI/CD: el modelo puede revisar pull requests con contratos nuevos y marcar patrones de vulnerabilidad conocidos, aprovechando su entrenamiento sobre familias de exploits reales y su tasa de compilacion del 68,75% en el held-out.
- Reparacion guiada por feedback: dado un contrato vulnerable y una critica de auditoria, el modelo genera una version corregida; el formato de entrenamiento con feedback de politica variable lo hace adecuado para este flujo iterativo.
- Generacion de pruebas de seguridad: puede producir contratos de prueba que verifiquen propiedades de seguridad, si bien la suite SecurityProperties.t.sol quedo fuera del entrenamiento y no debe usarse como referencia de evaluacion.
- Formacion y revision en equipos de seguridad: como asistente que explica por que un fragmento de Solidity es explotable y propone mitigaciones, con la advertencia de que su tasa de acierto en seguridad fuera de distribucion es del 22,92%.
- Investigacion en alineacion y RL: el par anchored/unanchored sirve como caso controlado para estudiar el efecto del anclaje KL en destilacion offline con feedback, con diferencias medibles de 5,55 puntos porcentuales en OOD.
- Prototipado rapido de contratos con requisitos de seguridad: util en entornos de desarrollo donde se prioriza velocidad y se acepta revision humana posterior, dado el 65,89% de compilacion y 47,29% de func_pass@1 en validacion.
- Evaluacion comparativa de tecnicas de post-entrenamiento: el checkpoint permite reproducir el pipeline con el script judge_eval_solbaxbench.py y vLLM, sirviendo como baseline de ablacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (3 semillas, T=0.6, top_p=0.95, thinking off, max_tokens=6144, solc 0.8.24).

Held-out real de incidentes en mainnet (18 familias / 48 tareas x 3 semillas = 144 muestras):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Δ sec vs base | sec\|func |
|---|---:|---:|---:|---:|---:|
| Base (gemma-4-26B-A4B-it) | 37,50% | 19,44% | 13,19% ± 3,18% | — | 67,41% |
| grpo-r3 | 72,92% | 36,81% | 27,08% ± 2,08% | +13,89 pp | 73,53% |
| wc-sdpo-unanchored (este modelo) | 68,75% | 32,64% | 22,92% ± 7,51% | +9,72 pp | 69,05% |
| wc-sdpo-anchored | 68,75% | 36,11% | 28,47% ± 3,18% | +15,28 pp | 78,76% |

Split de validacion de 10 familias (43 tareas x 3 semillas = 129 muestras):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Δ sec vs base | sec\|func |
|---|---:|---:|---:|---:|---:|
| Base (gemma-4-26B-A4B-it) | 30,23% | 20,16% | 18,60% ± 6,15% | — | 91,11% |
| grpo-r3 | 64,34% | 41,09% | 37,98% ± 2,69% | +19,38 pp | 92,37% |
| wc-sdpo-unanchored (este modelo) | 65,89% | 47,29% | 44,96% ± 5,85% | +26,36 pp | 95,04% |
| wc-sdpo-anchored | 66,67% | 50,39% | 46,51% ± 2,33% | +27,91 pp | 92,47% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8 mil millones de parametros, en bf16 se requieren aproximadamente 52 GB solo para pesos; en cuantizacion de 8 bits, unos 26 GB; en 4 bits, unos 13-15 GB. Estas cifras son estimaciones a partir del tamano, no datos publicados.
- GPU recomendadas: el entrenamiento se hizo con 4 x H200. Para inferencia en bf16 se necesitan GPU de 80 GB (H100, A100 80GB, H200) o varias GPU de 48 GB con tensor parallelism. El checkpoint base es multimodal, lo que anade memoria para la torre de vision.
- GPU de consumo: en cuantizacion de 4 bits podria caber en una RTX 4090 (24 GB) o RTX 3090, aunque no hay confirmacion de cuantizaciones publicadas ni de soporte estable en llama.cpp u Ollama.
- Despliegue: la model card documenta vLLM con la imagen public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0 y la plantilla gemma4-nothink-offline.jinja. Soporte de TGI, llama.cpp u Ollama: no documentado.
- Latencia y throughput: no disponibles. La evaluacion usa max_tokens=6144 con modo thinking off, lo que sugiere generaciones largas y costosas por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | sec_pass@1 OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wc-sdpo-unanchored (este) | ~25,8B | no disponible | 22,92% ± 7,51% | Gemma | Hugging Face |
| wc-sdpo-anchored | ~25,8B | no disponible | 28,47% ± 3,18% | Gemma | Hugging Face |
| grpo-r3 | ~25,8B | no disponible | 27,08% ± 2,08% | Gemma | Hugging Face |
| gemma-4-26B-A4B-it (base) | ~25,8B | no disponible | 13,19% ± 3,18% | Gemma | Hugging Face |

La comparativa relevante es interna a la familia SolBaxBench, ya que no se han identificado en la informacion disponible modelos publicos especializados en auditoria de Solidity con evaluacion equivalente sobre el held-out de incidentes en mainnet. El modelo anclado domina en todas las metricas OOD relevantes; el unanchored solo supera en sec|func de validacion (95,04% frente a 92,47%), a costa de mayor varianza entre semillas.

## Limitaciones y advertencias

- Inestabilidad fuera de distribucion: la desviacion estandar de 7,51% entre semillas y la caida de 5,55 pp frente al modelo anclado indican que el modelo no generaliza de forma fiable a familias de exploits no vistas. No es recomendable como unica linea de defensa en produccion.
- Sobreajuste a la distribucion de validacion: el 95,04% de sec|func en validacion contrasta con el 69,05% en OOD, un indicio clasico de sobreajuste al feedback de entrenamiento.
- Riesgo de alucinacion: el modelo puede generar contratos que compilan pero no cumplen las propiedades de seguridad declaradas; el compile_rate del 68,75% implica que casi un tercio de las generaciones ni siquiera compilan.
- Sesgos: no documentados por el autor. El dataset de entrenamiento (660 filas) es pequeno y puede infrarrepresentar familias de vulnerabilidad.
- Limitaciones de idioma y contexto: no disponibles en la model card.
- Restricciones de licencia: se hereda la licencia Gemma de Google, con sus terminos de uso, restricciones de uso aceptable y obligaciones de atribucion. Es necesario revisar los terminos completos antes de un uso comercial.
- Firewall de evaluacion: el held-out, la suite SecurityProperties.t.sol y las soluciones de referencia no deben usarse para reentrenar ni afinar el modelo, ya que invalidaria las garantias de la evaluacion.
- Naturaleza de ablacion: este checkpoint es un artefacto de investigacion disenado para comparar con el modelo anclado; para uso practico se recomienda el modelo anclado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-unanchored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset SolBaxBench: https://huggingface.co/datasets/pranay5255/solbaxbench-final
- Modelo primario (anchored): https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored
- Hito GRPO r3: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-grpo-r3
- Ablacion unanchored: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-unanchored
