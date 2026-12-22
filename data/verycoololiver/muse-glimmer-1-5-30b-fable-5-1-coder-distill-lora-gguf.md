# verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF

## Resumen

Muse Glimmer 1.5 30B · Fable 5.1 Coder Distill es un adaptador LoRA en formato GGUF (200 MiB, F16) que se aplica sobre el modelo base Meta Muse Glimmer 1.5 30B para inyectarle el estilo de razonamiento y generacion de codigo de "Claude Fable 5.1 Max". Lo publica el usuario verycoololiver bajo licencia Apache-2.0 y esta pensado para usarse con `llama.cpp` mediante el flag `--lora`, sin necesidad de fusionar pesos ni recompilar el modelo base.

El adaptador se entrena por destilacion sobre dos datasets publicos de trazas de codigo y razonamiento, filtrados contra los prompts de HumanEval+ y MBPP+ para evitar contaminacion en la evaluacion. Segun la model card, la version v2 Step 84 reduce la perdida en trazas de codigo retenidas un 40,2 % y mejora ligeramente el pass@1 combinado en EvalPlus (de 87,5 % a 89,6 %) con trazas un 13,1 % mas cortas.

Su relevancia practica es que permite experimentar con un ajuste de estilo y razonamiento sobre un modelo de 30B sin descargar ni gestionar un checkpoint completo adicional: basta con anadir un fichero de 200 MiB al flujo de inferencia existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; el adaptador es LoRA) |
| Parametros totales | no disponible (el adaptador pesa 200 MiB en F16; el modelo base se denomina 30B en su nombre, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | Adaptador en F16; el modelo base ofrece INT4-Q4_K y otras cuantizaciones GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA para `llama.cpp`); existe tambien version PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo aplicado unicamente al backbone de texto del modelo base Meta Muse Glimmer 1.5 30B; el codificador de vision queda sin tocar. La model card indica que se verificaron 832 tensores LoRA con un error absoluto maximo en F16 de 0,0 y sin NaN ni Inf, lo que sugiere una conversion cuidadosa al formato GGUF de `llama.cpp` (commit `6e57182938`).

El entrenamiento es una destilacion supervisada sobre dos conjuntos de datos: `MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x` (Apache-2.0) y `DSFFGFG456/fable-5-coding-and-debugging-traces` (CC-BY-4.0), ambos filtrados contra los 540 prompts de HumanEval+ y MBPP+ para reducir contaminacion. No se especifican hiperparametros, numero de pasos completo ni si hubo etapas de RLHF o DPO. El checkpoint publicado corresponde al paso 84 de la version v2.

## Capacidades

- Generacion de codigo en estilo de razonamiento tipo "Claude Fable 5.1 Max", con trazas de pensamiento mas concisas que el modelo base.
- Razonamiento paso a paso orientado a tareas de programacion y depuracion.
- Flujos agenticos y de multiples pasos (etiquetado como `agentic` en la model card).
- Cierre limpio de razonamiento (`to=self` Reasoning Closure) reportado al 100 %.
- Compatible con el modo conversacional de `llama.cpp` (`-cnv`) y con plantillas Jinja (`--jinja`).
- Capacidades multimodales heredadas del modelo base, aunque el adaptador solo modifica el backbone de texto y la release fusionada incluye un `mmproj` de vision.
- No se documentan capacidades de tool calling ni function calling especificas del adaptador.

## Casos de uso

- Asistente de programacion en local con `llama-server`: aplicar el LoRA sobre un GGUF Q4_K ya descargado permite obtener respuestas de codigo con trazas mas cortas sin cambiar de infraestructura.
- Depuracion asistida en pipelines de desarrollo: el adaptador se entrena con trazas de codigo y depuracion, por lo que encaja en tareas de analisis de errores y propuesta de parches.
- Evaluacion comparativa de estilos de razonamiento: investigadores pueden medir el efecto de un ajuste LoRA sobre el mismo modelo base manteniendo pesos congelados.
- Prototipado de agentes de codigo en entornos sin GPU de gran memoria: al no requerir un checkpoint extra, reduce el coste de almacenamiento y distribucion.
- Integracion en IDE o extensiones locales via API compatible con `llama.cpp`, aprovechando el modo conversacional y contexto de hasta 32K segun el ejemplo.
- Experimentos de destilacion reproducible: los datasets y el procedimiento de filtrado estan publicados, lo que facilita replicar o adaptar el ajuste a otros dominios.

## Benchmarks y rendimiento

| Metrica | Base Muse-Glimmer-1.5-30B | LoRA v2 Step 84 | Delta |
|---|---:|---:|---:|
| Perdida en trazas de codigo retenidas (64 filas) | 0,6053 | 0,3619 | -0,2434 (-40,2 %) |
| HumanEval+ pass@1 (subconjunto de 24 tareas) | 22/24 (91,7 %) | 22/24 (91,7 %) | -12,1 % tokens |
| MBPP+ pass@1 (subconjunto de 24 tareas) | 20/24 (83,3 %) | 21/24 (87,5 %) | +4,2 pp, -14,3 % tokens |
| EvalPlus combinado pass@1 (48 tareas) | 42/48 (87,5 %) | 43/48 (89,6 %) | +2,1 pp, -13,1 % tokens medios |
| Cierre de razonamiento `to=self` | 100,0 % | 100,0 % | sin cambio |

Los resultados provienen de la model card del autor y se obtuvieron con decodificacion greedy identica en base y adaptador. No hay comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base cuantizado (la model card menciona un GGUF Q4_K de 14,6 GB para el base).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; un base de 30B en Q4_K ronda los 15 GB, lo que en la practica exige GPUs con 16-24 GB o descarga parcial a CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`) con flag `--lora`; la release fusionada permite LM Studio, Ollama y GGUF autonomo sin `--lora`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF | Adaptador 200 MiB sobre base 30B (no verificado) | no disponible | EvalPlus 89,6 % pass@1 (48 tareas) | Apache-2.0 | Hugging Face, GGUF |
| Meta Muse-Glimmer-1.5-30B (base) | 30B (segun nombre) | no disponible | EvalPlus 87,5 % pass@1 (48 tareas) | Apache-2.0 | Hugging Face, GGUF |
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF (fusionado) | 30B (segun nombre) | no disponible | no disponible | Apache-2.0 | Hugging Face, GGUF |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- El adaptador modifica unicamente el backbone de texto; el comportamiento multimodal del base puede no reflejar el ajuste.
- Los benchmarks publicados son subconjuntos pequenos (24 y 48 tareas), por lo que la mejora de +2,1 pp tiene margen de error considerable.
- Riesgo de alucinacion en codigo no cuantificado; no hay evaluaciones de seguridad ni de sesgos.
- La licencia Apache-2.0 del adaptador no exime de cumplir las condiciones de los datasets de entrenamiento (CC-BY-4.0 en uno de ellos).
- El autor no detalla hiperparametros ni el proceso completo de entrenamiento, lo que dificulta la reproducibilidad exacta.
- Requiere una version concreta de `llama.cpp` (commit `6e57182938`) para garantizar la compatibilidad de los tensores LoRA.

## Enlaces

- Hugging Face (adaptador GGUF): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Release fusionada GGUF: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Adaptador PEFT: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
- Dataset de trazas de codigo: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
