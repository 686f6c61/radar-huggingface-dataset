# superbolt-labs/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es una familia de cuantizaciones GGUF publicada por superbolt-labs a partir del checkpoint BF16 de meta-models/Muse-Glimmer-1.5-30B, un transformer multimodal denso de aproximadamente 29,6B de parametros (27.854.794.240 parametros de pesos completos segun los metadatos del Hub). El modelo combina un backbone de texto de 52 bloques con un codificador visual ViT-G/14 de 50 capas, lo que permite entrada de imagen, video y texto (pipeline `image-text-to-text`).

La aportacion especifica de esta publicacion no es el modelo base, sino el proceso de cuantizacion: se evaluaron doce cuantizaciones de texto y once superaron el umbral de fidelidad de 0,20 nats de KLD medio (divergencia KL respecto al BF16 de referencia). Cada nivel publica mediciones de KLD en cinco dominios, coincidencia top-1 y perplejidad, ademas de incluir un proyector de vision mixto INT4/Q8 y un drafter DFlash-2 para decodificacion especulativa.

Es relevante para desarrolladores porque permite ejecutar un modelo multimodal de ~30B con contexto configurado de 1.048.576 tokens en hardware de consumo o en una unica GPU de datacenter, con datos objetivos de degradacion por nivel de cuantizacion en lugar de afirmaciones genericas de "calidad preservada". La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (52 bloques de texto: 13 de atencion completa y 39 de atencion con ventana deslizante; percepcion ViT-G/14 de 50 capas) |
| Parametros totales | ~29,6B (27.854.794.240 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens configurados; ventana deslizante de 2.048 tokens en 39 de los 52 bloques |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M, IQ2_S, IQ2_XS (IQ2_XXS retenida por superar el umbral de KLD) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

Otras especificaciones de arquitectura declaradas: anchura oculta de 6.656, 32 cabezas de consulta y 2 cabezas KV con dimension de cabeza 128 (atencion GQA), y un drafter DFlash-2 de 5 capas con 15 propuestas. El proyector de vision mixto INT4/Q8 y el drafter anaden 3,30 GiB a los pesos del checkpoint.

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal denso de aproximadamente 29,6B de parametros. El backbone de texto tiene 52 bloques: 13 con atencion completa y 39 con atencion de ventana deslizante de 2.048 tokens, una combinacion que reduce el coste de atencion en secuencias largas manteniendo acceso global periodico al contexto. La atencion usa 32 cabezas de consulta y solo 2 cabezas KV (GQA con ratio 16:1), lo que reduce notablemente la memoria de la cache KV. El modulo de percepcion es un ViT-G/14 de 50 capas que procesa imagenes y video. El contexto configurado alcanza 1.048.576 tokens.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card: no hay datos de numero de tokens, composicion del dataset ni si se empleo RLHF, DPO u otra alineacion. Lo que si se documenta es el proceso de cuantizacion de esta publicacion, que constituye su innovacion tecnica principal:

- **Model X-Ray**: se midieron 722 tensores estaticos de pesos y todos los forward hooks de las 52 capas de texto sobre la revision BF16 `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`. Los bloques de alta sensibilidad (0, 1, 5, 7, 8, 9, 50 y 51) reciben precision elevada; las proyecciones K/V de atencion global retienen mayor precision y los outliers de atencion mas fuertes en las capas 1, 43 y 51 reciben proteccion Q8_0 en los niveles bajos.
- **Calibracion**: 64 rollouts nativos on-policy y 120 fragmentos de matriz de importancia (imatrix), evaluados sobre cinco dominios disjuntos no vistos, con KV en BF16 y modelo profesor, ventanas de 512 tokens y hasta 8 fragmentos por dominio.
- **Decodificacion especulativa**: el drafter DFlash-2 (5 capas, 15 propuestas) se distribuye como companero del checkpoint para acelerar la generacion.

## Capacidades

- Generacion de texto conversacional en formato chat (`conversational` en los tags del Hub).
- Comprension de imagen y video: pipeline `image-text-to-text` con codificador ViT-G/14 de 50 capas.
- Contexto largo de hasta 1.048.576 tokens configurados, con atencion global intercalada cada pocos bloques de ventana deslizante.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido, con 15 propuestas por paso.
- Cuantizacion con fidelidad verificada: once niveles con KLD medio entre 0,00056 y 0,16403 nats respecto al BF16 y coincidencia top-1 entre 99,42% y 87,48%.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y con el ecosistema llama.cpp.
- Soporte de tool calling, function calling, agentes y modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub figura como no disponible).

## Casos de uso

- **Analisis de documentos extensos con imagenes intercaladas**: el contexto configurado de 1.048.576 tokens permite cargar informes, contratos o expedientes completos con figuras y tablas, y hacer preguntas sobre el conjunto sin trocear el documento. La atencion global en 13 de los 52 bloques mantiene coherencia entre secciones alejadas.
- **Procesamiento de video para extraccion de eventos**: el ViT-G/14 acepta video ademas de imagen, lo que habilita tareas de descripcion de clips, deteccion de objetos o resumen de secuencias en pipelines de analitica de medios.
- **Despliegue en GPU de consumo con cuantizacion agresiva**: los niveles IQ2_M (12,65 GiB de texto, 15,95 GiB con companeros) e IQ2_S (11,84 / 15,14 GiB) caben en tarjetas de 24 GB, con una degradacion medida de 0,10630 y 0,16380 nats de KLD respectivamente, lo que permite usar un modelo de ~30B multimodal en una RTX 4090.
- **Servicio de inferencia con requisitos de fidelidad alta**: el nivel Q8_0 (28,75 GiB de texto, 32,06 GiB con companeros) ofrece 0,00056 nats de KLD y 99,42% de coincidencia top-1, adecuado para tareas donde la degradacion de cuantizacion no es aceptable, como generacion de codigo o analisis tecnico.
- **Generacion acelerada con decodificacion especulativa**: el drafter DFlash-2 incluido permite reducir la latencia por token en despliegues interactivos, especialmente en los niveles bajos donde el ancho de banda de memoria es el cuello de botella.
- **Asistente multimodal en entornos con memoria limitada**: la combinacion de cuantizacion Q4_K_XL (18,90 GiB de texto, 22,21 GiB con companeros) y GQA con 2 cabezas KV reduce el coste de la cache KV, permitiendo sesiones conversacionales largas en una unica GPU de 24-32 GB.
- **Evaluacion y comparacion de cuantizaciones**: la publicacion incluye KLD por dominio, top-1 y perplejidad para once niveles, lo que sirve como referencia para equipos que necesitan elegir un compromiso tamano/fidelidad con datos medidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo proporciona metricas de fidelidad de cuantizacion respecto al BF16:

| Nivel | Texto (GiB) | Con companeros (GiB) | KLD medio (nats) | Top-1 | Perplejidad media | Estado |
|---|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 28,75 | 32,06 | 0,00056 | 99,42% | 3,619 | Disponible |
| SB-Q6_K_XL | 24,80 | 28,10 | 0,00114 | 99,15% | 3,621 | Disponible |
| SB-Q5_K_XL | 21,06 | 24,37 | 0,00234 | 98,40% | 3,624 | En cola de subida |
| SB-Q4_K_XL | 18,90 | 22,21 | 0,00791 | 97,20% | 3,639 | En cola de subida |
| SB-IQ4_XS | 17,45 | 20,75 | 0,01000 | 96,75% | 3,648 | En cola de subida |
| SB-Q3_K_XL | 15,95 | 19,25 | 0,03566 | 94,54% | 3,817 | En cola de subida |
| SB-IQ3_XXS | 14,41 | 17,72 | 0,04480 | 93,25% | 3,762 | En cola de subida |
| SB-Q2_K_XL | 13,25 | 16,55 | 0,08820 | 90,92% | 3,853 | En cola de subida |
| SB-IQ2_M | 12,65 | 15,95 | 0,10630 | 89,96% | 3,969 | En cola de subida |
| SB-IQ2_S | 11,84 | 15,14 | 0,16380 | 87,42% | 4,168 | En cola de subida |
| SB-IQ2_XS | 11,76 | 15,07 | 0,16403 | 87,48% | 4,172 | En cola de subida |
| SB-IQ2_XXS | 11,27 | 14,58 | 0,23003 | 85,82% | 4,397 | Retenida (supera el umbral) |

Como control, la model card cita el GGUF oficial INT4 QAD de Meta con 0,04507 nats de KLD, 94,07% de coincidencia top-1 y 14,61 GiB, lo que sitúa a IQ3_XXS (0,04480 nats, 14,41 GiB de texto) en un punto de fidelidad comparable con un tamano ligeramente inferior.

## Requisitos de hardware

- **VRAM estimada (solo pesos)**: entre 11,27 GiB (IQ2_XXS, retenida) y 28,75 GiB (Q8_0) para el texto; anadiendo el proyector de vision y el drafter (3,30 GiB en total), el rango util va de 14,58 a 32,06 GiB.
- **Memoria total de inferencia**: a los pesos hay que sumar la cache KV. Con 2 cabezas KV y dimension de cabeza 128, la cache es pequena por token, pero con contexto de 1.048.576 tokens el consumo crece de forma proporcional; la model card incluye graficos de capacidad de contexto por nivel Q8 pero no cifras textuales.
- **GPU de consumo**: los niveles IQ2_M (15,95 GiB con companeros) e IQ2_S (15,14 GiB) caben en tarjetas de 24 GB como la RTX 4090 o la RTX 3090. Q4_K_XL (22,21 GiB) cabe en 24 GB con margen estrecho para la cache KV; Q5_K_XL (24,37 GiB) y superiores requieren 32 GB o mas.
- **GPU de datacenter**: Q8_0 (32,06 GiB) y Q6_K_XL (28,10 GiB) caben en A100 40/80 GB, H100 80 GB o L40S 48 GB. No hay datos de rendimiento especificos por GPU en la informacion disponible.
- **Opciones de despliegue**: llama.cpp (formato nativo GGUF), y por extension los servidores basados en llama.cpp como Ollama o llama-server. El tag `endpoints_compatible` indica compatibilidad con endpoints gestionados. vLLM y TGI no se mencionan en la informacion disponible.
- **Latencia y throughput**: no se publican cifras concretas de tokens por segundo; la model card menciona mediciones de velocidad por nivel y el uso del drafter DFlash-2 para decodificacion especulativa, pero los valores no aparecen en el texto disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (esta publicacion) | ~29,6B denso, multimodal | 1.048.576 tokens configurados | GGUF, 11 niveles verificados por KLD | Apache 2.0 | Hugging Face (390 descargas) |
| Muse-Glimmer-1.5-30B (BF16 original, meta-models) | ~29,6B denso, multimodal | 1.048.576 tokens configurados | BF16 (safetensors, no confirmado en la informacion) | No disponible | Hugging Face (modelo base) |
| GGUF oficial INT4 QAD de Meta | ~29,6B denso, multimodal | No disponible | GGUF INT4 | No disponible | Citado como control en la model card |

No se dispone de datos de benchmarks de tareas para ninguno de los tres, por lo que la comparacion se limita a tamano, fidelidad de cuantizacion y licencia. Frente al control INT4 QAD de Meta (0,04507 nats, 94,07% top-1, 14,61 GiB), el nivel SB-IQ3_XXS de esta publicacion logra 0,04480 nats y 93,25% top-1 con 14,41 GiB de texto, y SB-IQ4_XS alcanza 0,01000 nats con 17,45 GiB. No se conocen otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no disponible. La model card no documenta evaluaciones de sesgo ni de seguridad.
- **Riesgo de alucinacion**: no cuantificado. No hay evaluaciones de veracidad ni de tasas de alucinacion en la informacion disponible.
- **Idiomas**: el campo de idiomas del Hub figura como no disponible, por lo que no se puede garantizar el rendimiento multilingue fuera del idioma de entrenamiento.
- **Estado de publicacion incompleto**: solo dos niveles (Q8_0 y Q6_K_XL) estan marcados como disponibles; los otros nueve aparecen como "upload queued". El tamano del repo (61,1 GB) sugiere que los archivos pueden no estar todos presentes.
- **Nivel IQ2_XXS retenido**: supera el umbral de 0,20 nats de KLD (0,23003) y no se publica; no debe usarse como alternativa valida.
- **Degradacion en niveles bajos**: por debajo de IQ3_XXS la coincidencia top-1 cae por debajo del 91% y la perplejidad sube de 3,85; en tareas sensibles a la precision (codigo, matematicas) esto puede traducirse en errores dificiles de detectar.
- **Contexto largo**: aunque el contexto configurado es de 1.048.576 tokens, la atencion con ventana deslizante de 2.048 tokens en 39 de los 52 bloques implica que la informacion solo es accesible globalmente en 13 bloques; el rendimiento real en contextos muy largos no esta medido en la informacion disponible.
- **Licencia**: Apache 2.0 en esta publicacion, pero la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B no se especifica en la informacion disponible; conviene verificarla antes de uso comercial.
- **Dependencia del drafter**: la decodificacion especulativa con DFlash-2 anade 3,30 GiB de pesos companeros; omitirlo reduce la memoria pero tambien la velocidad.
- **Sin benchmarks de tareas**: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que la calidad funcional del modelo base no puede evaluarse desde esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Recursos graficos de la model card (overview, fidelidad, Pareto, memoria, X-Ray, KLD por dominio, top-1 por dominio, emparejamiento de hardware), disponibles bajo `https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF/resolve/main/assets/`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
