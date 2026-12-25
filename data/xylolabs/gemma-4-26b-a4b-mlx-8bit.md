# Xylolabs/gemma-4-26B-A4B-MLX-8bit

## Resumen

Xylolabs/gemma-4-26B-A4B-MLX-8bit es una cuantizacion en 8 bits para MLX de los pesos de google/gemma-4-26B-A4B, una arquitectura MoE de 26B parametros totales y 4B activos publicada por Google. El modelo original es multimodal (entrada de imagen y texto y salida de texto), pero esta variante distribuye unicamente los pesos de texto para su uso con `mlx-lm`, de modo que en la practica funciona como un modelo de lenguaje optimizado para silicio de Apple.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 26B parametros en equipos Mac con memoria unificada de 48 GB o superior (26,811 GB de pesos), con una perdida de fidelidad muy baja frente a los pesos BF16 de Transformers: KL de 0,0047 sobre WikiText-2 y 97,37 % de coincidencia top-1. El modelo convierte a Xylolabs en un proveedor intermedio de cuantizaciones optimizadas para MLX, con alternativas en 4 bits (14,5 GB) y 8 bits.

El repo ocupa 26,8 GB, se distribuye bajo Apache 2.0 y se apoya en la libreria `mlx-lm` (probado con la version 0.32.2). No se ha publicado informacion adicional sobre composicion del dataset de entrenamiento, idiomas soportados ni benchmarks estandar de la variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) heredada de google/gemma-4-26B-A4B; el detalle exacto del bloque transformer y del router no esta disponible en la informacion proporcionada |
| Parametros totales | 26B (segun nombre del modelo base, no verificado) |
| Parametros activos | 4B (segun nombre del modelo base, no verificado) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | MLX 8-bit (esta variante); existe una variante MLX 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas de mezcla de expertos (MoE): 26B parametros totales con activacion de 4B por token, segun la nomenclatura del modelo base google/gemma-4-26B-A4B. El modelo original es multimodal (image-text-to-text), pero Xylolabs solo publica los pesos de la torre de texto adaptados a MLX para su uso con `mlx-lm`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni tecnicas de atencion lineal o decodificacion especulativa en la informacion proporcionada.

El trabajo tecnico de Xylolabs es el proceso de conversion y cuantizacion a MLX 8-bit con calibracion. La ficha reporta como metricas de fidelidad frente a los pesos BF16 de Transformers: divergencia KL media de 0,004689 en WikiText-2, 0,004118 en chat bruto y 0,003810 en texto reservado, con coincidencias top-1 del 97,37 %, 97,10 % y 97,26 % respectivamente, y una comprobacion de respuesta de 6/7. Se recomienda revisar BENCHMARKS.md del repo para resultados por archivo y graficos de divergencia.

## Capacidades

- Generacion de texto en lenguajes naturales (idiomas especificos no disponibles en la informacion).
- Razonamiento y resolucion de problemas en contexto de 32K tokens.
- Generacion de codigo y asistencia a programadores, con la salvedad de que la variante es solo de texto.
- Razonamiento de multiples pasos (multi-step reasoning) como Mixture of Experts.
- Uso con agentes: la model card proporciona una instruccion para que un agente de programacion ejecute la libreria `mlx-lm` contra el repo.
- Integracion con `mlx-lm` y la libreria MLX de Apple para inferencia local en Mac.
- La variante distribuida es solo de texto; la multimodalidad (image-text-to-text) del modelo base no se conserva en estos pesos.

## Casos de uso

- **Asistencia de programacion local en macOS**: ejecutar `mlx-lm generate` con este modelo sobre un Mac Studio M5 Max/Ultra con 48 GB o mas de memoria unificada permite generar codigo en local sin depender de la nube, manteniendo datos confidenciales en la maquina.
- **Chatbots y atencion al cliente en entorno local**: el contexto de 32K y el MoE con 4B activos permiten conversaciones multi-turno con un throughput moderado en equipos de escritorio, utiles cuando no se puede enviar informacion sensible a APIs externas.
- **Procesamiento offline de documentos largos**: analisis de informes, contratos o transcripciones de hasta 32K tokens en local, sin costes de token por uso ni conexion a internet.
- **Generacion de resumenes y extraccion de informacion estructurada**: convertir textos largos en tablas, JSON o listas dentro de un pipeline local de datos, aprovechando la ventana de 32K.
- **Evaluacion de modelos antes de desplegar otros**: al conservar el 97,37 % de coincidencia top-1 frente a BF16 en WikiText-2, el 8-bit puede usarse como referencia aproximada de calidad para comparar prompts o ajustes sin levantar un cluster.
- **Prototipado de agentes locales**: la ficha indica que un agente de programacion puede ejecutar el modelo via `mlx-lm`, lo que permite usar el modelo como cerebro de agentes en entornos macOS de desarrollo.
- **Educacion y experimentacion**: su licencia Apache 2.0 y su formato MLX permiten incluirlo en cursos o talleres sobre cuantizacion e inferencia local en Apple Silicon.

## Benchmarks y rendimiento

| Alternative | Size | WikiText-2 KL | top-1 | Raw chat KL | top-1 | Held-out KL | top-1 | Answer check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 8-bit | 26,811 GB | 0,004689 | 97,373% | 0,004118 | 97,098% | 0,003810 | 97,255% | 6/7 |
| Xylolabs MLX 4-bit | 14,467866 GB | 0,030878 | 92,902% | 0,026823 | 92,961% | 0,031417 | 91,686% | 6/7 |

Las metricas anteriores son de fidelidad de cuantizacion frente a los pesos BF16 de Transformers reportadas por el autor; no son benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.). En la informacion proporcionada no se han publicado resultados de benchmarks estandar del modelo base ni de la variante cuantizada.

## Requisitos de hardware

- **Memoria**: los pesos en MLX 8-bit ocupan 26,811 GB; con el overhead de contexto y KV cache de 32K se recomienda al menos 48 GB de memoria unificada en Apple Silicon, tal como indica la tabla de hardware del autor.
- **Equipos recomendados**: Mac Studio M5 Max con GPU de 40 nucleos y 48, 64 o 128 GB, y Mac Studio M5 Ultra con 96, 256 o 512 GB de memoria unificada.
- **Equipos con 36 GB**: para esa configuracion el autor recomienda la variante 4-bit (14,5 GB) en lugar de la 8-bit.
- **GPU consumer**: no es compatible con GPU NVIDIA/AMD de consumo; el formato es especifico de MLX (Apple Silicon). Para CUDA seria necesario recurrir a los pesos originales BF16/GGUF de google/gemma-4-26B-A4B.
- **Opciones de despliegue**: `mlx-lm==0.32.2` es la libreria recomendada en la ficha. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-MLX-8bit | 26B totales / 4B activos | 32K | Apache 2.0 | safetensors MLX 8-bit | Hugging Face (406 descargas) |
| Xylolabs/gemma-4-26B-A4B-MLX-4bit | 26B totales / 4B activos | 32K | Apache 2.0 | safetensors MLX 4-bit | Hugging Face |
| google/gemma-4-26B-A4B (base) | 26B totales / 4B activos | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |

No se dispone de comparacion con otros MoE de tamano similar (por ejemplo, familias Qwen o DeepSeek) en la informacion proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- La variante distribuida es **solo texto**: aunque la pipeline_tag es image-text-to-text, la model card aclara que estos son pesos de texto para `mlx-lm`. No debe asumirse soporte de entrada de imagen.
- El conteo de parametros (26B/4B) proviene del nombre del modelo base y no esta verificado por el autor.
- No se dispone de informacion sobre sesgos, idiomas soportados ni calidad en dominios especificos; son riesgos que deben evaluarse empíricamente.
- Como todo modelo de lenguaje, existe riesgo de alucinacion; el 6/7 en la comprobacion de respuesta indica que no todas las pruebas se aciertan en la variante cuantizada.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero es necesario revisar el fichero NOTICE del repo por si hay restricciones heredadas del modelo base.
- El contexto maximo documentado es 32K; no hay datos de comportamiento mas alla de esa ventana.
- La cuantizacion 8-bit introduce una pequeña deriva numerica frente a BF16 (KL ~0,0047 en WikiText-2); en tareas muy sensibles conviene validar contra BF16.
- El modelo solo corre sobre Apple Silicon con MLX; no es portable a CUDA sin recursos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proceso BFP-GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit/blob/main/BENCHMARKS.md
