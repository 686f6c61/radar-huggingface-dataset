# webmp3/Sakura-MiniCPM5-15B-A2.5B-GGUF

## Resumen

Sakura-MiniCPM5-15B-A2.5B-GGUF es una cuantizacion comunitaria, no oficial, del modelo openbmb/MiniCPM5-15B-A2.5B en formato GGUF. El autor, webmp3, parte del fichero BF16 GGUF publicado por OpenBMB (30,0 GB) y genera cuatro variantes de cuantizacion (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) mediante requantizacion de un GGUF ya existente, sin recalibracion con matrices de importancia. El objetivo es reducir el peso en disco y los requisitos de memoria para facilitar el despliegue en llama.cpp, LM Studio y Ollama.

El modelo subyacente es un Mixture of Experts de arquitectura `minicpm5_moe` con 15.002.556.640 parametros totales y 2,5 mil millones de parametros activos por token, segun la nomenclatura del identificador. Esta relacion de activacion reducida es lo que hace atractivo el modelo: se obtiene la capacidad de un modelo de 15B con un coste computacional por token cercano al de un 2,5B. La cuantizacion Q4_K_M ocupa 9,1 GB, un 70 % menos que el BF16 original.

La relevancia de esta ficha es practica: permite ejecutar un MoE de 15B en hardware de consumo con cuantizaciones de 5,6 a 10,7 GB. La model card declara verificacion de estructura GGUF valida y una prueba de inferencia real con cada fichero cargado en llama.cpp. No se aportan benchmarks de calidad, perplejidad ni puntuaciones de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `minicpm5_moe` (Mixture of Experts) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2,5 mil millones (segun nomenclatura del modelo) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 8192`) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requantizado desde BF16 GGUF) |

## Arquitectura y entrenamiento

La arquitectura declarada es `minicpm5_moe`, un transformer con mezcla de expertos. El modelo base es openbmb/MiniCPM5-15B-A2.5B, del que se conoce el commit de origen `9f0e57b2c67d789c4d746ea10090653fa37886c9` y el SHA-256 del fichero BF16 fuente (`46fafffe4cfa5349e07837399509bcf513628f97df231a13f6815ed9ffceb018`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

El proceso de cuantizacion es una requantizacion de GGUF existente: no se convirtio el checkpoint BF16/safetensors original y no se ejecuto calibracion con matrices de importancia. Las etiquetas de cuantizacion corresponden a los presets de llama.cpp; como llama.cpp mantiene algunos tensores (por ejemplo, pesos de normalizacion) en mayor precision, no todos los tensores se almacenan en el tipo nominal. La prueba de inferencia se realizo con el build `b12948-18264f8ee` de llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles y chino, segun los idiomas declarados.
- Razonamiento y generacion de codigo: capacidad esperable por la arquitectura del modelo base, aunque no se aportan benchmarks que la cuantifiquen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh; no se declara soporte de castellano.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (9,1 GB) permite cargar el modelo en una GPU con 12-16 GB de VRAM y servirlo con llama.cpp u Ollama para prototipos y pruebas internas.
- Servidor compatible con la API de OpenAI: `llama-server` expone un endpoint en `/v1` que permite sustituir un backend remoto por este modelo en aplicaciones ya integradas con el formato OpenAI, con contexto configurable (el ejemplo usa 8192 tokens).
- Chat conversacional en ingles o chino: el modelo esta orientado a dialogos multi-turno; su ventana de contexto permite mantener historial de conversacion, aunque el limite exacto no esta documentado.
- Experimentacion con arquitecturas MoE: al tener 15B totales y 2,5B activos, sirve para estudiar el equilibrio entre calidad y coste computacional por token en entornos de investigacion con recursos limitados.
- Evaluacion comparativa de cuantizaciones: disponer de cuatro niveles (Q2_K a Q5_K_M) con hashes y tamanos exactos permite medir la degradacion de calidad frente al BF16 en tareas propias.
- Integracion en LM Studio para usuarios de escritorio: el modelo se puede buscar en la pestana Discover y cargar directamente, lo que facilita pruebas sin configuracion de servidor.
- Pipelines de generacion de texto en chino: para aplicaciones que requieran procesamiento de texto en chino con licencia Apache 2.0 y despliegue on-premise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ninguna puntuacion de codigo, perplejidad o calidad salvo que se liste un valor medido, y no se lista ninguno. Solo se declara verificacion de estructura GGUF valida y una prueba de inferencia real por fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas el overhead de contexto y cache KV. Q2_K ~5,6 GB, Q3_K_M ~7,2 GB, Q4_K_M ~9,1 GB, Q5_K_M ~10,7 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q4_K_M; GPUs de 8 GB para Q2_K con contexto reducido. A100/H100 no son necesarias para estas cuantizaciones, aunque permitirian mayor contexto y throughput.
- Cabe en GPU de consumo: si, en todas las variantes con GPUs de 8 GB o mas, dependiendo del contexto configurado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio y Ollama. Se requiere un build de llama.cpp que soporte la arquitectura `minicpm5_moe` (probado con `b12948-18264f8ee`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Sakura-MiniCPM5-15B-A2.5B (esta ficha) | 15,0B | 2,5B | no disponible | apache-2.0 | GGUF |
| openbmb/MiniCPM5-15B-A2.5B (original) | 15,0B | 2,5B | no disponible | apache-2.0 | GGUF BF16 |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base del que se deriva: el original en BF16 GGUF pesa 30,0 GB frente a los 5,6-10,7 GB de las cuantizaciones. No se dispone de datos de rendimiento para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria independiente, no una release oficial de OpenBMB; los autores originales no la respaldan.
- La requantizacion parte de un GGUF BF16 y no de safetensors, y no se ejecuto calibracion con matrices de importancia, lo que puede degradar mas la calidad que una cuantizacion calibrada, especialmente en Q2_K y Q3_K_M.
- No hay benchmarks de calidad, perplejidad ni codigo: no se puede afirmar el nivel de degradacion respecto al BF16 sin medirlo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial y redistribucion con atribucion; se debe mantener la atribucion a OpenBMB y a webmp3.
- Requiere un build de llama.cpp que soporte `minicpm5_moe`; versiones antiguas fallaran al cargar el modelo. LM Studio y Ollama no fueron probados por el autor.
- La longitud de contexto real no esta documentada; el ejemplo de servidor usa 8192 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Model card del modelo base en el commit de origen: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF/blob/9f0e57b2c67d789c4d746ea10090653fa37886c9/README.md
- llama.cpp: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
