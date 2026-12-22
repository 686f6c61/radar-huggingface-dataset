# Transl/Nested-MoE-Qwen3.8-Flash-Next

## Resumen

Nested-MoE-Qwen3.8-Flash-Next es un modelo multimodal de tipo mixture-of-experts desarrollado por Transl como destilado del modelo base Qwen/Qwen3.8-Flash-Next. Su propuesta principal es un esquema de expertos anidados (nested MoE) que permite exportar variantes del modelo con entre 32 y 512 expertos por capa sin reentrenar, manteniendo siempre 10 expertos activos por token. El modelo se ha destilado sobre 16.000 pares imagen-pregunta durante aproximadamente una época (125 pasos).

La relevancia del modelo radica en la gestion del coste de despliegue: al conservar 256 de los 512 expertos originales, el tamano de los pesos se reduce de 330,42 GiB a 217,86 GiB manteniendo el 97,9 % de la puntuacion media del profesor congelado (77,29 frente a 78,93 en nueve benchmarks). El repositorio completo ocupa 354,8 GB y los pesos suman 177.392.830.611 parametros. La arquitectura es un transformer MoE multimodal con pipeline image-text-to-text y licencia Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts con expertos anidados (nested MoE) y componente multimodal |
| Parametros totales | 177.392.830.611 |
| Parametros activos | 10 expertos activos por token (sobre 32-512 expertos por capa segun exportacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se documenta exportacion por numero de expertos, no cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0, requiere licencia separada para ciertos usos comerciales) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next como base y aplica un proceso de destilacion sobre 16.000 pares imagen-pregunta durante aproximadamente una epoca, equivalente a 125 pasos de entrenamiento. La innovacion tecnica central es el esquema de expertos anidados: en cada capa se ordenan los expertos y se destilan conjuntamente dos tamanos muestreados por paso, de modo que las exportaciones mas pequenas conservan los primeros expertos del ranking de cada capa. Esto permite generar checkpoint de 32 a 512 expertos por capa sin reentrenar, manteniendo 10 expertos activos por token independientemente del tamano exportado.

El modelo incluye ademas una tabla n-gram de 95,37 GiB en todas las exportaciones, con soporte de memory mapping para que la CPU lea filas bajo demanda. El pipeline declarado es image-text-to-text, con capacidades multimodales de vision y etiquetas de destilacion y conversacional. No se especifican en la informacion disponible detalles sobre el dataset de destilacion (composicion, procedencia), ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional en formato multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), incluyendo lectura de graficos y figuras, como demuestra el ejemplo de la model card sobre identificar la barra mas alta de un grafico.
- Destilacion de capacidades del profesor Qwen3.8-Flash-Next hacia variantes de menor tamano.
- Exportacion flexible del numero de expertos por capa (32-512) para ajustar el compromiso entre calidad y huella de memoria.
- Soporte de inferencia en CPU mediante memory mapping de la tabla n-gram y pesos.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Analisis de graficos y documentos visuales: el modelo puede recibir una imagen de un grafico o tabla y responder preguntas concretas sobre su contenido, como se ilustra con la tarea de identificar la barra mas alta. Es adecuado porque el pipeline image-text-to-text esta entrenado especificamente sobre pares imagen-pregunta.
- Despliegue con restricciones de memoria: la exportacion a 32 o 64 expertos por capa (119,37 GiB y 133,44 GiB respectivamente) permite servir el modelo en infraestructura con menos VRAM que la version completa de 330,42 GiB, aceptando una caida de calidad documentada (48,50 y 58,41 de puntuacion media).
- Ajuste fino del compromiso calidad-coste en produccion: el equipo puede exportar variantes intermedias (128, 192, 256 expertos) y medir su rendimiento en tareas propias antes de fijar el tamano definitivo, gracias a que la exportacion no requiere reentrenamiento.
- Investigacion en destilacion de MoE: el codigo y los checkpoints publicados permiten reproducir el metodo de expertos anidados y entrenar sobre datos propios, util para estudiar la relacion entre numero de expertos y calidad.
- Inferencia en CPU con memoria mapeada: la tabla n-gram de 95,37 GiB con memory mapping permite ejecutar el modelo en CPU leyendo filas bajo demanda, adecuado para entornos sin GPU pero con almacenamiento local rapido y RAM suficiente para la cache KV.
- Evaluacion comparativa de variantes: los ocho tamanos evaluados con sus puntuaciones medias permiten seleccionar la exportacion optima para un presupuesto de disco y memoria dado, con datos publicados en el repositorio de resultados.

## Benchmarks y rendimiento

La model card publica la puntuacion media no ponderada de nueve benchmarks de precision (escala 0-100) para cada tamano de exportacion. El profesor congelado obtiene 78,93 y el checkpoint destilado completo (512 expertos) obtiene 80,91.

| Expertos por capa | Pesos (GiB) | Puntuacion media |
|---:|---:|---:|
| 32 | 119,37 | 48,50 |
| 64 | 133,44 | 58,41 |
| 96 | 147,51 | 63,02 |
| 128 | 161,58 | 67,58 |
| 192 | 189,72 | 73,34 |
| 256 | 217,86 | 77,29 |
| 384 | 274,14 | 80,14 |
| 512 | 330,42 | 80,91 |

No se detallan en la informacion disponible los nombres individuales de los nueve benchmarks ni sus resultados desglosados, aunque se enlaza un fichero budgets.csv en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos van de 119,37 GiB (32 expertos) a 330,42 GiB (512 expertos), a lo que se suma la tabla n-gram de 95,37 GiB y la cache KV.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por el tamano de pesos, las variantes pequenas superan la capacidad de GPUs consumer (RTX 4090, 24 GB) y requieren GPUs de datacenter o configuraciones multi-GPU.
- Cabe en consumer GPU: no, ninguna exportacion cabe en una GPU consumer por el tamano minimo de 119,37 GiB de pesos.
- Opciones de despliegue: el proyecto proporciona la herramienta nmoe (comandos plan, download, verify, run, export) con soporte de inferencia en CPU mediante memory mapping; se instala con extras [hub,infer,vision]. No se documenta en la informacion disponible integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE-Qwen3.8-Flash-Next (256 expertos) | 177.392.830.611 totales, 10 activos | no disponible | 77,29 media en 9 benchmarks | qwen-community-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (profesor) | no disponible | no disponible | 78,93 media en 9 benchmarks | no disponible | Hugging Face |
| Nested-MoE-Qwen3.8-Flash-Next (512 expertos) | 177.392.830.611 totales, 10 activos | no disponible | 80,91 media en 9 benchmarks | qwen-community-1.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos suficientes para comparar con otros modelos MoE multimodales de terceros.

## Limitaciones y advertencias

- La precision cae de forma acusada en exportaciones pequenas: con 32 expertos la puntuacion media baja a 48,50 frente a 80,91 con 512, por lo que las variantes reducidas deben validarse en tareas propias antes de usarse en produccion.
- La licencia Qwen Community License 1.0 exige una licencia separada para ciertos usos comerciales; es necesario revisar el fichero LICENSE y el NOTICE de modificaciones antes de desplegar comercialmente.
- El modelo es un destilado sobre 16.000 pares imagen-pregunta durante una epoca, por lo que puede heredar sesgos y lagunas del profesor y del dataset de destilacion, cuya composicion no se detalla.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo conversacional multimodal, conviene aplicar verificacion en tareas sensibles.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- El despliegue exige reservar espacio en disco para pesos (hasta 330,44 GiB de descarga inicial), shards temporales (hasta 4,57 GiB), metadatos, caches y la tabla n-gram de 95,37 GiB; se recomienda almacenamiento local rapido.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad sin validacion previa.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion que respalde su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen3.8-Flash-Next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de codigo: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guia de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guia de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Metodo: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento con datos propios: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validacion: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Resultados por presupuesto de expertos: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
