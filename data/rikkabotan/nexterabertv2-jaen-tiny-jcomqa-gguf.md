# RikkaBotan/NexteraBERTv2-JaEn-tiny-jcomqa-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-jcomqa-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-tiny-jcomqa, un encoder fine-tuneado para tareas de clasificacion de texto y eleccion multiple (multiple-choice) en japones e ingles. Lo publica el investigador independiente japones RikkaBotan, y su proposito es ofrecer una version compacta y portable del modelo base para entornos con recursos limitados o para despliegue offline.

El modelo emplea una arquitectura de encoder tipo BERT (familia NexteraBERTv2) con un head de clasificacion, y se distribuye en seis niveles de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que ocupan entre 204,6 MiB y 43,1 MiB. Su relevancia practica radica en que permite ejecutar un clasificador japones-ingles de eleccion multiple en CPU o GPUs modestas con perdidas de precision muy bajas (99,2-100 % de acuerdo con el modelo fp32).

Es importante senalar que los archivos usan el contenedor GGUF y los formatos de cuantizacion de ggml (los mismos que usa llama.cpp), pero llama.cpp no reconoce esta arquitectura: deben cargarse mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (familia NexteraBERTv2) con head de clasificacion multiple-choice |
| Parametros totales | no disponible (variante "tiny") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml, cuantizacion K-type y uniforme) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer orientado a clasificacion de texto, derivado de la familia NexteraBERTv2, con un head especifico para tareas de eleccion multiple (multiple-choice QA, como indica el sufijo "jcomqa"). El modelo base fue fine-tuneado y posteriormente cuantizado a GGUF mediante la herramienta NexteraBERTv2.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta release es el esquema de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y los tensores pequenos permanecen en float de 32 bits. Para los tipos K (Q6_K, Q5_K_M, Q4_K_M) se requiere que las filas sean multiplos de 256 pesos; el resto de filas usa el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada archivo GGUF es autocontenido: incluye pesos, hiperparametros, tokenizer y head del modelo.

## Capacidades

- Clasificacion de texto y tareas de eleccion multiple (multiple-choice QA) en japones e ingles.
- Inferencia sobre pares de frases o frases individuales (el tokenizer acepta una o dos sentencias).
- Ejecucion en CPU o GPU modesta gracias a los formatos cuantizados de 43-105 MiB.
- Carga mediante PyTorch tras descomprimir los pesos con `nexterabert_v2_gguf.load_model`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio (es un encoder de clasificacion).
- Capacidades multilingues limitadas a japones e ingles.

## Casos de uso

- Clasificacion de preguntas de opcion multiple en japones: el modelo evalua cada opcion frente al enunciado y devuelve logits para seleccionar la respuesta correcta, util en sistemas de evaluacion automatica o tutoria.
- Filtrado de contenido en foros y comentarios: dado un par de frases (post y etiqueta candidata), el modelo puntua la relevancia o categoria, ejecutandose en CPU con la cuantizacion Q4_K_M (43,1 MiB).
- Enrutamiento de consultas en chatbots japoneses: clasificar la intencion del usuario entre un conjunto cerrado de opciones antes de derivar a un modelo generativo mayor, reduciendo coste computacional.
- Analisis de pares de frases para deteccion de duplicados o similitud semantica en corpus japones-ingles, aprovechando la naturaleza encoder del modelo.
- Despliegue en dispositivos edge o entornos air-gapped: el archivo Q4_K_M de 43,1 MiB cabe en memoria de dispositivos con pocos recursos y no requiere conexion a red.
- Investigacion academica en NLP japones: como baseline cuantizado para comparar el impacto de la cuantizacion en tareas de eleccion multiple, con datos de acuerdo frente a fp32 ya publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente metricas de fidelidad de cuantizacion frente al modelo fp32 (500 ejemplos de validacion, posiciones enmascaradas para un encoder):

| Tipo de archivo | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,80 | 1,0000 |
| Q6_K | 99,80 | 1,0000 |
| Q5_K_M | 99,40 | 0,9966 |
| Q4_K_M | 99,20 | 0,9985 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 43,1 MiB (Q4_K_M) y 204,6 MiB (F32) solo para los pesos; el overhead de PyTorch y del runtime anade varios cientos de MiB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el modelo es demasiado pequeno para justificar A100/H100.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: no es compatible con llama.cpp, llama-server ni llama-embedding; debe cargarse con `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime a PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jcomqa-gguf | no disponible ("tiny") | no disponible | cc-by-sa-4.0 | GGUF cuantizado, carga via NexteraBERTv2.cpp |
| Modelo base NexteraBERTv2-JaEn-tiny-jcomqa | no disponible ("tiny") | no disponible | cc-by-sa-4.0 | Pesos PyTorch en Hugging Face |
| Alternativas BERT japones-ingles | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es compatible con llama.cpp ni con las herramientas estandar del ecosistema GGUF (llama-server, llama-embedding); requiere el script especifico de NexteraBERTv2.cpp.
- Solo soporta japones e ingles; no hay soporte para castellano ni otros idiomas.
- Es un encoder de clasificacion, no un modelo generativo: no puede usarse para chat, generacion de codigo ni razonamiento abierto.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si riesgo de clasificaciones erroneas en dominios fuera de la distribucion de entrenamiento (no se documenta el dataset).
- La licencia cc-by-sa-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- No se documentan sesgos conocidos, longitud de contexto ni datos de entrenamiento; cualquier uso en produccion deberia validarse empiricamente.
- El autor es un investigador independiente y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcomqa-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcomqa
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Twitter del autor: https://twitter.com/peony__snow
