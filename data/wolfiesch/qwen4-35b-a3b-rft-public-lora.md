# wolfiesch/Qwen4-35B-A3B-rft-public-lora

## Resumen
wolfiesch/Qwen4-35B-A3B-rft-public-lora es un adaptador LoRA de rango 16 para el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario wolfiesch bajo licencia Apache 2.0. No es un modelo completo, sino un ajuste fino orientado a una tarea muy concreta: convertir el modelo base en un agente de codigo de terminal capaz de reparar bugs en repositorios Python. El entrenamiento se hizo por rejection sampling sobre las propias trayectorias exitosas del modelo base, sin datos privados, usando solo librerias Python con licencias MIT y BSD ejecutadas en un sandbox.

El adaptador pesa apenas 0,1 GB (25.067.520 parametros entrenables) y se distribuye en dos formatos: safetensors para PEFT/Transformers y vLLM, y un GGUF en f16 para llama.cpp. Su relevancia es metodologica: demuestra un ciclo de self-improvement acotado y reproducible, con evaluacion honesta que reconoce que la mejora de +2,5 puntos en repos no vistos no es estadisticamente significativa (intervalo bootstrap del 95% de -2,1 a +7,5).

El efecto medido real es una reduccion del 7% en tokens de salida en ejecuciones exitosas sin perdida de tasa de exito, lo que se traduce en menor coste y latencia en pipelines de agentes de codigo. Es, por tanto, una pieza de investigacion y de ajuste fino de bajo coste, no una actualizacion general de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B, rango 16, alpha 32 |
| Parametros totales | 25.067.520 (parametros del adaptador) |
| Parametros activos | no disponible (depende del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | adaptador en f16 (GGUF); el modelo base admite Q4_K_M segun la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF (f16) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE (35B totales, 3B activos segun la nomenclatura). El LoRA de rango 16 y alpha 32 se entrena sobre las proyecciones de atencion, atencion lineal y expertos compartidos (shared-expert projections). El entrenamiento uso 231 ventanas con 5,47M tokens totales, de los cuales 1,18M fueron tokens entrenados, incluyendo el razonamiento propio del modelo. Se aplicaron 2 epocas con learning rate 1e-4, completando los 114 pasos del checkpoint final.

El pipeline de datos es el elemento diferenciador: se inyecto un bug por tarea (rama eliminada, argumentos intercambiados, condicion negada, off-by-one y similares) en siete librerias Python fijadas (boltons, funcy, parse, python-slugify, schema, tomli, toolz). Se ejecutaron 852 rollouts del modelo base (213 tareas x 4) con un presupuesto de 300 s, de los cuales 635 pasaron. Se conservaron hasta dos ejecuciones exitosas y bien fundamentadas por tarea, exigiendo ausencia de errores de herramienta, ausencia de bucles y que cada edicion estuviera anclada a contenido leido por la ejecucion. La evaluacion se hizo sobre tres repos nunca vistos en entrenamiento (cachetools, natsort, semver).

## Capacidades
- Reparacion de bugs en codigo Python mediante edicion anclada a contenido leido, con verificacion por la suite de tests del propio repositorio.
- Operacion como agente de codigo de terminal con prompts de agente estandar, sin instrucciones especiales.
- Razonamiento multi-paso dentro de un presupuesto de tiempo acotado (300 s en los rollouts de entrenamiento).
- Reduccion de tokens de salida en ejecuciones exitosas (0,93x respecto al base) manteniendo la tasa de exito.
- Compatibilidad con tool calling segun el modelo base Qwen4-35B-A3B (no verificado de forma independiente en la informacion disponible).
- Soporte en llama.cpp con `--jinja` y en vLLM con `--enable-lora`.
- Capacidades multilingues: no disponible.

## Casos de uso
- Reparacion automatica de bugs en CI: el adaptador puede integrarse en un pipeline que, ante un test fallido, lance al agente sobre el repositorio, aplique una edicion y verifique con la suite de tests; su menor consumo de tokens reduce el coste por ejecucion.
- Agentes de codigo en terminal de bajo coste: al recortar un 7% los tokens de salida en ejecuciones exitosas, encaja en entornos con presupuesto ajustado de GPU o de API.
- Mantenimiento de librerias Python open source: el entrenamiento se hizo sobre librerias MIT/BSD, por lo que el dominio de aplicacion natural son repos pequenos y medianos con tests propios.
- Evaluacion de tecnicas de rejection sampling: sirve como referencia reproducible para investigadores que quieran replicar el ciclo de self-improvement con datos publicos.
- Despliegue en hardware de consumo: al ser un adaptador de 0,1 GB, puede cargarse junto al modelo base cuantizado en Q4_K_M en llama.cpp sobre equipos con GPU consumer.
- Prototipado rapido de agentes de reparacion: permite comparar el comportamiento base frente al ajustado cargando y descargando el adaptador en caliente en el mismo servidor vLLM.
- Investigacion sobre eficiencia de razonamiento: el hecho de que el adaptador reduzca tokens de salida sin perder precision lo hace util para estudiar trade-offs entre verbosidad y exito.

## Benchmarks y rendimiento

| Evaluacion | Base | rft-public |
|---|---|---|
| Reparacion de bugs en 3 repos no vistos, 60 tareas x 4 ejecuciones (vLLM bf16) | 178/240 (74,2%) | 184/240 (76,7%) |
| Por repo retenido: cachetools, natsort, semver | 59, 58, 61 de 80 | 59, 61, 64 de 80 |
| Suite core en Mac, 20 tareas x 3 rondas con JavaScript, TypeScript y Go (llama.cpp Q4_K_M) | 57/60 | 59/60 |
| Tokens de salida en la suite core en Mac | 1,00x | 0,93x |

La diferencia en repos retenidos es de +2,5 puntos con intervalo bootstrap del 95% de -2,1 a +7,5 sobre tareas, por lo que no es estadisticamente significativa. Ningun repo retenido ni lenguaje de la suite core obtuvo peor resultado que el base.

## Requisitos de hardware
- VRAM para el adaptador: despreciable (0,1 GB en f16); el grueso corresponde al modelo base Qwen4-35B-A3B.
- VRAM para el modelo base: no disponible en la informacion proporcionada; un MoE de 35B totales y 3B activos requiere planificacion segun cuantizacion (Q4_K_M reduce sustancialmente el peso respecto a bf16).
- GPU recomendadas: no disponibles de forma explicita; la model card cita vLLM en bf16 y llama.cpp en Q4_K_M, lo que sugiere GPU de datacenter (A100/H100) para bf16 y GPU consumer para Q4_K_M.
- Cabe en GPU consumer: si, en el escenario llama.cpp Q4_K_M documentado en la suite core en Mac.
- Opciones de despliegue: vLLM con `--enable-lora`, llama.cpp con `llama-server -m ... --lora ... --jinja`, y PEFT/Transformers.
- Latencia y throughput: no disponibles; solo se reporta la reduccion de tokens de salida (0,93x) en ejecuciones exitosas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-rft-public-lora (este) | 25M en adaptador sobre 35B/A3B | no disponible | LoRA de reparacion de bugs por rejection sampling | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Modelo MoE generalista | no disponible en la informacion | Hugging Face |
| Otros LoRA de codigo para Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El adaptador se entreno con una sola ronda de rejection sampling sobre reparacion de bugs en Python; no es una actualizacion general de instrucciones.
- No eleva de forma medible la tasa de exito en repositorios no vistos; el efecto medido es reducir tokens de salida en ejecuciones exitosas sin perder precision.
- La mejora de +2,5 puntos no es estadisticamente significativa (intervalo -2,1 a +7,5); la mayoria de fallos en ambos brazos fueron ejecuciones cortadas por el presupuesto de 300 s.
- Dominio limitado a Python y a librerias con tests propios; el rendimiento en otros lenguajes solo se midio de forma cualitativa en la suite core.
- El GGUF del adaptador solo es compatible con modelos base convertidos con tensores `attn_qkv_gate` fusionados; conversiones antiguas de llama.cpp no coinciden en nombres de tensores.
- Convertir un LoRA propio de Qwen4 o Qwen3.5 a GGUF requiere la fusion de entrada compartida propuesta en llama.cpp PR #33869.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible; al ser un adaptador sobre un modelo base, hereda los del base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-rft-public-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio con codigo, pipeline de datos y writeup: https://github.com/wolfiesch/omp-lora
- PR de llama.cpp sobre fusion de tensores LoRA: https://github.com/ggml-org/llama.cpp/pull/33869
