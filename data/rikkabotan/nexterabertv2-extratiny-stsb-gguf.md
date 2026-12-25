# RikkaBotan/NexteraBERTv2-extratiny-stsb-gguf

## Resumen

NexteraBERTv2-extratiny-stsb-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-extratiny-stsb, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (tarea STS-B, similitud semantica de frases). Lo publica RikkaBotan, un investigador independiente japones, y el paquete incluye seis ficheros GGUF autocontenidos (pesos, hiperparametros, tokenizer y cabeza de clasificacion) generados con su propio runtime, NexteraBERTv2.cpp.

El modelo tiene 19.558.163 parametros (aproximadamente 19,6 M), lo que lo situa en la categoria "extratiny" de encoders, con un peso en disco que va de 78,0 MiB en F32 a 15,5 MiB en Q4_K_M. Su utilidad practica es servir inferencia en CPU sin PyTorch ni GPU, con un kernel int8 compartido por todos los tipos cuantizados, lo que reduce el coste de despliegue de tareas de similitud semantica y clasificacion en entornos con recursos limitados.

La relevancia de esta publicacion es doble: por un lado demuestra que la cuantizacion GGUF/ggml puede aplicarse con perdida practicamente nula respecto a fp32 en un encoder de este tamano (Spearman 91,74 en Q4_K_M frente a 91,76 en fp32); por otro, advierte de que estos ficheros no son compatibles con llama.cpp, ya que la arquitectura NexteraBERTv2 no esta soportada alli, y requieren su runtime especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (familia NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 19.558.163 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); tambien disponible el modelo base en PyTorch |

## Arquitectura y entrenamiento

Se trata de un encoder de la familia NexteraBERTv2, derivado por fine-tuning para clasificacion de secuencias a partir del checkpoint RikkaBotan/NexteraBERTv2-extratiny-stsb. La model card del repositorio GGUF no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se emplearon tecnicas de RLHF o DPO; tampoco se especifica la innovacion arquitectonica concreta que distingue a NexteraBERTv2 frente a un BERT clasico, mas alla de que los ficheros GGUF incluyen "la head del modelo" junto con pesos, hiperparametros y tokenizer.

En cuanto a la cuantizacion, solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y demas tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas multiples de 256 pesos y, en caso contrario, se aplica la regla de llama.cpp de usar el tipo uniforme mas cercano. El runtime C++ cuantiza ademas las activaciones de los tipos cuantizados a 8 bits.

## Capacidades

- Clasificacion de secuencias de texto (pipeline text-classification), en concreto evaluacion de similitud semantica de frases (corpus STS-B).
- Inferencia en CPU sin dependencias de PyTorch mediante el runtime C++ NexteraBERTv2.cpp (binario `nexterabertv2-cli` o su binding de Python).
- Carga a traves de `huggingface_hub.hf_hub_download` y del modulo `nexterabertv2_cpp`, con la que se obtienen los logits de una o dos frases.
- Ejecucion de todos los tipos cuantizados con el mismo kernel int8, lo que iguala la velocidad entre Q8_0, Q6_K, Q5_K_M y Q4_K_M.
- Devolucion de logits compatibles con la comparacion de pares de frases ("first sentence", "second sentence").
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes ni multimodalidad.
- Multilingue: no; solo ingles.

## Casos de uso

- Deduplicacion de corpus y deteccion de casi duplicados: el modelo puntua pares de frases y permite filtrar documentos solapados en pipelines de ingesta; al ser un encoder de ~19,6 M de parametros en Q4_K_M (15,5 MiB) se puede ejecutar en cualquier CPU sin GPU.
- Busqueda semantica ligera en entornos edge: para indexar y consultar catalogos pequenos o medianos con requisitos de memoria minimos, dado que el modelo cabe en decenas de MiB de RAM.
- Clasificacion de tickets o comentarios en aplicaciones de escritorio: el runtime `nexterabertv2-cli` se puede integrar como subproceso local sin servicio externo ni dependencias de PyTorch.
- Evaluacion de calidad de traducciones y parafrasis: uso de la cabeza de clasificacion bajo el esquema STS-B para comparar frases originales y reescritas en productos de documentacion en ingles.
- Servido en contenedores pequenos: con un fichero de 15,5 MiB Q4_K_M, la imagen Docker que lo embebe sigue siendo muy pequena, lo que encaja en funciones serverless con cold start reducido.
- Re-ranking en recuperacion de informacion: usar los logits del par consulta-documento como puntuacion de segundo nivel tras un retriever lexical.
- Experimentacion academica y prototipado: permite reproducir los resultados de STS-B en equipos de sobremesa (Core Ultra 7 265K, 18 threads), con aceleracion de 2,3x a 5,0x frente a PyTorch fp32 segun los datos del autor.

## Benchmarks y rendimiento

El autor publica una comparativa de fidelidad frente al modelo fp32 (500 ejemplos de validacion, posiciones enmascaradas), con puntuacion Spearman y similitud coseno con fp32 (la puntuacion se multiplica por 100, salvo la coseno):

| Fichero | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 91,76 | - |
| F32 | 91,76 | 1,0000 |
| F16 | 91,76 | 1,0000 |
| Q8_0 | 91,77 | 1,0000 |
| Q6_K | 91,79 | 0,9999 |
| Q5_K_M | 91,80 | 0,9998 |
| Q4_K_M | 91,74 | 0,9994 |

En rendimiento, la latencia de una secuencia en CPU (Core Ultra 7 265K, 18 hilos) indica que Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 (2,0x a 3,5x con batch de 8). Todos los tipos cuantizados van a la misma velocidad, porque comparten el kernel int8, y solo cambian en tamano y precision. No se han publicado resultados de benchmarks externos como MMLU, HumanEval o GSM8K, que ademas no aplican a un encoder de clasificacion.

## Requisitos de hardware

- VRAM: ninguna en el modo previsto; la inferencia es en CPU con el runtime C++ (binario `nexterabertv2-cli` o binding Python).
- RAM estimada: en el orden del tamano del fichero (78,0 MiB en F32, 40,9 MiB en F16, 23,6 MiB en Q8_0, 19,5 MiB en Q6_K, 17,4 MiB en Q5_K_M y 15,5 MiB en Q4_K_M) mas el overhead del proceso.
- GPU recomendadas: no aplica; el autor no menciona soporte CUDA ni GPU.
- Consumidor: cabe en cualquier CPU contemporanea y en maquinas con poca RAM; no necesita GPU dedicada.
- Opciones de despliegue: NexteraBERTv2.cpp (CLI y binding de Python), o `python/nexterabert_v2_gguf.py` para cargar los pesos descuantizados en PyTorch. No es compatible con `llama-server` ni `llama-embedding` de llama.cpp.
- Latencia y throughput: cifras publicadas solo en forma de ratios relativos a PyTorch fp32 (2,3x-5,0x en una secuencia y 2,0x-3,5x en batch de 8, en un Core Ultra 7 265K con 18 hilos); no se publica una latencia absoluta en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-extratiny-stsb-gguf | 19,6 M | no disponible | GGUF (runtime propio) | MIT | Cuantizado, solo CPU, no compatible con llama.cpp |
| RikkaBotan/NexteraBERTv2-extratiny-stsb | 19,6 M (mismo modelo base) | no disponible | PyTorch | MIT | Version sin cuantizar; misma precision (Spearman 91,76) |
| Otros encoders BERT extratiny/tiny de la comunidad | no disponible | no disponible | safetensors / GGUF | variable | No se aportan datos comparables en la informacion disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no se establece una comparativa numerica adicional.

## Limitaciones y advertencias

- Idioma: solo ingles; no se declara soporte de castellano ni de otros idiomas.
- Aplicabilidad: es un encoder de clasificacion, no un modelo generativo; no se debe usar para generacion de texto, resumen ni dialogos.
- Incompatibilidad de runtime: los ficheros GGUF no cargan en `llama-server` ni `llama-embedding` de llama.cpp; el autor lo advierte explicitamente y requiere NexteraBERTv2.cpp.
- Licencia MIT: permite uso comercial y modificaciones, pero se debe conservar el aviso de copyright; la model card remite a la ficha del modelo base para la explicacion de los terminos.
- Riesgo de sesgo y alucinacion: no se han publicado evaluaciones de sesgo ni de robustez; al ser un encoder de similitud, sus puntuaciones pueden heredar sesgos del corpus STS-B y del preentrenamiento.
- Precision: Q4_K_M degrada ligeramente (Spearman 91,74 frente a 91,76; coseno 0,9994), degradacion pequena pero documentada.
- Longitud de contexto: no figura en los metadatos ni en la model card; conviene validarla empíricamente antes de usarlo con secuencias largas.
- Mantenimiento: el proyecto lo mantiene un autor independiente con un runtime propio; la interoperabilidad con el ecosistema de inferencia estandar es reducida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-stsb-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-stsb
- Runtime C++ (codigo, Python y grafico de latencia): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Twitter del autor: https://twitter.com/peony__snow
