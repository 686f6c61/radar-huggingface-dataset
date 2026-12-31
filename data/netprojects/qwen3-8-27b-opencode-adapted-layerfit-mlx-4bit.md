# netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit

## Resumen

Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-opencode-adapted, una adaptacion del Qwen3.8-27B orientada a tareas de agente y programacion con OpenCode. La publica netprojects (Paris Michalas) y emplea LayerFit, una tecnica de cuantizacion de precision mixta por capas que reparte el presupuesto de bits segun la sensibilidad medida de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida), en lugar de aplicar el mismo numero de bits a todas las capas.

El resultado ocupa 16,5 GB en disco y esta pensado para Macs con 32 GB de memoria unificada, manteniendo la torre de vision en bf16 y una ventana de contexto de 262K tokens. Incluye ademas la cabeza de prediccion multi-token (MTP) del modelo original en 8 bits, que permite decodificacion especulativa. Es relevante porque demuestra que una cuantizacion de 4 bits bien planificada puede acercarse al modelo en bf16 con el mismo presupuesto de memoria, y porque el ecosistema MLX permite ejecutar un modelo multimodal de 27B en hardware Apple Silicon de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, segun tag qwen3_5) con bloques de atencion y atencion lineal; torre de vision en bf16 |
| Parametros totales | 27B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 4 bits con precision mixta por capas (LayerFit); cabeza MTP en 8 bits; torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 16,5 GB en disco |

## Arquitectura y entrenamiento

El modelo base es harness-hub/Qwen3.8-27B-opencode-adapted, una adaptacion de Qwen3.8-27B para el flujo de trabajo de OpenCode (agente de programacion). La arquitectura combina bloques de atencion clasica con bloques de atencion lineal, lo que explica que LayerFit mida por separado la sensibilidad de cada tipo de bloque al cuantizar. La torre de vision se conserva en bf16 para no degradar la entrada de imagenes, y la cabeza de prediccion multi-token (MTP) se mantiene en 8 bits para habilitar decodificacion especulativa.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion destacable de esta publicacion es LayerFit: un busqueda por capas que mide la degradacion (KL) de cada bloque a baja precision y asigna mas bits donde mas ayuda. Segun la model card, frente a una cuantizacion estandar de 4 bits del mismo tamano, LayerFit alcanza un 94,0% de acuerdo top-1 con bf16 (frente a 92,5%) y reduce el error KL de 0,0357 a 0,0232 (un 35% menos). La receta exacta de bits esta en `layerfit-recipe.json`.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y en modo pensamiento (etiquetas think).
- Generacion de codigo y soporte de tool calling / function calling, orientado al flujo de OpenCode.
- Entrada de imagenes (pipeline image-text-to-text) con torre de vision en bf16.
- Razonamiento matematico (evaluado con GSM8K-50).
- Capacidades de agente y razonamiento multi-paso, con adaptador de harness incluido.
- Decodificacion especulativa mediante la cabeza MTP integrada en 8 bits.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local para Mac: el modelo puede integrarse en OpenCode o en un flujo similar para autocompletar, refactorizar y explicar codigo sin salir del equipo, aprovechando el soporte nativo de tool calling y la ventana de 262K tokens para incluir varios archivos en el contexto.
- Revision de codigo en pipelines de CI/CD: con tool calling puede consultar el repositorio, ejecutar comprobaciones y generar informes de cambios; su naturaleza local evita enviar codigo propietario a servicios externos.
- Agente de terminal con vision: al aceptar imagenes, puede analizar capturas de pantalla de errores, diagramas de arquitectura o interfaces para diagnosticar problemas y proponer parches.
- Atencion al cliente tecnica multi-turno: la ventana de 262K tokens permite mantener conversaciones largas con historial extenso y documentacion adjunta sin truncar el contexto.
- Analisis de documentacion tecnica con imagenes: extraccion de informacion de manuales, planos o graficos combinada con generacion de resumenes y respuestas en texto.
- Prototipado de agentes de investigacion: el modo pensamiento y la decodificacion especulativa permiten iterar rapidamente en tareas de razonamiento multi-paso sobre un Mac de 32 GB.
- Educacion y tutoria de matematicas: el rendimiento en GSM8K-50 (45/50 con pensamiento desactivado) lo hace util para resolver y explicar problemas paso a paso en local.

## Benchmarks y rendimiento

Resultados publicados en la model card de esta cuantizacion (evaluacion propia del autor de la cuantizacion, no del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50, pensamiento desactivado | 45/50 |
| Tool call y coding | 3/3 (pass) |
| Pensamiento (thinking) | 2/2 (pass) |
| Entrada de imagen | pass |

Comparativa de cuantizacion (mismo tamano, mismo test, pesos de lenguaje frente al merge bf16):

| Metodo | Acuerdo top-1 con bf16 | Error KL |
|---|---|---|
| 4 bits estandar | 92,5% | 0,0357 |
| LayerFit 4 bits | 94,0% | 0,0232 (35% menor) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base; la model card remite a la ficha de harness-hub/Qwen3.8-27B-opencode-adapted para los resultados del publicador.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,5 GB de pesos en disco; la model card recomienda un Mac de 32 GB para dejar margen a macOS y a prompts largos (la descarga es como maximo el 60% de la memoria).
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior; no esta pensado para GPUs NVIDIA (formato MLX).
- Cabe en GPU de consumo: si, en Macs de 32 GB; existen builds alternativos para 16 GB (2 bits, 9,1 GB, solo texto; 2,5 bits, 11,5 GB), 24 GB (3 bits, 13,1 GB) y 48 GB o mas (6 y 8 bits).
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (multimodal), LM Studio; comandos de ejemplo en la model card con `mlx_lm.generate` y `mlx_vlm.generate`.
- Latencia y throughput: no disponibles. La decodificacion especulativa con la cabeza MTP puede reducir la latencia en generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit (este) | 27B | 262K | MLX 4 bits, precision mixta | Apache-2.0 | Hugging Face, 76 descargas |
| Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit | 27B | 262K | MLX 3 bits, 13,1 GB | Apache-2.0 | Hugging Face (misma coleccion) |
| Qwen3.8-27B-opencode-adapted-MLX-6bit / 8bit | 27B | 262K | MLX 6/8 bits | Apache-2.0 | Hugging Face (misma coleccion) |
| harness-hub/Qwen3.8-27B-opencode-adapted (base) | 27B | no disponible | safetensors sin cuantizar | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de otros fabricantes de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo de lenguaje, puede generar contenido incorrecto; la cuantizacion a 4 bits introduce una degradacion adicional medible (94,0% de acuerdo top-1 con bf16, no 100%).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados; la evaluacion de LayerFit incluye pasajes en ingles, otros idiomas, codigo, tool calls y matematicas, pero sin detalle por idioma.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio; el modelo no esta afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub.
- Hardware: exclusivo de Apple Silicon (MLX); no es ejecutable en GPUs NVIDIA con las herramientas habituales (vLLM, TGI).
- Memoria: en Macs de 32 GB hay que vigilar el uso de memoria con prompts largos; la model card sugiere limitar prompts a unos miles de tokens o ajustar `iogpu.wired_limit_mb`.
- La receta de cuantizacion LayerFit se reutiliza del modelo Qwen3.8-27B base y se revalido en esta adaptacion; cambios en el modelo base podrian requerir recalibrar.
- Recuento de parametros sin verificar: el tamano de 27B procede de la denominacion, no de un recuento confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Build 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit
- Build 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
