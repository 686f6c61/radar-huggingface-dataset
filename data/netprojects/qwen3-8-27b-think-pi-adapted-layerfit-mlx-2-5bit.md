# netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-think-pi-adapted LayerFit MLX 2.5-bit es una cuantizacion de precision mixta del modelo harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptacion del Qwen3.8-27B de Alibaba para el agente de programacion "pi" con el modo de razonamiento activado. La publica netprojects (Paris Michalas), un tercero no afiliado al editor original, y esta empaquetada en formato MLX para ejecutarse en Apple Silicon. El modelo base tiene 27.781.427.952 parametros (unos 27,8 mil millones) y es multimodal de entrada imagen-texto.

La innovacion principal no esta en el modelo en si, sino en el metodo de cuantizacion: LayerFit, una busqueda por capa que asigna mas bits a las partes del modelo que mas sufren con baja precision (bloques MLP, atencion, atencion lineal, embeddings y cabeza de salida) y menos a las que la toleran. El resultado ocupa 11,5 GB en disco, lo que permite cargarlo en Macs de 16 GB de memoria unificada, un umbral historicamente fuera del alcance de un modelo de casi 28B.

Es relevante porque demuestra que una cuantizacion de 2,5 bits bien distribuida puede acercarse bastante al modelo en bf16, y porque mantiene la torre de vision en bf16 y la cabeza de prediccion multi-token (MTP) en 4 bits para acelerar la decodificacion. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, tag qwen3_5) con atencion lineal y cabeza de prediccion multi-token (MTP) |
| Parametros totales | 27.781.427.952 (unos 27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits de precision mixta (LayerFit); torre de vision en bf16; cabeza MTP en 4 bits; existen builds de 2, 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible (la model card menciona pasajes en ingles y otros idiomas en el harness de evaluacion, pero no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 11,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con componentes de atencion lineal ademas de atencion estandar, y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa usando el propio modelo como borrador. La adaptacion "pi" del modelo base lo ajusta para el agente de programacion pi con el modo de pensamiento activado; no se dispone de detalles sobre el dataset de ese ajuste ni sobre si hubo RLHF o DPO.

La innovacion tecnica de esta ficha es LayerFit: en lugar de aplicar el mismo numero de bits a todas las capas, se mide cuanto degrada cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) al bajar a baja precision y se reparte un presupuesto de bits fijo donde mas ayuda. Segun el autor, con el mismo tamano, la receta LayerFit alcanza un 83,2% de acuerdo top-1 con bf16 frente al 76,1% de una cuantizacion estandar de 2,5 bits, y reduce el error KL un 52% (0,1854 frente a 0,3859). La receta exacta esta en `layerfit-recipe.json` del repositorio. El harness de evaluacion cubre solo pesos de lenguaje, comparado contra un build bf16 del mismo modelo base, con pasajes en ingles, otros idiomas, codigo, llamadas a herramientas y matematicas.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) activado por defecto en la adaptacion pi.
- Entrada de imagen: pipeline image-text-to-text con torre de vision conservada en bf16.
- Generacion de codigo, incluida la resolucion de tareas de programacion y llamadas a herramientas (tool call verificado como correcto en el build).
- Razonamiento matematico basico: 46/50 en GSM8K-50 con el pensamiento desactivado.
- Decodificacion especulativa mediante la cabeza MTP incluida a 4 bits, que acelera la generacion.
- Soporte de function calling y uso como agente de codificacion multi-paso (adaptacion pi).
- Capacidades multilingues: la model card menciona evaluacion con pasajes en otros idiomas, pero no se declara una lista cerrada de idiomas.

## Casos de uso

- Asistente de codificacion en local para desarrolladores con Mac: el modelo se carga con mlx-lm o LM Studio y sirve para autocompletar, explicar y refactorizar codigo sin enviar datos a la nube, gracias a su tamano de 11,5 GB que cabe en 16 GB.
- Agente de programacion pi en portatil: la adaptacion pi y el soporte de tool calling permiten encadenar pasos de edicion, ejecucion de tests y correccion en un flujo agentico sobre Apple Silicon.
- Analisis de capturas y diagramas tecnicos: la torre de vision en bf16 permite describir imagenes, leer diagramas de arquitectura o interpretar errores en capturas de pantalla, usando `mlx_vlm.generate` con `--image`.
- Prototipado de razonamiento matematico: con GSM8K-50 en 46/50 y modo de pensamiento, sirve para resolver problemas de varios pasos en cuadernos y scripts locales.
- Generacion asistida con decodificacion especulativa: activando `--draft-kind mtp` se acelera la generacion en tareas de codigo y texto largo, util para iterar rapido en un IDE.
- Evaluacion de cuantizaciones en investigacion: el repositorio incluye la receta LayerFit y un harness reproducible, lo que permite comparar tecnicas de cuantizacion de precision mixta sobre un modelo de 27B en hardware de consumo.
- Despliegue de demos offline en ferias o entornos sin conectividad: al ser MLX y ejecutarse en local, permite montar demos multimodales en un Mac sin depender de APIs externas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del harness propio del autor y las pruebas del build:

| Prueba | Resultado |
|---|---|
| Acuerdo top-1 con bf16 (LayerFit 2,5 bits) | 83,2% |
| Acuerdo top-1 con bf16 (2,5 bits estandar) | 76,1% |
| Error KL (LayerFit 2,5 bits) | 0,1854 |
| Error KL (2,5 bits estandar) | 0,3859 |
| GSM8K-50, pensamiento desactivado | 46/50 |
| Coding, 3 tareas | 3/3 (pass) |
| Tool call | pass |
| Thinking, 2 pruebas | 2/2 (pass) |
| Entrada de imagen | misma torre de vision que el build de 4 bits (verificado alli) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible para este build; el autor remite a la model card del modelo base para los resultados del editor.

## Requisitos de hardware

- VRAM/memoria unificada: 11,5 GB de pesos; el autor recomienda que la descarga no supere aproximadamente el 60% de la memoria del equipo, por lo que el objetivo son Macs de 16 GB.
- En Macs de 16 GB es un build "stretch": conviene cerrar otras aplicaciones, limitar los prompts a unos miles de tokens y, opcionalmente, ampliar el limite de memoria de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (se revierte al reiniciar).
- GPU: exclusivamente Apple Silicon (MLX). No esta pensado para CUDA ni para GPUs NVIDIA (A100, H100, RTX 4090); para esos entornos habria que buscar los pesos originales del modelo base.
- Opciones de despliegue: mlx-vlm (multimodal), mlx-lm (texto) y LM Studio, todos con formato MLX estandar.
- Aceleracion: decodificacion especulativa con la cabeza MTP a 4 bits mediante `--draft-kind mtp`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 2,5 bits) | 27,8B | no disponible | 2,5 bits mixta, 11,5 GB | Apache-2.0 | Hugging Face, MLX |
| Build LayerFit MLX 4 bits (mismo autor) | 27,8B | no disponible | 4 bits, 16,5 GB | Apache-2.0 | Hugging Face, MLX |
| Build LayerFit MLX 2 bits (mismo autor) | 27,8B | no disponible | 2 bits, 9,3 GB, solo texto | Apache-2.0 | Hugging Face, MLX |
| harness-hub/Qwen3.8-27B-think-pi-adapted (base) | 27,8B | no disponible | bf16 (referencia) | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: con 2,5 bits el acuerdo top-1 con bf16 es del 83,2%, lo que implica una degradacion medible frente al modelo original; no es adecuado para tareas que exijan maxima fidelidad.
- El build esta pensado como "stretch" para 16 GB: prompts largos o concurrencia pueden provocar presion de memoria y swap.
- Solo Apple Silicon: no hay soporte para CUDA, ROCm ni GPUs de servidor en este formato.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la model card; como en cualquier LLM, presente especialmente en modo de pensamiento y en tareas factuales.
- Idiomas: no se declara una lista oficial de idiomas soportados, lo que dificulta garantizar calidad fuera del ingles.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no esta afiliado al editor del modelo base; conviene revisar LICENSE y NOTICE del repositorio.
- "LayerFit" es una marca registrada de NetProjects; el uso del nombre en derivados puede estar restringido aunque la licencia del modelo sea permisiva.
- No se dispone de informacion sobre la longitud de contexto real ni sobre el dataset de la adaptacion pi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
