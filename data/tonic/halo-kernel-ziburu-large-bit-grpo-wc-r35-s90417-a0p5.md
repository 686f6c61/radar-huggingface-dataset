# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0p5

## Resumen

`halo-kernel-vcv-grpo-wc-r35-s90417-a0p5` es un adaptador LoRA entrenado por Tonic sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, orientado a la generacion de kernels de GPU para cargas de trabajo tipo softmax, layernorm, gelu, matmul, atencion y reduce en el esquema `task.yml` de gpu-mode. El adaptador se ha post-entrenado con GRPO (Group Relative Policy Optimization) sobre tareas de escritura de kernels generadas de forma procedural, dentro de la competicion White Circle Halo (track `ft-hf`, fecha de corte 10 de diciembre de 2026).

La relevancia tecnica del modelo radica en su metodologia: cada tarea de entrenamiento es una instancia aleatorizada y fresca de una familia de cargas de trabajo real, y familias completas se mantienen fuera del conjunto de entrenamiento para medir generalizacion real (pass@1 sobre familias no vistas) en lugar de memorizacion. Ademas, introduce una variante de GRPO con un control variate a nivel de secuencia (VCV, alpha 0.5) que resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out. El adaptador ocupa aproximadamente 0.1 GB y se distribuye bajo licencia Apache-2.0, mientras que los pesos base heredan los terminos de Qwen3-4B-Instruct-2507.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre transformer Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador); los pesos base se rigen por la licencia de Qwen/Qwen3-4B-Instruct-2507 |
| Formato de pesos | Safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer de 4 mil millones de parametros, y se entrena con PEFT. El procedimiento de post-entrenamiento es GRPO con 30 pasos, 2 generaciones por prompt y batch de 2, usando la semilla 90417 y VCV alpha 0.5. La variante VCV (sequence-level verifier control variate) resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out; con `alpha=0` el algoritmo se reduce a GRPO estandar.

Los datos de entrenamiento se generan de forma procedural mediante `competition/kernelgen2.py` con semilla fija 90417, y no se emplea ningun dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay obligaciones de licencias de reciprocidad. Las tareas cubren familias de cargas de trabajo reales (softmax, layernorm, gelu, matmul, atencion, reduce) en el esquema `task.yml` de gpu-mode. Familias enteras de cargas de trabajo se excluyen del entrenamiento para que la evaluacion de pass@1 en holdout mida generalizacion a problemas de kernel no vistos.

## Capacidades

- Generacion de codigo de kernels de GPU para familias de cargas de trabajo tipo softmax, layernorm, gelu, matmul, atencion y reduce en el esquema `task.yml` de gpu-mode.
- Razonamiento orientado a tareas de programacion de kernels, entrenado con refuerzo (GRPO) sobre verificadores de ejecucion.
- Generacion de texto en ingles (unico idioma declarado).
- Capacidad de generalizacion a familias de cargas de trabajo no vistas durante el entrenamiento (evaluada en holdout).
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de kernels de GPU para familias de cargas de trabajo conocidas: el adaptador puede producir implementaciones de softmax, layernorm, gelu, matmul, atencion o reduce en el esquema `task.yml` de gpu-mode, lo que permite automatizar la escritura de kernels para tareas de competicion o prototipado.
- Evaluacion de generalizacion en competiciones de kernels: al haberse entrenado con familias enteras fuera del conjunto de entrenamiento, es adecuado para medir pass@1 sobre problemas no vistos y comparar variantes de algoritmos de RL (por ejemplo, GRPO estandar frente a VCV con distintos valores de alpha).
- Investigacion en RL para generacion de codigo: sirve como punto de partida reproducible (semilla 90417, 30 pasos, 2 generaciones por prompt) para estudiar el efecto del control variate a nivel de secuencia en tareas verificables de programacion.
- Pipeline de evaluacion con proveedores compatibles con OpenAI: el comando `competition.eval_kernel_api` permite evaluar el adaptador contra un proveedor como OpenRouter sin necesidad de un trabajo con GPU, lo que facilita la reproducibilidad por parte de terceros.
- Prototipado de kernels en entornos de investigacion: para equipos que ya usan Qwen3-4B-Instruct-2507 y quieren anadir capacidades especificas de escritura de kernels sin cambiar de modelo base, el adaptador LoRA se integra sobre los pesos existentes.
- Analisis de trazas de ejecucion: el repositorio incluye trazas por episodio (prompt, kernel generado, caso, semilla, veredictos completo y proxy, tiempos de pared, commit y job id) utiles para depurar y comparar el comportamiento del modelo en tareas de kernel.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index se refieren a pass@1 en holdout sobre familias de cargas de trabajo no vistas, servido con SGLang:

| Modelo | Metrica | Valor |
|---|---|---|
| Base Qwen/Qwen3-4B-Instruct-2507 | pass@1 (holdout) | ver run logs |
| Este adaptador (seed 90417, alpha 0.5) | pass@1 (holdout) | ver run logs |

El autor no publica cifras numericas en la model card; remite a los run logs y a las trazas en `completions/`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador LoRA sobre un modelo base de 4B, los requisitos vendran determinados por el modelo base y la cuantizacion elegida.
- GPU recomendadas: no disponible. El modelo base Qwen3-4B-Instruct-2507 es de 4B parametros, por lo que en principio podria ejecutarse en GPU de consumo con cuantizacion adecuada, pero no se especifican requisitos en la informacion disponible.
- Cabe en GPU de consumo: no disponible (depende del modelo base y de la cuantizacion).
- Opciones de despliegue: el autor menciona SGLang para la evaluacion; tambien se referencia un proveedor compatible con OpenAI (OpenRouter) para ejecutar la evaluacion sin GPU. No se detallan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-4B-Instruct-2507) | 4B (base) + LoRA | no disponible | pass@1 en holdout: ver run logs | Apache-2.0 (adaptador) | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | pass@1 en holdout: ver run logs | licencia de Qwen3-4B-Instruct-2507 | Hugging Face |

No se dispone de datos de otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en generacion de kernels de GPU en el esquema `task.yml` de gpu-mode; fuera de ese dominio su comportamiento no esta caracterizado.
- Solo se declara soporte de ingles; no hay informacion sobre otros idiomas.
- Los resultados de pass@1 en holdout no se publican como cifras numericas en la model card, sino que remiten a los run logs, lo que limita la comparacion directa.
- El entrenamiento es muy corto (30 pasos, 2 generaciones por prompt, batch 2), por lo que el efecto del post-entrenamiento puede ser limitado.
- La licencia Apache-2.0 aplica al adaptador; los pesos base Qwen/Qwen3-4B-Instruct-2507 tienen sus propios terminos, que deben revisarse para uso comercial.
- No se declara soporte de tool calling, agentes, vision ni audio; no debe asumirse su disponibilidad.
- Riesgo de alucinacion en la generacion de codigo de kernels no verificado: el propio autor enfatiza la evaluacion con verificadores de ejecucion (pass@1) en lugar de juicios subjetivos.
- No se dispone de informacion sobre sesgos conocidos ni sobre el comportamiento del modelo en dominios ajenos a la generacion de kernels.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-vcv-grpo-wc-r35-s90417-a0p5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio de la competicion (referenciado en la model card): `Josephrp/halo-1`, rama `submission` (no se proporciona URL directa en la informacion disponible)
- Demo de resultados en vivo (referenciado en la model card): `Tonic/halo-demo-v1` (no se proporciona URL directa en la informacion disponible)
