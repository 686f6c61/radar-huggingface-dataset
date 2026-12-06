# netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-opencode-adapted, una adaptacion del Qwen3.8-27B de Alibaba orientada a tareas de agente y generacion de codigo (OpenCode). La publica netprojects (Paris Michalas), un tercero no afiliado ni a Alibaba Cloud ni al equipo Qwen ni a harness-hub, bajo licencia Apache-2.0.

El modelo resuelve un problema muy concreto: ejecutar un modelo de aproximadamente 27.800 millones de parametros en Macs con 16 GB de memoria unificada. Para ello aplica LayerFit, una tecnica de cuantizacion de precision mixta por capa que asigna mas bits a las capas que mas sufren a baja precision y menos a las que la toleran, manteniendo el mismo presupuesto de tamano que una cuantizacion uniforme de 2,5 bits. El resultado ocupa 11,5 GB en disco y conserva la torre de vision en bf16 y una ventana de contexto de 262.000 tokens.

Es relevante porque demuestra que un modelo de casi 28B con vision, tool calling y modo de razonamiento puede caber en hardware de consumo Apple Silicon sin recurrir a un modelo mas pequeno, a costa de una perdida de fidelidad frente al original que el autor cuantifica en su propio harness. La arquitectura subyacente es la de Qwen3.8-27B (familia Qwen3.5, transformer con bloques de atencion lineal), con cabeza de prediccion multi-token (MTP) incluida a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag `qwen3_5`), con bloques de atencion lineal; torre de vision incluida |
| Parametros totales | 27.781.427.952 (datos de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | 2,5 bits de precision mixta por capa (LayerFit); torre de vision en bf16; cabeza MTP a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 11,5 GB) |
| Libreria | mlx (compatible con mlx-lm, mlx-vlm y LM Studio) |
| Modelo base | harness-hub/Qwen3.8-27B-opencode-adapted |
| Pipeline | image-text-to-text |
| Descargas / likes | 94 / 0 |
| Fecha de creacion | 2026-11-27 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. Hereda la arquitectura del Qwen3.8-27B de la familia Qwen3.5: un transformer con atencion estandar y bloques de atencion lineal, torre de vision para entrada de imagen y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa usando el propio modelo como draft. El autor indica que la receta de bits es la que LayerFit encontro para la base Qwen3.8-27B y se volvio a verificar sobre esta adaptacion; la receta exacta esta en `layerfit-recipe.json` del repositorio.

La innovacion tecnica es LayerFit: en lugar de aplicar el mismo numero de bits a todas las capas, mide la degradacion de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a baja precision y redistribuye el presupuesto de bits hacia las partes mas sensibles. Segun el harness del autor, con el mismo tamano, la cuantizacion uniforme de 2,5 bits logra un 76,2% de acuerdo top-1 con bf16 y un error KL de 0,3827, mientras que LayerFit alcanza un 83,3% de acuerdo top-1 y un KL de 0,1865 (un 51% menos de error). El harness cubre solo pesos del modelo de lenguaje, comparado contra una fusion bf16 propia del modelo base, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas. No se detallan los datos de entrenamiento originales del Qwen3.8-27B ni si hubo RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Modo de razonamiento (thinking): el autor reporta 2/2 en pruebas de thinking; usa etiquetas think.
- Generacion de codigo y tareas de agente: adaptacion especifica para OpenCode, con 3/3 en pruebas de tool call y coding.
- Tool calling / function calling: validado en el harness del autor.
- Razonamiento matematico basico: 45/50 en GSM8K-50 con thinking desactivado.
- Entrada de imagen (image-text-to-text): torre de vision conservada en bf16, la misma que la build de 4 bits.
- Prediccion multi-token (MTP) para decodificacion especulativa con `--draft-kind mtp`.
- Capacidades multilingues: no disponibles como lista explicita; el harness menciona pasajes en "otros idiomas" ademas del ingles.

## Casos de uso

- Asistente de codigo en local para Mac de 16 GB: el modelo puede integrarse en editores o terminales (por ejemplo, flujos tipo OpenCode) y generar o completar funciones en Python y otros lenguajes, aprovechando el tool calling validado y su tamano de 11,5 GB que deja margen en 16 GB de memoria unificada.
- Agente de refactorizacion multi-paso: con 262K de contexto puede cargar varios ficheros de un repositorio y razonar sobre dependencias entre ellos en una sola sesion, usando el modo thinking para planificar y el tool calling para aplicar cambios.
- Automatizacion de tareas de terminal: al estar adaptado a OpenCode, encaja en pipelines donde el modelo decide que comando ejecutar, interpreta la salida y corrige errores en bucle.
- Descripcion y analisis de capturas o diagramas: con la torre de vision en bf16 puede procesar imagenes (capturas de pantalla, diagramas de arquitectura) y generar texto explicativo mediante `mlx_vlm.generate`.
- Prototipado de agentes en Apple Silicon sin GPU dedicada: sirve para validar disenos de agentes y prompts en un portatil antes de desplegar la version completa en servidor, gracias a la compatibilidad con mlx-lm, mlx-vlm y LM Studio.
- Inferencia con decodificacion especulativa: usar la cabeza MTP como draft model para acelerar la generacion de codigo en tareas interactivas, donde la latencia por token importa mas que el throughput agregado.
- Evaluacion de cuantizaciones: como referencia practica para comparar el impacto de LayerFit frente a cuantizaciones uniformes en tareas reales de codigo y tool calling.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (harness propio, no benchmarks estandar completos):

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 45/50 |
| Tool call y coding (3 pruebas) | 3/3 pass |
| Thinking (2 pruebas) | 2/2 pass |
| Entrada de imagen | misma torre de vision que la build de 4 bits (verificada alli) |
| Acuerdo top-1 con bf16 (LayerFit 2.5-bit) | 83,3% |
| Acuerdo top-1 con bf16 (2.5-bit uniforme) | 76,2% |
| Error KL (LayerFit 2.5-bit) | 0,1865 |
| Error KL (2.5-bit uniforme) | 0,3827 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible para esta build; el autor remite a la model card del modelo base para los resultados del publicador original.

## Requisitos de hardware

- VRAM/memoria unificada: 11,5 GB de pesos; el autor recomienda 16 GB de RAM como minimo y sugiere que la descarga no supere aproximadamente el 60% de la memoria del equipo.
- Macs objetivo: 16 GB (esta build, marcada como "stretch"), 24 GB (3-bit), 32 GB (4-bit), 48 GB o mas (6-bit y 8-bit).
- Ajuste recomendado en 16 GB: cerrar otras aplicaciones, limitar los prompts a unos miles de tokens y elevar el limite de memoria de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (persiste hasta reiniciar).
- GPU dedicadas: no aplica; el formato MLX esta pensado para Apple Silicon. No hay datos de despliegue en A100, H100 o RTX 4090.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (texto e imagen), LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (LayerFit MLX 2.5-bit) | 27,8B | 262K | 2,5 bits mixta, 11,5 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-opencode-adapted 4-bit (mismo autor) | 27,8B | 262K | 4 bits, 16,5 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-opencode-adapted 2-bit (mismo autor) | 27,8B | 262K | 2 bits, 9,1 GB, solo texto | Apache-2.0 | Hugging Face, MLX |
| harness-hub/Qwen3.8-27B-opencode-adapted (base) | 27,8B | no disponible | bf16 (original) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits degrada la fidelidad respecto al modelo en bf16: el propio autor mide un 83,3% de acuerdo top-1, es decir, aproximadamente una de cada seis predicciones difiere del original.
- En Macs de 16 GB la build esta marcada como "stretch": requiere cerrar aplicaciones y mantener prompts cortos; no es adecuada para cargas de contexto largo en ese hardware.
- El modelo es una adaptacion de terceros (netprojects) no afiliada a Alibaba Cloud, al equipo Qwen ni a harness-hub; los resultados del harness son del autor y no estan replicados de forma independiente.
- Riesgo de alucinacion: no cuantificado en la documentacion; como en cualquier modelo de lenguaje, el riesgo persiste y puede aumentar con la cuantizacion agresiva.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no se ofrece una lista oficial; el harness menciona "otros idiomas" ademas del ingles, sin detalle.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio, asi como las condiciones del modelo base y del Qwen3.8-27B original.
- Solo formato MLX: no hay pesos GGUF en esta build, por lo que no se puede usar con llama.cpp u Ollama directamente.
- La fecha de creacion del repositorio (2026-11-27) y el bajo numero de descargas (94) indican poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Coleccion de builds LayerFit: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
