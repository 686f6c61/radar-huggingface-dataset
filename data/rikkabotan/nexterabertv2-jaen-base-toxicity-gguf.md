# RikkaBotan/NexteraBERTv2-JaEn-base-toxicity-gguf

## Resumen

NexteraBERTv2-JaEn-base-toxicity-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-base-toxicity, un encoder de la familia NexteraBERTv2 afinado para clasificacion de texto (secuencia) en japones e ingles, con foco en deteccion de toxicidad. Lo desarrolla RikkaBotan, un investigador independiente japones, y se distribuye bajo licencia MIT.

El modelo resuelve la tarea de clasificar textos cortos o pares de frases (sequence classification) sin necesidad de infraestructura de inferencia generativa: es un encoder puro con cabeza de clasificacion, cuantizado en seis formatos (F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M) que reducen el peso en disco desde 633,5 MiB hasta 112,4 MiB. Cada fichero GGUF es autocontenido (pesos, hiperparametros, tokenizer y cabeza).

Su relevancia practica radica en que se ejecuta en CPU con el runtime C++ propio NexteraBERTv2.cpp (con binding de Python), sin PyTorch y usando un kernel int8, lo que lo hace apto para filtrado de contenido en entornos sin GPU. Los ficheros usan el contenedor GGUF de ggml, pero llama.cpp no conoce esta arquitectura y no los carga en `llama-server` ni `llama-embedding`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERTv2 con cabeza de clasificacion de secuencia (sequence classification) |
| Parametros totales | No disponible (el fichero F32 ocupa 633,5 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); runtime propietario NexteraBERTv2.cpp |

Tamano de los ficheros publicados:

| Fichero | Tipo | Peso | Tamano |
|---|---|---|---|
| F32 | F32 | sin cuantizar | 633,5 MiB |
| F16 | F16 | media precision | 320,8 MiB |
| Q8_0 | Q8_0 | 8 bits | 174,2 MiB |
| Q6_K | Q6_K | 6 bits | 142,5 MiB |
| Q5_K_M | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 127,0 MiB |
| Q4_K_M | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 112,4 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder Transformer (modelo de la familia NexteraBERTv2) con una cabeza de clasificacion de secuencia anadida, derivado por fine-tuning del checkpoint base RikkaBotan/NexteraBERTv2-JaEn-base-toxicity. El autor no detalla en la model card el numero de capas, dimensiones ocultas ni el corpus de entrenamiento o el procedimiento de ajuste (por ejemplo, si hubo RLHF o DPO, algo poco habitual en modelos de clasificacion).

La innovacion tecnica relevante esta en el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; las filas restantes usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. El runtime C++ ademas cuantiza las activaciones de los tipos cuantizados a 8 bits, con lo que todos los tipos comparten el mismo kernel int8 y rinden a la misma velocidad: el tipo solo afecta al tamano y a la precision.

## Capacidades

- Clasificacion de texto (sequence classification) por pares o frases individuales, con salida de logits (`model.logits(frase1, frase2)`).
- Deteccion de toxicidad en japones e ingles, segun el nombre y la naturaleza del checkpoint afinado.
- Soporte de entradas de una o dos secuencias (par de frases opcional).
- Inferencia en CPU sin PyTorch mediante `nexterabertv2-cli` o su binding de Python.
- Carga alternativa en el modelo PyTorch mediante `python/nexterabert_v2_gguf.py` (descuantiza: menor en disco, no mas rapido).
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo encoder de clasificacion.

## Casos de uso

- Moderacion de comentarios en foros y redes sociales: el encoder clasifica cada mensaje como toxico o no toxico en japones o ingles, ejecutandose en CPU con el fichero Q4_K_M (112,4 MiB) y sin GPU.
- Filtrado de contenido en pipelines de ingestion de datos: procesado por lotes con el runtime C++, 2,0x a 3,5x mas rapido que PyTorch fp32 en batches de 8 (segun el autor), ideal para depurar datasets antes de entrenar.
- Moderacion en aplicaciones de chat con mezcla de usuarios japoneses e ingleses: el soporte bilingue del modelo cubre ambos idiomas en una sola instancia.
- Clasificacion de pares de frases (por ejemplo, comparar un mensaje con una plantilla o respuesta de referencia) usando la doble entrada del encoder.
- Despliegue en entornos sin GPU (portatiles, contenedores pequenos, edge): los ficheros Q4_K_M y Q5_K_M caben en la cache y ocupan menos de 130 MiB en disco.
- Evaluacion de la calidad de contenido generado: clasificar salidas de modelos generativos antes de exponerlas a usuarios, en un paso previo ligero independiente del LLM.
- Uso como componente en una aplicacion Python de investigacion: el binding Python de NexteraBERTv2.cpp expone los logits directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si provide metricas de fidelidad de la cuantizacion frente al modelo fp32, medidos sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder):

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 100,00 | 1,0000 |
| Q5_K_M | 100,00 | 1,0000 |
| Q4_K_M | 100,00 | 0,9999 |

En velocidad, el autor reporta para el runtime C++ en CPU (Core Ultra 7 265K, 18 hilos, encoders en ingles extratiny/small/base) que Q4_K_M es entre 2,3x y 5,0x mas rapido que PyTorch fp32 para una secuencia, y entre 2,0x y 3,5x para batches de 8.

## Requisitos de hardware

- VRAM: no requiere GPU; el diseno es de inferencia en CPU. Los ficheros oscilan entre 112,4 MiB (Q4_K_M) y 633,5 MiB (F32) en disco, con consumo de memoria proporcional en RAM.
- GPU recomendadas: no aplica; el runtime NexteraBERTv2.cpp ejecuta en CPU.
- Cabe en cualquier equipo consumer: desde un portatil convencional en CPU hasta mini-PCs; el fichero Q4_K_M ocupa 112,4 MiB.
- Opciones de despliegue: `nexterabertv2-cli` y binding de Python de NexteraBERTv2.cpp; carga alternativa en PyTorch con `python/nexterabert_v2_gguf.py` (descuantiza). No es compatible con vLLM, llama.cpp, Ollama, TGI ni `llama-server`/`llama-embedding`.
- Latencia y throughput: segun el autor, Q4_K_M en C++ es 2,3x a 5,0x mas rapido que PyTorch fp32 (secuencia unica) y 2,0x a 3,5x para batch de 8 en un Core Ultra 7 265K de 18 hilos; no se dan valores absolutos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-toxicity-gguf | Encoder clasificacion, ja/en | No disponible (633,5 MiB en F32) | No disponible | MIT | HF + NexteraBERTv2.cpp | Cuantizado en GGUF para CPU, sin PyTorch |
| NexteraBERTv2-JaEn-base-toxicity (original) | Encoder clasificacion, ja/en | No disponible | No disponible | MIT | HF | Version sin cuantizar del mismo modelo |
| Otros clasificadores de toxicidad de la familia BERT (jBERT, albert-japanese, etc.) | Encoder clasificacion | No disponible | No disponible | Variable | HF | No se dispone de datos comparativos publicados en la informacion disponible |

No se dispone de resultados de benchmarks publicados que permitan comparar el rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce logits de clasificacion; no sirve para chat, generacion ni razonamiento.
- Los ficheros GGUF no cargan en llama.cpp, `llama-server` ni `llama-embedding`: requieren el runtime propio NexteraBERTv2.cpp. Un usuario que espere el ecosistema llama.cpp debe saberlo antes de descargar.
- La cuantizacion K requiere filas de un multiplo de 256 pesos; las filas restantes usan un tipo uniforme, detalle que puede afectar a la reproducibilidad de la cuantizacion exacta.
- Idiomas limitados a japones e ingles; no hay garantia de comportamiento fuera de esos idiomas.
- No se detalla el conjunto de entrenamiento ni el procedimiento de fine-tuning, por lo que se desconoce el riesgo de sesgos y de alucinacion de etiquetas (falsos positivos y negativos en toxicidad).
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base original antes de produccion.
- El runtime C++ es un proyecto independiente y poco extendido; la madurez del ecosistema y del mantenimiento es un riesgo operativo.
- El repositorio ocupa 1,6 GB y tiene 0 likes en el momento de la consulta; la adopcion y verificacion por terceros es baja.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-toxicity-gguf
- Modelo base (sin cuantizar): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-toxicity
- Repositorio del runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de rendimiento del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
