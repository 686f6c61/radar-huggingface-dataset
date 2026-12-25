# RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-jsts-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts, un encoder afinado para clasificacion de secuencias y tareas de similitud de frases en japones e ingles. Lo publica RikkaBotan, un investigador independiente japones, y se distribuye bajo licencia CC-BY-SA-4.0.

El modelo resuelve el problema de ejecutar un encoder afinado sin depender de PyTorch ni de GPU: los ficheros GGUF incluyen pesos, hiperparametros, tokenizer y cabeza de clasificacion en un unico contenedor, y se ejecutan en CPU con el runtime C++ NexteraBERTv2.cpp (kernel int8). No son compatibles con llama.cpp pese a usar su formato de cuantizacion, porque esa herramienta no reconoce esta arquitectura.

Es relevante porque ofrece un modelo de 100-200 MiB (43 MiB en Q4_K_M) con precision practicamente identica al modelo fp32 (Spearman 86.78 frente a 86.86 en Q4_K_M) y una aceleracion de 2,3x a 5,0x en CPU respecto a PyTorch fp32 para una sola secuencia, lo que permite desplegar clasificacion japones/ingles en entornos sin GPU o con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | No disponible (el modelo base se denomina "tiny"; repo de 0,5 GB con 6 cuantizaciones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor propio con pesos, hiperparametros, tokenizer y cabeza) |

Detalle de ficheros publicados:

| Fichero | Tipo | Peso | Tamano |
|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jsts-F32.gguf | F32 | sin cuantizar | 204,6 MiB |
| NexteraBERTv2-JaEn-tiny-jsts-F16.gguf | F16 | media precision | 105,6 MiB |
| NexteraBERTv2-JaEn-tiny-jsts-Q8_0.gguf | Q8_0 | 8 bits | 59,2 MiB |
| NexteraBERTv2-JaEn-tiny-jsts-Q6_K.gguf | Q6_K | 6 bits | 59,2 MiB |
| NexteraBERTv2-JaEn-tiny-jsts-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 45,8 MiB |
| NexteraBERTv2-JaEn-tiny-jsts-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 43,1 MiB |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de la familia NexteraBERTv2, orientado a clasificacion de secuencias y similitud de frases (lamodel card muestra el uso de `model.logits` con dos frases). El modelo base RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts fue afinado para clasificacion de secuencias, por lo que conserva las convenciones de un encoder con cabeza (head) para tareas de sentence-level.

En cuanto a la cuantizacion, solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Los tipos K requieren filas multiplo de 256 pesos y el resto usa el tipo uniforme mas cercano (regla de llama.cpp). No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO o tecnicas de alineacion.

## Capacidades

- Clasificacion de secuencias y calculo de logits para emparejamiento de frases (el ejemplo oficial llama a `model.logits("first sentence", "second sentence (or omit)")`).
- Procesamiento bilingue japones-ingles (etiquetas `ja`, `en`).
- Inferencia en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), con kernel int8 para los tipos cuantizados.
- Los ficheros son autocontenidos: incluyen tokenizer, hiperparametros y cabeza, por lo que no se necesita cargar componentes externos.
- Soporte de dos via de uso: runtime C++ nativo (rapido en CPU) o carga de los pesos desroceinizados en el modelo PyTorch original (via `python/nexterabert_v2_gguf.py`).
- No se menciona soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Clasificacion de texto en produccion sin GPU: al ocupar 43,1 MiB en Q4_K_M y ejecutarse en CPU con un kernel int8, puede desplegarse en contenedores pequenos o funciones lambda para etiquetar entradas en japones o ingles.
- Deduplicacion y similitud de frases: el modelo expone logits por pares de frases, apropiado para agrupar titulos, preguntas o comentarios repetidos en un indice de busqueda.
- Moderacion y filtrado bilingue: para clasificar comentarios o mensajes en japones e ingles en entornos con recursos limitados, donde un modelo de 100-200 MiB de RAM es viable.
- Clasificacion de tickets o correos: afinado como sequence-classification, puede etiquetar categorias en un sistema de atencion al cliente japones/ingles con latencia baja en CPU.
- Enrutado en pipelines RAG o de busqueda: usar el modelo para puntuar relevancia entre consulta y documento antes de la generacion con un LLM grande, reduciendo coste computacional.
- Servicio embebido en aplicaciones de escritorio o moviles: el contenedor GGUF y el runtime C++ sin PyTorch permiten integrar clasificacion de texto en software cliente con requisitos de memoria minimos.
- Evaluacion experimental de cuantizacion: comparar F32/Q8_0/Q4_K_M con la precision del original para seleccionar el punto adecuado entre tamano y fidelidad (Q8_0 dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3 en los modelos verificados).

## Benchmarks y rendimiento

La model card reporta evaluacion frente al modelo fp32 (500 ejemplos de validacion, posiciones enmascaradas; puntuaciones multiplicadas por 100 salvo el coseno):

| Tipo de fichero | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 86,78 | - |
| F32 | 86,78 | 1,0000 |
| F16 | 86,78 | 1,0000 |
| Q8_0 | 86,75 | 1,0000 |
| Q6_K | 86,75 | 1,0000 |
| Q5_K_M | 86,67 | 0,9998 |
| Q4_K_M | 86,86 | 0,9996 |

Rendimiento del runtime C++ en CPU (Core Ultra 7 265K, 18 hilos) medido sobre encoders en proxy(extratiny/small/base): Q4_K_M es 2,3x a 5,0x mas rapido que PyTorch fp32 para una secuencia, y 2,0x a 3,5x para un lote de 8. Todos los tipos cuantizados corren a la misma velocidad porque comparten el kernel int8. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; se ejecuta en CPU. Memoria RAM aproximada segun fichero: 205 MiB en F32, 106 MiB en F16, 59 MiB en Q8_0 y Q6_K, 46 MiB en Q5_K_M y 43 MiB en Q4_K_M, mas el overhead del runtime.
- GPU recomendadas: no aplica, el runtime documentado es de CPU. No se documenta ejecucion en GPU.
- Cabe en GPU consumer: no se indica, ya que el soporte es CPU. En cualquier caso el tamano del fichero es menor que el VRAM de practicamente cualquier GPU actual.
- Opciones de despliegue: NexteraBERTv2.cpp (`cmake -B build && cmake --build build --config Release -j`), CLI `nexterabertv2-cli` o binding de Python (`nexterabertv2_cpp`). No carga en llama.cpp (`llama-server` ni `llama-embedding`) ni en vLLM, Ollama o TGI.
- Latencia y throughput: en Core Ultra 7 265K con 18 hilos, Q4_K_M es entre 2,3x y 5,0x mas rapido que PyTorch fp32 por secuencia; no se publican valores absolutos de milisegundos ni de throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jsts-gguf | Encoder cuantizado GGUF | No disponible ("tiny") | No disponible | CC-BY-SA-4.0 | Hugging Face (runtime C++ propio) |
| NexteraBERTv2-JaEn-tiny-jsts (base) | Encoder PyTorch | No disponible | No disponible | CC-BY-SA-4.0 | Hugging Face |
| Otros encoders bilingues japones/ingles de tamano tiny | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparacion con alternativas en la informacion proporcionada; la model card solo compara el modelo cuantizado con su version fp32 original.

## Limitaciones y advertencias

- No compatible con llama.cpp: pese al formato GGUF, `llama-server` y `llama-embedding` no cargan la arquitectura; hay que usar NexteraBERTv2.cpp o cargar los pesos desroceinizados en PyTorch.
- Solo documentos la tarea de clasificacion de secuencias / similitud de frases; no es un modelo generativo y no debe usarse como LLM de chat.
- Solo japones e ingles; no se ha evaluado en otros idiomas.
- No se han publicado datos sobre sesgos, riesgo de alucinacion (poco relevante en un encoder de clasificacion), longitud maxima de contexto ni comportamiento fuera de dominio.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia; conviene revisar las condiciones para productos propietarios.
- La cuantizacion introduce diferencias menores (Q4_K_M varianza de hasta 1,3 puntos en los modelos verificados segun la model card), aunque en esta tabla concreta Q4_K_M obtiene Spearman 86,86, ligeramente superior al fp32 (86,78).
- El autor advierte que el modelo base tiene una licencia justificada por separado; para detalles de uso debe consultarse la tarjeta del modelo original.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
- Autor en X (Twitter): https://twitter.com/peony__snow
