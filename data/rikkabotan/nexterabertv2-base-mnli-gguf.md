# RikkaBotan/NexteraBERTv2-base-mnli-gguf

## Resumen

NexteraBERTv2-base-mnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-base-mnli, un encoder de clasificacion de secuencias afinado sobre MNLI (inferencia de lenguaje natural). Lo desarrolla RikkaBotan, un investigador independiente japones, y se publica bajo licencia CC-BY-SA-4.0. El modelo resuelve tareas de clasificacion de texto, en particular la relacion entre dos frases (entailment, neutral, contradiction), mediante un encoder con 128.752.601 parametros.

Su relevancia radica en que ofrece una version ejecutable en CPU sin PyTorch: los ficheros GGUF contienen pesos, hiperparametros, tokenizer y cabeza de clasificacion en un unico contenedor, y se ejecutan con el runtime C++ propio NexteraBERTv2.cpp (no con llama.cpp, que no reconoce esta arquitectura). El modelo solo admite ingles, con una longitud de contexto no disponible en la informacion proporcionada, y el repositorio ocupa 1,2 GB con seis variantes de cuantizacion de 90,6 MiB a 494,6 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de tipo transformer (NexteraBERTv2), modelo de clasificacion de secuencias |
| Parametros totales | 128.752.601 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor GGUF con pesos, hiperparametros, tokenizer y cabeza del modelo) |

## Arquitectura y entrenamiento

NexteraBERTv2-base-mnli-gguf es la traduccion a GGUF del modelo base RikkaBotan/NexteraBERTv2-base-mnli, un encoder de tipo transformer con 128.752.601 parametros afinado para clasificacion de secuencias sobre MNLI. Los ficheros GGUF se han generado con el runtime C++ propio NexteraBERTv2.cpp. Cada fichero es autocontenido y almacena pesos, hiperparametros, tokenizer y la cabeza de clasificacion.

La cuantizacion afecta solo a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; las normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Los tipos K exigen filas con un numero de pesos multiplo de 256 y, en caso contrario, se utiliza el tipo uniforme mas cercano siguiendo la regla de llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Clasificacion de secuencias de texto en ingles (head de sequence-classification).
- Inferencia de lenguaje natural entre pares de frases (MNLI: entailment, neutral, contradiction).
- Ejecucion en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp (binario `nexterabertv2-cli` o su binding de Python).
- Kernel int8 para los tipos cuantizados: todos los tipos cuantizados corren a la misma velocidad, cambiando solo tamano y precision.
- Carga de ficheros GGUF en el modelo PyTorch original mediante `python/nexterabert_v2_gguf.py` (descuantizacion).
- No se dispone de informacion sobre tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Clasificacion de pares de frases en pipelines de NLP: el modelo se usa para determinar la relacion logica entre dos textos en aplicaciones de control de calidad de respuestas o deteccion de contradicciones en bases de conocimiento.
- Validacion de textos generados: comparar una respuesta generada con una referencia para detectar entailment o contradiccion en sistemas de evaluacion automatica.
- Moderacion de contenido en ingles: clasificacion de pares de frases para verificar coherencia entre titulo y cuerpo, o entre pregunta y respuesta, en plataformas de contenido.
- Ejecucion en entornos sin GPU: gracias al runtime C++ en CPU con kernel int8, es adecuado para servidores sin aceleradores o despliegues en edge que requieran clasificacion de texto de baja latencia (Q4_K_M hasta 5,0x mas rapido que PyTorch fp32 en secuencia unica segun el autor).
- Sistemas de busqueda y ranking: clasificacion de pares consulta-documento para reordenar resultados en ingles en un ranking basado en entailment.
- Investigacion y prototipado de bajo coste: los ficheros Q4_K_M (90,6 MiB) y Q5_K_M (101,0 MiB) permiten prototipar en cualquier maquina sin dependencias de PyTorch.
- Reduccion de tamano para distribucion: integrar un modelo de clasificacion de 90,6 MiB en aplicaciones de escritorio o contenedores con restricciones de espacio, evitando el peso de un motor de aprendizaje profundo completo.

## Benchmarks y rendimiento

El autor publica una comparativa de precision de cada cuantizacion frente al modelo fp32 original (500 ejemplos de validacion):

| Fichero | Precision | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 89,00 | - | - |
| F32 | 89,00 | 100,00 | 1,0000 |
| F16 | 89,00 | 100,00 | 1,0000 |
| Q8_0 | 89,00 | 100,00 | 1,0000 |
| Q6_K | 89,20 | 99,80 | 0,9999 |
| Q5_K_M | 88,60 | 99,20 | 0,9998 |
| Q4_K_M | 88,60 | 99,20 | 0,9993 |

Precision en el runtime C++ con activaciones cuantizadas a 8 bits: Q8_0 se mantiene a 0,4 puntos del fp32 y Q4_K_M a 1,3 puntos. En latencia (Core Ultra 7 265K, 18 hilos, secuencia unica), Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que PyTorch fp32 (2,0x a 3,5x con batch de 8). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; el runtime C++ se ejecuta en CPU. En GPU no se ha documentado soporte.
- Memoria RAM necesaria segun fichero: 90,6 MiB (Q4_K_M), 101,0 MiB (Q5_K_M), 111,9 MiB (Q6_K), 135,4 MiB (Q8_0), 250,1 MiB (F16) y 494,6 MiB (F32), mas el overhead del runtime.
- GPUs recomendadas: no disponible (el runtime documentado es CPU; no se menciona CUDA).
- Cabe en practicamente cualquier equipo, incluidos portatiles consumer, porque el fichero mas pequeno ocupa 90,6 MiB.
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o binding de Python `nexterabertv2_cpp`); carga en PyTorch mediante `python/nexterabert_v2_gguf.py`. No es compatible con llama.cpp (`llama-server` ni `llama-embedding`) porque no reconoce la arquitectura.
- Latencia y throughput estimados: en un Intel Core Ultra 7 265K con 18 hilos, Q4_K_M en C++ es 2,3x-5,0x mas rapido que PyTorch fp32 para una secuencia y 2,0x-3,5x para batch de 8; todos los tipos cuantizados tienen la misma velocidad en el runtime C++.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NexteraBERTv2-base-mnli-gguf | 128,75 M | GGUF | No disponible | CC-BY-SA-4.0 | Hugging Face + runtime propio C++ |
| NexteraBERTv2-base-mnli (original) | 128,75 M | PyTorch | No disponible | CC-BY-SA-4.0 | Hugging Face |
| Alternativas BERT-base MNLI de la comunidad | No disponible | PyTorch/GGUF | No disponible | Variable | No disponible en la informacion proporcionada |

No se dispone en la informacion proporcionada de resultados comparativos frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay soporte multilingue documentado.
- No es compatible con llama.cpp ni con el ecosistema estandar de GGUF, pese a usar el contenedor GGUF; requiere el runtime NexteraBERTv2.cpp.
- Al estar orientado a clasificacion de secuencias y afinado en MNLI, su utilidad queda acotada a tareas de clasificacion y pares de frases; no es un modelo generativo.
- Las cuantizaciones agresivas (Q4_K_M, Q5_K_M) degradan ligeramente la precision (88,60 frente a 89,00 en fp32) y la concordancia con fp32 cae al 99,20%.
- Licencia CC-BY-SA-4.0: exige atribucion y compartir igual las obras derivadas; puede ser una restriccion para uso comercial propietario.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o longitud de contexto maxima en la documentacion proporcionada.
- El modelo cuenta con 207 descargas y 0 likes, lo que indica una adopcion muy baja y ausencia de validacion comunitaria extensa; conviene evaluarlo antes de usarlo en produccion.

## Enlaces

- Modelo GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-mnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-mnli
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow
