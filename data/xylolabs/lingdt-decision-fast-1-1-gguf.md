# Xylolabs/LingDT-Decision-Fast-1.1-GGUF

## Resumen

LingDT-Decision-Fast-1.1-GGUF es una cuantizacion en formato GGUF del modelo antdigital-ai/LingDT-Decision-Fast-1.1, publicada por Xylolabs con el peso de 5,18 GB. No es un modelo generativo de chat: es un modelo de decision disenado para elegir entre opciones (tarea single y multi) y extraer fragmentos nombrados de texto (tarea extract), en ingles y chino.

El modelo resuelve un problema concreto: la clasificacion y extraccion estructurada directamente sobre la salida del modelo, sin prompts conversacionales ni decodificacion autoregresiva libre. La publicacion se justifica porque requiere una rama especifica de llama.cpp (rama lingdt del repositorio XylolabsInc/llama.cpp) con cabezas de decision que no existen en llama.cpp oficial, y ese mismo fork expone un endpoint HTTP y un binario de linea de comandos.

Segun la model card, esta cuantizacion iguala el tamano del Q4_K_M oficial de antdigital-ai (5,178 GB en ambos casos) pero se acerca mas a las respuestas de referencia de los pesos BF16 en FP32 en las seis medidas reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabezas de decision (single, multi y extract); no disponible el detalle de configuracion |
| Parametros totales | 7.909.123.619 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens configurados por defecto en el ejemplo de despliegue; las peticiones del ejemplo usan hasta 512 tokens, ampliable subiendo -c, -b y -ub |
| Tipos de cuantizacion | GGUF; la card menciona comparacion con Q4_K_M, pero no lista todas las variantes ofrecidas |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un solo fichero de 5,18 GB: LingDT-Decision-Fast-1.1-5.18GB.gguf) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna, el numero de capas, la dimension oculta ni el regimen de entrenamiento del modelo base antdigital-ai/LingDT-Decision-Fast-1.1. Se sabe que el modelo base tiene 7.909.123.619 parametros y que la variante aqui publicada es una cuantizacion GGUF con relacion base_model_relation: quantized.

El elemento tecnico diferencial no es la red, sino la integracion en llama.cpp: las cabezas de decision no existen en llama.cpp oficial, por lo que la card exige compilar la rama lingdt del fork de XylolabsInc y ejecuta el servidor con --embeddings --pooling none, es decir, explotando la salida de embeddings del modelo en lugar de generar tokens. Los argumentos recomendados en el ejemplo son -ngl 99 --no-op-offload --no-repack -fa off -ctk f32 -ctv f32 -np 1 -c 1024 -b 512 -ub 512, con NVIDIA_TF32_OVERRIDE=0, lo que sugiere que la fidelidad numerica del calculo es sensible.

## Capacidades

- Eleccion de una opcion entre varias (tarea "single") a partir de un estado o enunciado y una lista de opciones.
- Eleccion multiple entre varias opciones (tarea "multi").
- Extraccion de fragmentos nombrados (tarea "extract") a partir de un contenido y una lista de campos, cada uno con nombre y descripcion.
- Procesamiento de texto en ingles y en chino.
- Exposicion como servicio HTTP en el endpoint /v1/lingdt de llama-server y como CLI (llama-lingdt) que lee una peticion JSON por linea de la entrada estandar.
- Compatible con endpoints (etiqueta endpoints_compatible en el Hub).
- No dispone de modo chat ni de generacion de texto libre, segun la propia model card.

## Casos de uso

- Enrutado de peticiones o tickets: el modelo elige entre opciones predefinidas (departamento, categoria, prioridad) con la tarea single, lo que permite clasificar cada entrada sin construir prompts conversacionales.
- Triaje de incidencias con varias etiquetas: la tarea multi devuelve seleccion multiple, adecuada para asignar combinaciones de categorias a un ticket o a un documento.
- Extraccion de campos estructurados en facturas, pedidos u ordenes de compra: la tarea extract con "content" y "fields" recupera fragmentos nombrados; la propia card reporta un 46 % de F1 por caracter sobre un conjunto de tickets anotados, tanto para la referencia BF16 como para esta cuantizacion.
- Automatizacion documental en entornos con recursos limitados: al ser GGUF de 5,18 GB, puede ejecutarse con llama.cpp en CPU (-ngl 0) o GPU consumer, integrado en un pipeline local de extraccion.
- Normalizacion de formularios bilingues ingles-chino: el soporte de ambos idiomas permite aplicar la misma tarea de extraccion a entradas en las dos lenguas sin modelos separados.
- Evaluacion y comparacion de cuantizaciones: el endpoint HTTP /v1/lingdt y el binario llama-lingdt facilitan ejecutar lotes de 1.200 prompts (400 por tarea, mitad ingles, mitad chino) como los usados en los benchmarks publicados.
- Agentes de codigo y pipelines de datos: la card indica un flujo para agentes ("Slowstart for humans") que arranca el servidor y consulta el endpoint, util para automatizar decisiones dentro de un sistema mayor.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs comparan ambos ficheros GGUF (5,178 GB cada uno) con la referencia de los pesos BF16 de antdigital-ai calculada en FP32, sobre 1.200 prompts: 400 por tarea (single, multi y extract), mitad en ingles y mitad en chino. El error es la diferencia media en probabilidad (menor es mejor); la concordancia, el F1 por caracter y el F1 exacto de fragmento son mayores mejor. Todos los valores se comparan con la referencia, no con la respuesta correcta.

| Fichero | Tamano | Error single | Error multi | Concordancia single | Concordancia multi | F1 por caracter | F1 exacto de fragmento |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs (este) | 5,178 GB | 1,61 % | 2,28 % | 98,00 % | 87,75 % | 95,91 % | 73,18 % |
| antdigital-ai Q4_K_M | 5,178 GB | 2,37 % | 3,28 % | 96,00 % | 83,00 % | 94,76 % | 67,75 % |

La card advierte que, sobre los tickets anotados propios, incluso la referencia BF16 alcanza solo un 46 % de F1 por caracter, y ambos ficheros obtienen ese mismo resultado. El metodo, los intervalos y los datos de velocidad estan en BENCHMARKS.md y los numeros en accuracy-by-size.csv del repositorio.

No hay resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: fichero GGUF unico de 5,18 GB.
- VRAM estimada: no disponible de forma explicita; con 7,91 mil millones de parametros y pesos cuantizados en un fichero de 5,18 GB, la inferencia completa requiere cargar esos pesos y las estructuras de contexto KV en FP32 (-ctk f32 -ctv f32 segun el ejemplo).
- GPU recomendadas: la card no indica modelos concretos; el ejemplo de compilacion activa GGML_CUDA y descarga todas las capas con -ngl 99. Existe opcion para CPU con -ngl 0.
- GPU consumer: no confirmado por la card; por tamano de fichero (5,18 GB) es plausible en tarjetas de 8 GB o mas, pero el fabricante no lo verifica.
- Metal (Apple): la card indica explicitamente que no hay resultados de test en Metal.
- Despliegue: exclusivamente mediante la rama lingdt de XylolabsInc/llama.cpp, compilando los objetivos llama-lingdt y llama-server. El ejemplo usa NVIDIA_TF32_OVERRIDE=0, --no-op-offload, --no-repack y -fa off, por lo que no debe asumirse compatibilidad con llama.cpp oficial ni con Ollama o vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada; la card remite a BENCHMARKS.md.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento (error single / multi) |
|---|---|---|---|---|---|
| Xylolabs LingDT-Decision-Fast-1.1-GGUF | 7.909.123.619 | 1024 tokens configurados | Apache 2.0 | GGUF, 5,178 GB | 1,61 % / 2,28 % |
| antdigital-ai LingDT-Decision-Fast-1.1-GGUF (Q4_K_M) | 7.909.123.619 (base) | no disponible | Apache 2.0 | GGUF, 5,178 GB | 2,37 % / 3,28 % |
| antdigital-ai LingDT-Decision-Fast-1.1 (pesos BF16, referencia) | 7.909.123.619 | no disponible | Apache 2.0 | BF16 | referencia |

No se han indicado en la informacion disponible otros modelos comparables de la misma tarea (decision y extraccion de fragmentos) aparte de las variantes del propio LingDT-Decision-Fast-1.1.

## Limitaciones y advertencias

- No es un modelo de chat ni de generacion libre: solo acepta las tareas single, multi y extract.
- Requiere una rama no oficial de llama.cpp (XylolabsInc, rama lingdt); el llama.cpp oficial carece de las cabezas de decision.
- Soporte linguistico limitado a ingles y chino.
- Riesgo de alucinacion y de extraccion incorrecta: la propia card reporta un 46 % de F1 por caracter sobre tickets anotados incluso con los pesos BF16 de referencia, por lo que la calidad en extraccion puede ser insuficiente para produccion en dominios exigentes.
- Las metricas publicadas miden fidelidad frente a la referencia BF16 en FP32, no exactitud frente a la respuesta correcta.
- Las peticiones del ejemplo estan pensadas para hasta 512 tokens; superar ese tamano obliga a reajustar -c, -b y -ub y puede degradar la precision numerica.
- El ejemplo recomienda desactivar TF32 y la cuantizacion del contexto KV (-ctk f32 -ctv f32, -fa off), lo que aumenta el consumo de memoria frente a configuraciones cuantizadas.
- Sin resultados de test en Metal; uso en Apple Silicon no verificado.
- Licencia Apache 2.0, igual que el original; se recomienda revisar NOTICE para atribuciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: validacion comunitaria inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Cuantizacion Q4_K_M oficial del modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1-GGUF
- Fork de llama.cpp con la rama lingdt: https://github.com/XylolabsInc/llama.cpp
- Fichero de pesos: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF/resolve/main/LingDT-Decision-Fast-1.1-5.18GB.gguf
- Metodologia de benchmarks: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF/blob/main/BENCHMARKS.md
- Datos numericos: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF/blob/main/LICENSE
- Avisos de atribucion: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF/blob/main/NOTICE
