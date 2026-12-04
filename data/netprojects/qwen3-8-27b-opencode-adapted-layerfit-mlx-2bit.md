# netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit

## Resumen

Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit es una cuantizacion de 2 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-opencode-adapted, una adaptacion del Qwen3.8-27B de Alibaba orientada a tareas de agente y generacion de codigo en el entorno OpenCode. La publica netprojects (Paris Michalas), un tercero no afiliado a Alibaba Cloud ni al equipo Qwen, y su proposito es hacer viable un modelo de casi 27.000 millones de parametros en Macs de 16 GB de memoria unificada, un escenario en el que una cuantizacion uniforme a 2 bits degradaria severamente la calidad.

La innovacion central es LayerFit, una busqueda de precision mixta por capa: en lugar de asignar el mismo numero de bits a todas las capas, mide la sensibilidad de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) y reparte el presupuesto de bits donde mas reduce el error. Segun la model card, con el mismo tamano en disco la cuantizacion LayerFit alcanza un 76,7 % de acuerdo top-1 con el modelo en bf16 frente al 68,0 % de una cuantizacion estandar de 2 bits, y reduce la divergencia KL un 45 % (0,3722 frente a 0,6795).

El resultado ocupa 9,1 GB en disco, conserva una ventana de contexto de 262K tokens y se carga con mlx-lm, mlx-vlm y LM Studio sin modificaciones. Es una build exclusivamente de texto: la torre de vision se ha eliminado para ajustarse a los 16 GB y no incluye cabeza MTP, que a 2 bits no aporta ganancia segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal hibrida (familia qwen3_5), pesos en MLX |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 2 bits con precision mixta por capa (LayerFit); receta en `layerfit-recipe.json` |
| Idiomas soportados | no disponible (la evaluacion del autor incluye pasajes en ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 9,1 GB |
| Modelo base | harness-hub/Qwen3.8-27B-opencode-adapted (relacion: quantized) |
| Modalidad | solo texto (torre de vision eliminada) |
| Cabeza MTP | no incluida en esta build |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen3.8 (etiqueta `qwen3_5` en el repositorio) y emplea una arquitectura transformer con bloques de atencion lineal junto a atencion estandar, segun se deduce de la descripcion de LayerFit, que distingue explicitamente entre capas MLP, atencion y atencion lineal. La adaptacion "opencode-adapted" de harness-hub ajusta el modelo base para tareas de agente y codigo en el entorno OpenCode. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base ni en la adaptacion.

Esta build concreta no reentrena nada: es una cuantizacion post-entrenamiento. LayerFit realiza una busqueda por capa que mide la degradacion de cada bloque a baja precision y asigna el presupuesto de bits de forma no uniforme, con el objetivo de minimizar la divergencia respecto al merge en bf16 del modelo adaptado. La receta de bits se calculo originalmente sobre el Qwen3.8-27B base y se revalido sobre este modelo adaptado; los detalles exactos estan en el fichero `layerfit-recipe.json` del repositorio. La evaluacion del autor se hizo solo con pesos de modelo de lenguaje, comparando contra su propio merge en bf16 y usando pasajes en ingles, otros idiomas, codigo, tool calls y matematicas.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262K tokens.
- Generacion de codigo y tareas de agente de programacion, por la adaptacion a OpenCode del modelo base.
- Tool calling / function calling: la model card reporta que la prueba de tool call y codigo (2/3) pasa.
- Modo de razonamiento (thinking): la prueba de thinking (2/2) pasa; el modelo usa etiquetas think.
- Razonamiento matematico basico: 43/50 en GSM8K-50 con thinking desactivado.
- Capacidades multilingues: el modelo base las soporta, pero no hay listado oficial de idiomas en esta ficha.
- Sin vision: la torre visual se elimino en esta build.
- Sin decodificacion especulativa via cabeza MTP en esta build.

## Casos de uso

- Asistencia de programacion en local en un Mac de 16 GB: el modelo puede integrarse en editores o terminales como backend de autocompletado y generacion de parches, ya que ocupa 9,1 GB y deja margen para el sistema y prompts largos.
- Agente de codigo en OpenCode: la adaptacion especifica a OpenCode y el soporte de tool calling permiten encadenar lecturas de ficheros, ediciones y ejecucion de comandos en flujos multi-paso.
- Analisis de repositorios completos: con 262K tokens de contexto se pueden cargar varios ficheros o un modulo entero en una sola peticion para revision de codigo, deteccion de bugs o generacion de documentacion.
- Prototipado de agentes con razonamiento explicito: el modo thinking permite obtener trazas de razonamiento antes de la respuesta final, util para depurar pipelines de agentes.
- Automatizacion de tareas de refactorizacion: el modelo puede recibir un diff o un fragmento de codigo y devolver una version reescrita, aprovechando la ventana larga para mantener coherencia entre ficheros.
- Inferencia offline y privada en Apple Silicon: al ejecutarse con mlx-lm o LM Studio sobre memoria unificada, permite procesar codigo propietario sin enviar datos a servicios externos.
- Evaluacion y experimentacion con cuantizacion extrema: util para investigadores que quieran medir el impacto de 2 bits con precision mixta frente a cuantizaciones uniformes en el mismo presupuesto de memoria.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, medidos por el autor sobre esta build concreta:

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 43/50 |
| Tool call y coding | 2/3 (pass) |
| Thinking | 2/2 (pass) |
| Acuerdo top-1 con bf16 (LayerFit 2-bit) | 76,7 % |
| Acuerdo top-1 con bf16 (2-bit estandar) | 68,0 % |
| Divergencia KL (LayerFit 2-bit) | 0,3722 |
| Divergencia KL (2-bit estandar) | 0,6795 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completo) para esta build en la informacion disponible. El autor remite a la model card de harness-hub/Qwen3.8-27B-opencode-adapted para los resultados del modelo sin cuantizar.

## Requisitos de hardware

- Memoria: 9,1 GB en disco; pensado para Macs con 16 GB de memoria unificada, dejando margen para macOS y prompts largos (el autor recomienda que la descarga no supere el 60 % de la memoria).
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y posteriores) mediante MLX; no esta pensado para GPU NVIDIA ni AMD.
- Ajuste "stretch" para 16 GB: cerrar aplicaciones, limitar prompts a unos miles de tokens y ampliar el limite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (se restablece al reiniciar).
- Alternativas del mismo autor: 2,5 bits (11,5 GB) para 16 GB en modo stretch, 3 bits (13,1 GB) para 24 GB, 4 bits (16,5 GB) para 32 GB, y 6 y 8 bits para 48 GB o mas.
- Despliegue: mlx-lm (`mlx_lm.generate`), mlx-vlm y LM Studio; al ser formato MLX estandar, no requiere parches.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LayerFit MLX 2-bit) | ~26,9 mil millones | 262K | 2 bits precision mixta | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-opencode-adapted (bf16) | ~26,9 mil millones | 262K | sin cuantizar | Apache-2.0 | Hugging Face |
| Build MLX 4-bit del mismo modelo | ~26,9 mil millones | 262K | 4 bits | Apache-2.0 | Hugging Face, 16,5 GB |
| Build MLX 6-bit del mismo modelo | ~26,9 mil millones | 262K | 6 bits | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo publicadas por el autor.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la calidad de forma inevitable: incluso con LayerFit, el acuerdo top-1 con bf16 es del 76,7 %, lo que implica que aproximadamente una de cada cuatro predicciones difiere del modelo original.
- Es una build solo de texto: no procesa imagenes, aunque el modelo base pudiera tener capacidades multimodales.
- No incluye cabeza MTP, por lo que no se beneficia de decodificacion especulativa en esta configuracion.
- No hay listado oficial de idiomas soportados; el rendimiento fuera del ingles y del codigo no esta cuantificado.
- Riesgo de alucinacion y de errores en tool calls: los propios tests del autor muestran 2/3 en tool call y codigo, no un aprobado completo.
- En Macs de 16 GB el margen de memoria es ajustado; prompts muy largos o contextos cercanos a 262K pueden provocar presion de memoria y ralentizacion.
- El modelo es un derivado de terceros (netprojects) no afiliado a Alibaba Cloud ni al equipo Qwen; la licencia Apache-2.0 se hereda del modelo base, pero conviene revisar LICENSE y NOTICE del repositorio antes de uso comercial.
- LayerFit es una marca registrada de NetProjects; la receta de bits esta en `layerfit-recipe.json` y conviene verificarla si se va a reproducir.
- No hay datos publicados de latencia ni throughput, por lo que el rendimiento en produccion debe medirse en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Build 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Build 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
