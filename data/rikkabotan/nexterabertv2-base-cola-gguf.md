# RikkaBotan/NexteraBERTv2-base-cola-gguf

## Resumen

NexteraBERTv2-base-cola-gguf es la version cuantizada en formato GGUF de RikkaBotan/NexteraBERTv2-base-cola, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline `text-classification`). Lo publica el investigador independiente RikkaBotan y esta pensado para ejecutar inferencia de un encoder en CPU sin depender de PyTorch, mediante el runtime en C++ propio NexteraBERTv2.cpp.

El modelo cuenta con 128.751.832 parametros en su checkpoint base y se distribuye en seis variantes GGUF, desde F32 (494,6 MiB) hasta Q4_K_M (90,6 MiB). El interes practico de esta publicacion es que reduce el modelo a un fichero autocontenido de menos de 100 MiB que incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion, con una perdida de precision medida de apenas 0,5 puntos de MCC respecto a fp32 en Q4_K_M. Se publico el 18 de diciembre de 2026 y acumula 466 descargas.

Es relevante ahora porque demuestra un patron de despliegue de clasificadores tipo BERT cuantizados fuera del ecosistema llama.cpp: los ficheros usan el contenedor GGUF y los formatos de ggml, pero llama-server y llama-embedding no reconocen la arquitectura, de modo que el autor ofrece su propio runtime con kernel int8 para CPU. Para equipos que clasifican texto a gran escala en servidores sin GPU, es una alternativa compacta y sin dependencias de Python en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder transformer de la familia NexteraBERTv2 (arquitectura `nexterabert_v2`, con convolucion y normas en float32) |
| Parametros totales | 128.751.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (un fichero autocontenido por variante; pesos, hiperparametros, tokenizador y cabeza) |
| Pipeline | text-classification (clasificacion de secuencias) |
| Tamano de ficheros | F32 494,6 MiB; F16 250,1 MiB; Q8_0 135,4 MiB; Q6_K 111,9 MiB; Q5_K_M 101,0 MiB; Q4_K_M 90,6 MiB |
| Tamano del repo | 1,2 GB |
| Runtime requerido | NexteraBERTv2.cpp (CLI en C++ o binding de Python); no compatible con llama.cpp |

## Arquitectura y entrenamiento

Se trata de un encoder transformer bidireccional de la familia NexteraBERTv2 en variante `base`, afinado sobre el checkpoint NexteraBERTv2-base-cola para una tarea de clasificacion de secuencias. La model card indica que la arquitectura incluye convoluciones y normas, ademas de las proyecciones lineales y la matriz de embeddings; solo las matrices bidimensionales de las capas lineales y la matriz de embeddings se cuantizan, mientras que normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32.

No se publican en la informacion disponible datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; en un encoder de clasificacion lo habitual es un fine-tuning supervisado, pero no se detalla. La innovacion tecnica destacable de esta publicacion no esta en el modelo sino en el proceso de cuantizacion: los ficheros se generan con NexteraBERTv2.cpp aplicando las reglas de llama.cpp (las filas de las capas K-type deben ser multiplos de 256; en caso contrario se usa el tipo uniforme mas cercano) y el runtime cuantiza tambien las activaciones de los tipos cuantizados a 8 bits, lo que permite que todos los tipos cuantizados corran a la misma velocidad sobre el mismo kernel int8.

## Capacidades

- Clasificacion de secuencias de texto en ingles: es el pipeline declarado (`text-classification`), orientado a tareas de clasificacion tipo CoLA (aceptabilidad gramatical en ingles, segun el nombre del checkpoint `cola`).
- Inferencia en CPU sin PyTorch: el runtime `nexterabertv2-cli` y su binding de Python ejecutan el modelo compilado en C++.
- Ficheros autocontenidos: cada GGUF incluye tokenizador, hiperparametros y cabeza de clasificacion, de modo que no se requiere descargar archivos adicionales.
- Cuantizacion configurable de F32 a Q4_K_M con degradacion controlada de precision.
- API de pares de frases en el binding de Python (`logits("first sentence", "second sentence")`), util para tareas de similaridad o clasificacion con par de entradas.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es un encoder de clasificacion.
- Idiomas: solo ingles.

## Casos de uso

- Filtrado de aceptabilidad gramatical en pipelines de redaccion: el modelo puede clasificar frases candidatas en ingles y descartar las agramaticales antes de enviarlas a un modelo generativo, thanks a la reducida huella de Q4_K_M (90,6 MiB).
- Clasificacion de tickets o comentarios en servidores sin GPU: al ejecutarse sobre el kernel int8 de NexteraBERTv2.cpp con un consumo despreciable de memoria, permite clasificar millones de textos diarios en CPU dentro de una misma instancia.
- Moderacion y etiquetado previo en ingestion de datos: como paso de preprocesado antes de un LLM, clasifica pares de frases o textos cortos y reduce el volumen que llega al modelo grande.
- Validacion de calidad en editores y correctores en ingles: evaluacion de si una frase es aceptable para marcar sugerencias en una interfaz offline o de escritorio, donde no se quiere arrastrar PyTorch.
- Deduplicacion y deteccion de pares near-duplicate: la API de pares de frases permite comparar dos textos y clasificar su relacion, util en deduplicacion de corpus.
- Despliegue en entornos embebidos o edge: el fichero Q4_K_M de 90,6 MiB cabe en dispositivos con memoria limitada y no requiere entorno Python en produccion si se compila el CLI en C++.
- Investigacion sobre cuantizacion de encoders: sirve como referencia reproducible para medir el efecto de Q8_0, Q6_K, Q5_K_M y Q4_K_M frente a fp32 sobre una tarea de clasificacion real (MCC por variante publicado en la model card).

## Benchmarks y rendimiento

La model card publica la precision de cada variante cuantizada frente al modelo original en PyTorch fp32, evaluada sobre 500 ejemplos de validacion con posiciones enmascaradas (MCC y acuerdo y coseno con fp32; las puntuaciones salvo el coseno van multiplicadas por 100). No hay resultados de benchmarks estandar como MMLU o GLUE publicados en la informacion disponible.

| Variante | MCC | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 74,08 | - | - |
| F32 | 74,08 | 100,00 | 1,0000 |
| F16 | 74,08 | 100,00 | 1,0000 |
| Q8_0 | 74,08 | 100,00 | 0,9999 |
| Q6_K | 73,57 | 99,80 | 0,9958 |
| Q5_K_M | 74,08 | 100,00 | 0,9991 |
| Q4_K_M | 73,58 | 99,00 | 0,9866 |

Respecto a la velocidad, la model card indica que, en el runtime C++, todos los tipos cuantizados corren a la misma velocidad (comparten kernel int8) y que Q4_K_M es entre 2,3 y 5,0 veces mas rapido que PyTorch fp32 en una secuencia (Core Ultra 7 265K, 18 hilos), y entre 2,0 y 3,5 veces con batch de 8. La medicion se hizo sobre los encoders English extratiny/small/base.

## Requisitos de hardware

- VRAM: 0; el runtime de referencia es solo CPU.
- Memoria RAM necesaria: aproximadamente el tamano del fichero, de 90,6 MiB (Q4_K_M) a 494,6 MiB (F32), mas el overhead del runtime.
- GPU: no es necesaria; no se documenta soporte de aceleracion por GPU en la informacion disponible.
- Cabe en cualquier equipo consumer, incluidas CPUs de escritorio o portatiles modestos y dispositivos arm con el CLI compilado.
- Opciones de despliegue: `nexterabertv2-cli` o su binding de Python del repositorio NexteraBERTv2.cpp; para cargar en PyTorch existe `python/nexterabert_v2_gguf.py`, que descomprime los pesos (menos espacio en disco, mismo rendimiento lento de PyTorch).
- No es compatible con llama.cpp (`llama-server`, `llama-embedding`), vLLM, TGI, Ollama ni ninguna herramienta que dependa de llama.cpp para GGUF.
- Latencia y throughput: no se publican numeros absolutos de latencia, solo ratios relativos frente a PyTorch fp32 (2,3x a 5,0x mas rapido con Q4_K_M, 2,0x a 3,5x con batch de 8).

## Comparativa con modelos similares

Segun la informacion disponible, no puede establecerse con datos fiables una comparativa numerica frente a encoders comparables, porque la model card no publica resultados de benchmarks estandar (GLUE, MMLU) ni existe en la informacion proporcionada un baseline equivalente de la misma arquitectura. A modo orientativo y solo en formato y despliegue, la comparativa seria:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / compatibilidad |
|---|---|---|---|---|
| RikkaBotan/NexteraBERTv2-base-cola-gguf | 128,75 M | no disponible | MIT | GGUF, requiere runtime NexteraBERTv2.cpp; no enchufable en llama.cpp |
| RikkaBotan/NexteraBERTv2-base-cola (base) | 128,75 M | no disponible | MIT | PyTorch; requiere entorno Python |
| Alternativas tipo BERT-base cuantizadas en GGUF | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Solo ingles: no esta entrenado ni evaluado para castellano ni otros idiomas; no usar en tareas multilingues.
- Tarea especifica: es un clasificador derivado de CoLA, no un modelo generativo ni un encoder de proposito general; no debe usarse para generacion, RAG, chat ni tool calling.
- No hay datos publicados de sesgos, composicion del dataset de entrenamiento ni longitud maxima de secuencia, lo que impide estimar el riesgo de alucinacion o sesgo de la prediccion mas alla de un clasificador discriminativo.
- Riesgo de sobreajuste a dominios de ingles academico o de noticias; conviene revalidar en el dominio de destino.
- Compatibilidad limitada: los ficheros GGUF no cargan en llama.cpp ni en herramientas que dependan de el; el uso en produccion obliga a compilar y mantener NexteraBERTv2.cpp.
- Solo se cuantizan matrices lineales y embeddings; normas, sesgos y convoluciones permanecen en float32, por lo que el ahorro maximo no es el de un esquema totalmente int8.
- La cuantizacion Q4_K_M pierde 0,5 puntos de MCC respecto a fp32 en la evaluacion del autor; en dominios mas dificiles la perdida podria ser mayor.
- Licencia MIT: permite uso comercial sin restriccion, pero depende de la licencia del modelo base, que tambien es MIT.
- No se publica tokenizador independiente, configuracion JSON ni script de entrenamiento en la informacion disponible; solo los ficheros GGUF y el repositorio del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-cola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-cola
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor: https://huggingface.co/RikkaBotan
- X (Twitter) del autor: https://twitter.com/peony__snow
