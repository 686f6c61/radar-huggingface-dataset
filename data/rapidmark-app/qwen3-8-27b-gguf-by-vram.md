# rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM

## Resumen

Qwen3.8-27B-GGUF-by-VRAM es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B, producida por el usuario rapidmark-app y publicada bajo licencia Apache 2.0. Su caracteristica diferencial es que los ficheros no se organizan por tipo de cuantizacion estandar, sino por la VRAM disponible en la tarjeta grafica y la longitud de contexto deseada: se ofrecen variantes desde 12 GB hasta 32 GB de VRAM, con contextos de 32.768 a 262.144 tokens. La mezcla de niveles de cuantizacion se hace tensor por tensor para llenar la memoria con pesos y contexto, dejando 1 GB libre para el programa y la pantalla.

El modelo base es multimodal (pipeline image-text-to-text) y conversacional, con 27.000 millones de parametros segun la denominacion del repositorio. El repo pesa 42,0 GB y contiene 12 ficheros GGUF distintos, cada uno acompanado de mediciones de divergencia KL y coincidencia de token superior frente al modelo original en precision completa.

Es relevante para desarrolladores que despliegan modelos locales en hardware consumer o estaciones de trabajo con GPU de 12 a 32 GB: la tabla de seleccion elimina la necesidad de calcular manualmente si una cuantizacion cabe junto con el contexto en un presupuesto de memoria concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen/Qwen3.8-27B, multimodal image-text-to-text) |
| Parametros totales | 27.000 millones (segun la denominacion del modelo base; recuento no verificado) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | Hasta 262.144 tokens en las variantes de mayor VRAM (32.768, 65.536, 131.072 y 262.144 segun fichero) |
| Tipos de cuantizacion | GGUF: IQ2_M, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, con mezcla por tensor (entre 3,29 y 8,50 bits por peso) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La informacion disponible solo describe la cuantizacion, no la arquitectura del modelo base. Se sabe que Qwen/Qwen3.8-27B es un modelo multimodal de tipo imagen-texto a texto, cuantizado a GGUF mediante mezcla por tensor con tablas de importancia (imatrix), segun las etiquetas del repositorio. Los detalles de arquitectura interna, composicion del dataset de entrenamiento, numero de tokens y proceso de alineacion (RLHF, DPO u otros) del modelo base no se especifican en la ficha proporcionada.

La innovacion del trabajo de rapidmark-app es el metodo de cuantizacion orientado a presupuesto de VRAM: para cada combinacion de tarjeta (12, 16, 20, 24 o 32 GB) y contexto (32k a 256k), se seleccionan tipos de cuantizacion por tensor y se cuantiza tambien la cache KV (q8 o q4) para que el conjunto quepa dejando 1 GB libre. El autor publica divergencia KL y porcentaje de coincidencia del token superior frente al modelo a precision completa, medidos sobre 51.000 tokens de WikiText-2 (conjunto de test no usado para generar los ficheros). La tabla de referencias indica que el estandar Q4_K_M de este modelo obtiene KL 0,0134 y 94,9 % de coincidencia, Q5_K_M 0,00449 y 97,0 %, y Q6_K 0,00212 y 97,9 %; las variantes de este repo oscilan entre KL 0,118 (IQ2_M, 85,3 %) y KL 0,000770 (Q8_0, 98,8 %).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), lo que permite entrada multimodal con imagenes.
- Contexto largo: hasta 262.144 tokens en las variantes de 24 y 32 GB con cache KV en q4 o q8.
- Compatibilidad con el ecosistema llama.cpp y con endpoints compatibles (etiqueta endpoints_compatible).
- Decodificacion especulativa con borrador MTP en llama.cpp (segun el ejemplo de ejecucion de la model card: `--spec-type draft-mtp`).
- Tool calling, agentes o capacidades de razonamiento especificas: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en PC con GPU de 12 GB: seleccionar `12GB_32k_q8` (10,48 GB, 3,29 bits por peso) permite ejecutar un modelo de 27B con 32.768 tokens de contexto en tarjetas como RTX 3060 12GB o RTX 4070, a cambio de una divergencia KL de 0,118 (85,3 % de coincidencia de token superior), aceptable para tareas conversacionales generales.
- Servidor de chat con API expuesta: el comando de ejemplo de la model card levanta un servidor HTTP en `http://localhost:8080` con interfaz de chat y API usando `llama-server`, adecuado para prototipos internos o asistentes personales.
- Analisis de documentos con contexto largo: la variante `24GB_256k_q4` (18,83 GB, KL 0,00378) permite procesar hasta 262.144 tokens en una GPU de 24 GB como la RTX 4090, util para resumir o consultar libros, expedientes o bases de codigo extensas.
- Procesos multimodales ligeros: al ser un pipeline image-text-to-text, permite integrar descripcion de imagenes o preguntas sobre imagenes dentro de una aplicacion local, aunque la calidad concreta en tareas de vision no esta documentada.
- Investigacion sobre cuantizacion: los 12 ficheros con metricas de KL y coincidencia de token forman un banco de pruebas para estudiar el compromiso entre bits por peso, memoria y fidelidad al modelo original en un modelo de 27B.
- Estaciones de trabajo con 32 GB de VRAM: `Q8_0` (27,05 GB, KL 0,000770, 98,8 % de coincidencia) ofrece casi la fidelidad del original en precisión completa para entornos donde la precision del texto generado es critica.
- Despliegue en entornos con memoria limitada que exigen contexto de 64k o 128k: las variantes de 16 GB (`16GB_64k_q4`, `16GB_128k_q4`) permiten mantener contextos largos con cache KV en q4 a costa de una KL de 0,0193 a 0,0363.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son de fidelidad de cuantizacion frente al modelo a precision completa, medidas sobre 51.000 tokens de WikiText-2 (test):

| Fichero | Tamano (GB) | Bits por peso | En uso (GB) | KL divergence | Coincidencia top token |
|---|---:|---:|---:|---:|---:|
| `12GB_32k_q8` / `12GB_64k_q4` | 10,48 | 3,29 | 10,7 / 10,8 | 0,118 | 85,3 % |
| `16GB_32k_q8` / `16GB_64k_q4` | 14,48 | 4,55 | 14,7 / 14,8 | 0,0193 | 93,9 % |
| `16GB_128k_q4` | 13,22 | 4,15 | 14,8 | 0,0363 | 91,6 % |
| `RM-Q4_K_M` | 16,44 | 5,17 | 17,8 / 18,0 | 0,0101 | 95,6 % |
| `24GB_64k_q8` | 21,35 | 6,71 | 22,7 | 0,00184 | 98,1 % |
| `24GB_128k_q8` / `24GB_256k_q4` | 18,83 | 5,92 | 22,5 / 22,9 | 0,00378 | 97,2 % |
| `Q8_0` | 27,05 | 8,50 | 30,7 | 0,000770 | 98,8 % |
| `32GB_256k_q8` | 22,58 | 7,10 | 30,9 | 0,00146 | 98,3 % |

Como referencia, mixes estandar del mismo modelo medidos igual: Q2_K (KL 0,147, 83,5 %), Q3_K_M (0,0486, 90,7 %), Q4_K_M (0,0134, 94,9 %), Q5_K_M (0,00449, 97,0 %) y Q6_K (0,00212, 97,9 %). Segun el autor, la cuantizacion de la cache KV anade una KL de 0,00039 a 0,0013 en q8 y de 0,0025 a 0,0047 en q4, sin crecer con la profundidad del contexto (peor caso medido a 262.144 tokens: 0,0014 y 0,0051).

## Requisitos de hardware

- VRAM: disenado explicitamente para GPU de 12, 16, 20, 24 y 32 GB, con 1 GB reservado para programa y pantalla. Los ficheros ocupan en tarjeta entre 10,7 GB (12GB_32k_q8) y 30,9 GB (32GB_256k_q8).
- La tabla de entrada de tokens del modelo (1,26 GB por fichero) se queda en memoria principal; el resto de los pesos va a la GPU.
- Cabe en GPU consumer: RTX 3060 12GB o RTX 4070 12GB (variantes de 12 GB); RTX 4060 Ti 16GB, RTX 4070 Ti Super o RTX 4080 (variantes de 16 GB); RTX 4090 24GB (variantes de 24 GB, hasta 262k de contexto); tarjetas de 32 GB (variantes de 32 GB). Las variantes de 20 GB no encajan exactamente en tarjetas consumer de esa capacidad pero sirven en GPU profesionales con 20 o 24 GB.
- GPU de datacenter: A100 40/80GB, H100 80GB y similares pueden ejecutar la variante Q8_0 con amplio margen y contexto maximo.
- Despliegue: llama.cpp (ejemplo oficial con `llama-server -hf ... -c <contexto> -np 1 -fitt 128 -ctk q8_0 -ctv q8_0 --spec-type draft-mtp`), Ollama y cualquier runtime GGUF con soporte de cache KV cuantizada. Es critico fijar el tipo de cache KV (q8 o q4) tal como indica el nombre del fichero: la cache en 16 bits, por defecto en llama.cpp y Ollama, consume 1,9 veces mas memoria que q8 y el fichero no cabra.
- Latencia y throughput: no disponibles de forma numerica; el autor indica que las mediciones de memoria "en uso" se hicieron con decodificacion especulativa y contexto a longitud completa, pero no publica tokens por segundo.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados de benchmarks ni datos de modelos alternativos comparables. Como referencia estructural, dentro del propio repositorio se pueden comparar las variantes entre si (vease la tabla de benchmarks); frente a otros modelos de ~27B no hay datos en la ficha.

## Limitaciones y advertencias

- Las variantes de 12 GB (IQ2_M, 3,29 bits por peso) presentan una divergencia KL de 0,118 y solo un 85,3 % de coincidencia con el token superior del modelo original: degradacion apreciable en tareas sensibles a precision.
- El autor advierte que las metricas KL y de coincidencia miden la cercania al original, no la calidad de las respuestas.
- Es obligatorio configurar el tipo de cache KV (q8 o q4) indicado en el nombre del fichero; con el valor por defecto de 16 bits el fichero no cabe en la GPU y se produce desbordamiento a memoria del sistema o error.
- El contexto debe elegirse lo mas corto posible para el caso de uso: un contexto mayor deja menos memoria para los pesos y puede no ajustarse.
- La etiqueta de recuento de 27B parametros no esta verificada y no debe usarse para inferir tamano de pesos o VRAM; las cifras fiables son las de la tabla de ficheros.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta y fue creado el mismo dia de la consulta (2026-12-29): no hay validacion de la comunidad ni historial de uso.
- La model card citada aparece truncada en el ejemplo de uso; no se dispone de la documentacion completa del autor.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del ingles sin pruebas propias.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; el modelo base Qwen/Qwen3.8-27B tambien se declara Apache 2.0 en este repo, pero no se ha verificado la licencia del modelo base de forma independiente.
- No hay datos publicados sobre sesgos, riesgo de alucinacion ni comportamiento en vision; al ser un modelo cuantizado de un base no documentado en esta ficha, esas advertencias quedan sin cuantificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fichero `12GB_32k_q8` (IQ2_M): https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM/blob/main/Qwen3.8-27B-IQ2_M-12GB_32k_q8.gguf
- Fichero `12GB_64k_q4` (IQ2_M): https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM/blob/main/Qwen3.8-27B-IQ2_M-12GB_64k_q4.gguf
- Fichero `16GB_32k_q8` (IQ4_XS): https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM/blob/main/Qwen3.8-27B-IQ4_XS-16GB_32k_q8.gguf
- Fichero `16GB_64k_q4` (IQ4_XS): https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM/blob/main/Qwen3.8-27B-IQ4_XS-16GB_64k_q4.gguf
- Fichero `16GB_128k_q4` (IQ3_M): https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM/blob/main/Qwen3.8-27B-IQ3_M-16GB_128k_q4.gguf
- Fichero `RM-Q4_K_M`: https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM/blob/main/Qwen3.8-27B-RM-Q4_K_M.gguf
- Fichero `24GB_64k_q8` (Q6_K): https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM/blob/main/Qwen3.8-27B-Q6_K-24GB_64k_q8.gguf
- Fichero `24GB_128k_q8` (Q5_K_M): https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM/blob/main/Qwen3.8-27B-Q5_K_M-24GB_128k_q8.gguf
- Fichero `24GB_256k_q4` (Q5_K_M): https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM/blob/main/Qwen3.8-27B-Q5_K_M-24GB_256k_q4.gguf
- Fichero `Q8_0`: https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM/blob/main/Qwen3.8-27B-Q8_0.gguf
- Fichero `32GB_256k_q8` (Q6_K): https://huggingface.co/rapidmark-app/Qwen3.8-27B-GGUF-by-VRAM/blob/main/Qwen3.8-27B-Q6_K-32GB_256k_q8.gguf
- Mediciones por fichero: `measurements/files.json` dentro del repositorio
