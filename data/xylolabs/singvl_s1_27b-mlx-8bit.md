# Xylolabs/SingVL_S1_27B-MLX-8bit

## Resumen

SingVL_S1_27B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal de decision inclusionAI/SingVL_S1_27B, publicada por Xylolabs. No es un modelo generativo al uso: responde preguntas de opcion multiple (choice), si/no (yes/no) y puntuacion por niveles (score) sobre texto o JSON y hasta cuatro imagenes, devolviendo la probabilidad de cada etiqueta candidata evaluada en la ultima posicion de entrada.

El modelo base se construye sobre Qwen3.5-27B y combina atencion bidireccional completa con un modulo causal Gated DeltaNet (GDN), lo que le permite codificar cada pregunta como un prompt completo y puntuar las etiquetas en una sola pasada. Esta version MLX mantiene la torre de vision en BF16 y cuantiza el resto de pesos a 8 bits, con un tamano de repositorio de 29,5 GB.

Su relevancia practica esta en el uso como clasificador y evaluador determinista en pipelines de agentes y moderacion: ofrece probabilidades calibradas por etiqueta en lugar de texto libre, con resultados publicados en el indice Decision Index 0.3 (75,76 en texto y 84,34 en vision). La licencia Apache-2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-27B, con atencion bidireccional completa y Gated DeltaNet (GDN) causal; torre de vision en BF16 |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 29,5 GB |

## Arquitectura y entrenamiento

SingVL_S1_27B es un modelo de decision multimodal derivado de Qwen3.5-27B. Cada pregunta se codifica como un prompt completo y el modelo puntua las etiquetas candidatas en la ultima posicion de entrada, combinando atencion bidireccional completa con un modulo causal Gated DeltaNet (GDN). Soporta tres modos de tarea: choice (selecciona una opcion y devuelve probabilidad por candidato), yes/no (probabilidad de que una proposicion sea verdadera) y score (puntuacion sobre 2 a 10 niveles ordenados, devolviendo probabilidad por nivel y el nivel esperado indexado desde cero).

La cuantizacion de Xylolabs aplica 8 bits a los pesos del modelo base (revision 4e42b47570d4) manteniendo la torre de vision en BF16 para mlx-vlm. El repositorio incluye un script `decide.py` que reproduce la atencion bidireccional del original; los comandos estandar de mlx-vlm 0.8.6 (`generate`, `chat`, `server`) usan atencion causal y obtienen menor precision (806 de 900 decisiones frente a 827 con `decide.py`). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion por opcion multiple (choice) con probabilidad por etiqueta candidata.
- Evaluacion de proposiciones si/no (yes/no) con probabilidad de veracidad.
- Puntuacion ordinal (score) sobre 2 a 10 niveles, con nivel esperado.
- Entrada multimodal: texto o JSON y hasta cuatro imagenes por peticion.
- Procesamiento de preguntas independientes en lotes dentro de cada peticion (predictor nativo).
- Evaluacion en una sola pasada con atencion bidireccional mediante `decide.py`.
- Soporte de tareas de vision: VQA, grounding, OCR, infografias, documentos, moderacion de memes y agentes web (segun los benchmarks publicados).
- Soporte de tareas de texto: function calling, recuperacion de herramientas, clasificacion de intenciones y dominio bancario.
- No es un modelo generativo de texto libre: no produce respuestas abiertas, solo puntuaciones sobre etiquetas.

## Casos de uso

- Moderacion de contenido multimodal: el modelo evalua si una imagen y su texto asociado son ofensivos mediante preguntas yes/no o score, devolviendo probabilidad calibrada (85,49 de precision en Hateful Memes) que se puede usar como umbral configurable en un pipeline de moderacion.
- Enrutamiento de intenciones en atencion al cliente: clasifica mensajes de usuario entre opciones predefinidas (choice) con probabilidad por etiqueta; el benchmark BANKING77 con macro-F1 de 94,09 respalda su uso en dominios bancarios.
- Seleccion de herramientas en agentes: dado un catalogo de funciones, el modelo puntua que herramienta invocar (BFCL con 97,70 de exactitud y ToolRet con nDCG@10 de 73,14), integrándose como paso de decision previo a la ejecucion.
- Extraccion de informacion de documentos e infografias: responde preguntas sobre imagenes de formularios o graficos (InfographicVQA 99,59; KIE CORD+FUNSD 96,55) para validar campos extraidos por OCR.
- Evaluacion automatica de calidad con escala ordinal: el modo score permite puntuar respuestas o imagenes en 2 a 10 niveles y obtener el nivel esperado, util para rankings y control de calidad en pipelines de datos.
- Agentes web y automatizacion de interfaz: con Mind2Web a 95,79, el modelo puede decidir la siguiente accion sobre capturas de pantalla, actuando como policy de seleccion entre elementos candidatos.
- Filtrado de pares imagen-texto: Winoground a 95,50 permite descartar pares mal emparejados en conjuntos de datos de entrenamiento multimodal antes de incorporarlos a un pipeline.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion en 900 decisiones de ocho datasets publicos, con prompts del codigo de inclusionAI:

| Cuantizacion | Tamano | Aciertos con atencion causal | Aciertos con `decide.py` |
|---|---:|---:|---:|
| MLX 3-bit | 13,93 GB | 88,6% | 90,6% |
| MLX 4-bit | 16,05 GB | 89,4% | 91,6% |
| MLX 6-bit | 22,78 GB | 89,6% | 91,7% |
| MLX 8-bit | 29,50 GB | 89,6% | 91,9% |

Indice Decision Index 0.3 del modelo base:

| Panel | Indice publico | Peticiones correctas |
|---|---:|---:|
| Texto | 75,76 | 140.178 / 140.178 |
| Vision | 84,3352 | 12.210 / 12.210 |

Resultados por benchmark de vision (11 benchmarks):

| Benchmark | Precision | Skill |
|---|---:|---:|
| CV-Bench | 90,48 | 84,30 |
| BLINK | 88,66 | 82,44 |
| RealWorldQA | 87,27 | 79,19 |
| CharXiv | 88,16 | 84,21 |
| InfographicVQA | 99,59 | 99,45 |
| Mind2Web | 95,79 | 94,38 |
| Winoground | 95,50 | 91,00 |
| KIE (CORD+FUNSD) | 96,55 | 94,32 |
| Moderation (Hateful Memes) | 85,49 | 70,98 |
| R-Bench-M | 63,61 | 56,32 |
| MMMU-Pro vision | 61,04 | 55,32 |

Resultados parciales de texto (43 benchmarks; la model card muestra solo una parte):

| Benchmark | Metrica original | Raw | Skill |
|---|---|---:|---:|
| BFCL | exactitud exacta de caso | 97,70 | 96,89 |
| ToolRet | nDCG@10 | 73,14 | 68,98 |
| API-Bank | precision | 86,42 | 86,16 |
| BANKING77 | macro-F1 | 94,09 | 94,01 |
| CLINC150+OOS | macro-F1 | 97,71 | no disponible |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 29,5 GB; en 8 bits con torre de vision en BF16 se necesita aproximadamente 30-32 GB de memoria para cargar los pesos, mas espacio para el estado de inferencia.
- GPU recomendadas: NVIDIA H200 (unica plataforma verificada por el autor, con MLX CUDA 0.33.0); por tamano, encajan tambien A100 40/80 GB, H100 y L40S 48 GB.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en 8 bits; las variantes de 3 y 4 bits (13,93 GB y 16,05 GB) si son candidatas en GPUs de 24 GB.
- Despliegue: mlx-vlm 0.8.6 (comandos `generate`, `chat`, `server` con atencion causal) y `decide.py` para el modo bidireccional; el autor indica que los archivos se probaron en NVIDIA H200 con MLX CUDA 0.33.0, no en Mac.
- Latencia y throughput: no disponibles; el modelo base ejecuto el panel de texto en 16 workers PPU-ZW810E y el de vision en 8 workers PPU-ZW810E con un maximo de 1.638.400 pixeles por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingVL_S1_27B-MLX-8bit | 27B (no verificado) | no disponible | Decision multimodal (choice/yes-no/score) | Apache-2.0 | Hugging Face, MLX |
| inclusionAI/SingVL_S1_27B | 27B | no disponible | Decision multimodal, pesos originales | Apache-2.0 | Hugging Face |
| Xylolabs/SingVL_S1_27B-MLX-4bit | 27B | no disponible | Misma arquitectura, 16,05 GB, 91,6% con `decide.py` | Apache-2.0 | Hugging Face, MLX |
| Xylolabs/SingVL_S1_27B-MLX-3bit | 27B | no disponible | Misma arquitectura, 13,93 GB, 90,6% con `decide.py` | Apache-2.0 | Hugging Face, MLX |

No se dispone de datos en la informacion proporcionada sobre modelos de decision comparables de otros autores.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo probabilidades sobre etiquetas candidatas; no sirve para chat abierto ni para generacion de codigo.
- Los comandos estandar de mlx-vlm 0.8.6 usan atencion causal y pierden precision frente a `decide.py` (806 frente a 827 aciertos de 900); en produccion conviene usar el script incluido.
- Solo se ha verificado ejecucion en NVIDIA H200 con MLX CUDA 0.33.0; el comportamiento en Apple Silicon (plataforma natural de MLX) no esta validado por el autor.
- La model card indica que la distancia KL frente al original BF16 se publicara tras una nueva medicion; no hay dato de degradacion por cuantizacion.
- Limite de cuatro imagenes por peticion y tope de 1.638.400 pixeles por imagen en la ejecucion publicada de vision.
- Rendimiento mas bajo en razonamiento visual avanzado: MMMU-Pro vision 61,04 y R-Bench-M 63,61.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios fuera de los benchmarks publicados.
- Licencia Apache-2.0 permite uso comercial; revisar NOTICE para la revision de origen y las modificaciones introducidas por la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Revision del modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/4e42b47570d43d46cb45b5e1e5f11a3caa2c8920
- Variante 3 bits: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/singvl_s1_27b-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Resultados Decision Index (texto): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/text
- Resultados Decision Index (vision): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision
