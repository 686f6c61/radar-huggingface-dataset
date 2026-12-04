# webmp3/Sakura-MiniCPM5-15B-A2.5B-Uncensored-GGUF

## Resumen

Sakura-MiniCPM5-15B-A2.5B-Uncensored-GGUF es una cuantizacion GGUF de tipo Q2_K del modelo webmp3/MiniCPM5-15B-A2.5B-Uncensored, un fine-tune sin censura del MiniCPM5-15B-A2.5B de OpenBMB. El modelo original emplea una arquitectura Mixture of Experts (MoE) denominada `minicpm5_moe`, con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, segun se deduce de la nomenclatura A2.5B. Esta publicacion concreta la firma el usuario webmp3 como cuantizacion comunitaria independiente, no como lanzamiento oficial del autor original.

El interes practico de esta ficha reside en que reduce un modelo MoE de 15B desde 30 GB en BF16 hasta 5,6 GB en Q2_K, lo que permite ejecutarlo en hardware de consumo con VRAM limitada. La cuantizacion se genero por requerimiento de un GGUF BF16 intermedio usando el `convert_hf_to_gguf.py` oficial de llama.cpp y posteriormente el pipeline de cuantizacion estandar, sin calibracion por matriz de importancia.

El modelo solo declara soporte para ingles y chino, tiene licencia Apache 2.0 y esta pensado para despliegues locales mediante llama.cpp, LM Studio u Ollama. No se han publicado resultados de benchmarks, perplexity ni puntuaciones de calidad en la informacion disponible, por lo que cualquier evaluacion de rendimiento queda pendiente de validacion por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minicpm5_moe (Mixture of Experts, transformer) |
| Parametros totales | 15.002.556.640 (15,0 B) |
| Parametros activos | 2,5 B (segun nomenclatura A2.5B) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 8192`, pero no se declara contexto nativo) |
| Tipos de cuantizacion | Q2_K (unico archivo publicado en este repo) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q2_K); origen safetensors bfloat16 |

## Arquitectura y entrenamiento

La arquitectura es `minicpm5_moe`, una variante Mixture of Experts del transformer MiniCPM5 de OpenBMB. Con 15,0 B de parametros totales y 2,5 B activos por token, el modelo sigue el patron de eficiencia computacional tipico de los MoE: alta capacidad de almacenamiento con coste de inferencia reducido. El modelo base declarado es openbmb/MiniCPM5-15B-A2.5B, sobre el que webmp3 aplico un fine-tune orientado a eliminar restricciones de contenido (uncensored). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La publicacion aqui descrita es exclusivamente una cuantizacion. El proceso consistio en convertir los pesos safetensors originales a un GGUF BF16 mediante el script oficial de llama.cpp (revision `9a811bab3c4242226acfcdff4b75e64d590a1e0f`) y despues requerir ese BF16 a Q2_K. No se ejecuto calibracion por matriz de importancia. El archivo Q2_K contiene 195 tensores en Q2_K, 83 en Q3_K, 28 en Q4_K, 1 en Q6_K y 111 en F32, reflejando que llama.cpp mantiene ciertos tensores (normalizacion, embeddings) en mayor precision. La verificacion incluyo carga real en llama.cpp (build `b12969-74e7f4465`) y una generacion de texto, pero no pruebas de calidad.

## Capacidades

- Generacion de texto en ingles y chino, con el estilo y sesgos propios de un fine-tune sin censura.
- Razonamiento multi-paso y conversacion multi-turno, herencia del modelo base MiniCPM5.
- Capacidad de codigo y matematicas presumible del modelo base, aunque no validada en esta cuantizacion.
- Soporte de tool calling y function calling: no declarado en la informacion disponible para este fine-tune.
- Capacidades de agente: no declaradas explicitamente; dependen del modelo base.
- Multilingue limitado a en y zh; no se declara soporte para castellano ni otras lenguas.
- Sin modo thinking declarado, sin vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue local en equipos con GPU de consumo: el archivo Q2_K de 5,6 GB cabe en GPUs de 8 GB de VRAM, permitiendo ejecutar un MoE de 15B en portatiles o estaciones modestas mediante llama.cpp u Ollama.
- Prototipado de chatbots en ingles o chino: el modelo puede gestionar conversaciones multi-turno en local sin depender de APIs externas, util para demos y pruebas de concepto.
- Generacion de contenido creativo sin restricciones de filtrado: el fine-tune uncensored esta orientado a escritura de ficcion, roleplay y textos donde los modelos alineados rechazan peticiones.
- Investigacion sobre alineacion y censura: comparar las respuestas de este fine-tune frente al MiniCPM5 original permite estudiar el efecto del fine-tuning sin censura en el comportamiento del modelo.
- Servidor compatible con OpenAI en local: mediante `llama-server` se expone un endpoint `/v1` que permite integrar el modelo en herramientas que hablan el protocolo de OpenAI sin coste de API.
- Experimentacion con cuantizacion extrema: Q2_K es una de las cuantizaciones mas agresivas; este repo sirve para medir la degradacion de calidad de un MoE de 15B a 2,5 bits efectivos por peso en tareas reales.
- Evaluacion de arquitecturas MoE en hardware limitado: util para investigadores que quieran medir throughput y latencia de un MoE con 2,5B activos en GPUs pequenas antes de invertir en hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ninguna puntuacion de codigo, perplexity ni calidad salvo que se liste un valor medido, y no se lista ninguno. La unica verificacion realizada es que el archivo carga en llama.cpp y genera texto correctamente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB para los pesos Q2_K, mas overhead de contexto KV cache; con `-c 8192` se recomienda al menos 8 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090; en el segmento profesional, A100 o H100 si se busca throughput alto, aunque para Q2_K son sobredimensionadas.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM; en GPUs de 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama (`ollama run hf.co/webmp3/...:Q2_K`). Requiere una version de llama.cpp que soporte la arquitectura `minicpm5_moe` (probado con build `b12969-74e7f4465`).
- Latencia y throughput: no disponibles. Al ser un MoE con 2,5B activos, se espera un throughput superior al de un modelo denso de 15B, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Sakura-MiniCPM5-15B-A2.5B-Uncensored (Q2_K) | 15,0 B | 2,5 B | no disponible | Apache 2.0 | GGUF Q2_K |
| MiniCPM5-15B-A2.5B (openbmb, base) | 15,0 B | 2,5 B | no disponible | no disponible en esta ficha | safetensors |
| MiniCPM5-15B-A2.5B-Uncensored (webmp3, original) | 15,0 B | 2,5 B | no disponible | Apache 2.0 | safetensors, BF16 GGUF |
| Alternativas MoE de tamano similar (p. ej. Qwen MoE) | variable | variable | variable | variable | no comparable directamente sin datos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia y formatos.

## Limitaciones y advertencias

- La cuantizacion Q2_K es extremadamente agresiva (aproximadamente 2,5 bits efectivos por peso en la mayoria de tensores); se espera una degradacion notable de calidad frente al BF16, aunque no se ha medido.
- No hay benchmarks, perplexity ni evaluaciones de calidad publicadas; no se puede afirmar que el modelo mantenga las capacidades del base tras la cuantizacion.
- El fine-tune es "uncensored": puede generar contenido que modelos alineados rechazan, con implicaciones legales y de seguridad en produccion.
- Solo soporta ingles y chino; no se declara castellano ni otros idiomas.
- No se declara longitud de contexto nativa; el ejemplo de servidor usa 8192 tokens, pero no es un dato oficial del modelo.
- La cuantizacion la realiza un tercero (webmp3) y no es una publicacion oficial de OpenBMB; la calidad del proceso no esta auditada mas alla de la verificacion de carga.
- Licencia Apache 2.0 permite uso comercial con atribucion, pero el caracter uncensored puede incumplir politicas de plataformas o normativas locales.
- No se han publicado resultados de benchmarks en la informacion disponible sobre tool calling, agentes o capacidades de codigo en esta cuantizacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-MiniCPM5-15B-A2.5B-Uncensored-GGUF
- Modelo original (uncensored): https://huggingface.co/webmp3/MiniCPM5-15B-A2.5B-Uncensored
- GGUF BF16 intermedio: https://huggingface.co/webmp3/Sakura-MiniCPM5-15B-A2.5B-Uncensored-BF16-GGUF
- Modelo base declarado: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model card original en el commit cuantizado: https://huggingface.co/webmp3/MiniCPM5-15B-A2.5B-Uncensored/blob/8e1b031a5cbe22fd98c1014b38b976b2a74ddab7/README.md
