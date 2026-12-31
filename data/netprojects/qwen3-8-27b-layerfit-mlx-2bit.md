# netprojects/Qwen3.8-27B-LayerFit-MLX-2bit

## Resumen

Qwen3.8-27B-LayerFit-MLX-2bit es una cuantización de precisión mixta a 2 bits del modelo Qwen/Qwen3.8-27B, publicada por netprojects para su ejecución en Apple Silicon mediante MLX. La cuantización emplea LayerFit, una técnica propia del autor que mide la sensibilidad de cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) a la baja precisión y reparte un presupuesto fijo de bits donde más contribuye, en lugar de aplicar un número uniforme de bits a todas las capas.

El resultado ocupa 9,1 GB en disco y está pensado para Macs de 16 GB de memoria unificada, con una ventana de contexto de 262K tokens. Es una build solo de texto: se elimina la torre de visión para reducir el consumo de memoria, y no incluye la cabeza MTP porque a 2 bits ralentizaba la decodificación. Los pesos están en formato MLX y son compatibles con mlx-lm, mlx-vlm y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags del repositorio) |
| Parametros totales | 27B en el modelo base; no disponible el recuento exacto tras cuantizar |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 2 bits con precision mixta por capa (LayerFit); existen builds hermanas de 2.5, 3 y 4 bits |
| Idiomas soportados | no disponible (la model card no detalla la lista; las pruebas del autor cubren ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repositorio de 9,1 GB) |

## Arquitectura y entrenamiento

La ficha describe una cuantizacion del modelo base Qwen3.8-27B, no un entrenamiento nuevo. El modelo base pertenece a la familia Qwen3.5 y combina bloques de atencion estandar con bloques de atencion lineal, segun la propia descripcion del proceso de LayerFit, que mide por separado el MLP, la atencion y los bloques de atencion lineal de cada capa. La model card no proporciona datos sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica de esta build es LayerFit: un buscador por capa que asigna bits de forma no uniforme dentro de un presupuesto de tamano fijo. El autor reporta que, frente a una cuantizacion uniforme de 2 bits del mismo tamano, LayerFit alcanza un 76,7 % de acuerdo Top-1 con bf16 frente a un 68,2 %, reduce la divergencia KL un 46 % y mejora GSM8K-50 de 30/50 a 46/50. La receta exacta de asignacion de bits se publica en el archivo `layerfit-recipe.json` del repositorio. Se elimina la cabeza MTP (multi-token prediction) porque a 2 bits empeoraba la velocidad de decodificacion, y se retira la torre de vision para encajar en 16 GB.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas, con ventana de 262K tokens.
- Razonamiento y matematicas: el autor reporta 42/50 en GSM8K-50 con el modo de pensamiento desactivado; la model card menciona etiquetas think para el modo de razonamiento del modelo base.
- Generacion de codigo: la build pasa las pruebas de codigo del autor (3/3) en tool calls.
- Soporte de tool calling y function calling: supera las pruebas de tool calls del autor (3/3 en codigo, 2/2 con razonamiento).
- Capacidades de agente y razonamiento multi-paso: no se detallan explicitamente, pero el soporte de tool calls y el contexto largo lo permiten.
- Solo texto: no incluye vision, audio ni otras modalidades (la torre de vision fue eliminada en esta build).
- Compatible con mlx-lm, mlx-vlm y LM Studio.

## Casos de uso

- Asistente local en un Mac de 16 GB: el modelo cabe en memoria unificada con margen para macOS y prompts largos (pico de 11,7 GB con un prompt de 8K tokens), lo que permite ejecutar un modelo de 27B en portatiles Apple sin conexion a la nube.
- Agente de codigo con tool calling: las pruebas del autor confirman que emite llamadas a funciones correctas en tareas de programacion, por lo que puede integrarse en flujos de edicion de codigo o automatizacion local con herramientas.
- Analisis de documentos largos: la ventana de 262K tokens permite procesar contratos, informes o repositorios completos en una sola pasada, siempre que el prompt se mantenga dentro del presupuesto de memoria del equipo.
- Razonamiento matematico asistido: con el modo de pensamiento activado (etiquetas think) y 42/50 en GSM8K-50 sin pensamiento, es util para resolver problemas paso a paso en entornos sin GPU dedicada.
- Prototipado de chatbots multilingues: el autor valida la cuantizacion con pasajes en varios idiomas, codigo y matematicas, lo que lo hace adecuado para demos y pruebas de concepto de conversacion.
- Inferencia privada en local: al ejecutarse con mlx-lm o LM Studio en el propio equipo, los datos no salen del dispositivo, lo que encaja en escenarios con requisitos de privacidad o cumplimiento.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica la receta LayerFit y las metricas frente a 2 bits uniforme, por lo que sirve como referencia reproducible para investigar precision mixta en Apple Silicon.

## Benchmarks y rendimiento

Datos publicados por el autor de la build (arnes propio: pesos de lenguaje, 32 pasajes x 512 tokens en ingles, otros idiomas, codigo, tool calls y matematicas, frente a su conversion MLX bf16; GSM8K-50 con pensamiento desactivado):

| Prueba | 2 bits uniforme | LayerFit 2 bits |
|---|---|---|
| Acuerdo Top-1 con bf16 | 68,2 % | 76,7 % |
| Error KL | linea base | 46 % menor |
| GSM8K-50 | 30/50 | 46/50 |

Metricas adicionales de esta build concreta:

| Metrica | Valor |
|---|---|
| Acuerdo Top-1 con bf16 (12 prompts) | 84,8 % (KL 0,297) |
| GSM8K-50, pensamiento desactivado | 42/50 |
| Tool calls, codigo | 3/3 |
| Tool calls, pensamiento | 2/2 |
| Memoria pico con prompt de 8K tokens | 11,7 GB |
| Decodificacion en M5 Max (equipo no silencioso, indicativo) | 46 tok/s |

No se han publicado en la informacion disponible resultados de benchmarks del modelo base Qwen3.8-27B; el autor remite a la model card de Qwen.

## Requisitos de hardware

- VRAM/memoria unificada: 9,1 GB en disco; pico de 11,7 GB con un prompt de 8K tokens. Pensado para Macs de 16 GB.
- GPUs recomendadas: Apple Silicon (M-series). El rendimiento de decodificacion reportado es de 46 tok/s en un M5 Max, con la advertencia de que el equipo no estaba silencioso y la cifra es indicativa.
- Cabe en GPU de consumo: si, en Macs de 16 GB o superiores; no aplica a GPU NVIDIA/AMD porque el formato MLX es exclusivo de Apple Silicon.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), mlx-vlm y LM Studio.
- Ajuste de memoria: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para builds "stretch" de 16 GB, con la advertencia de que dura hasta reiniciar.
- Latencia y throughput: 46 tok/s de decodificacion en M5 Max (indicativo); no se publican datos de prefill ni de latencia.

## Comparativa con modelos similares

| Build | Tamano en disco | Bits | Contexto | GSM8K-50 | Mac objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-LayerFit-MLX-2bit (esta build) | 9,1 GB | 2 (mixta) | 262K | 42/50 (pensamiento off) | 16 GB |
| Qwen3.8-27B-LayerFit-MLX-2.5bit | 11,5 GB | 2,5 (mixta) | no disponible | no disponible | 16 GB (stretch) |
| Qwen3.8-27B-LayerFit-MLX-3bit | 13,1 GB | 3 (mixta) | no disponible | no disponible | 24 GB |
| Qwen3.8-27B-LayerFit-MLX-4bit | 16,5 GB | 4 (mixta) | no disponible | no disponible | 32 GB |
| Builds uniformes de 6/8 bits (lmstudio-community, mlx-community) | no disponible | 6 u 8 | no disponible | no disponible | 48 GB o mas |

Todas las builds comparten licencia Apache-2.0 y modelo base Qwen3.8-27B. El autor indica que, a partir de 48 GB, las builds uniformes de 6 u 8 bits son una buena opcion y LayerFit no aporta ventaja. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 2 bits: el acuerdo Top-1 con bf16 es del 84,8 % en la comprobacion de 12 prompts del autor; se espera degradacion en tareas sensibles a la precision numerica, aunque no se cuantifica por tarea.
- Solo texto: la torre de vision se elimino en esta build; no admite imagenes ni otras modalidades.
- Sin cabeza MTP: el modelo no puede usar decodificacion especulativa multi-token en esta build.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni tasas de alucinacion; el riesgo es el habitual en modelos cuantizados a baja precision.
- Idiomas: la model card no lista los idiomas soportados; el arnes del autor cubre ingles, otros idiomas, codigo y matematicas, pero sin detalle por idioma.
- Memoria: con prompts muy largos (cerca de la ventana de 262K) el pico de memoria supera los 11,7 GB medidos con 8K tokens, por lo que en Macs de 16 GB la ventana completa no es practicable.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio.
- Marcas y afiliacion: LayerFit es marca registrada de NetProjects; la build no esta afiliada a Alibaba Cloud ni al equipo de Qwen.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
