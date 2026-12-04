# netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit

## Resumen

Qwen3.8-27B-hermes-adapted LayerFit MLX 2-bit es una cuantizacion de 2 bits del modelo harness-hub/Qwen3.8-27B-hermes-adapted, una adaptacion del Qwen3.8-27B de Alibaba para el agente Hermes. La publica netprojects (Paris Michalas), un tercero no afiliado a Alibaba Cloud ni al equipo Qwen, y su objetivo es hacer viable un modelo de unos 27.000 millones de parametros en Macs de 16 GB de memoria unificada. El resultado ocupa 9,1 GB en disco y se carga con mlx-lm estandar.

La innovacion central es LayerFit, una busqueda de precision mixta por capa: en lugar de asignar el mismo numero de bits a todas las capas, mide cuanto degrada cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) al bajar a 2 bits y reparte el presupuesto de tamano donde mas ayuda. Segun la model card, esto eleva la concordancia top-1 con el modelo bf16 del 68,3 % al 76,4 % y reduce la divergencia KL un 46 % respecto a una cuantizacion 2-bit estandar del mismo tamano.

Esta build es solo texto (se elimina la torre de vision para caber en 16 GB), conserva una ventana de contexto de 262K tokens y no incluye cabeza MTP porque a 2 bits no aporta. Es relevante para desarrolladores que quieran ejecutar localmente en Apple Silicon un modelo orientado a agentes y codigo con contexto largo, a costa de una perdida de calidad notable frente al original en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (qwen3_5) con bloques de atencion lineal, cuantizado en MLX con precision mixta por capa (LayerFit) |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 2 bits con receta LayerFit por capa (existen builds 2.5, 3, 4, 6 y 8 bits del mismo modelo) |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 (tag qwen3_5) con bloques de atencion lineal ademas de atencion estandar, adaptado por harness-hub para el agente Hermes. Sobre ese base, netprojects aplica una cuantizacion post-entrenamiento de 2 bits en formato MLX. La receta LayerFit se obtuvo midiendo la sensibilidad de cada capa (MLP, atencion, atencion lineal, embeddings y cabeza de salida) y asignando mas bits a las mas fragiles dentro de un presupuesto de tamano fijo; la receta concreta se publica en `layerfit-recipe.json`. La receta se calculo originalmente para el Qwen3.8-27B base y se revalido sobre esta adaptacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card solo cubre el proceso de cuantizacion. En esta build se elimino la torre de vision y la cabeza MTP (multi-token prediction); el autor indica que a 2 bits la MTP no aporta beneficios. El harness de evaluacion de LayerFit cubre pesos de lenguaje unicamente, con pasajes en ingles, otros idiomas, codigo, llamadas a herramientas y matematicas, comparados contra una fusion bf16 del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262K tokens.
- Razonamiento con modo thinking (la model card reporta 2/2 en su prueba de thinking).
- Generacion de codigo y tareas de programacion (prueba de codigo y tool call 2/3).
- Llamadas a herramientas (tool calling / function calling), heredadas de la adaptacion Hermes para agentes.
- Aritmetica basica y problemas de matematicas de nivel escolar (GSM8K-50 con thinking desactivado: 43/50).
- Uso como agente con razonamiento multi-paso, segun el enfoque del modelo base Hermes.
- Capacidades multilingues: no disponibles de forma explicita en la model card.
- Vision: no soportada en esta build (torre de vision eliminada).
- Audio: no soportado.

## Casos de uso

- Asistente de codigo local en un Mac de 16 GB: cargado con mlx-lm o LM Studio, sirve para autocompletar, explicar y refactorizar codigo sin conexion, aprovechando el soporte de tool calling para integrarse con editores.
- Agente de terminal o de escritorio: el modelo puede encadenar pasos y emitir llamadas a herramientas, adecuado para automatizar tareas de shell, gestion de ficheros o consultas a APIs en un entorno local.
- Analisis de documentos largos: con 262K tokens de contexto puede resumir o extraer informacion de repositorios completos, expedientes o transcripciones extensas en una sola pasada.
- Prototipado de pipelines de agentes: util para desarrolladores que quieran validar flujos multi-paso y de tool calling en local antes de desplegar en infraestructura mayor.
- Chat de soporte tecnico offline: permite mantener conversaciones multi-turno con contexto largo en portatiles sin GPU dedicada, para demos o entornos con requisitos de privacidad.
- Educacion y experimentacion: sirve para estudiar tecnicas de cuantizacion extrema (2 bits) y precision mixta por capa comparando esta build con las de 4, 6 y 8 bits del mismo autor.
- Generacion de tests y documentacion: puede producir casos de prueba o docstrings a partir de fragmentos de codigo, aunque con menor fiabilidad que el modelo en bf16.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Concordancia top-1 con bf16 (LayerFit 2-bit) | 76,4 % |
| Concordancia top-1 con bf16 (2-bit estandar) | 68,3 % |
| Divergencia KL (LayerFit 2-bit) | 0,3717 |
| Divergencia KL (2-bit estandar) | 0,6856 |
| GSM8K-50, thinking off | 43/50 |
| Tool call y coding (2/3) | pasa |
| Thinking (2/2) | pasa |

Los datos de concordancia y KL provienen del harness propio del autor contra su fusion bf16 del modelo base, no de benchmarks publicos estandarizados. Para resultados del modelo sin cuantizar, la model card remite a la ficha de harness-hub/Qwen3.8-27B-hermes-adapted. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,1 GB de pesos; el autor recomienda dejar margen para macOS y prompts largos (la descarga es como maximo el 60 % de la memoria).
- Equipo objetivo: Mac con 16 GB de memoria unificada (Apple Silicon).
- Para prompts muy largos en 16 GB, el autor sugiere el ajuste `sudo sysctl iogpu.wired_limit_mb=12800` (se pierde al reiniciar) y cerrar otras aplicaciones.
- Alternativas del mismo modelo segun memoria: 2.5 bits (11,5 GB, 16 GB al limite), 3 bits (13,1 GB, 24 GB), 4 bits (16,5 GB, 32 GB), 6 y 8 bits (48 GB o mas).
- GPU NVIDIA: no aplica, es un formato MLX exclusivo de Apple Silicon; no se puede cargar en vLLM, TGI ni llama.cpp.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), mlx-vlm (aunque esta build es solo texto) y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Esta build (LayerFit MLX 2-bit) | 26,9 B | 262K | 2 bits mixta | Apache-2.0 | Apple Silicon (MLX) |
| netprojects LayerFit MLX 4-bit | 26,9 B | 262K | 4 bits mixta | Apache-2.0 | Apple Silicon (MLX), 32 GB |
| harness-hub/Qwen3.8-27B-hermes-adapted (bf16) | ~27 B | no disponible | sin cuantizar | Apache-2.0 | GPU / servidor |
| Qwen3.8-27B (base de Alibaba) | ~27 B | no disponible | multiples | Apache-2.0 | multiple |

La comparacion relevante es interna a la familia LayerFit: a igual modelo, cada escalon de bits gana calidad a cambio de memoria. Frente al modelo sin cuantizar, esta build pierde aproximadamente un 24 % de concordancia top-1 en el harness del autor, por lo que el bf16 sigue siendo preferible cuando hay hardware suficiente. No se dispone de datos de benchmarks comparables con otros modelos de ~27 B en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad significativa: solo el 76,4 % de concordancia top-1 con el modelo en bf16 en el harness del autor; no es equivalente al original para tareas de alta precision.
- Cuantizacion a 2 bits: esperable mayor tasa de alucinacion y errores en matematicas, codigo y llamadas a herramientas complejas que con 4 u 8 bits.
- Solo texto: la torre de vision se elimino; no procesa imagenes.
- Sin cabeza MTP: no se beneficia de decodificacion multi-token especulativa en esta build.
- Exclusivo de Apple Silicon: el formato MLX no es portable a CUDA, ROCm ni CPU x86; no se puede usar con vLLM, TGI o llama.cpp.
- Memoria ajustada: en un Mac de 16 GB los prompts largos pueden provocar presion de memoria; el contexto de 262K es teorico y no practico en ese hardware.
- Idiomas: la model card no declara cobertura linguistica; el rendimiento fuera del ingles no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no esta afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; conviene revisar LICENSE y NOTICE del repositorio.
- Modelo de terceros: la adaptacion Hermes y la cuantizacion son obra de la comunidad, no de los desarrolladores originales del modelo base.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Build 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit
- Build 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
