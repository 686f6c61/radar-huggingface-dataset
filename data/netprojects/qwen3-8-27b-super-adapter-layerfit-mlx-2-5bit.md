# netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-super-adapter LayerFit MLX 2.5-bit es una cuantizacion de precision mixta publicada por NetProjects (Paris Michalas) sobre el modelo harness-hub/Qwen3.8-27B-super-adapter, que a su vez es la fusion de varios adaptadores de agentes de codigo (pi, Hermes y OpenCode) sobre la base Qwen3.8-27B. El resultado es un unico modelo capaz de responder a varios arneses de agente, empaquetado en formato MLX para Apple Silicon con un presupuesto de 2,5 bits por peso y un total de 11,5 GB en disco.

La innovacion principal es LayerFit, un procedimiento de busqueda por capa que mide la degradacion de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a baja precision y distribuye el presupuesto de bits donde mas ayuda, en lugar de aplicar la misma cuantizacion a todas las capas. Segun la model card, con el mismo tamano que una cuantizacion estandar de 2,5 bits, LayerFit eleva la coincidencia top-1 con bf16 del 76,0% al 83,2% y reduce la divergencia KL de 0,3839 a 0,1847 (un 52% menos).

El modelo conserva la torre de vision en bf16, mantiene el contexto de 262K tokens, incluye la cabeza de prediccion multi-token (MTP) en 4 bits y esta pensado para Macs de 16 GB, aunque en modo "stretch". Es relevante para desarrolladores que quieren ejecutar un modelo de 27.781 millones de parametros con capacidades de agente, codigo y vision en hardware de consumo Apple sin renunciar al contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atencion lineal (tag qwen3_5), torre de vision y cabeza MTP |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 2,5 bits con receta LayerFit de precision mixta; torre de vision en bf16; cabeza MTP en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors); compatible con mlx-lm, mlx-vlm y LM Studio |

## Arquitectura y entrenamiento

La base es Qwen3.8-27B, un transformer de la familia Qwen3.5 que combina bloques de atencion estandar con bloques de atencion lineal, segun los tags del repositorio. Sobre esa base, harness-hub fusiono los adaptadores de tres arneses de agente distintos (pi, Hermes y OpenCode) para producir un unico modelo que responde a varios formatos de agente. El resultado se cuantiza aqui con LayerFit: una busqueda por capa que asigna mas bits a las partes mas sensibles y menos a las mas robustas, dentro del mismo presupuesto de almacenamiento.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la base. La model card si menciona que se conserva la cabeza de prediccion multi-token (MTP) en 4 bits, lo que permite decodificacion especulativa usando el propio modelo como draft model. La receta exacta de bits esta en el fichero `layerfit-recipe.json` del repositorio, y el harness de evaluacion de LayerFit cubre pesos del modelo de lenguaje (no la torre de vision) frente a la fusion en bf16, con pasajes en ingles, otros idiomas, codigo, llamadas a herramientas y matematicas.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion y edicion de codigo, con soporte para flujos de agente de codigo (pi, Hermes, OpenCode).
- Entrada de imagen junto a texto (pipeline image-text-to-text) gracias a la torre de vision conservada en bf16.
- Llamadas a herramientas y function calling, verificado en la propia model card (3/3 en tool call y coding).
- Modo de razonamiento explicito (thinking), verificado 2/2 en las pruebas del autor.
- Prediccion multi-token (MTP) para decodificacion especulativa con el mismo modelo como draft.
- Contexto largo de hasta 262K tokens.
- Capacidades multilingues: no disponibles en detalle, aunque el harness de evaluacion incluye pasajes en otros idiomas ademas del ingles.

## Casos de uso

- Agente de codigo en local sobre Mac: el modelo esta entrenado para varios arneses (pi, Hermes, OpenCode) y soporta tool calling, por lo que puede integrarse en un bucle de agente que lee ficheros, ejecuta comandos y aplica parches en un portatil Apple Silicon de 16 GB en modo stretch.
- Asistente de programacion con contexto de repositorio: los 262K tokens de contexto permiten cargar varios ficheros y el historial de una sesion larga sin truncar, util para revisiones de codigo o refactorizaciones guiadas.
- Analisis de capturas y diagramas: al conservar la torre de vision, puede describir imagenes, extraer texto de capturas o interpretar diagramas de arquitectura junto a una pregunta en texto.
- Automatizacion de tareas con function calling: su verificacion 3/3 en tool call lo hace apto para pipelines que encadenan llamadas a APIs externas, consultas a bases de datos o ejecucion de scripts.
- Razonamiento matematico asistido: la model card reporta 45/50 en GSM8K-50 con thinking desactivado, suficiente para tutoria o comprobacion de calculos en flujos internos, no para produccion de alta exigencia.
- Prototipado offline y privado: al ejecutarse en local con mlx-lm o LM Studio, permite procesar codigo o documentos sensibles sin enviar datos a la nube, con licencia Apache-2.0 que facilita el uso comercial.
- Decodificacion acelerada con MTP: usar la cabeza multi-token como draft model en mlx-vlm para reducir la latencia en generaciones largas manteniendo la calidad del modelo principal.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| GSM8K-50 (thinking off) | 45/50 | Build 2.5-bit LayerFit |
| Tool call y coding | 3/3 | Pass |
| Thinking | 2/2 | Pass |
| Coincidencia top-1 con bf16 | 83,2% | LayerFit 2.5-bit vs 76,0% estandar |
| Divergencia KL vs bf16 | 0,1847 | LayerFit 2.5-bit vs 0,3839 estandar (52% menos) |
| Entrada de imagen | Verificada en build 4-bit | Misma torre de vision |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks estandar para este build; el autor remite a la model card del modelo base para sus resultados propios.

## Requisitos de hardware

- VRAM/unified memory estimada: 11,5 GB de pesos; en Mac de 16 GB requiere modo stretch (cerrar aplicaciones, prompts de pocos miles de tokens y `sudo sysctl iogpu.wired_limit_mb=12800`).
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB (stretch) o 24 GB y superiores con holgura. No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en Macs de 16 GB en modo stretch; para uso comodo se recomienda 24 GB o mas (existe build de 3 bits de 13,1 GB para 24 GB y de 4 bits de 16,5 GB para 32 GB).
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (texto e imagen), LM Studio; tambien compatible con decodificacion especulativa MTP via mlx-vlm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 2.5-bit) | ~27,8B | 262K | 2,5 bits mixta, 11,5 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-super-adapter (base, bf16) | ~27,8B | 262K | bf16 | Apache-2.0 | Hugging Face |
| Build LayerFit MLX 4-bit (mismo autor) | ~27,8B | 262K | 4 bits, 16,5 GB | Apache-2.0 | Hugging Face, MLX |
| Build LayerFit MLX 2-bit (mismo autor) | ~27,8B | 262K | 2 bits, 9,1 GB, solo texto | Apache-2.0 | Hugging Face, MLX |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits degrada la fidelidad respecto a bf16: la coincidencia top-1 con el original es del 83,2%, por lo que hay un 16,8% de casos en los que la prediccion difiere.
- En Mac de 16 GB el uso es "stretch": requiere cerrar aplicaciones, limitar la longitud del prompt y ajustar el limite de memoria del GPU; no es un escenario de produccion estable.
- La evaluacion de LayerFit se realizo solo sobre pesos del modelo de lenguaje; la torre de vision se verifico en el build de 4 bits, no en este.
- Los benchmarks reportados (GSM8K-50, tool call 3/3, thinking 2/2) son pruebas internas del autor con muestras pequenas, no evaluaciones estandarizadas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la baja precision; conviene validar salidas en tareas criticas.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; LayerFit es marca registrada de NetProjects.
- El modelo esta atado al ecosistema MLX/Apple Silicon; no hay pesos GGUF ni soporte CUDA indicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Build LayerFit 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
