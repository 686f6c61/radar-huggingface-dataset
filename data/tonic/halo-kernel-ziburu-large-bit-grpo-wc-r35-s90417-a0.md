# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0

## Resumen

`halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` mediante GRPO (Group Relative Policy Optimization) para la generacion de kernels de GPU. Lo desarrolla el usuario Tonic en el contexto de la competicion White Circle Halo Competition (pista `ft-hf`, fecha limite 10 de diciembre de 2026), y esta disenado para escribir kernels que resuelvan familias de workloads reales (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` del proyecto gpu-mode.

El adaptador se entrena sobre tareas generadas de forma procedural por `competition/kernelgen2.py` (semilla 90417), con familias enteras de workloads excluidas del entrenamiento para medir generalizacion real (pass@1 en holdout) y no memorizacion. La rama de entrenamiento usa semilla 90417, alpha 0 (GRPO plano, sin control variate a nivel de secuencia), 30 pasos, 2 generaciones por prompt y batch de 2.

Es relevante porque representa un ejemplo de post-entrenamiento con RL sobre un modelo pequeno (4B) orientado a una tarea tecnica muy especifica: generar codigo de kernel GPU correcto y ejecutable. El repo ocupa 0.1 GB, lo que confirma que se trata unicamente del adaptador y no de los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B-Instruct-2507) + adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 para el adaptador; se aplican los terminos del modelo base Qwen3-4B-Instruct-2507 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen3-4B-Instruct-2507`, entrenado con GRPO sobre tareas de generacion de kernels de GPU. Cada tarea es una instancia aleatoria fresca de una familia de workloads real (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode, generada por `competition/kernelgen2.py` con la semilla 90417.

La configuracion de entrenamiento reportada es: 30 pasos, 2 generaciones por prompt, batch de 2, semilla 90417 y VCV alpha 0 (es decir, GRPO plano; el control variate a nivel de secuencia restaria `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out, pero con alpha 0 ese termino es nulo). Los datos de entrenamiento son 100 % sinteticos y generados proceduralmente; no se uso ningun dataset de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay flujo de licencias de reciprocidad. El commit del repo es `e07e458446c9abc4dfa349915329829939e19fdc` y el job de HF Jobs es `6b173e98ee3e16bc21b22ae2`.

## Capacidades

- Generacion de codigo de kernels de GPU para familias de workloads como softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento tecnico orientado a escribir codigo ejecutable y verificable en el esquema `task.yml` de gpu-mode.
- Post-entrenamiento con RL (GRPO) que refuerza la correccion funcional del kernel generado frente a un verificador.
- Capacidad de generalizacion a familias de workloads no vistas durante el entrenamiento (evaluacion en holdout).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (`en`).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de kernels de GPU para familias de workloads conocidas: el adaptador puede invocarse sobre prompts con el esquema `task.yml` para producir kernels candidatos que luego se compilan y verifican en un pipeline de evaluacion.
- Evaluacion de generalizacion en RL para kernel writing: sirve como brazo experimental (semilla 90417, alpha 0) para comparar pass@1 en holdout frente al modelo base y frente a otras ramas de entrenamiento.
- Investigacion en post-entrenamiento con GRPO sobre modelos de 4B: el adaptador es un caso reproducible de RL con verificador para tareas de codigo tecnico, con comandos de evaluacion y logs publicados.
- Integracion en pipelines de CI/CD para generacion y validacion de kernels: el adaptador se sirve con SGLang y se evalua con un proveedor compatible con OpenAI (`competition.eval_kernel_api`), lo que permite automatizar la generacion y el juicio de kernels en cada commit.
- Benchmarking de tecnicas de control variate (VCV) en RL: la rama con alpha 0 sirve de linea base frente a ramas con alpha distinto de cero para medir el efecto del control variate en la ventaja.
- Prototipado rapido de kernels en entornos de investigacion: al ser un adaptador ligero (0.1 GB) sobre un modelo de 4B, puede cargarse y servirse con recursos modestos para experimentar con generacion de kernels en dominios acotados.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el `model-index` de la model card son los siguientes. Los valores de pass@1 no estan publicados numericamente: la model card indica "see run logs" en ambos casos, y las metricas figuran como no verificadas (`verified: false`).

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| base Qwen/Qwen3-4B-Instruct-2507 | Held-out kernel pass@1 (unseen workload families, SGLang-served) | kernelgen2 holdout (familias no vistas en entrenamiento) | pass@1 | see run logs (no verificado) |
| este brazo (seed 90417, alpha 0) | Held-out kernel pass@1 (unseen workload families, SGLang-served) | kernelgen2 holdout (familias no vistas en entrenamiento) | pass@1 | see run logs (no verificado) |

La evaluacion se realiza sobre 8 casos de holdout, servidos con SGLang, mediante el comando `python -m competition.eval_kernel_api --provider openrouter --model <qwen3-4b route> --adapter Tonic/halo-kernel-vcv-grpo-wc-r35-s90417-a0 --holdout 8 --seed 90417`. Los trazos por episodio (prompt, kernel generado, caso, semilla, veredictos completo y proxy, tiempos de pared, commit y job id) estan en `completions/` y en los logs del job. La model card indica que los resultados de la competicion se actualizan automaticamente desde `Tonic/halo-demo-v1` y que, a fecha de actualizacion (2026-12-12 14:40 UTC), el entrenamiento y la evaluacion seguian en curso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al ser un adaptador LoRA sobre Qwen3-4B-Instruct-2507, el requisito dominante es el del modelo base (aproximadamente 8 GB en FP16/BF16 para 4B parametros, menos con cuantizacion de 4 u 8 bits); el adaptador anade una huella minima.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, cabria en GPUs consumer de gama alta (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100) para servir con mayor throughput.
- Cabe en GPU consumer: previsiblemente si, dado que el modelo base es de 4B, aunque la informacion proporcionada no lo confirma explicitamente.
- Opciones de despliegue: SGLang (usado en la evaluacion oficial del autor). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0 (este) | Adaptador LoRA sobre Qwen3-4B (~4B base) | No disponible | pass@1 en holdout: see run logs (no verificado) | Apache-2.0 (adaptador) + terminos del base | Hugging Face (Tonic) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4B | No disponible | pass@1 en holdout: see run logs (no verificado) | Terminos del modelo base Qwen | Hugging Face (Qwen) |
| Otras ramas de la White Circle Halo Competition | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria (adaptadores LoRA para generacion de kernels GPU con GRPO) en la informacion proporcionada. La comparativa mas directa es frente al modelo base Qwen3-4B-Instruct-2507, pero los valores numericos de pass@1 no estan publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse solo con datos sinteticos de familias de workloads acotadas, el comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: el adaptador genera codigo de kernel; la model card no reporta tasas de error, y los valores de pass@1 en holdout no estan publicados numericamente ("see run logs"), por lo que no hay evidencia cuantitativa publicada de su fiabilidad.
- Limitaciones de contexto o idioma: solo soporta ingles (`en`); la longitud de contexto no esta disponible.
- Restricciones de licencia para uso comercial: el adaptador se distribuye bajo Apache-2.0, pero se aplican los terminos del modelo base Qwen/Qwen3-4B-Instruct-2507, que deben revisarse antes de uso comercial.
- Caveats para produccion: las metricas del `model-index` figuran como no verificadas (`verified: false`); la model card indica que el entrenamiento y la evaluacion seguian en curso en la ultima actualizacion (2026-12-12), por lo que los resultados pueden cambiar. El repo contiene solo el adaptador (0.1 GB), no los pesos completos; es necesario cargar el modelo base Qwen3-4B-Instruct-2507. El modelo esta orientado a una tarea muy especifica (generacion de kernels GPU) y no se ha evaluado en tareas generales de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio del proyecto (referenciado en la model card): `Josephrp/halo-1`, rama `submission` (archivos `competition/FULL_RUN_PLAN.md` y `competition/kernelgen2.py`)
- Demo de resultados de la competicion (referenciado en la model card): `Tonic/halo-demo-v1`
- Resultados de busqueda web: no se encontraron enlaces relevantes al modelo; los resultados devueltos corresponden a entidades no relacionadas (Tonic App, agua tonica, ToNIC, Etonic).
