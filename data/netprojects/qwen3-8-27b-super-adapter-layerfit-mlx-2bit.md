# netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit

## Resumen

Qwen3.8-27B super-adapter LayerFit MLX 2-bit es una cuantizacion de 2 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-super-adapter, publicada por netprojects (Paris Michalas). El modelo base es a su vez una fusion de tres adaptadores de agente de codigo (pi, Hermes y OpenCode) sobre Qwen3.8-27B, de modo que un unico modelo cubre varios arneses de agente. Esta build traslada ese modelo a Apple Silicon con un presupuesto de 9,1 GB en disco, pensado para Macs de 16 GB de memoria unificada.

La innovacion principal es LayerFit, una busqueda de precision mixta por capa que asigna mas bits a las partes del modelo que mas degradan a baja precision (bloques MLP, atencion, atencion lineal, embeddings y cabeza de salida) y menos a las que toleran mejor la cuantizacion. Segun el autor, con el mismo tamano que un 2 bits estandar, LayerFit sube la concordancia top-1 con el modelo bf16 del 68,1 % al 76,5 % y reduce la divergencia KL de 0,6794 a 0,3721.

El resultado es un modelo de 26.895.998.464 parametros (unos 26,9 mil millones), solo texto (se elimina la torre de vision para caber en 16 GB), con 262K tokens de contexto y sin cabeza MTP en esta build. La licencia es Apache-2.0 y los pesos se distribuyen en safetensors para la libreria mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag qwen3_5) con atencion lineal; cuantizacion mixta por capa LayerFit |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | 2 bits con receta mixta por capa (LayerFit); el autor publica tambien builds de 2,5, 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible (la model card no lista idiomas; el arnes de evaluacion incluye pasajes en ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 (etiqueta qwen3_5) que combina bloques de atencion estandar con bloques de atencion lineal, segun se deduce de la descripcion de la receta LayerFit, que menciona explicitamente "every layer's MLP, attention and linear-attention blocks". Sobre el modelo Qwen3.8-27B, harness-hub fusiono tres adaptadores orientados a agentes de codigo (pi, Hermes y OpenCode) para obtener un unico modelo que funciona con varios arneses de agente.

Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento de 2 bits con asignacion de bits por capa. El autor indica que la receta de bits es la que LayerFit encontro para la base Qwen3.8-27B y se revalido sobre este modelo; la receta exacta esta en el fichero `layerfit-recipe.json` del repositorio. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. Esta build elimina la torre de vision y la cabeza MTP (multi-token prediction), que segun el autor no aporta a 2 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de 262K tokens.
- Razonamiento con modo thinking (la model card reporta "Thinking 2/2: pass").
- Generacion de codigo y tareas de agente de codigo, gracias a la fusion de los adaptadores pi, Hermes y OpenCode.
- Tool calling y function calling (la model card reporta "Tool call and coding 2/3: pass").
- Aritmetica y razonamiento matematico basico (GSM8K-50: 43/50 con thinking desactivado).
- Capacidades multilingues: no disponibles de forma explicita; el arnes de evaluacion del autor incluye pasajes en varios idiomas.
- Solo texto: no procesa imagenes en esta build (torre de vision eliminada).
- Sin soporte de audio indicado.

## Casos de uso

- Asistente de codigo en local para Macs de 16 GB: el modelo cabe en 9,1 GB y se ejecuta con mlx-lm o LM Studio, lo que permite autocompletado, explicacion y refactorizacion de codigo sin enviar el codigo a la nube.
- Agente de terminal o IDE con tool calling: los adaptadores fusionados (pi, OpenCode) estan pensados para arneses de agente, de modo que el modelo puede invocar herramientas, leer ficheros y ejecutar pasos multi-etapa en un pipeline de desarrollo.
- Revision de pull requests y generacion de parches: con 262K de contexto puede ingerir varios ficheros y el diff completo en una sola pasada y proponer cambios coherentes.
- Prototipado de agentes en Apple Silicon: util para desarrolladores que quieren probar flujos de agente (ReAct, tool use) sin GPU dedicada, aprovechando la memoria unificada del Mac.
- Analisis de documentacion tecnica extensa: la ventana de 262K permite resumir o consultar manuales y especificaciones largas manteniendo el contexto.
- Tareas de razonamiento y matematicas en local con modo thinking: adecuado para experimentos academicos o demos donde no se puede usar un servicio en la nube por privacidad.
- Educacion y experimentacion con cuantizacion: el repositorio incluye la receta LayerFit, lo que permite estudiar el efecto de la precision mixta por capa en un modelo de ~27B.

## Benchmarks y rendimiento

| Prueba (segun el autor) | Resultado |
|---|---|
| GSM8K-50, thinking off | 43/50 |
| Tool call y coding | 2/3 (pass) |
| Thinking | 2/2 (pass) |
| Concordancia top-1 con bf16 (2 bits estandar) | 68,1 % |
| Concordancia top-1 con bf16 (LayerFit 2 bits) | 76,5 % |
| Divergencia KL con bf16 (2 bits estandar) | 0,6794 |
| Divergencia KL con bf16 (LayerFit 2 bits) | 0,3721 (45 % menor) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks estandar para esta build. El autor remite a la model card del modelo base para los resultados del publicador.

## Requisitos de hardware

- VRAM/memoria unificada: 9,1 GB de pesos; el autor recomienda que la descarga no supere en torno al 60 % de la memoria del equipo, por lo que esta build esta pensada para Macs de 16 GB.
- GPU: exclusivamente Apple Silicon (MLX). No es una build para CUDA ni para GPU dedicadas tipo A100, H100 o RTX 4090.
- Cabe en consumer: si, en Macs de 16 GB; el autor ofrece builds de 2,5 bits (11,5 GB) para 16 GB en modo stretch, 3 bits (13,1 GB) para 24 GB, 4 bits (16,5 GB) para 32 GB y 6/8 bits para 48 GB o mas.
- Despliegue: mlx-lm (comando `mlx_lm.generate`), mlx-vlm y LM Studio, segun la model card.
- Ajuste opcional: `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el limite de memoria de la GPU (se pierde al reiniciar).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B super-adapter LayerFit MLX 2-bit (esta build) | 26,9 mil M | 262K | 2 bits mixto, 9,1 GB | Apache-2.0 | MLX, solo Apple Silicon |
| Qwen3.8-27B super-adapter LayerFit MLX 4-bit | 26,9 mil M | 262K | 4 bits, 16,5 GB | Apache-2.0 | MLX, Macs de 32 GB |
| Qwen3.8-27B super-adapter MLX 6-bit / 8-bit | 26,9 mil M | 262K | 6/8 bits | Apache-2.0 | MLX, Macs de 48 GB o mas |
| harness-hub/Qwen3.8-27B-super-adapter (base) | 26,9 mil M | no disponible | bf16 (sin cuantizar) | Apache-2.0 | Pesos completos, requiere mas memoria |

No se dispone de datos para comparar con modelos de otros fabricantes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la calidad respecto al bf16: la concordancia top-1 con el modelo original es del 76,5 %, no del 100 %.
- Solo texto: la torre de vision se ha eliminado, por lo que no puede procesar imagenes.
- Sin cabeza MTP en esta build; el autor indica que a 2 bits no aporta.
- La evaluacion reportada es limitada (GSM8K-50 y pruebas de tool call y thinking); no hay benchmarks estandar publicados para esta build.
- Riesgo de alucinacion inherente a un modelo de ~27B cuantizado a 2 bits; conviene validar las salidas en produccion.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y del codigo no esta medido.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud, al equipo de Qwen ni a harness-hub; conviene revisar LICENSE y NOTICE del repositorio.
- Dependencia de Apple Silicon: no se puede ejecutar en CUDA ni en GPU dedicadas sin reconvertir los pesos.
- En Macs de 16 GB, los prompts largos pueden agotar la memoria; el autor recomienda limitar el prompt a unos miles de tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
