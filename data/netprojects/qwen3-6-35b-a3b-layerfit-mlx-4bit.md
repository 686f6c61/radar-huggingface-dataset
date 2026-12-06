# netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-4bit

## Resumen

Qwen3.6-35B-A3B LayerFit MLX 4-bit es una cuantizacion de 4 bits del modelo Qwen3.6-35B-A3B de Qwen (Alibaba Cloud), publicada por NetProjects (Paris Michalas) para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.107.181.936 parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. Esta version cuantizada ocupa 21,6 GB en disco y conserva el vision tower en bf16.

La innovacion principal de esta build es LayerFit, una tecnica de cuantizacion de precision mixta por capas que asigna mas bits a las partes del modelo mas sensibles (expertos enrutados, experto compartido, bloques de atencion lineal y atencion, embeddings y cabeza de salida) dentro de un presupuesto fijo de tamano. Segun el autor, LayerFit 4-bit alcanza un 95,2 % de acuerdo top-1 con el modelo bf16 de referencia y un error KL de 0,0129, frente al 90,3 % y 0,0509 de una cuantizacion uniforme de 4 bits del mismo tamano. El modelo soporta contexto de 262K tokens, thinking mode activado por defecto y entrada image-text-to-text.

Es relevante porque hace viable en Macs de 32-48 GB un modelo MoE multimodal de 35B con contexto largo, algo que con pesos bf16 o fp16 seria inviable en hardware de consumo. La licencia Apache-2.0 y el formato MLX estandar (cargable en mlx-vlm y mlx-lm) facilitan su integracion en flujos de trabajo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con atencion lineal y vision tower |
| Parametros totales | 35.107.181.936 |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 4 bits con precision mixta por capas (LayerFit); router y gate del experto compartido en bf16; vision tower en bf16 |
| Idiomas soportados | No disponible (la model card no detalla idiomas; el harness de evaluacion incluye ingles, otras lenguas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (21,6 GB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de tipo mixture-of-experts con atencion lineal combinada con bloques de atencion, disenado por Qwen (Alibaba Cloud). Cuenta con 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponderia a la model card original de Qwen, que no se incluye en la informacion proporcionada.

La contribucion tecnica de esta build es LayerFit: un proceso de busqueda por capas que mide la degradacion de cada componente (expertos enrutados, experto compartido, bloques de atencion lineal y atencion, embeddings y cabeza de salida) a baja precision y distribuye un presupuesto fijo de bits donde mas impacta. El resultado es una build de 4 bits que, segun el autor, supera a una cuantizacion uniforme de 4 bits y a una mixta simple (expertos a 4 bits, resto a 8 bits) en acuerdo top-1 y error KL, con el mismo tamano que la mixta simple. El router y el gate del experto compartido se mantienen en bf16. La receta exacta esta en `layerfit-recipe.json` dentro del repositorio.

## Capacidades

- Generacion de texto conversacional y razonamiento con thinking mode activado por defecto (se puede desactivar con `enable_thinking: false` en el chat template).
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y manejo de multiples imagenes por prompt (el smoke test del autor cubre dos imagenes).
- Generacion de codigo, matematicas y tool calls, segun el harness de evaluacion del autor (32 pasajes de 512 tokens en ingles, otras lenguas, codigo, tool calls y matematicas).
- Capacidades multilingues: no detalladas en la model card; el harness incluye "otras lenguas" sin especificar cuales.
- Contexto largo de 262K tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Compatibilidad con mlx-vlm (multimodal) y mlx-lm (texto) en formato MLX estandar.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de 35B MoE con vision y contexto de 262K en un MacBook Pro o Mac Studio de 48 GB, sin depender de la nube, usando mlx-vlm para consultas sobre imagenes y documentos.
- Analisis de documentos largos con imagenes: procesar informes, capturas o diagramas junto a texto extenso aprovechando la ventana de 262K tokens y el vision tower conservado en bf16.
- Generacion de codigo en local: usar mlx-lm para autocompletado, explicacion y refactorizacion de codigo en un entorno de desarrollo sin conexion, con tool calling para integrarse en scripts de automatizacion.
- Prototipado de agentes multimodales: construir agentes que combinen razonamiento multi-paso, llamadas a herramientas y entrada visual, con thinking mode para tareas que requieran cadena de razonamiento.
- Investigacion y evaluacion de tecnicas de cuantizacion: comparar LayerFit 4-bit frente a cuantizaciones uniformes y mixtas usando el harness y la receta publicados por el autor.
- Educacion y experimentacion: desplegar un modelo multimodal grande en laboratorios o aulas con hardware Apple Silicon, sin GPU dedicada, para practicas de IA y demostraciones.
- Atencion al cliente prototipo: gestionar conversaciones multi-turno con contexto largo en local para pruebas de concepto, con la ventaja de privacidad al no enviar datos a un servicio externo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (harness propio: solo pesos del modelo de lenguaje, vision excluida, 32 pasajes x 512 tokens en ingles, otras lenguas, codigo, tool calls y matematicas, contra la conversion MLX bf16 de Qwen/Qwen3.6-35B-A3B; medido en un MacBook Pro M5 Max el 28 de noviembre de 2026):

| Build | Pesos del modelo de lenguaje | Acuerdo top-1 con bf16 | Error (KL) |
|---|---|---|---|
| 4-bit uniforme | 19,5 GB | 90,3 % | 0,0509 |
| 4-bit mixto (expertos 4 bits, resto 8 bits) | 20,7 GB | 95,1 % | 0,0134 |
| LayerFit 4-bit (esta build) | 20,7 GB | 95,2 % | 0,0129 |

Ademas, GSM8K-20 con thinking desactivado: 18/20. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) para esta cuantizacion; el autor remite a la model card de Qwen/Qwen3.6-35B-A3B para los resultados del modelo base.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 21,6 GB de pesos en disco; el autor recomienda esta build para Macs de 48 GB o de 32 GB en modo "stretch" (cerrando aplicaciones y ajustando `iogpu.wired_limit_mb` a aproximadamente el 75 % de la RAM).
- Builds alternativas del mismo modelo para menos memoria: 2-bit (10,3 GB, 16 GB stretch, solo texto), 2,5-bit (13,7 GB, 24 GB) y 3-bit (16,1 GB, 32 GB).
- GPU recomendadas: Apple Silicon (el autor midio en un MacBook Pro M5 Max). No es compatible de forma nativa con CUDA; requiere MLX.
- Cabe en GPU de consumo Apple: si, en Macs de 32-48 GB de memoria unificada segun la tabla del autor.
- Opciones de despliegue: mlx-vlm (multimodal), mlx-lm (texto) y LM Studio (tag `lm-studio`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B LayerFit MLX 4-bit (esta build) | 35B totales, ~3B activos | 262K | 4 bits mixta por capas | Apache-2.0 | Hugging Face, MLX |
| Qwen3.6-35B-A3B LayerFit MLX 3-bit | 35B totales, ~3B activos | 262K | 3 bits | Apache-2.0 | Hugging Face, MLX |
| Qwen3.6-35B-A3B LayerFit MLX 2,5-bit | 35B totales, ~3B activos | 262K | 2,5 bits | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.6-35B-A3B (base, bf16) | 35B totales, ~3B activos | 262K | bf16 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de modelos de otros fabricantes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion respecto al bf16: el propio autor reporta un 95,2 % de acuerdo top-1 y un error KL de 0,0129, no una equivalencia exacta.
- Sesgos conocidos: no documentados en la model card; al derivar del modelo base de Qwen, heredaria los sesgos de este, no detallados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento largo.
- Limitaciones de idioma: la model card no especifica los idiomas soportados; el harness incluye "otras lenguas" sin detallarlas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor indica que LayerFit es una marca registrada de NetProjects y que el proyecto no esta afiliado a Alibaba Cloud ni al equipo de Qwen; conviene revisar LICENSE y NOTICE del repositorio.
- Dependencia de hardware: solo funciona en Apple Silicon con MLX; no es desplegable en GPU NVIDIA de forma nativa.
- El modo "stretch" en Macs de 32 GB requiere ajustes del sistema (`iogpu.wired_limit_mb`) y cerrar otras aplicaciones, lo que puede afectar a la estabilidad en produccion.
- Fecha de creacion y actualizacion del repositorio: 28 y 30 de noviembre de 2026; con solo 71 descargas, la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2bit
- Build 2,5-bit: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-3bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
