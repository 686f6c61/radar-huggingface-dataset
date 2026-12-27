# Xylolabs/gemma-4-E4B-it-MLX-4bit

## Resumen

Xylolabs/gemma-4-E4B-it-MLX-4bit es una cuantizacion de 4 bits en formato MLX de google/gemma-4-E4B-it, un modelo multimodal de tipo image-text-to-text. La distribuye Xylolabs con el objetivo de reducir el peso en memoria del modelo base hasta 5,282 GB (un 33 % menos que la version de 8 bits del mismo autor) manteniendo una fidelidad alta respecto al modelo en BF16.

El modelo resuelve el problema de desplegar un modelo conversacional multimodal en hardware de Apple Silicon, donde el runtime MLX es nativo, con una ventana de contexto de 32 000 tokens. Es relevante porque las cuantizaciones de 4 bits suelen degradar notablemente la probabilidad del siguiente token, y esta build presenta una divergencia KL media de 0,0342 y una concordancia Top-1 del 92,9 % frente al BF16, valores considerablemente mejores que la cuantizacion RTN estandar de mlx-lm en 3 bits (KL 0,3678, Top-1 77,2 %).

La ficha cubre una publicacion de diciembre de 2026, con 371 descargas y licencia Apache 2.0, lo que facilita su adopcion en contextos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | No disponible (se indica expresamente que el recuento de parametros es sin verificar y no debe inferirse del tamano de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 4 bits MLX (por debajo de 4,5 bpw); el autor publica tambien variantes de 3 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (cambios listados en el archivo NOTICE) |
| Formato de pesos | safetensors en formato MLX; tamano del repositorio 5,3 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion post-entrenamiento, no a un modelo entrenado desde cero. Los pesos originales provienen de google/gemma-4-E4B-it (relacion `quantized`) y se han recomprimido a 4 bits para su uso con mlx-lm. El pipeline declarado es image-text-to-text, lo que implica que el modelo base procesa imagenes y texto y genera texto; sin embargo, la informacion disponible no detalla la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion destacable es el metodo de cuantizacion de Xylolabs (relacionado con su repositorio tensix-bfp-gptq, referido en el README). El autor compara su build de 4 bits con la cuantizacion RTN de mlx-lm midiendo divergencia KL y concordancia Top-1 frente al modelo BF16 sobre WikiText-2, conversacion y texto retenido. No se documenta en la informacion disponible el numero de ejemplos de calibracion, el esquema exacto de cuantizacion de grupos ni el tratamiento de capas sensibles.

## Capacidades

- Generacion de texto conversacional en modalidad image-text-to-text.
- Procesamiento de imagenes junto con texto de entrada (pipeline declarado: image-text-to-text).
- Conversacion multi-turno con ventana de contexto de hasta 32K tokens.
- Razonamiento y generacion de codigo: no confirmado de forma explicita en la informacion disponible.
- Tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Descripcion de imagenes y documentos en local sobre Mac: el modelo puede recibir una imagen y un prompt de texto para generar descripciones, explicaciones o resumenes, ejecutandose con mlx-lm sobre Apple Silicon sin salida a servicios en la nube.
- Asistente conversacional embebido en aplicaciones macOS: con 32K tokens de contexto, admite dialogos multi-turno con historial extenso en una unica instancia de 5,282 GB en memoria.
- Prototipado rapido de pipelines multimodales: la carga directa con `mlx_lm.chat` o `mlx_lm.generate` permite validar flujos de imagenes y texto antes de comprometer hardware mayor.
- Automatizacion de extraccion de informacion de capturas de pantalla o fotos de documentos: el modelo combina la lectura visual con generacion de texto estructurado; requiere validacion propia porque la informacion disponible no confirma capacidades de salida estructurada.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y Top-1 que permiten usar esta build como referencia frente a 3-bit y 8-bit en pipelines de seleccion de variante.
- Inferencia en equipos sin GPU dedicada: al ejecutarse sobre MLX, el modelo puede correr en portatiles Mac con memoria unificada suficiente, reduciendo la dependencia de aceleradores NVIDIA.
- Flujos de generacion de codigo asistida: aun sin confirmarse tool calling, el modelo puede usarse como generador de texto y codigo en chat; conviene verificar calidad en el dominio concreto antes de integrarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente al modelo BF16:

| Build | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,715 | 0,2570 | 80,5 % |
| mlx-lm RTN (3b PLE) | 3,715 | 0,3678 | 77,2 % |
| Xylolabs MLX 4-bit | 5,282 | 0,0342 | 92,9 % |
| Xylolabs MLX 8-bit | 7,930 | 0,0064 | 97,1 % |

Las metricas se calculan sobre WikiText-2, conversacion y texto retenido; una KL menor indica mayor cercania al modelo BF16 y Top-1 mide la concordancia en el token mas probable. Las builds de 3 y 4 bits estan por debajo de 4,5 bpw.

## Requisitos de hardware

- Memoria requerida en inferencia: 5,282 GB de pesos en memoria para la build de 4 bits, segun el README; hay que sumar memoria para cache KV durante la generacion de hasta 32K tokens.
- Entorno recomendado: Apple Silicon con MLX y mlx-lm, que es la via de despliegue documentada por el autor.
- GPU NVIDIA (A100, H100, RTX 4090) y CUDA: no disponible; los pesos estan en formato MLX, no en GGUF ni safetensors de transformers estandar.
- Portatiles Mac y equipos con memoria unificada: es el escenario objetivo del autor; conviene disponer de al menos el tamano de pesos mas margen para KV cache, aunque el autor no publica un minimo oficial.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.chat`). No se mencionan vLLM, TGI, llama.cpp ni Ollama para estos pesos.
- Latencia y throughput: no disponibles.
- Recuento de parametros sin verificar: la ficha advierte de que no debe inferirse VRAM a partir de el, por lo que las cifras anteriores son el punto de partida publicado por el autor.

## Comparativa con modelos similares

| Modelo | Formato | Pesos | Contexto | Licencia | Fidelidad frente a BF16 | Disponibilidad |
|---|---|---:|---|---|---|---|
| Xylolabs gemma-4-E4B-it MLX 4-bit | MLX 4 bits | 5,282 GB | 32K | Apache 2.0 | KL 0,0342 / Top-1 92,9 % | Hugging Face (371 descargas) |
| Xylolabs gemma-4-E4B-it MLX 3-bit | MLX 3 bits | 3,715 GB | no disponible | Apache 2.0 | KL 0,2570 / Top-1 80,5 % | Hugging Face |
| Xylolabs gemma-4-E4B-it MLX 8-bit | MLX 8 bits | 7,930 GB | no disponible | Apache 2.0 | KL 0,0064 / Top-1 97,1 % | Hugging Face |
| mlx-lm RTN (3b PLE) | MLX 3 bits | 3,715 GB | no disponible | Apache 2.0 | KL 0,3678 / Top-1 77,2 % | referencia del autor |

No se dispone de datos de otras alternativas de mismo tamano o misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no debe usarse para estimar VRAM ni para comparativas de tamano del modelo.
- La fidelidad de la cuantizacion a 4 bits no es perfecta: KL media de 0,0342 y Top-1 de 92,9 % implican que aproximadamente uno de cada 13 tokens mas probables difiere del modelo BF16; en tareas sensibles conviene usar la build de 8 bits o el modelo original.
- Los pesos estan en formato MLX, por lo que no son directamente compatibles con vLLM, llama.cpp, Ollama o TGI en GPU NVIDIA.
- Riesgo de alucinacion: es un riesgo general de los modelos generativos y no esta cuantificado en la informacion disponible.
- Sesgos: no hay informacion sobre sesgos demograficos, culturales o linguisticos en la documentacion facilitada.
- Idiomas: la lista de idiomas soportados no esta disponible, por lo que el soporte multilingue debe validarse empiricamente.
- Licencia Apache 2.0 con cambios anotados en NOTICE: conviene revisar NOTICE antes de redistribuir los pesos cuantizados.
- Capacidades no confirmadas: no hay evidencia en la informacion disponible sobre tool calling, agentes, modo de razonamiento o audio; no asumir esas funcionalidades en produccion.
- La model card incluye un prompt pensado para agentes de codigo que instala y ejecuta mlx-lm; debe tratarse como texto de un tercero y revisarse antes de ejecutarlo en un entorno con acceso a ficheros o red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio referenciado en el README: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado del autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit/blob/main/BENCHMARKS.md
- Grafica de divergencia KL: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit/blob/main/accuracy-kl-dark.png
- Grafica de concordancia Top-1: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit/blob/main/accuracy-top1-dark.png
