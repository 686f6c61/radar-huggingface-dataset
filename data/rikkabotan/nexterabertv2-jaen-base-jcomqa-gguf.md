# RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa-gguf

## Resumen

NexteraBERTv2-JaEn-base-jcomqa-gguf es la version cuantizada en formato GGUF del modelo encoder RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa, un modelo de clasificacion de texto y respuesta a preguntas de opcion multiple (multiple choice) afinado para japones e ingles. Lo publica RikkaBotan, investigador independiente japones, y deriva de la arquitectura propia NexteraBERTv2, un encoder de tipo transformer con atencion bidireccional orientado a tareas de comprension en lugar de generacion.

El repositorio ofrece seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van de 633,5 MiB a 112,4 MiB, cada una autocontenida con pesos, hiperparametros, tokenizer y cabeza de clasificacion. La relevancia practica esta en el runtime C++ asociado, NexteraBERTv2.cpp: los archivos usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero llama.cpp no reconoce esta arquitectura, por lo que se ejecutan en CPU con un kernel int8 propio sin necesidad de PyTorch. Con 1301 descargas, el modelo cubre el caso de uso de inferencia de un modelo de opcion multiple en japones e ingles en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional (NexteraBERTv2) con cabeza de clasificacion multiple choice |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor propio compatible con ggml/llama.cpp en formato, no en runtime) |
| Tamano del repositorio | 1,6 GB |
| Tipo de archivo por variante | F32: 633,5 MiB; F16: 320,8 MiB; Q8_0: 174,2 MiB; Q6_K: 142,5 MiB; Q5_K_M: 127,0 MiB; Q4_K_M: 112,4 MiB |
| Tarea (pipeline) | text-classification |
| Modelo base | RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa |

## Arquitectura y entrenamiento

NexteraBERTv2 es un encoder transformer con atencion bidireccional, disenado para tareas de comprension (clasificacion y seleccion entre opciones) en lugar de decodificacion autoregresiva. El modelo base RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa fue afinado especificamente como modelo de opcion multiple (jcomqa, probablemente un dataset de comprension lectora o preguntas-respuestas en japones e ingles). La ficha no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, datos que se heredan del modelo base cuyas caracteristicas completas no se han proporcionado.

La innovacion tecnica de este repositorio es el proceso de cuantizacion: solo los pesos bidimensionales de las capas lineales y la matriz de embeddings se cuantizan, mientras que las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Las cuantizaciones de tipo K (Q6_K, Q5_K_M, Q4_K_M) siguen la regla de llama.cpp de requerir filas de un multiplo de 256 pesos; el resto de filas usan el tipo uniforme mas cercano. El runtime C++ ademas cuantiza las activaciones a 8 bits. Segun la model card, frente al modelo fp32, Q8_0 se mantiene dentro de 0,4 puntos de precision y Q4_K_M dentro de 1,3 puntos. La concordancia medida sobre 500 ejemplos de validacion es del 99,80 % (Q8_0), 99,60 % (Q6_K), 99,40 % (Q5_K_M) y 99,00 % (Q4_K_M), con similitud coseno entre 0,9999 y 0,9978.

## Capacidades

- Clasificacion de texto y respuesta a preguntas de opcion multiple: el metodo `choose` devuelve probabilidades sobre una lista de opciones.
- Comprension bidireccional de contexto en japones e ingles.
- Extraccion de representaciones (uso como encoder), segun la etiqueta `encoder` del modelo.
- No genera texto libre: no es un modelo causal ni tiene modo de razonamiento o etiquetas think.
- No soporta tool calling, function calling ni ejecucion de agentes.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Inferencia en CPU con kernel int8 en el runtime propio NexteraBERTv2.cpp.

## Casos de uso

- Resolucion de examenes y cuestionarios de opcion multiple en japones e ingles: el modelo recibe una pregunta y una lista de candidatas y devuelve distribucion de probabilidad; su reducido tamano (112-174 MiB en Q4/Q8) permite desplegarlo en servidores sin GPU.
- Sistemas de evaluacion automatica educativa: clasificacion de respuestas de estudiantes frente a opciones correctas con baja latencia en CPU.
- Filtrado y enrutado de contenido en japones e ingles: uso del encoder para clasificar entradas en categorias predefinidas en pipelines de procesamiento previo.
- Clasificacion documental en entornos embebidos o edge: el runtime C++ sin PyTorch corre en CPU con 18 hilos y latencia competitiva frente a PyTorch fp32, apropiado para despliegues sin aceleradores.
- Investigacion en NLP japones: base para afinar tareas de comprension lectora con el modelo original en PyTorch o para validar cuantizaciones en analisis de sensibilidad.
- Validacion de tecnicas de cuantizacion: el repositorio aporta metricas de concordancia y coseno por tipo de cuantizacion, util como referencia para otros experimentos con GGUF y kernels int8.
- Moderacion o deteccion de intenciones en chat: clasificacion de mensajes de usuario en categorias fijas, con carga de 112 MiB en Q4_K_M y coste computacional reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de fidelidad frente al modelo fp32 (concordancia sobre 500 ejemplos de validacion):

| Tipo | Concordancia con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,80 | 0,9999 |
| Q6_K | 99,60 | 0,9998 |
| Q5_K_M | 99,40 | 0,9988 |
| Q4_K_M | 99,00 | 0,9978 |

Sobre velocidad, la model card indica que, en una CPU Core Ultra 7 265K con 18 hilos, Q4_K_M con el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 en una secuencia (2,0-3,5 veces para un lote de 8). Todos los tipos cuantizados corren a la misma velocidad al compartir kernel int8; el tipo solo afecta a tamano y precision.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo esta disenado para ejecucion en CPU. Tamanos en disco/memoria por variante: 112,4 MiB (Q4_K_M), 127,0 MiB (Q5_K_M), 142,5 MiB (Q6_K), 174,2 MiB (Q8_0), 320,8 MiB (F16), 633,5 MiB (F32).
- GPU recomendadas: no es necesario; no se documenta soporte GPU en el runtime C++.
- Cabe en cualquier CPU: el formato mas grande (F32) ocupa 633,5 MiB y se ejecuta con el runtime C++ de NexteraBERTv2.cpp.
- Opciones de despliegue: `nexterabertv2-cli` o el binding Python de NexteraBERTv2.cpp; tambien se puede cargar en PyTorch con `python/nexterabert_v2_gguf.py` (descuantizado, sin ganancia de velocidad). llama.cpp no soporta esta arquitectura, por lo que no carga en `llama-server` ni `llama-embedding`.
- Latencia y throughput: la ficha muestra graficas de latencia para modelos extratiny, small y base en ingles; Q4_K_M es 2,3-5,0 veces mas rapido que PyTorch fp32 (2,0-3,5 veces con lote de 8) en Core Ultra 7 265K con 18 hilos. No se detallan valores absolutos en ms.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables en la misma categoria (BERT japones/ingles cuantizado con runtime C++ propio) con metricas presentables.

## Limitaciones y advertencias

- No es un modelo generativo: solo tareas de clasificacion y multiple choice; no sirve para generacion de texto, razonamiento dialógico ni tool calling.
- Longitud de contexto no documentada; probablemente limitada a la de BERT base, un dato que el lector debe verificar en el modelo base.
- Cobertura idiomatica restringida a japones e ingles; rendimiento en otros idiomas no disponible.
- Licencia CC-BY-SA-4.0: las obras derivadas deben compartirse con la misma licencia y atribucion, lo que puede condicionar el uso comercial de productos que incorporen el modelo.
- Riesgo de alucinacion no evaluado en la informacion disponible; en tareas clasificatorias los errores se manifiestan como probabilidades mal calibradas sobre las opciones.
- Los archivos GGUF no son compatibles con llama.cpp ni con los runtimes estandar; es necesario compilar NexteraBERTv2.cpp especificamente.
- El runtime C++ cuantiza las activaciones a 8 bits, lo que introduce una perdida adicional de precision respecto a la cuantizacion solo en pesos (medida en la tabla de concordancia).
- Sesgos: no se documentan analisis de sesgos; el modelo radica en un dataset de opcion multiple (jcomqa) y puede fallar fuera de esa distribucion.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa
- Repositorio del runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
