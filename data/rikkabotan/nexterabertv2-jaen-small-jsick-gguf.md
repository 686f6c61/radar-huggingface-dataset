# RikkaBotan/NexteraBERTv2-JaEn-small-jsick-gguf

## Resumen

NexteraBERTv2-JaEn-small-jsick-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias (encoder) RikkaBotan/NexteraBERTv2-JaEn-small-jsick, afinado sobre el corpus JSICK para tareas de inferencia textual entre japones e ingles. Lo publica RikkaBotan, investigador independiente japones especializado en procesamiento de lenguaje natural. El modelo resuelve el clasificado de pares de frases (por ejemplo, determinar si dos oraciones mantienen una relacion de implicacion) en entornos sin GPU y sin PyTorch.

El repositorio incluye seis cuantizaciones (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van de los 333,4 MiB en F32 a los 59,5 MiB en Q4_K_M, junto con tokenizer, hiperparametros y cabeza de clasificacion empaquetados en un unico archivo autocontenido. Es relevante porque demuestra una alternativa practica de inferencia en CPU para encoders multilingues japon-ingles con precisión casi identica a fp32 (Q4_K_M mantiene un 99,40 % de acuerdo con el modelo original).

La pega importante es que, aunque el contenedor es GGUF y usa el sistema de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura: los archivos no cargan en `llama-server` ni en `llama-embedding` y requieren el runtime C++ propio NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (familia NexteraBERTv2, fine-tuned para clasificacion de secuencias) |
| Parametros totales | no disponible (la variante se etiqueta como "small"; el repositorio ocupa 0,8 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (cuantizacion ggml / K-type) |

Detalle adicional de los archivos publicados:

| Archivo | Tipo | Peso | Tamano |
|---|---|---|---:|
| NexteraBERTv2-JaEn-small-jsick-F32.gguf | F32 | sin cuantizar | 333,4 MiB |
| NexteraBERTv2-JaEn-small-jsick-F16.gguf | F16 | media precision | 170,3 MiB |
| NexteraBERTv2-JaEn-small-jsick-Q8_0.gguf | Q8_0 | 8 bits | 93,8 MiB |
| NexteraBERTv2-JaEn-small-jsick-Q6_K.gguf | Q6_K | 6 bits | 76,5 MiB |
| NexteraBERTv2-JaEn-small-jsick-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 67,8 MiB |
| NexteraBERTv2-JaEn-small-jsick-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 59,5 MiB |

Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, los nucleos de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256 y el resto de filas emplea el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

## Arquitectura y entrenamiento

Se trata de un encoder transformer afinado para clasificacion de secuencias binaria sobre el dataset JSICK (tareas de inferencia textual en par japones-ingles). El autor no detalla en la model card el numero de capas, dimensiones ocultas, numero de cabezas ni la composicion exacta del dataset de entrenamiento. Tampoco se documenta si hubo RLHF, DPO u otras etapas de alineacion; en un encoder de clasificacion de este tipo no es lo habitual, pero no se confirma.

La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado y el runtime: cada GGUF es autocontenido (pesos, hiperparametros, tokenizer y cabeza de clasificacion) y se ejecuta con NexteraBERTv2.cpp, una implementacion en C++ que no necesita PyTorch y que cuantiza tambien las activaciones a 8 bits. Todos los tipos cuantizados comparten el mismo kernel int8, de modo que la eleccion del tipo afecta al tamano y a la precision, pero no a la velocidad.

## Capacidades

- Clasificacion de secuencias sobre pares de oraciones (inferencia textual), con salida de logits mediante `model.logits("first sentence", "second sentence")` o con una sola secuencia.
- Trabajo directo con pares japones-ingles, gracias al corpus JSICK sobre el que se afino.
- Inferencia exclusivamente en CPU mediante el runtime C++ `nexterabertv2-cli` o su binding de Python, sin dependencias de PyTorch.
- Carga opcional en PyTorch des-cuantizando el GGUF con `python/nexterabert_v2_gguf.py`, util para comparar resultados con el modelo original.
- No dispone de generacion de texto, tool calling, modo agentico, vision ni audio: es un encoder clasificador.
- Capacidades multilingues limitadas a japones e ingles; no hay datos sobre otros idiomas.

## Casos de uso

- Filtrado de pares de preguntas y respuestas en foros bilingues japones-ingles: se puntua con los logits del modelo si una respuesta implica, contradice o es neutral respecto a la pregunta, a coste de unos 60 MiB de disco y sin GPU.
- Deduplicacion semantica de un corpus de textos en ja/en: encoders como este permiten detectar pares equivalentes o implicados antes de indexar, y Q8_0 mantiene un acuerdo del 100 % con fp32 en la validacion publicada.
- Moderacion ligera en dispositivos de baja potencia (Raspberry Pi, portatiles antiguos): al ejecutarse con un kernel int8 en CPU y no necesitar PyTorch, cabe en flujos embebidos donde no hay acelerador.
- Clasificacion de reclamaciones o tickets en castellano-adyacente multilingue solo si los textos estan en ja/en: se usa como primer filtro barato antes de enviar los casos dudosos a un LLM grande.
- Pipeline de evaluacion de NLI en investigación: el formato GGUF permite reproducir resultados del modelo original en CPU con desviaciones minimas (Q4_K_M a 1,3 puntos de fp32), lo que lo hace util para experimentos sin acceso a GPUs.
- Servido ligero en un microservicio C++: con `nexterabertv2-cli` o el binding de Python se expone un endpoint de clasificacion de pares con latencia de decenas de milisegundos por secuencia en Core Ultra 7 265K (18 hilos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Lo unico documentado es la fidelidad de cada cuantizacion frente al modelo fp32 (500 ejemplos de validacion, acuerdo multiplicado por 100 en las columnas que no son coseno):

| Tipo | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 100,00 | 0,9999 |
| Q5_K_M | 99,80 | 0,9998 |
| Q4_K_M | 99,40 | 0,9994 |

Segun el autor, en los modelos comprobados Q8_0 se mantiene a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3 puntos. En velocidad, Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que PyTorch fp32 para una secuencia (2,0 a 3,5 veces con lote de 8), medido en los encoders English extratiny, small y base sobre un Core Ultra 7 265K con 18 hilos. Todos los tipos cuantizados corren a la misma velocidad.

## Requisitos de hardware

- VRAM: no aplica, el runtime C++ funciona en CPU. El modelo completo cabe en memoria RAM en todas sus variantes (desde 59,5 MiB en Q4_K_M hasta 333,4 MiB en F32).
- GPU recomendadas: ninguna, al no existir backend GPU en el runtime documentado. Para la ruta PyTorch opcional (`nexterabert_v2_gguf.py`) cabria en cualquier GPU consumer, incluso integradas, dado el tamano.
- Encaje en GPU consumer: sobrado; es un modelo de decenas o cientos de MiB.
- Despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o el binding `nexterabertv2_cpp` de Python). No es compatible con vLLM, TGI, Ollama, `llama-server` ni `llama-embedding`, porque llama.cpp no conoce la arquitectura.
- Latencia y throughput: no se publican valores absolutos en la model card, solo el grafico de comparacion frente a PyTorch (factor 2,3x-5,0x por secuencia, 2,0x-3,5x con lote de 8) y el equipo de referencia (Core Ultra 7 265K, 18 hilos).

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para una comparativa con cifras de rendimiento frente a modelos NLI ja/en (por ejemplo, mDeBERTa-v3 en variantes XNLI o JSNLI): no se aportan mediciones de precision ni de longitud de contexto del modelo base. A nivel de empaquetado, la referencia natural es la del propio original sin cuantizar, comparada arriba.

| Aspecto | NexteraBERTv2-JaEn-small-jsick-gguf | NexteraBERTv2-JaEn-small-jsick (original) | Modelos NLI ja/en en llama.cpp |
|---|---|---|---|
| Tamano en disco | 59,5-333,4 MiB segun cuantizacion | mayor (pesos sin cuantizar) | no disponible |
| Precisión frente a fp32 | 99,40 %-100 % de acuerdo | 100 % | no disponible |
| Runtime | NexteraBERTv2.cpp (C++) | PyTorch | llama.cpp |
| Licencia | CC-BY-SA-4.0 | CC-BY-SA-4.0 | no disponible |
| Disponibilidad | HF, repo de 0,8 GB | HF | no disponible |

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp: aunque los archivos son GGUF, no cargan en `llama-server` ni `llama-embedding`. Cualquier despliegue requiere NexteraBERTv2.cpp.
- Licencia CC-BY-SA-4.0, que impone atribucion y compartir igual: el uso comercial derivado queda sujeto a esas condiciones; el autor remite a la model card del modelo base para el detalle.
- Sesgos desconocidos: el autor no documenta sesgos demograficos ni linguisticos, y no hay evaluacion publica.
- Riesgo de alucinacion: limitado por ser un clasificador de pares, pero los logits pueden ser erroneos en entradas fuera de dominio (por ejemplo, texto en idiomas distintos de ja/en o con terminologia tecnica).
- Capacidad de contexto: no disponible. Al tratarse de un encoder con enmascarado, las secuencias largas pueden truncarse en el tokenizer sin aviso.
- Cobertura multilingue restringida a japones e ingles; no se garantiza rendimiento en castellano.
- Precision en cuantizacion: Q4_K_M introduce una desviacion de hasta 1,3 puntos frente a fp32; en tareas sensibles conviene usar Q8_0 o F16.
- Las cifras de velocidad del repositorio corresponden a encoders English extratiny/small/base, no necesariamente a esta variante ja/en en concreto.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsick-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsick
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
