# Xylolabs/SingVL_S1_27B-MLX-3bit

## Resumen

SingVL_S1_27B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo multimodal inclusionAI/SingVL_S1_27B, publicada por Xylolabs el 20 de diciembre de 2026. El modelo base es un modelo de decision multimodal construido sobre Qwen3.5-27B que responde preguntas con nombre sobre texto o JSON y hasta cuatro imagenes, codificando cada pregunta como un prompt completo y puntuando etiquetas candidatas en la ultima posicion de entrada. Esta variante cuantizada ocupa 13,93 GB en disco y mantiene la torre de vision en BF16 para su uso con la libreria mlx-vlm.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B parametros con capacidad vision-language en hardware Apple Silicon con requisitos de memoria reducidos, a costa de una perdida de fidelidad medible frente al modelo original en BF16. La cuantizacion esta pensada explicitamente para entornos con memoria limitada, segun indica el propio autor en la model card.

La licencia es Apache-2.0, la misma que el modelo base, lo que facilita su adopcion en entornos comerciales. El pipeline declarado es image-text-to-text y la libreria de inferencia es mlx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-27B con atencion bidireccional completa y Gated DeltaNet (GDN) causal |
| Parametros totales | 27B segun el nombre del modelo base (recuento no verificado en el repo cuantizado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit MLX (por debajo de 4,5 bits por peso); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 13,9 GB |

## Arquitectura y entrenamiento

El modelo base Sing VL S1 27B se describe como un modelo de decision multimodal construido sobre Qwen3.5-27B. Codifica cada pregunta como un prompt completo y puntua las etiquetas candidatas en la ultima posicion de entrada combinando atencion bidireccional completa con Gated DeltaNet (GDN) causal. Soporta tres modos de decision: Choice (selecciona una opcion y devuelve probabilidad por candidato), Noul (probabilidad de que una proposicion si/no sea verdadera) y Score (puntuacion frente a 2-10 niveles ordenados de menor a mayor, devolviendo la probabilidad de cada nivel y el nivel esperado base cero). Admite texto o JSON y hasta cuatro imagenes por consulta.

Sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se proporciona informacion en la documentacion disponible. La cuantizacion de Xylolabs se aplica sobre la revision `4e42b47570d4` del modelo base y el autor indica que la torre de vision se mantiene en BF16. La evaluacion de fidelidad de la cuantizacion se realizo en NVIDIA H200 con PyTorch 2.15.0+cu132, calculo de dequantizacion en FP32 y TF32 desactivado, comparando contra BF16 en WikiText-2 (80x512), chat (37x512) y texto held-out (40x512).

## Capacidades

- Modelo de decision multimodal: seleccion de opciones (Choice), evaluacion de proposiciones si/no (Noul) y puntuacion por niveles ordenados (Score).
- Procesamiento conjunto de texto, JSON e imagenes (hasta cuatro imagenes por consulta).
- Puntuacion de etiquetas candidatas con devolucion de probabilidades por candidato.
- Capacidades de vision evaluadas en benchmarks como CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE (CORD+FUNSD), Moderation (Hateful Memes), R-Bench-M y MMMU-Pro vision.
- Capacidades de texto evaluadas en BFCL (function calling), ToolRet, API-Bank, BANKING77, CLINC150+OOS, RouterBench, SGD/SGD-X, ContractNLI, ANLI, BPoMP, Humicroedit, POP909-CL, cfcolor y MMLU, entre otros.
- Soporte de tool calling y seleccion de herramientas (BFCL, ToolRet, API-Bank).
- Modo de prediccion nativo que agrupa preguntas independientes dentro de cada peticion por defecto.

## Casos de uso

- Clasificacion de imagenes y documentos con probabilidades calibradas: usando el modo Choice o Score del modelo, se pueden puntuar etiquetas candidatas sobre imagenes (por ejemplo, tipos de documento o categorias visuales) y obtener una distribucion de probabilidad por etiqueta, util para pipelines de moderacion o triaje documental.
- Moderacion de contenido multimodal: el modelo evalua memes y contenido imagen-texto (benchmark Moderation Hateful Memes) devolviendo probabilidad de que una proposicion sea verdadera, lo que permite integrarlo como clasificador en sistemas de moderacion con umbrales ajustables.
- Extraccion de informacion de documentos (KIE): sobre formularios e imagenes de recibos (CORD, FUNSD) el modelo puntua etiquetas candidatas, adecuado para extraer campos estructurados con confianza por campo.
- Enrutamiento y seleccion de herramientas en agentes: con resultados en BFCL (97,70 de exactitud por caso) y ToolRet, el modelo puede decidir que funcion o API invocar y con que argumentos, integrándose en agentes que enrutan peticiones entre herramientas.
- Analisis de capturas y flujos de interfaz (Mind2Web): permite puntuar acciones o elementos candidatos sobre capturas de pantalla, util para agentes de automatizacion web.
- Puntuacion de calidad y ranking (Segmento Score): el modo Score con 2-10 niveles permite ordenar respuestas, productos o documentos segun criterios definidos, devolviendo el nivel esperado.
- Despliegue local en Apple Silicon: al ser una cuantizacion MLX de 3 bits de 13,93 GB, es adecuada para pruebas y prototipos en Mac con memoria unificada limitada donde el modelo completo en BF16 no cabe.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a BF16 (evaluado en NVIDIA H200, KL divergence y acuerdo Top-1):

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 13,93 GB | 0,095977 | 0,072647 | 0,097441 | 0,088688 | 88,54% |
| Xylolabs MLX 4-bit | 16,05 GB | 0,035996 | 0,025144 | 0,031757 | 0,030966 | 93,32% |
| Xylolabs MLX 6-bit | 22,78 GB | 0,005322 | 0,002158 | 0,002550 | 0,003343 | 98,18% |
| Xylolabs MLX 8-bit | 29,50 GB | 0,000972 | 0,000230 | 0,000186 | 0,000463 | 99,53% |

Resultados del modelo base en Public Decision Index 0.3:

| Panel | Indice publico | Peticiones exitosas |
|---|---:|---:|
| Text (43 benchmarks) | 75,76 | 140.178 / 140.178 |
| Vision (11 benchmarks) | 84,3352 | 12.210 / 12.210 |

Resultados por benchmark de vision:

| Benchmark | Accuracy | Skill |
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

Resultados seleccionados de texto (metrica original / raw / skill):

| Benchmark | Raw | Skill |
|---|---:|---:|
| BFCL | 97,70 | 96,89 |
| ToolRet | 73,14 | 68,98 |
| API-Bank | 86,42 | 86,16 |
| BANKING77 | 94,09 | 94,01 |
| CLINC150+OOS | 97,71 | 97,70 |
| RouterBench | 79,67 | 52,33 |
| Home appliance simulator | 94,32 | 94,32 |
| SGD/SGD-X | 71,42 | 52,45 |
| ContractNLI | 87,09 | 81,33 |
| ANLI | 82,79 | 74,22 |
| BPoMP | 99,31 | 98,61 |
| Humicroedit | 69,56 | 39,12 |
| POP909-CL | 85,81 | 85,70 |
| cfcolor | 73,38 | 46,76 |

Nota: estos resultados corresponden al modelo base en BF16, no a la cuantizacion de 3 bits. No se publican resultados de benchmarks de la variante cuantizada sobre los benchmarks de Decision Index.

## Requisitos de hardware

- Memoria para inferencia: el repo cuantizado pesa 13,9 GB, por lo que se requiere al menos ese espacio de memoria unificada o VRAM, mas overhead de activaciones y vision.
- Hardware objetivo: chips Apple Silicon con memoria unificada suficiente (la libreria de inferencia es MLX/mlx-vlm, orientada a Apple).
- Cabe en GPU consumer con al menos 16 GB de memoria (por ejemplo, RTX 4090 de 24 GB) si se usase una conversión compatible, aunque esta variante esta pensada para MLX.
- Opciones de despliegue: mlx-vlm (`pip install -U mlx-vlm`), `mlx_vlm.generate`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.
- En el modelo base, la ejecucion de referencia de Decision Index uso 16 y 8 workers PPU-ZW810E; para la variante cuantizada no se reportan datos de rendimiento.

## Comparativa con modelos similares

| Variante | Tamano | Mean KL | Top-1 | Formato |
|---|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 13,93 GB | 0,088688 | 88,54% | MLX (3-bit) |
| Xylolabs MLX 4-bit | 16,05 GB | 0,030966 | 93,32% | MLX (4-bit) |
| Xylolabs MLX 6-bit | 22,78 GB | 0,003343 | 98,18% | MLX (6-bit) |
| Xylolabs MLX 8-bit | 29,50 GB | 0,000463 | 99,53% | MLX (8-bit) |

Todas las variantes comparten licencia Apache-2.0, modelo base inclusionAI/SingVL_S1_27B y despliegue via mlx-vlm. No hay informacion disponible sobre otros modelos comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: la variante 3-bit alcanza un Top-1 del 88,54% frente al BF16 y un Mean KL de 0,088688, notablemente peor que las variantes 4, 6 y 8 bits. No apta cuando se exige maxima precision en la decision.
- El autor la recomienda solo para entornos con memoria limitada ("for memory-limited setups").
- El modelo base es un modelo de decision (Choice, Noul, Score) mas que un generador de texto libre conversacional; puede no responder bien a prompts de generacion abierta convencionales.
- Limita a un maximo de cuatro imagenes por consulta y un cap de 1.638.400 pixeles por imagen en la ejecucion de referencia.
- No se dispone de lista de idiomas soportados.
- Riesgo de alucinacion no cuantificado en la documentacion disponible.
- Sesgos conocidos: no documentados; los benchmarks de moderacion (Hateful Memes, 85,49 de accuracy) y MMMU-Pro vision (61,04) muestran margen de mejora en tareas sensibles.
- Uso comercial permitido bajo Apache-2.0; consultar NOTICE para detalle de modifcaciones sobre el modelo base.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Revision del modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/4e42b47570d43d46cb45b5e1e5f11a3caa2c8920
- Variante 4-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Dataset de resultados Decision Index (texto): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/text
- Dataset de resultados Decision Index (vision): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision
- Scores texto: https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/blob/ced7ce0232967486f5fb47061e25158c186dc188/runs/text/scores.json
- Scores vision: https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/blob/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision/vision-scores.json
- Repo de utilidades Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Libreria de inferencia: mlx-vlm (https://pypi.org/project/mlx-vlm/)
