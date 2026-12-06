# Starlinghq/qwen3.5-0.8b-ortgenai

## Resumen

Starlinghq/qwen3.5-0.8b-ortgenai es una conversion a ONNX Runtime GenAI del modelo Qwen/Qwen3.5-0.8B, realizada por el proyecto Starling (starlinghq). No se trata de un modelo entrenado desde cero, sino de un empaquetado de pesos convertidos y cuantizados para su uso con el runtime de Microsoft ONNX Runtime GenAI, pensado para el paquete .NET `Starlings.Models.Qwen35`. El objetivo es ofrecer una via de despliegue nativa en .NET sin depender de Python.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen3.5-0.8B (arquitectura y tamano no detallados en la informacion disponible); por otro, describe un artefacto de despliegue concreto con tres variantes de precision (fp32, fp16 e int4), construido con el model builder 0.17.1 de onnxruntime-genai sobre la revision `2fc06364715b967f1860aea9cf38778875588b17` del checkpoint original.

El repositorio ocupa 5,2 GB e incluye grafos ONNX, tokenizador (copia del generado por transformers 5.18.0), plantilla de chat jinja y ficheros de sumas SHA-256 para verificacion de integridad. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 0,8 mil millones (aprox., segun el nombre del modelo) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int4 (round-to-nearest, bloque 32, nivel de precision 4) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos para onnxruntime-genai), tokenizer.json, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,8 mil millones de parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Tampoco se especifica si emplea innovaciones como atencion lineal o decodificacion especulativa.

El artefacto de Starlinghq no reentrena ni modifica los pesos semanticamente: la conversion a ONNX se realizo con el model builder 0.17.1 de onnxruntime-genai usando una copia de `config.json` que declara float32, de modo que ningun peso se redondea a bfloat16 durante la construccion (las llamadas builds "x"). Las variantes fp32x y fp16x solo cambian por conversion de formato y cast a fp16; la variante int4 si aplica cuantizacion por parte del builder. El paquete .NET fija cada fichero por tamano y SHA-256, rechazando cualquier fichero alterado.

## Capacidades

- Generacion de texto autoregresiva mediante grafos ONNX ejecutados con onnxruntime-genai.
- Decodificacion guiada (guided decoding) con llguidance, usando los ficheros `tokenizer.json` y `tokenizer_config.json` incluidos en cada directorio de variante.
- Soporte de plantilla de chat (chat_template.jinja sin modificar) para conversaciones multi-turno en el formato previsto por Qwen.
- Ejecucion en CPU (variantes fp32x e int4) y en GPU via CUDA execution provider (fp32x con `use_tf32=0` y fp16x).
- Integracion con el ecosistema .NET a traves del paquete `Starlings.Models.Qwen35`.
- Capacidades adicionales del modelo base (codigo, matematicas, tool calling, modo thinking, vision) no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia en aplicaciones .NET de escritorio o servidor: el paquete `Starlings.Models.Qwen35` carga los grafos ONNX y evita depender de un stack Python, lo que simplifica el empaquetado y la distribucion en entornos Windows o Linux con runtime .NET.
- Inferencia en CPU sin GPU dedicada: la variante int4 (`-p int4 -e cpu`) reduce el peso del modelo para equipos sin acelerador, adecuada para asistentes locales o prototipos.
- Servicios con GPU CUDA: la variante fp16x permite ejecutar el grafo en CUDA con menor huella de memoria que fp32, util para atencion al cliente automatizada o generacion de texto en lote.
- Generacion con salida estructurada: la decodificacion guiada via llguidance permite forzar formatos JSON o gramaticas, util para extraccion de datos y pipelines que consumen respuestas parseables.
- Verificacion de integridad en produccion: las sumas SHA-256 y el pinning por tamano permiten auditar que los pesos desplegados son exactamente los publicados, requisito habitual en entornos regulados.
- Evaluacion comparativa de precisiones: disponer de fp32x, fp16x e int4 del mismo checkpoint facilita medir el impacto de la cuantizacion en la calidad de salida antes de elegir una variante para produccion.
- Chat multi-turno ligero en herramientas de desarrollo: con la plantilla de chat incluida, se puede integrar como asistente embebido en IDE o CLI para tareas acotadas de autocompletado o resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una comparacion cualitativa: la variante fp16x produce salida greedy identica en 18 de 22 prompts de referencia respecto a fp32x. La variante int4 se comparo con el mismo grafo ejecutado por el binding Python de upstream, no con la referencia fp32.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 5,2 GB, por lo que una variante individual sera sustancialmente menor (fp16 en torno a 1,6 GB de pesos, int4 en torno a 0,4-0,5 GB, estimaciones orientativas a partir de los 0,8B parametros, no confirmadas en la informacion).
- GPU recomendadas: no disponibles; la model card solo confirma soporte del CUDA execution provider para fp32x (con `use_tf32=0`) y fp16x.
- GPU de consumo: previsiblemente cabe en GPUs consumer de 8 GB o mas en fp16 e int4, aunque no se confirma en la documentacion.
- Opciones de despliegue: onnxruntime-genai (CPU y CUDA), paquete .NET `Starlings.Models.Qwen35`, script `model-pipeline/reference/generation/build_ortgenai_bundle.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Starlinghq/qwen3.5-0.8b-ortgenai | ~0,8B | no disponible | ONNX (fp32/fp16/int4) | Apache-2.0 | Conversion para onnxruntime-genai y .NET |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | safetensors (presumible) | Apache-2.0 | Modelo base original |
| Otras conversiones ONNX de modelos ~0,8B | no disponible | no disponible | ONNX | variable | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- La variante int4 es experimental: se valido contra el binding Python de upstream, no contra la referencia fp32, por lo que su fidelidad numerica no esta plenamente caracterizada.
- La variante fp16x es una "preview variant": solo se comprobo coincidencia de salida greedy en 18 de 22 prompts, no en todos los casos.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar comportamiento multilingue o conversaciones largas.
- El modelo es de 0,8B parametros: su capacidad de razonamiento, codigo y matematicas sera limitada en comparacion con modelos de mayor tamano.
- Aunque la licencia es Apache-2.0, conviene revisar `LICENSE` y `NOTICE` del repositorio y del modelo base antes de uso comercial.
- El pinning por SHA-256 implica que cualquier modificacion manual de ficheros rompe la carga en el paquete .NET; los despliegues deben usar los artefactos publicados sin alterar.
- La informacion disponible no permite confirmar compatibilidad con otros runtimes (vLLM, llama.cpp, Ollama, TGI); el artefacto esta pensado para onnxruntime-genai.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Starlinghq/qwen3.5-0.8b-ortgenai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del proyecto Starling: https://github.com/starlinghq/starling
- Script de construccion: `model-pipeline/reference/generation/build_ortgenai_bundle.py` (en el repositorio starlinghq/starling)
- ONNX Runtime GenAI: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
