# Omega-Factory/Qwen3-1.7B-Turbo-GGUF

## Resumen

Qwen3-1.7B-Turbo-GGUF es una redistribucion cuantizada en formato GGUF del modelo denso Qwen/Qwen3-1.7B, publicada por Omega-Factory. Su propuesta es ofrecer variantes comprimidas (Q8_0, Q4_K_M e IQ2_M) para inferencia local con llama.cpp, Ollama o cualquier backend compatible con GGUF, manteniendo el mayor porcentaje posible de la precision original del modelo base. La variante recomendada por el autor es Q8_0, que ocupa 1,83 GB en disco frente a los 4,07 GB del BF16 original, con una degradacion declarada de apenas 0,40 puntos porcentuales en ARC-MC y GSM8K y de 1,40 pp en MATH-500.

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B: 28 capas, ancho FFN de 6144 sin recortar y 1.720.574.976 parametros. La model card declara una longitud de contexto de 40960 tokens y una plantilla de chat verificada por hash SHA-256 contra la del modelo original, con paridad confirmada en 6 de 6 casos canonicos. El repositorio esta etiquetado como conversational y text-generation, con licencia Apache 2.0.

Su relevancia practica es doble: por un lado, permite ejecutar un modelo de 1,7 B en GPUs de perfil profesional modesto, como una NVIDIA RTX 2000 Ada Generation, con velocidades medidas de 103,5 tokens/s en Q8_0; por otro, el autor publica digests SHA-256 de cada fichero y evaluaciones emparejadas (500 items por benchmark, temperatura 0, seed 42) frente a la cuantizacion equivalente de Unsloth, lo que facilita la reproducibilidad. A fecha de creacion del repositorio (31 de diciembre de 2026) no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (dense) |
| Parametros totales | 1.720.574.976 (aprox. 1,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40960 tokens (segun model card) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, IQ2_M (generados con imatrix) |
| Idiomas soportados | Ingles (etiqueta declarada en el repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/BF16 |
| Capas | 28 |
| Ancho FFN | 6144 (sin recorte) |
| Tamano del repositorio | 3,8 GB |
| Tamano en disco por variante | Q8_0: 1,83 GB; Q4_K_M: 1,11 GB; IQ2_M: 0,81 GB |
| Modelo base | Qwen/Qwen3-1.7B (revision 70d244cc86cc) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-1.7B: un transformer denso de 28 capas con dimension de FFN de 6144, sin podas ni recortes de anchura segun la model card. Omega-Factory no reentrena el modelo; el proceso que documenta es de compresion y cuantizacion en formato GGUF con imatrix, manteniendo la plantilla de chat original (paridad verificada por SHA-256, con 0 discrepancias en tokens BOS/EOS y 6 de 6 coincidencias exactas en casos de prompt canonicos).

No se proporciona informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni el uso de RLHF, DPO o tecnicas de razonamiento en el modelo base. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Toda la actividad tecnica documentada del autor se centra en cuantizacion, verificacion de paridad, evaluacion emparejada y medicion de velocidad.

## Capacidades

- Generacion de texto en ingles, con perfil conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y matematicas: los benchmarks declarados son ARC-MC, GSM8K y MATH-500, por lo que el autor dirige la evaluacion a tareas de razonamiento y matematicas escolares.
- Capacidad de seguir plantillas de conversacion: la plantilla jinja del modelo base se ha verificado por hash y embebida en el GGUF.
- Ejecucion local mediante llama.cpp, llama-server y Ollama, con un comando por linea (por ejemplo, `llama-cli -hf Omega-Factory/Qwen3-1.7B-Turbo-GGUF:Q8_0 -ngl 99`).
- Soporte de offload completo a GPU con Flash Attention (`-ngl 99 -fa on`).
- Compatibilidad con endpoints (etiqueta endpoints_compatible del Hub).
- No se documentan en la informacion disponible capacidades de tool calling, vision, audio, agentes o modo think.

## Casos de uso

- Chat conversacional local en estaciones de trabajo con GPU modesta: el modelo cabe en alrededor de 1,83 GB en Q8_0 y ofrece hasta 40960 tokens de contexto, lo que permite mantener historiales largos sin salir de una unica GPU NVIDIA RTX 2000 Ada Generation o similar.
- Clasificacion y resolucion de problemas de matematicas escolares en pipelines de evaluacion interna: GSM8K (77,80 % en Q8_0) y MATH-500 (48,00 %) son los benchmarks declarados, de modo que el modelo es adecuado como baseline reproducible con temperatura 0 y seed fijo.
- Generacion de texto en dispositivos con memoria limitada: la variante IQ2_M ocupa 0,81 GB, permitiendo desplegar inferencia en entornos edge o contenedores pequenos a costa de una perdida declarada de 14,6 a 23,4 puntos porcentuales en precision.
- Servidor HTTP de bajo coste con llama-server: el comando documentado levanta un endpoint en el puerto 8080 con todas las capas en GPU, util para prototipos y demos internas.
- Integracion con Ollama: el comando `ollama run hf.co/Omega-Factory/Qwen3-1.7B-Turbo-GGUF` permite incorporar el modelo a flujos de trabajo ya basados en Ollama sin conversion adicional.
- Verificacion reproducibilidad de cuantizaciones: cada fichero incluye SHA-256 y evaluaciones emparejadas frente al BF16 de referencia, lo que resulta util para auditorias internas de degradacion por cuantizacion antes de adoptar un modelo en produccion.
- Evaluacion de compromiso entre velocidad y precision: con las tres variantes se puede medir en el mismo hardware el coste de ir de Q8_0 (103,5 tokens/s, 1,83 GB) a Q4_K_M (159,7 tokens/s, 1,11 GB) o IQ2_M (187,3 tokens/s, 0,81 GB) antes de elegir una configuracion.

## Benchmarks y rendimiento

Precision declarada por el autor (evaluacion emparejada frente al base BF16):

| Variante | Tamano en disco | Compresion | ARC-MC | GSM8K | MATH-500 | Estado |
|---|---:|---:|---:|---:|---:|---|
| Base BF16 | 4,07 GB | 1,00x | 83,00 % | 77,40 % | 49,40 % | Referencia |
| Q8_0 (recomendada) | 1,83 GB | 2,22x | 83,40 % (+0,40 pp) | 77,80 % (+0,40 pp) | 48,00 % (-1,40 pp) | Recomendada |
| Q4_K_M | 1,11 GB | 3,67x | 81,60 % (-1,40 pp) | 75,20 % (-2,20 pp) | 47,00 % (-2,40 pp) | Evidencia insuficiente |
| IQ2_M | 0,81 GB | 5,02x | 68,40 % (-14,60 pp) | 54,00 % (-23,40 pp) | 30,60 % (-18,80 pp) | Por debajo del objetivo, no recomendada |

Velocidad medida en un unico host (NVIDIA RTX 2000 Ada Generation, una peticion a la vez, prompt fijo, 128 tokens generados, 5 ensayos):

| Fichero | Mediana tokens/s |
|---|---:|
| Qwen3-1.7B-Turbo-Q8_0.gguf | 103,5 |
| Qwen3-1.7B-Turbo-Q4_K_M.gguf | 159,7 |
| Qwen3-1.7B-Turbo-IQ2_M.gguf | 187,3 |

Comparativa emparejada frente a Unsloth Qwen3-1.7B (UD-IQ2_M), 500 items por benchmark, temperatura 0, seed 42, contexto 16384, llama.cpp 1e03720e2f07:

| Benchmark | Items | Omega Factory | Unsloth | Delta | IC 95 % | Resultado |
|---|---:|---:|---:|---:|---:|---|
| ARC-MC | 500 | 68,40 % | 66,20 % | +2,20 pp | [-2,34, +6,75] | Omega Factory |
| GSM8K | 500 | 54,00 % | 37,60 % | +16,40 pp | [+11,79, +21,06] | Omega Factory |
| MATH-500 | 500 | 30,60 % | 20,60 % | +10,00 pp | [+6,35, +13,83] | Omega Factory |
| Pooled | 1500 | 51,00 % | 41,47 % | +9,53 pp | no disponible | Omega Factory |

Huella y velocidad frente a Unsloth en Q2:

| Build | Fichero | Disco | VRAM | Prompt tok/s | Decode tok/s |
|---|---|---:|---:|---:|---:|
| Omega Factory | Qwen3-1.7B-Turbo-IQ2_M.gguf | 810,3 MB | 2710 MiB | 2209,2 | 185,2 |
| Unsloth Qwen3-1.7B | Qwen3-1.7B-UD-IQ2_M.gguf | 708,7 MB | 2622 MiB | 2174,5 | 194,0 |

## Requisitos de hardware

- VRAM: el autor indica que la huella del fichero no equivale a VRAM; para la variante IQ2_M se mide un pico de 2710 MiB en su entorno de evaluacion. No se publican picos de VRAM para Q8_0 ni Q4_K_M.
- GPU de referencia del autor: NVIDIA RTX 2000 Ada Generation, con offload completo de capas (`-ngl 99`) y Flash Attention activado.
- Cabe en GPU de consumo: las tres variantes caben con holgura en tarjetas consumer de 8 GB o superiores si se limita la longitud de contexto; los datos publicados solo cubren la RTX 2000 Ada, no se documentan mediciones en RTX 4090, RTX 3090, etc.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; los comandos exactos estan en la model card.
- Throughput medido: 103,5 tokens/s en Q8_0, 159,7 en Q4_K_M y 187,3 en IQ2_M, con un prompt fijo y una peticion concurrente. Para contexto 16384 y lote evaluado, el prompt se procesa a 2209,2 tokens/s en IQ2_M.
- La memoria real depende del backend, del tamano de lote y de la longitud de contexto; el autor recomienda hacer perfilado de pico de memoria antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|---|
| Omega-Factory Qwen3-1.7B-Turbo (este) | 1,72 B | 40960 | GGUF (Q8_0, Q4_K_M, IQ2_M) | Apache 2.0 | Q8_0: 83,4 % ARC-MC, 77,8 % GSM8K, 48,0 % MATH-500 | Hugging Face, 0 descargas |
| Unsloth Qwen3-1.7B (UD-IQ2_M) | 1,72 B | no disponible | GGUF (UD-IQ2_M) | Apache 2.0 (base) | 66,2 % ARC-MC, 37,6 % GSM8K, 20,6 % MATH-500 | Hugging Face |
| Qwen/Qwen3-1.7B (base BF16) | 1,72 B | 40960 | safetensors | Apache 2.0 | 83,0 % ARC-MC, 77,4 % GSM8K, 49,4 % MATH-500 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion IQ2_M degrada de forma severa la precision: -14,6 pp en ARC-MC, -23,4 pp en GSM8K y -18,8 pp en MATH-500 respecto al BF16. El propio autor la marca como no recomendada.
- La variante Q4_K_M queda calificada como "not enough evidence": las perdidas declaradas son de hasta 2,4 pp y no se ha demostrado significancia estadistica.
- El idioma declarado en el repositorio es unicamente ingles; no se documenta cobertura multilingue, por lo que no debe asumirse buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de veracidad o de tasa de alucinacion.
- Los resultados de velocidad proceden de un unico host, un prompt fijo, una peticion concurrente y 5 ensayos; no son extrapolables a otros entornos ni a cargas con alta concurrencia.
- El modelo no muestra en la informacion disponible capacidades de tool calling, agentes, vision ni modo de razonamiento explicito.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye como aviso que el contenido es de su model card y que la huella en disco no equivale a VRAM: hay que validar el pico de memoria en produccion.
- El repositorio tiene 0 descargas y 0 likes y se creo el 31-12-2026; existe poco historial de uso comunitario que respalde los resultados frente a cuantizaciones mas establecidas.
- Es un derivado de Qwen3-1.7B: los sesgos y limitaciones del modelo base no se documentan en esta card y deben consultarse en la del original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Omega-Factory/Qwen3-1.7B-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Pagina de la release en Omega Factory: https://omega-factory.ai/models/qwen3-1-7b-turbo
