# netprojects/Qwen3.5-9B-LayerFit-MLX-3bit

## Resumen

Qwen3.5-9B-LayerFit-MLX-3bit es una cuantizacion de 3 bits del modelo Qwen3.5-9B de Qwen, publicada por NetProjects (Paris Michalas) para su ejecucion en Apple Silicon mediante MLX. El modelo base es un modelo multimodal de 9.000 millones de parametros que acepta texto e imagen como entrada (pipeline image-text-to-text) y que, segun la model card, piensa antes de responder mediante etiquetas think activadas por defecto.

La innovacion principal de esta build es LayerFit, un metodo de cuantizacion de precision mixta que mide la sensibilidad de cada componente del modelo (atencion, bloques de atencion lineal, MLP de cada capa, embeddings y cabeza de salida) a la reduccion de bits y distribuye el presupuesto de bits donde mas impacta, en lugar de aplicar la misma profundidad de bits a todas las capas. El resultado ocupa 4,8 GB en disco y la model card indica que cabe en un Mac con 8 GB de memoria unificada.

Es relevante porque permite ejecutar un modelo multimodal de 9B con capacidad de razonamiento y codigo en hardware de consumo de Apple, manteniendo una fidelidad al modelo en bf16 notablemente superior a la de una cuantizacion uniforme de 3 bits, segun las mediciones del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), con bloques de atencion lineal segun la model card; detalles completos no disponibles |
| Parametros totales | 9B (segun el nombre del modelo base Qwen3.5-9B; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits con precision mixta por capa (LayerFit); receta en `layerfit-recipe.json` |
| Idiomas soportados | No disponibles (la model card menciona pasajes de evaluacion en varios idiomas, sin listarlos) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 4,8 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura transformer con atencion lineal en algunos bloques, segun la descripcion de LayerFit en la model card, que menciona explicitamente "attention, the linear-attention blocks and the MLP of every layer, the embeddings and the output head" como componentes evaluados individualmente. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion tecnica de esta build es LayerFit: un proceso de busqueda por capa que cuantiza cada componente con distinto numero de bits dentro de un presupuesto de tamano fijo. Segun la model card, frente a una cuantizacion estandar de 3 bits con los mismos bits en todas las capas, LayerFit 3-bit obtiene un 84,0% de acuerdo Top-1 con bf16 (frente a 77,2%), reduce el error KL de 0,2926 a 0,1403 (un 52% menos) y mejora GSM8K de 16/20 a 19/20 en el arnes de evaluacion del autor. Estas mediciones se realizaron en un MacBook Pro M5 Max el 28 de noviembre de 2026, comparando los pesos de lenguaje contra la conversion bf16 a MLX del propio autor, con pasajes reservados en varios idiomas y GSM8K con el modo de pensamiento desactivado.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think); el modelo piensa antes de responder.
- Entrada de imagen junto con texto (image-text-to-text), con soporte de `--image` en `mlx_vlm.generate`.
- Generacion de codigo, con enfasis declarado en el tag `coding` y evaluaciones publicadas del modelo base en LiveCodeBench v6, OJBench, BFCL-V4 y TAU2-Bench.
- Capacidades multilingues: la model card menciona evaluacion con pasajes en varios idiomas, aunque no se lista el conjunto de idiomas soportados.
- Soporte de tool calling y function calling: no confirmado de forma explicita para esta build, aunque el modelo base publica resultados en BFCL-V4 y TAU2-Bench, benchmarks orientados a llamadas a funciones y agentes.
- Compatibilidad con LM Studio y mlx-lm, ademas de mlx-vlm.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar funciones y scripts (el ejemplo de la model card es una funcion Python que comprueba palindromos) ejecutandose integramente en Apple Silicon con 8 GB de memoria unificada, lo que permite usarlo sin conexion y sin enviar codigo a servicios externos.
- Servidor OpenAI-compatible en red local: mediante `python -m mlx_vlm.server` se expone una API compatible con OpenAI en el puerto 8080, util para conectar herramientas existentes (editores, scripts, agentes) a un modelo local en un Mac.
- Analisis de imagenes con preguntas en lenguaje natural: al aceptar entrada de imagen y texto, sirve para describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre diagramas en un flujo local.
- Prototipado de agentes con razonamiento multi-paso: el modo de pensamiento por defecto y los resultados del modelo base en TAU2-Bench (79,1) y BFCL-V4 (66,1) lo hacen adecuado para probar flujos de agentes con llamadas a herramientas antes de desplegar en infraestructura mayor.
- Evaluacion de tecnicas de cuantizacion: la receta `layerfit-recipe.json` y las metricas publicadas permiten a investigadores reproducir y comparar el metodo LayerFit frente a cuantizaciones uniformes de 3 bits en sus propios conjuntos de datos.
- Educacion y experimentacion en local: con 4,8 GB en disco y requisito de 8 GB de RAM, es una opcion practica para estudiantes o desarrolladores que quieran experimentar con un modelo multimodal de 9B en un portatil Apple sin GPU dedicada.
- Generacion de texto y resumen en aplicaciones de escritorio: la integracion con LM Studio y mlx-lm facilita incrustarlo en herramientas de escritorio para tareas de redaccion, resumen o reescritura con contexto conversacional.

## Benchmarks y rendimiento

La model card incluye resultados del arnes propio del autor comparando LayerFit 3-bit con una cuantizacion estandar de 3 bits del mismo tamano:

| Metrica (mismo tamano, mismo test) | 3-bit estandar | LayerFit 3-bit |
|---|---|---|
| Acuerdo Top-1 con bf16 | 77,2% | 84,0% |
| Error KL | 0,2926 | 0,1403 (52% menor) |
| GSM8K (20) | 16/20 | 19/20 |

Ademas, se citan resultados publicados por Qwen para el modelo base Qwen3.5-9B a precision completa:

| Benchmark | Qwen3.5-9B (precision completa) |
|---|---|
| LiveCodeBench v6 | 65,6 |
| OJBench | 29,2 |
| BFCL-V4 | 66,1 |
| TAU2-Bench | 79,1 |

No se han publicado en la informacion disponible resultados de benchmarks de esta build cuantizada en MMLU, HumanEval u otros estandares fuera del arnes del autor.

## Requisitos de hardware

- VRAM/memoria: 4,8 GB en disco; la model card sugiere 8 GB de memoria unificada en Mac.
- GPU recomendadas: Apple Silicon; las mediciones se realizaron en un MacBook Pro M5 Max. No se indican modelos concretos de chip minimos, solo el requisito de memoria de 8 GB.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada. No aplica a GPU NVIDIA porque el formato es MLX.
- Opciones de despliegue: mlx-vlm (generacion y servidor OpenAI-compatible), mlx-lm, LM Studio. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles. La model card solo indica que se probo con mlx-vlm 0.7.11 en un MacBook Pro M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-LayerFit-MLX-3bit (esta build) | 9B | No disponible | MLX safetensors, 3 bits mixtos | Apache-2.0 | 4,8 GB; solo Apple Silicon; multimodal |
| Qwen/Qwen3.5-9B (original) | 9B | No disponible | Pesos completos (bf16) | Apache-2.0 | Precision completa; referencia de calidad |
| Cuantizacion MLX 3-bit estandar de Qwen3.5-9B | 9B | No disponible | MLX safetensors, 3 bits uniformes | Apache-2.0 | Mismo tamano; segun el autor, 77,2% de acuerdo Top-1 frente a 84,0% de LayerFit |

No se dispone de datos en la informacion proporcionada sobre otras alternativas comparables (por ejemplo, otros modelos multimodales de ~9B en formato MLX), por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de calidad respecto al modelo en bf16: el acuerdo Top-1 medido es del 84,0%, no del 100%.
- Las metricas de LayerFit proceden del arnes del propio autor (conversion bf16 propia, pasajes reservados, GSM8K con pensamiento desactivado) y no han sido verificadas de forma independiente.
- El formato MLX limita el despliegue exclusivamente a Apple Silicon; no se puede ejecutar en GPU NVIDIA, AMD ni CPU x86 convencional sin reconvertir.
- El modelo piensa antes de responder por defecto (etiquetas think), lo que incrementa la latencia y el consumo de tokens en produccion si no se desactiva.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni idiomas soportados oficialmente; la evaluacion multilingue del autor no detalla que idiomas cubre.
- El recuento de parametros de 9B proviene del nombre del modelo base y esta marcado como no verificado en la informacion de Hugging Face.
- La licencia Apache-2.0 permite uso comercial, pero LayerFit es una marca registrada de NetProjects y el proyecto no esta afiliado a Qwen; conviene revisar `NOTICE` para los terminos de la conversion.
- El modelo tiene un numero muy bajo de descargas (72) y ninguna valoracion en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.5-9B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
