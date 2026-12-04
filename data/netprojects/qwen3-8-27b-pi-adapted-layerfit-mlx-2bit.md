# netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit

## Resumen

Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit es una cuantizacion de 2 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-pi-adapted, una adaptacion del Qwen3.8-27B de Alibaba orientada al agente de programacion pi. La publica netprojects (Paris Michalas) bajo licencia Apache-2.0, con un peso en disco de 9,1 GB y 26.895.998.464 parametros reales segun los safetensors del repositorio.

El valor diferencial no esta en el modelo base sino en el metodo de cuantizacion: LayerFit, una busqueda por capa que asigna mas bits a los bloques que mas degradan la calidad a baja precision (MLP, atencion, atencion lineal, embeddings y cabeza de salida de cada capa) manteniendo el mismo presupuesto de tamano. Segun la model card, frente a una cuantizacion estandar de 2 bits con los mismos bits en todas las capas, LayerFit eleva la coincidencia top-1 con bf16 del 67,9 % al 76,7 % y reduce el error KL de 0,6712 a 0,3673 (un 45 % menos).

El objetivo es claro: ejecutar un modelo de ~27.000 millones de parametros con 262K de contexto en Macs de 16 GB de memoria unificada, usando mlx-lm, mlx-vlm o LM Studio sin modificaciones. Esta build es solo texto (se elimino la torre de vision para encajar en 16 GB) y prescinde de la cabeza MTP, que a 2 bits no aporta beneficio segun el autor. Es relevante para desarrolladores que quieren un modelo de agente y codigo de gran contexto en hardware Apple Silicon de gama de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atencion lineal (tag `qwen3_5`; detalles completos no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 2 bits con receta LayerFit por capa (mixed-precision); existen builds 2.5, 3, 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible (la model card no enumera idiomas; el harness de evaluacion incluye ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repo | 9,1 GB |
| Modelo base | harness-hub/Qwen3.8-27B-pi-adapted (relacion: quantized) |
| Modalidad | solo texto (torre de vision eliminada) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, de la familia Qwen3.5, con atencion lineal entre sus bloques (el autor etiqueta el repositorio con `qwen3_5`). Sobre esa base, harness-hub publica una adaptacion para el agente de programacion pi que netprojects cuantiza. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta build es LayerFit: en lugar de aplicar el mismo numero de bits a todas las capas, el metodo mide la degradacion de cada componente (MLP, atencion, bloques de atencion lineal, embeddings y cabeza de salida) a baja precision y distribuye el presupuesto de bits donde mas mejora la fidelidad respecto a bf16. La receta concreta esta en el archivo `layerfit-recipe.json` del repositorio, generada para la base Qwen3.8-27B y revalidada sobre esta adaptacion. El harness de evaluacion usa solo pesos de lenguaje y compara contra una fusion bf16 del modelo base, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas. Esta build elimina la cabeza MTP (multi-token prediction) porque a 2 bits no aporta mejora segun el autor, y elimina la torre de vision para ajustarse a 16 GB.

## Capacidades

- Generacion de texto conversacional y de codigo, con enfasis en tareas de agente de programacion (el modelo base esta adaptado al agente pi).
- Razonamiento con modo thinking: la model card reporta "Thinking 2/2: pass" en su harness.
- Tool calling y function calling: "Tool call and coding 2/3: pass" en el harness del autor.
- Razonamiento matematico basico: GSM8K-50 con thinking desactivado da 43/50.
- Contexto largo de 262K tokens, adecuado para repositorios completos o conversaciones multi-turno extensas.
- Capacidades multilingues: no disponibles de forma explicita; el harness incluye pasajes en varios idiomas pero no se detalla cobertura.
- Sin vision: esta build es solo texto.
- Sin cabeza MTP en esta build.

## Casos de uso

- Agente de programacion en local: el modelo esta adaptado al agente pi y soporta tool calling, por lo que puede leer archivos, ejecutar comandos y editar codigo en un flujo multi-paso directamente en un Mac de 16 GB.
- Asistente de codigo en IDE: con 262K de contexto puede recibir varios archivos o un modulo completo y responder sobre ellos sin truncar, integrado via mlx-lm o LM Studio.
- Revision de pull requests: dado su contexto largo, puede analizar un diff extenso junto con el codigo circundante y senalar problemas de estilo, logica o seguridad.
- Automatizacion de tareas de refactorizacion: combinado con tool calling, puede encadenar lecturas y escrituras de archivos para renombrar APIs, migrar patrones o actualizar dependencias en un repositorio.
- Prototipado y experimentacion en Apple Silicon: al caber en 16 GB y cargarse con mlx-lm estandar, sirve para probar pipelines de agentes sin GPU dedicada ni servicios en la nube.
- Generacion de tests y documentacion: puede redactar tests unitarios o docstrings a partir del codigo fuente en contexto, con salida en formato estructurado mediante function calling.
- Chat tecnico con contexto largo: conversaciones multi-turno sobre documentacion o especificaciones extensas gracias a la ventana de 262K tokens.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (harness propio, no benchmarks oficiales del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 43/50 |
| Tool call y coding | 2/3 (pass) |
| Thinking | 2/2 (pass) |
| Coincidencia top-1 con bf16 (2-bit estandar) | 67,9 % |
| Coincidencia top-1 con bf16 (LayerFit 2-bit) | 76,7 % |
| Error KL (2-bit estandar) | 0,6712 |
| Error KL (LayerFit 2-bit) | 0,3673 (45 % menor) |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible. Para los resultados del publicador del modelo base, la model card remite a la ficha de harness-hub/Qwen3.8-27B-pi-adapted.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,1 GB de pesos; el autor indica que la descarga debe ocupar como maximo ~60 % de la memoria del sistema, por lo que apunta a Macs de 16 GB dejando espacio para macOS y prompts largos.
- GPU recomendadas: Apple Silicon con 16 GB o mas de memoria unificada. En el ecosistema MLX no aplican A100/H100/RTX de forma nativa; el formato es especifico de Apple Silicon.
- Cabe en GPU de consumo: si, en Macs de 16 GB (build objetivo). Para 16 GB en modo "stretch" el autor sugiere cerrar aplicaciones, limitar prompts a unos miles de tokens y ampliar el limite de memoria de GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (persiste hasta reiniciar).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), mlx-vlm y LM Studio, todos con el formato MLX estandar. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LayerFit MLX 2-bit) | ~26,9 B | 262K | 2 bits mixed-precision | Apache-2.0 | MLX, 9,1 GB |
| netprojects LayerFit MLX 3-bit (mismo base) | ~26,9 B | 262K | 3 bits | Apache-2.0 | MLX, 13,1 GB, para 24 GB |
| netprojects LayerFit MLX 4-bit (mismo base) | ~26,9 B | 262K | 4 bits | Apache-2.0 | MLX, 16,5 GB, para 32 GB |
| netprojects MLX 6-bit / 8-bit (mismo base) | ~26,9 B | 262K | 6 / 8 bits | Apache-2.0 | MLX, para 48 GB o mas |
| harness-hub/Qwen3.8-27B-pi-adapted (bf16) | ~26,9 B | 262K | bf16 | Apache-2.0 | Referencia de calidad |

Las alternativas mas directas son las otras builds del mismo autor, que permiten escalar en calidad segun la memoria disponible. No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva de 2 bits: aunque LayerFit reduce la perdida, la coincidencia top-1 con bf16 es del 76,7 %, lo que implica divergencias notables respecto al modelo original en generacion libre.
- Solo texto: la torre de vision fue eliminada, por lo que no admite entradas de imagen.
- Sin cabeza MTP: no se puede usar decodificacion multi-token especulativa en esta build.
- Idiomas no documentados: la model card no enumera los idiomas soportados; el rendimiento fuera del ingles no esta cuantificado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y potencialmente amplificado por la baja precision; conviene validar salidas en produccion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Compatibilidad limitada: el formato MLX solo funciona en Apple Silicon con mlx-lm, mlx-vlm o LM Studio; no es portable a CUDA sin conversion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; LayerFit es una marca registrada de NetProjects.
- En Macs de 16 GB el margen es ajustado: prompts largos o el modo stretch pueden provocar presion de memoria y swap.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Build 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Build 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
