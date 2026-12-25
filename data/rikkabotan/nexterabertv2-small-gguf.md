# RikkaBotan/NexteraBERTv2-small-gguf

## Resumen

NexteraBERTv2-small-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-small, un encoder preentrenado con cabeza de masked language modeling (MLM) desarrollado por RikkaBotan, un investigador independiente japones. El modelo resuelve tareas de representacion de texto y prediccion de tokens enmascarados (fill-mask) en ingles, y se distribuye con seis niveles de cuantizacion que van desde F32 (240,1 MiB) hasta Q4_K_M (44,4 MiB), lo que permite ejecutarlo en CPU sin PyTorch.

Su relevancia actual reside en que demuestra una via de despliegue de encoders BERT-like fuera del ecosistema PyTorch mediante un runtime C++ propio (NexteraBERTv2.cpp) que aplica kernels int8 y obtiene entre 2,3x y 5,0x menos latencia que el modelo fp32 en PyTorch sobre CPU (Core Ultra 7 265K, 18 hilos). Los archivos GGUF siguen el contenedor de llama.cpp, pero la arquitectura no es reconocida por llama.cpp, por lo que no cargan en `llama-server` ni `llama-embedding`.

Con 62.050.518 parametros y licencia MIT, el modelo esta orientado a tareas de embeddings, clasificacion ligera y rellenado de mascaras en ingles, con un repositorio de apenas 0,6 GB que facilita su distribucion en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT con cabeza MLM (familia NexteraBERTv2) |
| Parametros totales | 62.050.518 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

Detalle de archivos:

| Archivo | Tipo | Peso | Tamano |
|---|---|---|---|
| `NexteraBERTv2-small-F32.gguf` | F32 | sin cuantizar | 240,1 MiB |
| `NexteraBERTv2-small-F16.gguf` | F16 | media precision | 122,4 MiB |
| `NexteraBERTv2-small-Q8_0.gguf` | Q8_0 | 8 bits | 67,3 MiB |
| `NexteraBERTv2-small-Q6_K.gguf` | Q6_K | 6 bits | 55,5 MiB |
| `NexteraBERTv2-small-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 49,8 MiB |
| `NexteraBERTv2-small-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 44,4 MiB |

## Arquitectura y entrenamiento

La arquitectura es un encoder tipo BERT (denominada nexterabert_v2 en las etiquetas del Hub) con cabeza de masked language modeling, derivada del modelo base RikkaBotan/NexteraBERTv2-small. Los archivos GGUF son autocontenidos: incluyen pesos, hiperparametros, tokenizer y cabeza del modelo. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; las demas filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si documenta la fidelidad de la cuantizacion frente al modelo fp32 evaluado en el mismo modelo PyTorch: Q8_0 se mantiene dentro de 0,4 puntos de MLM top-1 y Q4_K_M dentro de 1,3 puntos, con coseno de 0,9977 para Q4_K_M y 1,0000 para Q8_0, sobre 1370 ejemplos de validacion.

## Capacidades

- Generacion de predicciones de token enmascarado (fill-mask) en ingles, con candidatos top por mascara.
- Extraccion de embeddings de texto: mean-pooled y normalizados L2 mediante `model.encode([...])`.
- Representacion de texto en ingles para tareas de clasificacion, similitud semantica o recuperacion, sin cabeza especifica incluida salvo la MLM.
- Ejecucion en CPU mediante el runtime C++ de NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), sin dependencia de PyTorch en inferencia.
- Inferencia sobre kernels int8 para todos los tipos cuantizados, con velocidad homogenea entre tipos.
- Carga de archivos cuantizados en el modelo PyTorch mediante `python/nexterabert_v2_gguf.py` (descuantizacion; menor en disco, no mas rapido).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no disponible (no aplica a un encoder MLM).

## Casos de uso

- Rellenado de huecos en textos en ingles: dado un texto con marcador `[MASK]`, el modelo devuelve los candidatos mas probables; util en correccion ortografica o sugerencia de palabras en editores y formularios.
- Embeddings para busqueda semantica: `model.encode()` produce vectores normalizados L2 listos para indices vectoriales, con latencia baja en CPU al ejecutarse sobre kernel int8.
- Clasificacion de texto ligera: se puede congelar el encoder y anadir una cabeza lineal sobre los embeddings para tareas de analisis de sentimiento o etiquetado, dado su tamano (62 M de parametros).
- Validacion de calidad de corpus: detectar frases anomalas o malformadas en ingles comparando la probabilidad MLM de los tokens originales frente a los predichos.
- Procesamiento en dispositivos sin GPU: el runtime C++ y los archivos de 44-67 MiB permiten ejecutar el modelo en servidores con CPU y RAM limitada, sin PyTorch.
- Sistemas de autocompletado educativo o de soporte linguistico en ingles: la prediccion de mascaras sirve para ejercicios de rellenar huecos y evaluacion de modelos linguisticos pequenos.
- Benchmarking de cuantizacion: el conjunto de seis niveles permite medir compromiso tamano/precision en produccion antes de elegir un formato definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). La model card si incluye la siguiente tabla de fidelidad de cuantizacion frente al modelo fp32, evaluada sobre 1370 ejemplos de validacion (posiciones enmascaradas de un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de archivo | MLM top-1 | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 41,90 | - | - |
| F32 | 41,90 | 99,93 | 1,0000 |
| F16 | 41,90 | 99,93 | 1,0000 |
| Q8_0 | 42,19 | 98,54 | 1,0000 |
| Q6_K | 41,82 | 95,99 | 0,9997 |
| Q5_K_M | 41,53 | 93,43 | 0,9993 |
| Q4_K_M | 41,39 | 87,52 | 0,9977 |

En cuanto a velocidad, la model card reporta que el runtime C++ con Q4_K_M es entre 2,3x y 5,0x mas rapido que el modelo fp32 en PyTorch para una secuencia (Core Ultra 7 265K, 18 hilos), y entre 2,0x y 3,5x para un lote de 8. Todos los tipos cuantizados corren a la misma velocidad porque comparten el kernel int8.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU mediante el runtime C++ de NexteraBERTv2.cpp; no requiere GPU.
- VRAM estimada para inferencia en GPU: no disponible (el runtime documentado es CPU; el repo no proporciona instrucciones de despliegue en GPU).
- Memoria RAM minima orientativa segun archivo: aproximadamente 44 MiB (Q4_K_M) hasta 240 MiB (F32) para los pesos, mas el coste de activaciones de un encoder de 62 M de parametros.
- GPU recomendadas: no disponible para este formato; el modelo no carga en `llama-server` ni `llama-embedding` de llama.cpp.
- Cabe en GPU consumer: no disponible para GGUF con el runtime C++ documentado; el modelo PyTorch equivalente (NexteraBERTv2-small) podria caber en cualquier GPU con unos pocos cientos de MB de VRAM, aunque no se facilita cifra.
- Opciones de despliegue: runtime C++ `nexterabertv2-cli`, binding de Python `nexterabertv2_cpp`, y carga via `python/nexterabert_v2_gguf.py` en PyTorch (descuantizando). vLLM, Ollama, TGI y llama.cpp no estan soportados segun la model card.
- Latencia y throughput estimados: entre 2,3x y 5,0x mas rapido que PyTorch fp32 en CPU con Q4_K_M (Core Ultra 7 265K, 18 hilos, una secuencia); no se publican cifras absolutas de latencia o tokens/s.

## Comparativa con modelos similares

No se proporcionan datos de benchmarks de modelos comparables en la informacion disponible. La siguiente tabla compara solo atributos estructurales y de licencia con alternativas de tamano similar de la familia BERT; los valores de los modelos comparables no estan verificados contra la informacion suministrada y se marcan como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF propio |
|---|---|---|---|---|
| NexteraBERTv2-small-gguf | 62.050.518 | no disponible | MIT | Si (runtime C++ propio) |
| Modelo comparable 1 (encoder BERT-like ~60M) | no disponible | no disponible | no disponible | no disponible |
| Modelo comparable 2 (encoder BERT-like ~110M) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo esta entrenado en ingles; no hay soporte documentado para castellano ni otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible.
- Riesgo de alucinacion en tareas generativas: la cabeza MLM solo produce predicciones de tokens enmascarados, no generacion libre de texto.
- Los sesgos del modelo base NexteraBERTv2-small no estan documentados en la model card.
- Los archivos GGUF usan el contenedor de llama.cpp pero no su arquitectura: no cargan en `llama-server`, `llama-embedding`, Ollama ni otras herramientas basadas en llama.cpp.
- La cuantizacion Q4_K_M reduce la concordancia con fp32 hasta el 87,52 % (aunque mantiene coseno 0,9977); en aplicaciones sensibles a la precision conviene Q8_0 o F16.
- El runtime C++ debe compilarse (`cmake -B build && cmake --build build --config Release -j`) antes de usar la CLI o el binding de Python; no se distribuye como paquete listo para instalar segun la informacion disponible.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero conviene revisar la model card del modelo base por si hubiera condiciones heredadas.
- Los tipos K requieren filas con multiplo de 256 pesos; las filas restantes se cuantizan a la regla uniforme de llama.cpp, lo que puede introducir pequenas diferencias segun la forma de los tensores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Twitter del autor: https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
- Papers, demos y blogs adicionales: no disponible
