# yvhkghdydnt/Ad-Qwen4-A35B-3B-NVFP4

## Resumen

Ad-Qwen4-A35B-3B-NVFP4 es un ajuste fino cuantizado en NVFP4 derivado de Swift-Qwen4-35B-A3B-LiberShift, que a su vez procede de la familia Qwen4-35B-A3B. Lo publica el usuario yvhkghdydnt en Hugging Face bajo licencia Apache-2.0. El modelo esta orientado a tareas de codigo e ingenieria y se ha entrenado con varias rondas de SFT y DPO sobre un curriculo propio de tareas docentes de programacion.

Su relevancia practica esta en que ofrece una mejora medible frente a la base en pruebas de ejecucion automatica: segun la model card, pasa del 41,0 % al 62,8 % en un conjunto de 39 tareas de codigo (156 generaciones), con una ganancia de +21,8 puntos porcentuales. En las 9 tareas mas dificiles pasa del 0,0 % al 11,1 %.

El punto critico es el formato: los pesos se distribuyen en un unico archivo `.basalt` de aproximadamente 44,6 GB, formato nativo del motor de inferencia basalt, y no en safetensors ni GGUF. No puede cargarse con transformers ni con llama.cpp; requiere el motor basalt. La ficha refleja unicamente los datos publicados por el autor, con numerosos campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (linaje Qwen4-35B-A3B; la nomenclatura A35B-3B sugiere arquitectura MoE con 35B totales y 3B activos, no confirmado en la model card) |
| Parametros totales | no disponible (etiqueta del nombre: 35B) |
| Parametros activos | no disponible (etiqueta del nombre: 3B, solo si es MoE) |
| Longitud de contexto | 262144 tokens (valor usado en el comando de ejemplo de basalt con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 en expertos, int8 en capas densas y head, fp8 en hc; incluye drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (binario nativo del motor basalt); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Indica que el modelo deriva de Swift-Qwen4-35B-A3B-LiberShift, descendiente de Qwen4-35B-A3B, y que la cuantizacion usa NVFP4 para los expertos, int8 para las capas densas y la head, y fp8 para hc, ademas de incluir un drafter (componente asociado a decodificacion especulativa). El nombre del repositorio sugiere una organizacion MoE de 35B parametros totales y 3B activos, pero la model card no lo confirma explicitamente.

El entrenamiento se realizo en varias rondas: series SFT r1-r5, DPO r1-r3 y una fase de "vacunacion de comportamiento" (B1) destinada a mitigar degradacion de comportamiento. Los adaptadores LoRA se fusionaron en el checkpoint base en BF16 y despues se cuantizo a NVFP4. Los datos de entrenamiento no se incluyen en el repositorio. La model card menciona un modo de razonamiento con esfuerzo ajustable (`none`, `low`, `medium`, `high`, `xhigh`, `max`), cuyos tokens de razonamiento comparten el presupuesto de generacion.

## Capacidades

- Generacion de codigo y tareas de ingenieria: el ajuste se ha hecho sobre un curriculo de tareas docentes de programacion.
- Razonamiento con esfuerzo ajustable (`none` a `max`) mediante etiquetas think gestionadas por el motor.
- Generacion de artefactos ejecutables: la evaluacion automatica comprueba que el resultado compila y se ejecuta correctamente.
- Servicio de API compatible con OpenAI (`/v1/chat/completions`) a traves del motor basalt.
- Cache de prompt y prefill configurable (`--prompt-cache 30`, `--prefill auto:8192`) en el motor.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo asistida en produccion: el modelo puede servir un endpoint compatible con OpenAI mediante basalt y aceptar prompts de programacion con un presupuesto de razonamiento configurable, lo que permite integrarlo en herramientas de autocompletado o revision de codigo.
- Evaluacion de tareas de ingenieria con verificacion automatica: su mejora medida en una suite de tareas que se compilan y ejecutan lo hace adecuado para pipelines internos que generan artefactos y los validan antes de aceptarlos.
- Reproduccion de benchmarks propios: el autor documenta una metodologia con 39 tareas, 4 generaciones por tarea, temperatura 0,8, top_p 0,95 y 2048 tokens maximos, reutilizable para comparar versiones del modelo.
- Prototipado de agentes de programacion por partes: con la API compatible con OpenAI del motor basalt, se puede conectar el modelo a un orquestador que envie tareas de codigo de forma iterativa.
- Ajuste de coste computacional mediante cuantizacion NVFP4: el archivo de 44,6 GB reduce el peso frente a un checkout BF16 y permite desplegar el modelo en infraestructura con GPU de memoria amplia.
- Experimentos academicos sobre efectos de la cuantizacion: permite comparar el mismo linaje en BF16 (base) frente a NVFP4 (ajustado) con los mismos prompts y presupuesto de tokens.
- Servicio de chat con contexto largo: el motor admite `--max-context 262144`, util para tareas de codigo que requieren repositorios o documentos extensos.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la suite de comportamiento del autor (39 tareas de codigo, 4 generaciones cada una, verificador automatico build-and-run). No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

| Suite | Base zero-shot | Ad-Qwen4-A35B-3B | Delta |
|---|---|---|---|
| 39 tareas (156 generaciones) | 41,0 % pass | 62,8 % pass | +21,8 pp |
| 9 tareas mas dificiles (36 generaciones) | 0,0 % pass | 11,1 % pass | +11,1 pp |

Desglose por tarea: 21 mejoraron, 17 sin cambios y 1 empeoro. Nota metodologica del autor: el modelo ajustado se evaluo en el despliegue basalt con NVFP4 y esfuerzo de razonamiento medio (los tokens de razonamiento comparten el presupuesto de 2048 tokens), mientras que la base en modo zero-shot se midio en BF16 con los mismos prompts y presupuesto.

## Requisitos de hardware

- Tamano del archivo: aproximadamente 44,6 GB en un unico `.basalt`; se requiere memoria suficiente para cargarlo en GPU o en el nodo donde se ejecute basalt.
- VRAM estimada para inferencia: no disponible de forma exacta; con 44,6 GB de pesos, se necesitan del orden de 50 GB o mas de VRAM, dependiendo de la cache KV y de la configuracion de contexto.
- GPU recomendadas: no especificadas por el autor; por tamano, encajan A100 80 GB, H100 80 GB o GPU de 48 GB o mas, aunque no se confirma en la model card.
- Consumer GPU: no disponible; con 44,6 GB de pesos no cabe en GPU de consumo tipicas, aunque no se documenta oficialmente.
- Opciones de despliegue: exclusivamente el motor basalt (`basalt --serve --model ...`). No es compatible con vLLM, llama.cpp, Ollama ni TGI segun la model card.
- Latencia y throughput: no disponibles. El motor admite `--kv int8`, `--prompt-cache 30` y `--prefill auto:8192` como opciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Ad-Qwen4-A35B-3B-NVFP4 | 35B totales / 3B activos (segun nombre, no confirmado) | 262144 | 62,8 % pass en suite propia de 39 tareas | Apache-2.0 | `.basalt` |
| Swift-Qwen4-35B-A3B-LiberShift | no disponible | no disponible | no disponible (base de este modelo) | Apache-2.0 | no disponible |
| Qwen4-35B-A3B | 35B / 3B (segun nomenclatura) | no disponible | no disponible | Apache-2.0 | no disponible |

No se han publicado datos en la informacion proporcionada para establecer comparativas cuantitativas con modelos equivalentes de otros proveedores.

## Limitaciones y advertencias

- Dependencia total del motor basalt: el formato `.basalt` no es compatible con transformers, llama.cpp, vLLM ni Ollama; sin el motor basalt el modelo es inutilizable.
- La arquitectura y el numero exacto de parametros no estan documentados en la model card; la nomenclatura A35B-3B no es una confirmacion oficial.
- Los datos de entrenamiento no se han publicado, lo que impide auditar la composicion del curriculo y el riesgo de sesgo en el codigo generado.
- Riesgo de alucinacion en la generacion de codigo: el modelo produce artefactos que en un 62,8 % de los intentos pasan la verificacion automatica; el 37,2 % restante falla.
- El benchmark del autor usa muestras pequenas (4 generaciones por tarea) y un verificador build-and-run; no permite extrapolar a todas las tareas de programacion.
- La medicion del modelo ajustado en NVFP4 con esfuerzo medio y la base en BF16 no es una comparacion estrictamente controlada; el autor la considera incluso desfavorable para el modelo ajustado.
- Idiomas soportados no disponibles; no se sabe si el ajuste degrada el rendimiento multilingue de la base.
- Licencia Apache-2.0 declarada siguiendo la cadena de Qwen; conviene revisar las condiciones de Qwen4-35B-A3B antes de uso comercial.
- "Provided as-is, no warranty": la calidad de inferencia cuantizada puede variar segun la version del motor.
- Un caso de regresion documentado (1 de 39 tareas empeora tras el ajuste).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yvhkghdydnt/Ad-Qwen4-A35B-3B-NVFP4
- Motor basalt (GitHub): https://github.com/jesdga95/basalt
- Modelo base citado en la model card: Swift-Qwen4-35B-A3B-LiberShift (no se proporciona URL)
- Linaje declarado: Qwen4-35B-A3B (no se proporciona URL)
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada
