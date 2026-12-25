# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-jcomqa-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa, un encoder bifuncional japones-ingles ajustado para tareas de eleccion multiple (multiple-choice / QA). Lo publica el investigador independiente RikkaBotan (Rikka-Botan en GitHub), que mantiene la arquitectura propia NexteraBERTv2 y su runtime en C++ independiente de llama.cpp.

El modelo resuelve el problema de clasificar y puntuar opciones candidatas (por ejemplo, respuestas a una pregunta) sin necesidad de PyTorch en produccion: el runtime NexteraBERTv2.cpp ejecuta los tipos cuantizados sobre un kernel int8 en CPU. Cada archivo GGUF es autocontenido (pesos, hiperparametros, tokenizador y cabeza del modelo), con tamanos que van de 24,4 MiB (Q4_K_M) a 126,0 MiB (F32).

Es relevante porque demuestra una via de despliegue ligera para encoders: los pesos cuantizados mantienen una concordancia del 98,8-100 % frente a fp32 y el runtime C++ es entre 2,3x y 5,0x mas rapido que PyTorch fp32 en un Core Ultra 7 265K. La advertencia clave es que los archivos no cargan en `llama-server` ni `llama-embedding`, porque llama.cpp no reconoce esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (familia NexteraBERTv2) con cabeza de eleccion multiple |
| Parametros totales | no disponible (variante "extratiny"; el repo ocupa 0,3 GB con todos los formatos) |
| Parametros activos | No es MoE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor GGUF con cuantizacion ggml, pesos autocontenidos) |

Tabla de archivos publicados:

| Archivo | Tipo | Peso | Tamano |
|---|---|---|---|
| ...-F32.gguf | F32 | sin cuantizar | 126,0 MiB |
| ...-F16.gguf | F16 | media precision | 66,2 MiB |
| ...-Q8_0.gguf | Q8_0 | 8 bits | 38,2 MiB |
| ...-Q6_K.gguf | Q6_K | 6 bits | 31,4 MiB |
| ...-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 27,8 MiB |
| ...-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 24,4 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder de la familia NexteraBERTv2, ajustado como modelo de eleccion multiple (pipeline `text-classification`, variante jcomqa). La card indica que solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y los tensores pequenos permanecen en float32. Los tipos K requieren filas con un numero de pesos multiplo de 256; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se documenta la relacion con el modelo original (base_model con `base_model_relation: quantized`): la cuantizacion no modifica los terminos de la licencia. Como innovacion tecnica destacable, el runtime C++ de NexteraBERTv2.cpp cuantiza tambien las activaciones de los tipos cuantizados a 8 bits y todos los tipos cuantizados comparten el mismo kernel int8.

## Capacidades

- Clasificacion de texto y eleccion multiple: la API `choose("question", ["opcion1", "opcion2", ...])` devuelve probabilidades sobre las opciones candidatas.
- Puntuacion de respuestas a preguntas (QA) en japones e ingles.
- Inferencia en CPU sin PyTorch mediante `nexterabertv2-cli` o su binding de Python.
- Funciona con pesos autocontenidos: tokenizador, hiperparametros y cabeza incluidos en cada archivo GGUF.
- No se mencionan capacidades de generacion de texto libre, tool calling, agentes, vision ni audio.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Puntuacion de respuestas en QA: dado un enunciado y varias respuestas candidatas, el modelo devuelve la distribucion de probabilidad entre ellas con `model.choose`, adecuado para reordenar resultados de un buscador o de un sistema de preguntas frecuentes.
- Clasificacion de intenciones en chatbots: usar las opciones candidatas como posibles intenciones y seleccionar la de mayor probabilidad en un pipeline de atencion al cliente, con inferencia en CPU sin dependencias de PyTorch.
- Filtrado previo de candidatos en generacion aumentada por recuperacion (RAG): puntuar pasajes o respuestas candidatas antes de pasarlos a un LLM generativo, reduciendo coste computacional en el servidor.
- Evaluacion automatica de examenes de opcion multiple: el modelo puntua alternativas en japones e ingles, util para plataformas de evaluacion de idiomas.
- Despliegue en entornos con recursos limitados: con archivos de 24,4-38,2 MiB, cabe en servidores sin GPU, contenedores ligeros o dispositivos con poca memoria, usando el runtime int8 en CPU.
- Integracion en herramientas de linea de comandos o scripts de analisis: `nexterabertv2-cli` permite invocar la clasificacion desde shell sin cargar un entorno de PyTorch.
- Preprocesado de conjuntos de datos bilingues: clasificar y etiquetar entradas en japonés e ingles en lote (la card reporta 2,0x a 3,5x de aceleracion frente a PyTorch con batch de 8).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La card si publica una evaluacion de la precision de la cuantizacion frente al modelo fp32, de cuantizar y ejecutar en el mismo modelo PyTorch (500 ejemplos de validacion):

| Tipo | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,60 | 0,9998 |
| Q6_K | 98,80 | 0,9945 |
| Q5_K_M | 99,20 | 0,9873 |
| Q4_K_M | 98,80 | 0,9768 |

Segun la card, con la cuantizacion de activaciones a 8 bits del runtime C++, Q8_0 se mantuvo a 0,4 puntos de fp32 y Q4_K_M a 1,3 puntos. En velocidad, Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que PyTorch fp32 (frente a 2,0x-3,5x con batch de 8), medido en un Core Ultra 7 265K con 18 hilos sobre los encoders extratiny, small y base en ingles.

## Requisitos de hardware

- VRAM: innecesaria; el runtime NexteraBERTv2.cpp ejecuta en CPU. El archivo mayor (F32) ocupa 126,0 MiB y el mas pequeno (Q4_K_M) 24,4 MiB.
- GPU recomendadas: no disponible; la documentacion describe ejecucion en CPU.
- Cabe en consumer GPU: no aplica segun la informacion disponible; cabe en cualquier CPU con varios cientos de MiB de RAM.
- Opciones de despliegue: `nexterabertv2-cli` (CLI C++), binding de Python `nexterabertv2_cpp`, o `python/nexterabert_v2_gguf.py` para cargar los pesos de-cuantizados en PyTorch. No compatible con vLLM, llama.cpp, `llama-server`, `llama-embedding`, Ollama ni TGI, segun la card.
- Latencia y throughput: un diagrama de la card muestra latencia por secuencia en CPU (Core Ultra 7 265K, 18 hilos) para encoders extratiny/small/base; no se dan numeros absolutos en el texto. Todos los tipos cuantizados corren a la misma velocidad porque comparten kernel int8.
- Compilacion: `cmake -B build && cmake --build build --config Release -j`.

## Comparativa con modelos similares

No hay datos de benchmarks en la informacion disponible para comparar el rendimiento con alternativas. La comparativa disponible se limita a datos de plataforma frente al propio modelo base en PyTorch y frente a los modelos encoders extratiny/small/base de la misma familia:

| Modelo | Variante | Tamano en disco | Runtime | Compatible con llama.cpp |
|---|---|---|---|---|
| Este repo (F32) | extratiny | 126,0 MiB | NexteraBERTv2.cpp / PyTorch | No |
| Este repo (Q4_K_M) | extratiny | 24,4 MiB | NexteraBERTv2.cpp (CPU, int8) | No |
| Modelo base RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa | extratiny | no disponible | PyTorch | No disponible |

Alternativas de mismo tamano o misma tarea (encoders BERT multilingues/ja-en para clasificacion y eleccion multiple) no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con el ecosistema llama.cpp: los archivos usan el contenedor GGUF y la cuantizacion de ggml, pero llama.cpp no conoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. Depende del runtime propio NexteraBERTv2.cpp.
- Es un modelo de clasificacion/eleccion multiple, no un modelo generativo; no debe esperarse generacion de texto libre.
- Idiomas limitados a japones e ingles; el rendimiento fuera de estos idiomas no esta documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al puntuar opciones candidatas, la salida refleja las opciones proporcionadas y puede ser sensible a la formulacion de la pregunta.
- Sesgos: no se documentan analisis de sesgos ni de composicion del dataset de entrenamiento.
- Licencia cc-by-sa-4.0: se mantiene al cuantizar; requiere atribucion y compartir la obra derivada bajo la misma licencia, lo que condiciona el uso comercial. La card remite a la del modelo base para detalles.
- Prestaciones dependientes de CPU: la velocidad reportada se midio en un Core Ultra 7 265K con 18 hilos; en CPUs mas modestas la latencia sera mayor.
- Los tipos cuantizados K requieren filas con numero de pesos multiplo de 256; en otras filas se aplica el tipo uniforme mas cercano, lo que puede introducir pequenas diferencias de precision segun el caso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa
- Runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Diagrama de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
