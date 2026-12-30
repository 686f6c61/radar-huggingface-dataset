# Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit

## Resumen

LingDT-Decision-Fast-1.1-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo LingDT-Decision-Fast-1.1 de antdigital-ai, publicada por Xylolabs. No es un modelo generativo conversacional: es un modelo de decision disenado para dos tareas concretas, elegir entre un conjunto de opciones (seleccion simple o multiple) y extraer fragmentos nombrados (spans) de texto en ingles y chino. No dispone de modo chat.

El modelo trabaja con peticiones JSON por linea: recibe un estado o contenido, una lista de opciones o campos a extraer, y devuelve un JSON con el indice de la opcion elegida o los offsets de caracter del span. La arquitectura declarada en los tags es `bailing_moe_v3`, con codigo personalizado (`custom_code`). El repositorio pesa 8,9 GB y los pesos estan en formato safetensors.

Su relevancia actual es practica: antdigital-ai cerro sus repositorios de la version 1.1, por lo que esta cuantizacion de terceros (junto con las variantes GGUF, MLX 4-bit y NVFP4 del mismo autor) constituye una via de acceso al modelo. La evaluacion publicada por Xylolabs compara la cuantizacion con los pesos BF16 del modelo original en FP32 sobre 1.200 prompts (400 por tarea, mitad ingles y mitad chino), con metricas de divergencia KL y acuerdo por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `bailing_moe_v3`, `custom_code`) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); el autor publica tambien GGUF Q8_0, Q5_K_M, 5,18 GB y MLX 4-bit y NVFP4 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repositorio | 8,9 GB |
| Modelo base | antdigital-ai/LingDT-Decision-Fast-1.1 |
| Libreria | mlx |
| Tareas | Decision (single/multi) y extraccion de spans |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no detalla el entrenamiento del modelo original. El tag de arquitectura `bailing_moe_v3` indica un transformer con mezcla de expertos, y el modelo requiere `custom_code`, lo que implica implementaciones especificas fuera de la arquitectura estandar de transformers. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

La informacion tecnica disponible se centra en el proceso de cuantizacion: los pesos se obtuvieron a partir del GGUF BF16 de antdigital-ai y se convirtieron a 8 bits para MLX. La evaluacion compara la salida del modelo cuantizado con la de los pesos BF16 en FP32 sobre 1.200 prompts (400 por tarea, mitad en ingles y mitad en chino), midiendo divergencia KL y tasas de acuerdo y F1. El modelo se ejecuto con un prompt por tarea sobre la build de MLX para Linux en CPU y no se ha probado aun en Mac.

## Capacidades

- Seleccion single: elige una opcion entre una lista numerada desde 0.
- Seleccion multi: selecciona varias opciones de una lista.
- Extraccion de spans: devuelve offsets de caracter (sin incluir el final) sobre el campo `content`, con soporte de campos con `description`.
- Soporte bilingue: ingles y chino.
- Interfaz JSONL: una peticion JSON por linea y una respuesta JSON por linea.
- No dispone de modo chat ni de generacion de texto libre.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Clasificacion de tickets de soporte: se pasa el texto del ticket como `state` y una lista de categorias como `options`; el modelo devuelve el indice de la categoria.
- Enrutado de consultas en un pipeline: dado un mensaje de usuario y varias opciones de destinatario o departamento, el modelo selecciona la ruta sin necesidad de un LLM generativo.
- Extraccion de entidades ligeras: con `task: "extract"` y campos como `city`, el modelo devuelve los offsets exactos del span, apto para resaltar o indexar entidades en buscadores.
- Etiquetado de datos a gran escala: los 400 prompts por tarea de la evaluacion sugieren un uso de anotacion masiva de opciones y spans con un modelo dedicado y predecible.
- Filtrado de contenido bilingue: sobre textos en ingles o chino, elegir entre opciones de clasificacion (por ejemplo, relevancia o categoria) en una etapa previa a un modelo mayor.
- Procesamiento de formularios y documentos: extraccion de campos nombrados de texto estructurado en chino e ingles, con el control fino que dan los offsets de caracter.

## Benchmarks y rendimiento

Resultados comparados con los pesos BF16 en FP32 de antdigital-ai (KL y tasas de acuerdo; 1.200 prompts, 400 por tarea, mitad ingles y mitad chino):

| Archivo | Tamano | Single KL | Multi KL | Single agreement | Multi agreement | Character F1 | Exact-span F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 8,64 GB | 0,0035 | 0,0016 | 99,00% | 93,50% | 97,95% | 84,83% |
| antdigital-ai Q8_0 | 8,64 GB | 0,0042 | 0,0019 | 99,00% | 94,75% | 97,66% | 83,96% |
| Xylolabs Q5_K_M | 5,96 GB | 0,0085 | 0,0032 | 97,75% | 92,00% | 97,06% | 79,59% |
| antdigital-ai Q5_K_M | 5,96 GB | 0,0130 | 0,0055 | 98,25% | 87,75% | 96,29% | 74,31% |
| Xylolabs 5,18 GB | 5,18 GB | 0,0148 | 0,0053 | 98,00% | 87,75% | 95,97% | 73,08% |
| antdigital-ai Q4_K_M | 5,18 GB | 0,0269 | 0,0108 | 96,00% | 83,00% | 94,80% | 67,65% |
| Xylolabs MLX 8-bit | 8,89 GB | 0,0043 | 0,0011 | 99,25% | 93,50% | 97,95% | 85,75% |

Las filas GGUF corresponden al repositorio GGUF de Xylolabs y a los archivos propios de antdigital-ai. Los datos de acuerdo y F1 se presentan en BENCHMARKS.md del repositorio. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo MLX 8-bit pesa 8,9 GB; los pesos en si ocupan ese orden de magnitud, por lo que se necesita al menos ~9-10 GB de memoria unificada o GPU dedicada para cargar el modelo completo.
- El autor ejecuto el modelo con la build de MLX para Linux en CPU; no lo ha probado en Mac.
- No cabe en consumer GPU de menos de 10 GB; seria necesario cuantizar a 4-bit (variante MLX 4-bit o ~5 GB en GGUF) para GPUs de 8 GB.
- Opciones de despliegue: `mlx-lm` 0.32.2 y `mlx` 0.33.0 (requeridos por la guia), con el script `lingdt_request.py` incluido en el repositorio; para los formatos GGUF, llama.cpp o Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada. como referencia funcional, la alternativa mas cercana son los demas formatos del mismo modelo:

| Variante | Tamano | Exact-span F1 | Single agreement | Licencia |
|---|---:|---:|---:|---|
| MLX 8-bit (esta) | 8,89 GB | 85,75% | 99,25% | Apache 2.0 |
| Q8_0 GGUF | 8,64 GB | 84,83% | 99,00% | Apache 2.0 |
| Q5_K_M GGUF | 5,96 GB | 79,59% | 97,75% | Apache 2.0 |
| GGUF 5,18 GB | 5,18 GB | 73,08% | 98,00% | Apache 2.0 |

## Limitaciones y advertencias

- No tiene modo chat: cualquier intento de usarlo como modelo conversacional fallara.
- Cubre unicamente dos tareas (seleccion de opciones y extraccion de spans) y solo en ingles y chino.
- El modelo base de antdigital-ai (version 1.1) tiene sus repositorios cerrados; el mantenimiento depende de cuantizaciones de terceros como esta.
- La cuantizacion a 8 bits introduce una divergencia medible respecto a FP32: KL de 0,0043 en seleccion simple y 0,0011 en multi, con una caida de acuerdo en multi (93,50% frente a 94,75% de la cuantizacion Q8_0 original).
- No se ha probado en Mac a pesar de ser un formato MLX; solo se valido en Linux CPU.
- La licencia Apache 2.0 permite uso comercial, pero el codigo personalizado (`custom_code`) debe revisarse y el NOTICE del repositorio ha de mantenerse.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible para este modelo; al ser un modelo de clasificacion y extraccion, los errores se manifiestan como eleccion de opcion incorrecta o spans mal delimitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lingdt-decision-fast-1.1-mlx-8bit/
- Variante GGUF: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit
- Variante NVFP4: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-NVFP4
- BENCHMARKS.md: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit/blob/main/NOTICE
