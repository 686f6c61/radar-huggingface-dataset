# spacecatjp/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B es un modelo multimodal de tipo image-text-to-text desarrollado por meta-models, publicado en diciembre de 2026. Esta ficha cubre `spacecatjp/Muse-Glimmer-1.5-30B-GGUF`, la cuantizacion GGUF elaborada por el usuario spacecatjp a partir de los pesos originales `meta-models/Muse-Glimmer-1.5-30B` y de la variante `meta-models/Muse-Glimmer-1.5-30B-NVFP4`. El modelo resuelve tareas de generacion de texto y comprension de imagenes con un flujo de razonamiento configurable (niveles de esfuerzo medium y xhigh), orientado a usos conversacionales y de agentes.

La publicacion es relevante porque el autor ofrece 16 variantes GGUF con distintos metodos de cuantizacion -incluidas tecnicas imatrix (IM), importance-based (UIM) y Q3-Protect-QEP con proteccion selectiva de capas FFN y atencion- con mediciones publicas sobre una RTX 5090: velocidad de decodificacion de 101,58 tokens/s en promedio con llama-bench, y resultados de tareas SQL ejecutadas en paralelo. El peso completo del modelo es de 27.854.794.240 parametros (~27,85 mil millones), con licencia Apache 2.0.

La model card proporcionada no detalla la arquitectura (si es densa o MoE), la longitud de contexto nativa, los idiomas oficiales ni el esquema de entrenamiento. Tampoco se han publicado resultados de benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; familia `muse_glimmer`; no se especifica transformer denso, MoE o hibrido) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor nativo; en las pruebas del autor se usan 4.608 y 9.216 tokens por slot (`-c 9216 -np 1`) |
| Tipos de cuantizacion | GGUF: Q3_K_S, Q3_K_S-IM, Q3-protect, Q3-Protect-QEP, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, Q3_K_S-UIM, Q4_K_M-UIM, Q5_K_M-UIM, Q6_K-UIM, Mix-IQ4_XS, Mix-Q4_K_XL, NVFP4; proyector multimodal mmproj en F16 |
| Idiomas soportados | no disponible (la model card incluye evaluacion en japones e ingles, pero no declara lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto) + mmproj F16 (3,85 GB) para entrada de imagen |

## Arquitectura y entrenamiento

La informacion disponible indica que Muse-Glimmer-1.5-30B es un modelo multimodal de pipeline `image-text-to-text` con capacidades de razonamiento configurable: la model card menciona niveles de esfuerzo ("medium" y "xhigh") que se ajustan en la peticion de chat, y un presupuesto de salida que incluye las etiquetas think del razonamiento. La variante GGUF es una cuantizacion de los pesos originales `meta-models/Muse-Glimmer-1.5-30B` y `meta-models/Muse-Glimmer-1.5-30B-NVFP4`. No se especifica el tipo de transformer (denso frente a MoE), el numero de capas, el mecanismo de atencion ni si existe decodificacion especulativa.

El autor documenta el proceso de cuantizacion con detalle tecnico: las variantes IM aplican matrices de importancia (imatrix), las UIM aplican un enfoque unificado de importancia, y Q3-Protect-QEP protege selectivamente capas FFN (la variante FFN28 reduce la divergencia KL media respecto a BF16 un 46,2 % en texto en japones y un 36,2 % en Python) y cuantiza la atencion en Q4_K. La model card no describe los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO o entrenamiento con refuerzo, por lo que estos puntos quedan como no disponibles.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`), mediante el proyector multimodal `mmproj-Muse-Glimmer-1.5-30B-F16.gguf`.
- Razonamiento configurable con niveles de esfuerzo "medium" y "xhigh" y presupuesto de tokens de salida controlable (la model card sugiere 4.096 tokens para tareas SQL en modo medium y 8.192 en modo xhigh).
- Generacion de codigo orientada a SQL: en las pruebas del autor el modelo resuelve tareas de escritura y ejecucion de consultas SQLite (muse-sql-v1).
- Ejecucion con llama.cpp: las pruebas usan `llama.cpp` b13683/b13717 con Flash Attention, temperatura 0 y semilla fija.
- Compatibilidad con endpoints (`endpoints_compatible`) segun las etiquetas del Hub.
- Soporte de tool calling, function calling, agentes multi-paso, vision avanzada o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de consultas SQL en produccion: el modelo resuelve tareas SQLite (8 tareas concurrentes en las pruebas del autor con resultados 8/8 en varias cuantizaciones). Puede integrarse como generador de SQL supervisado en pipelines de analitica donde las consultas se validan contra la base de datos.
- Asistente conversacional autoalojado: la etiqueta `conversational` y la disponibilidad de cuantizaciones de 12,5 a 29,6 GB permiten desplegarlo en una estacion de trabajo con 16-32 GB de VRAM como chatbot de codigo abierto con licencia Apache 2.0.
- Descripcion y analisis de imagenes: con el mmproj F16 (3,85 GB) el modelo acepta entradas de imagen y texto, util para clasificacion asistida, extraccion de informacion de capturas o revision de contenido visual en flujos automatizados.
- Razonamiento con presupuesto controlable para tareas de extraccion de datos: el modo "medium" con 4.096 tokens de salida sirve para tareas cerradas y rapidas, y "xhigh" con 8.192 tokens para tareas que requieren mas pasos de razonamiento antes de emitir la respuesta.
- Evaluacion y comparacion de cuantizaciones en investigacion: el repositorio incluye mediciones de PPL y KL respecto a BF16 en japones y Python, lo que permite a investigadores reproducir el analisis de degradacion por cuantizacion y elegir variante segun memoria disponible.
- Despliegue en entornos con VRAM limitada: la variante Q3-Protect-QEP (12,5 GiB) cabe en una GPU de 16 GB y mantiene resultados 8/8 en las tareas SQL probadas, adecuada para servidores modestos o GPUs de consumo de gama alta.
- Servicio local en Windows con llama.cpp: la model card documenta el flujo exacto (llama.cpp b13717, Flash Attention, `-c 9216 -np 1`) para montar un servidor de inferencia local con un solo usuario concurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. El autor publica, en cambio, mediciones propias de tareas SQLite y metricas de fidelidad de cuantizacion:

Resultados en tareas SQL (8 tareas SQLite concurrentes, RTX 5090, llama.cpp b13717, Flash Attention, temperatura 0, semilla 1):

| GGUF | Tamano (GB) | medium 4.096 |

|---|---|---|
| Q3_K_S | 12,512 | 7/8 - 62,01 s |
| Q3_K_S-IM | 12,512 | 7/8 - 61,59 s |
| Q3-protect | 12,737 | 8/8 - 56,00 s |
| Q3-Protect-QEP | 13,419 | 8/8 - 34,67 s |
| Q3_K_M | 13,681 | 8/8 - 40,40 s |
| Q4_K_M | 16,935 | 7/8 - 35,08 s |
| Q5_K_M | 19,811 | 8/8 - 47,00 s |
| Q6_K | 22,867 | 8/8 - 50,62 s |
| Q8_0 | 29,613 | 8/8 - 61,81 s |
| Q3_K_S-UIM | 12,512 | 7/8 - 45,06 s |
| Q4_K_M-UIM | 16,935 | 8/8 - 38,62 s |
| Q5_K_M-UIM | 19,811 | 8/8 - 33,77 s |
| Q6_K-UIM | 22,867 | 8/8 - 61,09 s |
| Mix-IQ4_XS | 15,679 | 8/8 - 27,78 s |
| Mix-Q4_K_XL | 15,686 | 8/8 - 29,74 s |
| NVFP4 | 17,620 | 8/8 - 35,40 s |

Fidelidad de cuantizacion (PPL y divergencia KL respecto a BF16):

| Modelo | JA PPL | JA KL | Python PPL | Python KL | Top-1 JA / Python |
|---|---|---|---|---|---|
| Q3-protect | 7,0809 | 0,098296 | 2,8280 | 0,074316 | 85,46 % / 93,20 % |
| QEP only | 6,8592 | 0,081592 | 2,7802 | 0,069636 | 86,73 % / 92,94 % |
| AttnQ4_K + QEP | 6,7333 | 0,064773 | 2,7098 | 0,057245 | 87,81 % / 93,99 % |
| Q3-Protect-QEP (FFN28) | 6,6378 | 0,052909 | 2,6691 | 0,047397 | 89,61 % / 94,90 % |
| Q3_K_M + QEP + IM | 6,6354 | 0,052381 | 2,6900 | 0,047280 | 88,63 % / 94,31 % |
| Q4_K_M | no disponible (dato truncado en la model card) | no disponible | no disponible | no disponible | no disponible |

Velocidad de decodificacion: 101,58 tokens/s promedio en cinco ejecuciones con llama-bench b13717 (sin prompt, 256 tokens generados); 101,86 tokens/s en Q3-Protect-QEP a profundidad de contexto cero en una RTX 5090.

## Requisitos de hardware

- VRAM por variante (valores de la model card, decimal GB, incluyendo uso de escritorio):
  - 16 GB: Q3_K_S-IM o Q3-protect para texto; imagenes a 8K con Q3_K_S-IM y `--no-mmproj-offload`.
  - 24 GB: Q5_K_M para texto; Q4_K_M para imagenes a 8K.
  - 32 GB: Q6_K para margen extra o Q8_0 para maxima fidelidad; Q6_K para imagenes a 8K.
- GPU recomendadas: RTX 5090 (mediciones reales del autor). Las indicaciones de 16 y 24 GB son estimaciones, no mediciones. No se publican datos para A100, H100 ni RTX 4090.
- Cabe en GPUs de consumo: si, con Q3-Protect-QEP (12,4976 GiB) o Q3_K_S/Q3_K_M en tarjetas de 16 GB procedentes de gama alta; las variantes Q4-Q5 quedan en el rango de 24 GB.
- Opciones de despliegue: llama.cpp (entorno documentado) y el runtime compatible con GGUF; la etiqueta `endpoints_compatible` indica compatibilidad con endpoints del Hub. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: 101,58 tokens/s promedio en decodificacion a contexto cero; las tareas SQL de 8 unidades tardan entre 27,78 s (Mix-IQ4_XS) y 62,01 s (Q3_K_S) en modo medium, y entre 75,86 s (NVFP4) y 178,54 s (Q3_K_S) en modo xhigh. Los tiempos incluyen calificacion y excluyen carga del modelo.

## Comparativa con modelos similares

No disponible: la model card no compara con otros modelos y no se proporcionan alternativas en la informacion recibida.

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF | ~27,85 mil millones | no disponible | 8/8 tareas SQL propias | Apache 2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: el modelo usa razonamiento con etiquetas think que consume presupuesto de salida; la model card advierte que en modo medium el razonamiento puede agotar el presupuesto de 4.096 tokens en tareas SQL, lo que obliga a subir a xhigh o ampliar el presupuesto.
- Limitaciones de contexto: no se especifica el contexto nativo; las pruebas del autor usan 4.608 o 9.216 tokens por slot y un unico usuario concurrente (`-np 1`). El uso con mas concurrencia no esta validado.
- Limitaciones de idioma: no hay lista oficial de idiomas; las pruebas de fidelidad de cuantizacion cubren japones y Python, pero no garantizan calidad en otros idiomas.
- Restricciones de licencia: Apache 2.0 permitiria uso comercial, pero conviene verificar la licencia de los pesos originales `meta-models/Muse-Glimmer-1.5-30B` y de la variante NVFP4, que no se detalla en la informacion disponible.
- Caveats para produccion: los resultados de las tareas SQL son de muestra pequena (8 tareas) y no equivalen a fiabilidad en produccion; las estimaciones de VRAM para 16 y 24 GB son aproximadas; el proyector multimodal anade 3,85 GB de VRAM adicional; el metodo de cuantizacion afecta a la calidad (KL de Q3-protect es el doble que el de Q3-Protect-QEP en japones).
- Publicacion de terceros: el repositorio lo mantiene un usuario independiente (spacecatjp), no el autor original del modelo, por lo que conviene verificar los pesos originales y el SHA-256 publicado en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF
- README en japones: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF/blob/main/README.ja.md
- Modelo fuente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Repositorio de construccion y evaluacion: https://github.com/spacecatjp/muse-glimmer-1.5-30b-gguf
- Sumas SHA-256: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
