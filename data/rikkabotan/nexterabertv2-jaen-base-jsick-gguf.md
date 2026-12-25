# RikkaBotan/NexteraBERTv2-JaEn-base-jsick-gguf

## Resumen

NexteraBERTv2-JaEn-base-jsick-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-base-jsick, un encoder de clasificacion de secuencias afinado sobre el corpus JSICK (Japanese Simulated Inference Corpus) y desarrollado por el investigador independiente japonés RikkaBotan. El modelo trabaja por pares de frases (NLI y tareas relacionadas) y esta orientado a texto en japones e ingles.

El artefacto publicado el 18 de diciembre de 2026 contiene seis ficheros GGUF autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) con cuantizaciones desde F32 hasta Q4_K_M, generados con el runtime propio NexteraBERTv2.cpp. La relevancia practica es que permite ejecutar el encoder unicamente en CPU, sin PyTorch, mediante un kernel int8, con una precision muy cercana al modelo fp32 (100,00 de concordancia y coseno 0.9983 en Q4_K_M).

El repo ocupa 1,6 GB y acumula 980 descargas desde su publicacion. No es un modelo de generacion: es un encoder para clasificacion y similitud de frases, por lo que sus casos de uso son tareas de inferencia textual y filtrado, no chat ni razonamiento generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NexteraBERTv2), cabeza de clasificacion de secuencias |
| Parametros totales | no disponible (modelo de tamano "base"; el fichero F32 ocupa 633,5 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (ggml), autocontenido con tokenizador y cabeza |
| Tarea (pipeline) | text-classification |
| Modelo base | RikkaBotan/NexteraBERTv2-JaEn-base-jsick |
| Runtime | NexteraBERTv2.cpp (CLI C++ y binding de Python) |
| Tamano del repo | 1,6 GB |

Tabla de ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---|
| NexteraBERTv2-JaEn-base-jsick-F32.gguf | F32 | sin cuantizar | 633,5 MiB |
| NexteraBERTv2-JaEn-base-jsick-F16.gguf | F16 | media precision | 320,8 MiB |
| NexteraBERTv2-JaEn-base-jsick-Q8_0.gguf | Q8_0 | 8 bits | 174,2 MiB |
| NexteraBERTv2-JaEn-base-jsick-Q6_K.gguf | Q6_K | 6 bits | 142,5 MiB |
| NexteraBERTv2-JaEn-base-jsick-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 127,0 MiB |
| NexteraBERTv2-JaEn-base-jsick-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 112,4 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder tipo BERT de la familia NexteraBERTv2, con cabeza de clasificacion de secuencias, afinado sobre JSICK para trabajar con pares de frases (el uso de ejemplo en la model card acepta dos frases). La cuantizacion solo se aplica a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas multiples de 256 pesos y, en caso contrario, se aplica la regla de llama.cpp de usar el tipo uniforme mas cercano.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO (en un encoder de clasificacion no seria lo habitual). La model card aporta unicamente la relacion con el modelo base afinado sobre JSICK y las metricas de fidelidad de la cuantizacion, no los hiperparametros de entrenamiento.

## Capacidades

- Clasificacion de secuencias y de pares de frases (tarea NLI sobre JSICK), con salida de logits mediante `model.logits("frase 1", "frase 2")`.
- Evaluacion de inferencia textual y relaciones entre frases en japones e ingles.
- Ejecucion en CPU sin PyTorch gracias al runtime C++ NexteraBERTv2.cpp y su kernel int8.
- Carga en PyTorch de los ficheros GGUF dequantizados mediante `python/nexterabert_v2_gguf.py` (menor tamano en disco, no mas rapido).
- No dispone de generacion de texto, tool calling, modo agente, vision ni audio: es un encoder de clasificacion.

## Casos de uso

- Deteccion de contradicciones y relaciones NLI en japones e ingles: el modelo esta afinado sobre JSICK y devuelve logits por par de frases, adecuado para pipelines de verificacion de afirmaciones.
- Clasificacion de pares de frases en sistemas de soporte: comparar la consulta del usuario con respuestas candidatas para enrutar tickets o seleccionar la respuesta de la base de conocimiento.
- Moderacion y filtrado de contenido en CPU: con Q4_K_M (112,4 MiB) se puede desplegar en servidores sin GPU y ejecutar clasificacion de pares a bajo coste.
- Deduplicacion y agrupacion de textos bilingues: puntuar similitud entre frases para detectar duplicados o emparejar traducciones ja-en.
- Clasificacion en entornos embebidos o de borde: el runtime C++ no requiere PyTorch y los ficheros pequenos (Q4_K_M 112,4 MiB) caben en dispositivos con poca memoria.
- Evaluacion de conversaciones multipartida: comparar el historial de un agente con las respuestas generadas para detectar inconsistencias, con un modelo ligero que complementa a un LLM generativo.
- Procesos batch de anotacion linguistica: el C++ es 2,3x a 5,0x mas rapido que PyTorch fp32 en un modelo base en CPU (Core Ultra 7 265K, 18 hilos), lo que reduce el coste de anotar grandes corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta fidelidad de la cuantizacion frente al modelo fp32, con 500 ejemplos de validacion y multiplicando por 100 las puntuaciones distintas del coseno:

| Fichero | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1.0000 |
| F16 | 100,00 | 1.0000 |
| Q8_0 | 100,00 | 1.0000 |
| Q6_K | 99,80 | 0.9995 |
| Q5_K_M | 100,00 | 0.9996 |
| Q4_K_M | 100,00 | 0.9983 |

Segun el autor, el runtime C++ cuantiza tambien las activaciones a 8 bits: en los modelos comprobados Q8_0 queda a menos de 0,4 puntos del fp32 y Q4_K_M a menos de 1,3.

Respecto a velocidad, en un CPU Core Ultra 7 265K con 18 hilos y en encoders en ingles extratiny/small/base, Q4_K_M es de 2,3x a 5,0x mas rapido que PyTorch fp32 (2,0x a 3,5x con lote de 8). Todos los tipos cuantizados corren a la misma velocidad porque comparten el kernel int8; el tipo solo cambia el tamano y la precision.

## Requisitos de hardware

- VRAM: no aplica, el runtime C++ de NexteraBERTv2.cpp ejecuta en CPU. Si se usa la variante PyTorch dequantizada, bastaria con una GPU pequena para los pesos, pero no se han publicado requisitos concretos de VRAM.
- GPU recomendadas: no disponible; el enfoque publicado es CPU.
- Cabe en consumer GPU: no disponible; el modelo cabe en cualquier CPU moderna por su tamano (112,4 MiB en Q4_K_M, 633,5 MiB en F32).
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python `nexterabertv2_cpp`) o carga en PyTorch con `python/nexterabert_v2_gguf.py`. llama.cpp no reconoce esta arquitectura: los ficheros no cargan en `llama-server` ni en `llama-embedding`, por lo que vLLM, Ollama o TGI no son opciones oficiales con estos GGUF.
- Latencia y throughput estimados: el C++ es 2,3x a 5,0x mas rapido que PyTorch fp32 en CPU (Core Ultra 7 265K, 18 hilos, una secuencia) y 2,0x a 3,5x con lote de 8; no se dan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. El modelo es una cuantizacion de RikkaBotan/NexteraBERTv2-JaEn-base-jsick y su uso se restringe al runtime propio; no hay informacion de benchmarks frente a otros encoders NLI (como modelos BERT multilingues) con los que comparar parametros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-jsick-gguf | no disponible (base) | no disponible | CC BY-SA 4.0 | GGUF en Hugging Face |
| RikkaBotan/NexteraBERTv2-JaEn-base-jsick | no disponible (base) | no disponible | CC BY-SA 4.0 | Hugging Face |
| Otros encoders NLI ja-en | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes; solo clasifica secuencias o pares de frases.
- Los GGUF usan el contenedor de llama.cpp, pero la arquitectura NexteraBERTv2 no es reconocida por llama.cpp; no funcionan en `llama-server`, `llama-embedding`, Ollama, vLLM ni TGI.
- Requiere el runtime de terceros NexteraBERTv2.cpp y su build con CMake; el binding de Python no esta en el paquete oficial de Hugging Face.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual, lo que condiciona su uso en produccion cerrada.
- Solo se han documentado capacidades en japones e ingles; no se han publicado limites de contexto, sesgos ni tasas de alucinacion.
- Los datos de precision y velocidad se han medido en un conjunto reducido (500 ejemplos para la fidelidad, un CPU concreto para la velocidad) y no constituyen garantia para todos los despliegues.
- La model card indica que el runtime C++ cuantiza activaciones a 8 bits, lo que introduce una diferencia adicional frente al modelo fp32, estimada en menos de 0,4 puntos para Q8_0 y menos de 1,3 para Q4_K_M en los modelos comprobados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsick-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsick
- Repositorio del runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
