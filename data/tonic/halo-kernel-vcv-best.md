# Tonic/halo-kernel-vcv-best

## Resumen

halo-kernel-vcv-best es un adaptador LoRA de tipo PEFT desarrollado por Tonic (equipo liderado por @MagellaX) para la competicion White Circle Halo (track `ft-hf`). Se trata de un ajuste fino del modelo base Qwen/Qwen3-4B-Instruct-2507 mediante GRPO (Group Relative Policy Optimization) sobre tareas de escritura de kernels de GPU generadas de forma procedimental. El objetivo es mejorar la capacidad del modelo para generar codigo kernel correcto en el esquema `task.yml` de gpu-mode para familias de cargas de trabajo como softmax, layernorm, gelu, matmul, attention y reduce.

El adaptador corresponde a la rama piloto (seed 731, alpha 0, 30 pasos), con un checkpoint de revision `9fed8dff0edd`. Segun la model card, alcanza un pass@1 de 0.833 en familias retenidas (no vistas en entrenamiento) frente al 0.500 del modelo base, sobre 6 casos evaluados con SGLang. La rama de 120 pasos obtuvo 0.500 sobre 8 casos y se mantiene en la rama principal del repositorio de origen.

Es relevante ahora por su caracter experimental: demuestra un flujo de RL con verificador a nivel de secuencia (VCV, con alpha=0 equivalente a GRPO plano) aplicado a generacion de kernels, un dominio donde la correccion funcional y el rendimiento en GPU son criticos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es de 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar materializados o que el repo esta practicamente vacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre Qwen3-4B-Instruct-2507 (transformer decoder-only) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 (adaptador); se aplican los terminos del modelo base |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El ajuste se realiza con LoRA y GRPO. La variante VCV (verifier control variate) resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out; en esta rama alpha=0, por lo que equivale a GRPO plano. La configuracion del piloto es de 30 pasos, 4 generaciones por prompt y batch de 4, con commit `9c68ba67` y job id de HF Jobs `6b12b43d5f905d98005567a8`.

Los datos de entrenamiento son tareas de kernel generadas de forma procedimental por `competition/kernelgen2.py` con seed 731, en el esquema `task.yml` de gpu-mode. No se utilizaron datasets de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay flujo de licencias de reciprocidad. Familias completas de cargas de trabajo se retienen fuera del entrenamiento para medir generalizacion a problemas de kernel no vistos, no memorizacion.

## Capacidades

- Generacion de codigo kernel de GPU en el esquema `task.yml` de gpu-mode para familias softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento sobre tareas de optimizacion de kernels y correccion funcional.
- Ajuste especializado en familias retenidas, con mejora medida de pass@1 de 0.500 a 0.833 en el piloto.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (generacion de texto, codigo general, matematicas e instrucciones), aunque el adaptador esta orientado a kernels.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de kernels de softmax para produccion: el adaptador produce implementaciones en el esquema gpu-mode que pueden validarse con el verificador y desplegarse en pipelines de inferencia que requieran kernels personalizados.
- Optimizacion de layernorm en entrenamiento: util para generar variantes de kernel ajustadas a formas tensoriales concretas, reduciendo el trabajo manual de especialistas en CUDA/Triton.
- Evaluacion de generalizacion en RL: sirve como banco de pruebas para medir si el ajuste con GRPO generaliza a familias de kernels retenidas, con protocolo de evaluacion reproducible via `competition.eval_kernel_api`.
- Investigacion en RL con verificadores: el checkpoint permite reproducir el piloto (seed 731, alpha 0, 30 pasos) y comparar contra la rama de 120 pasos, aislando el efecto del numero de pasos.
- Generacion de kernels de atencion para prototipado: adecuado para experimentar con variantes de attention en entornos de investigacion donde se prioriza la correccion funcional sobre el rendimiento absoluto.
- Benchmarking de adaptadores LoRA en dominios de codigo: util para comparar tecnicas de post-entrenamiento (GRPO vs VCV con alpha distinto de cero) sobre una base Qwen3-4B.
- Educacion y formacion: permite estudiar como un modelo de 4B aborda tareas de kernel y donde falla, con trazas por episodio disponibles en `completions/`.

## Benchmarks y rendimiento

Evaluacion sobre familias retenidas (no entrenadas), pass@1 sobre 6 casos, servido con SGLang:

| Modelo | pass@1 (holdout) |
|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | 0.500 |
| halo-kernel-vcv-best (seed 731, alpha 0) | 0.833 |

La rama de 120 pasos (large-run) obtuvo 0.500 sobre n=8 y se mantiene en la rama principal del repositorio de origen. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; el modelo base Qwen3-4B-Instruct-2507 requiere aproximadamente 8 GB en FP16 y unos 2,5-3 GB en cuantizacion de 4 bits, aunque estos valores no se confirman en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo base es de 4B, por lo que cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores), pero no se confirma para este adaptador.
- Cabe en GPU consumer: probablemente si, al ser un adaptador sobre un modelo de 4B; no confirmado.
- Opciones de despliegue: la model card menciona SGLang para la evaluacion y un proveedor compatible con OpenAI (OpenRouter) para el comando de evaluacion. No se detallan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 holdout | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-vcv-best | LoRA sobre 4B | no disponible | 0.833 (n=6) | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 0.500 (n=6) | terminos del base | Hugging Face |
| Rama large-run 120 pasos (mismo repo de origen) | LoRA sobre 4B | no disponible | 0.500 (n=8) | apache-2.0 | Hugging Face |

No se dispone de comparativas con otros adaptadores de kernel o modelos especializados en generacion de kernels en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion con muestra muy pequena: n=6 en holdout, lo que limita la significancia estadistica del 0.833 frente al 0.500 del base.
- El repositorio reporta 0.0 GB de tamano y 0 descargas; los pesos del adaptador pueden no estar materializados o el repo puede estar incompleto.
- El adaptador esta entrenado solo en ingles y en familias concretas de kernels; puede degradar el rendimiento del modelo base en tareas generales de texto o codigo no relacionadas.
- Riesgo de alucinacion en la generacion de kernels: el modelo puede producir codigo sintacticamente valido pero funcionalmente incorrecto; se requiere verificacion con el juez.
- Licencia: el adaptador es apache-2.0, pero se aplican los terminos del modelo base Qwen/Qwen3-4B-Instruct-2507, que deben revisarse para uso comercial.
- La rama de 120 pasos no mejoro sobre el base (0.500), lo que sugiere inestabilidad en el entrenamiento RL y riesgo de sobreajuste o colapso con mas pasos.
- No hay datos de benchmarks estandar (MMLU, HumanEval) ni de latencia/throughput, lo que dificulta evaluar su idoneidad en produccion.
- Producido para una competicion con fecha limite (Dec 10, 2026); puede no recibir mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-vcv-best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de origen del checkpoint: https://huggingface.co/Tonic/halo-kernel-vcv-s731-a0
- Repositorio privado de entrenamiento: `MagellaX/halo-private` (rama `ft-hf-kernel-rl`), no accesible publicamente
- Los resultados de busqueda web no contienen enlaces relevantes al modelo (corresponden a entidades no relacionadas).
