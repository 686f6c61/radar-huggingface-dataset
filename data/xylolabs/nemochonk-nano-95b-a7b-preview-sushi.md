# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Sushi es un empaquetado cuantizado del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por Xylolabs. Se trata de una mezcla de expertos (MoE) multimodal de 95,2 mil millones de parametros totales con 6,7 mil millones activos por token, disenada para caber en un unico acelerador H100 o H200 en FP8 y con una ventana de contexto de 1 millon de tokens. La variante Sushi reduce el peso a 52,61 GB (49,00 GiB) para ejecutarse en Macs Apple Silicon de 64 GB mediante el runtime sushi v1.11+ sobre macOS 26.2 o superior.

El modelo base fue desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition, siendo el primer modelo preentrenado conjuntamente por ambos. Incorpora vision de Pixtral de 30 capas, un drafter MTP para decodificacion especulativa y expertos enrutados nativos en MXFP4 que la variante Sushi conserva podados en lugar de recuantizarlos. El resultado es una ficha orientada a desarrolladores que necesitan capacidades frontier en hardware de consumo o semiprofesional con perdida de precision medida y acotada.

La relevancia de esta publicacion radica en que demuestra que un MoE de ~95B con contexto de 1M puede servirse en un equipo de sobremesa con 64 GB de memoria unificada manteniendo una fidelidad top-1 superior al 97,5% respecto al checkpoint original en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, multimodal, con drafter MTP y vision Pixtral de 30 capas |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (pack Sushi); variantes adicionales GGUF, NVFP4, MLX 4/3/2 bits, Strata y Sushi-STQ-1.75bpw |
| Idiomas soportados | Aproximadamente 50 idiomas segun la documentacion del modelo base; lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con atribucion en NOTICE) |
| Formato de pesos | safetensors (52,61 GB / 49,00 GiB en el pack Sushi) |

## Arquitectura y entrenamiento
El modelo base es una mezcla de expertos con 95,2B de parametros totales y 6,7B activos por token, lo que permite servir la inferencia en una sola GPU H100 o H200 en precision FP8. Incorpora entrada multimodal de texto e imagen con salida de texto, con un codificador de vision Pixtral de 30 capas. El tokenizador es n4-v6 con un vocabulario de aproximadamente 262.000 tokens. Ademas incluye un drafter MTP (multi-token prediction) para decodificacion especulativa, que la variante Sushi mantiene intacto.

El entrenamiento fue realizado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. No se dispone de datos publicos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de Xylolabs parte del checkpoint MXFP4 + BF16 original (commit 734979ee6f) y conserva los expertos enrutados en su formato MXFP4 podado, evitando una recuantizacion adicional. El pack Sushi se distribuye como un conjunto de ficheros safetensors de 52,61 GB (49,00 GiB) pensado para el runtime sushi en Apple Silicon.

## Capacidades
- Generacion de texto con razonamiento configurable en tres niveles: low, high (por defecto) y max.
- Procesamiento multimodal: entrada de texto e imagen, salida de texto.
- Generacion y asistencia de codigo en produccion.
- Matematicas y razonamiento multi-paso, con modo de esfuerzo max para tareas complejas.
- Soporte de tool calling y function calling segun las guias de prompting del modelo base.
- Flujos agenticos con descomposicion explicita de tareas y definicion de herramientas.
- Capacidades multilingues en aproximadamente 50 idiomas.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas largas.
- Decodificacion especulativa mediante el drafter MTP incluido en el pack.
- Ajuste fino local posible segun la documentacion del modelo base.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite arrastrar el historial completo de un cliente o el manual de producto sin truncar. El nivel de esfuerzo low reduce la latencia en consultas rutinarias.
- Copilotos de codigo en IDE: con 6,7B de parametros activos y tool calling, se puede integrar en extensiones de editor para autocompletado, refactorizacion y explicacion de codigo con coste de inferencia contenido.
- Analisis de documentos largos: informes financieros, expedientes legales o libros tecnicos de cientos de miles de tokens caben en la ventana de 1M, permitiendo preguntas sobre el documento completo sin tecnicas de recuperacion.
- Flujos agenticos multi-paso: el modelo puede descomponer tareas, invocar herramientas externas y mantener estado a lo largo de sesiones extensas, adecuado para automatizacion de back-office.
- Procesamiento de imagenes con texto asociado: extraccion de informacion de capturas, formularios o diagramas gracias al codificador Pixtral de 30 capas.
- Traduccion y localizacion: cobertura de aproximadamente 50 idiomas con salida de texto, util para pipelines de traduccion de contenido.
- Investigacion y prototipado local: investigadores con un Mac de 64 GB pueden ejecutar un modelo frontier sin depender de infraestructura en la nube, usando el pack Sushi con el runtime sushi.
- Resumen y sintesis de reuniones o transcripciones extensas: la ventana de 1M tokens permite resumir horas de transcripcion en una sola pasada.

## Benchmarks y rendimiento
La model card de Xylolabs publica metricas de fidelidad del pack Sushi frente al checkpoint upstream MXFP4 + BF16, medidas en NVIDIA H200 sobre WikiText-2, chat de Mistral v15 y texto held-out en ingles y coreano (ventanas de 512 tokens, 12 prompts greedy):

| Pack | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Sushi | 52,61 GB | 0,002878 | 97,70% | 0,002308 | 98,24% | 0,004286 | 97,58% | 12/12 |

La model card del modelo base menciona una tabla de Artificial Analysis Intelligence Index v5.0.2, pero los valores numericos no estan disponibles en la informacion proporcionada. Tampoco se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM/memoria estimada: 52,61 GB (49,00 GiB) de pesos safetensors para el pack Sushi, pensado para Macs Apple Silicon de 64 GB de memoria unificada.
- GPU recomendadas para el modelo base: 1x NVIDIA H100 o 1x NVIDIA H200 en FP8.
- Compatibilidad con GPU de consumo: el pack Sushi esta orientado a Apple Silicon de 64 GB; para GPUs consumer existen variantes GGUF, NVFP4 y MLX 2/3/4 bits del mismo autor.
- Opciones de despliegue: runtime sushi v1.11+ en Apple Silicon con macOS 26.2 o superior; para el modelo base, despliegue en H100/H200. Otras variantes del autor cubren GGUF y MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi (Xylolabs) | 95,2B / 6,7B | 1M tokens | Si (texto e imagen) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, pack para Apple Silicon 64 GB |
| NemoChonk-Nano-95B-A7B-Preview (Mistral AI) | 95,2B / 6,7B | 1M tokens | Si (texto e imagen) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, checkpoint MXFP4 + BF16 para H100/H200 |
| Variantes GGUF / NVFP4 / MLX del mismo autor | 95,2B / 6,7B | 1M tokens | Si | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores de la misma categoria (MoE multimodal de ~95B con contexto de 1M).

## Limitaciones y advertencias
- El modelo base no esta disenado para diagnostico medico, asesoria legal ni decisiones de alto riesgo sin revision humana, segun su documentacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas especificas en la informacion disponible.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso y requiere atribucion en NOTICE; es necesario revisar el texto completo antes de uso comercial.
- El pack Sushi requiere el runtime sushi v1.11+ y macOS 26.2 o superior en Apple Silicon; no es un formato portable a otras plataformas sin conversion.
- La lista concreta de idiomas soportados no esta publicada; solo se indica "aproximadamente 50".
- Los datos de entrenamiento (tokens, composicion, RLHF/DPO) no son publicos.
- Las metricas de fidelidad publicadas se miden en H200 y en un conjunto limitado de prompts (12 greedy) y ventanas de 512 tokens; no cubren todos los dominios de uso.
- El modelo es una Preview del modelo base, por lo que puede haber cambios en versiones posteriores.
- No se dispone de datos de sesgos conocidos especificos en la informacion proporcionada.

## Enlaces
- Hugging Face del pack Sushi: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Variante Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
