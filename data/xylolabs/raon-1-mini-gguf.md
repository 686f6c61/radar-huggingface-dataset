# Xylolabs/Raon-1-mini-GGUF

## Resumen

Raon-1-mini GGUF es la distribución cuantizada en formato GGUF del modelo Raon-1-mini desarrollado por KRAFTON, publicada por Xylolabs. Se trata de un modelo de generación de texto con arquitectura Mixture of Experts (MoE), según las etiquetas de la model card, orientado a conversación y con soporte para coreano e inglés. La relevancia de esta ficha radica en que facilita el despliegue local del modelo base mediante llama.cpp, con ocho niveles de cuantización que van desde Q8_0 (30,69 GB) hasta Q2_K (13,14 GB), lo que permite ejecutarlo en hardware de consumo.

El repositorio incluye además un modelo borrador (drafter) DFlash2 para decodificación especulativa y una importance matrix (imatrix) empleada para calibrar las cuantizaciones de menor precisión. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las que impone dicha licencia.

Es importante señalar que el dato de parámetros totales reportado en safetensors (677.776.640, aproximadamente 678 millones) resulta inconsistente con los tamaños de fichero publicados: un Q8_0 de 30,69 GB implicaría del orden de 30.000 millones de parámetros. Esta discrepancia debe tenerse en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según etiquetas del autor; detalles no disponibles |
| Parametros totales | 677.776.640 según safetensors; inconsistente con el tamaño de los pesos (ver advertencias) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecución; hasta 256K según tabla de hardware con KV en f16 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K, más drafter DFlash2 Q8_0 |
| Idiomas soportados | coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix para calibración |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como MoE, pero no proporciona detalles sobre el número de expertos, el enrutamiento, la dimensión oculta ni el número de capas. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El modelo base es KRAFTON/Raon-1-mini, y esta publicación se limita a la conversión a GGUF y a la cuantización de los pesos originales.

La innovación técnica destacable de esta distribución es el soporte de decodificación especulativa mediante el drafter Raon-1-mini-dflash2-Q8_0 (0,73 GB), que se usa junto al modelo objetivo Q8_0 con los parámetros `--spec-type draft-dflash`, `--spec-draft-n-max 7` y muestreo probabilístico. Además, requiere una bifurcación específica de llama.cpp (rama `raon-1-mini` del repositorio krafton-ai/llama.cpp, commit e1647091 o posterior), lo que indica que el modelo base incorpora operaciones no presentes en el llama.cpp upstream.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` y la pipeline `text-generation`.
- Soporte bilingüe coreano-inglés.
- Ejecución local mediante llama.cpp con soporte de plantilla Jinja (`--jinja`).
- Decodificación especulativa compatible con el drafter DFlash2 para acelerar la inferencia.
- Contexto extensible hasta 256K tokens con KV cache en f16 en hardware con memoria suficiente.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integración con servicios de inferencia tipo API.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Asistente conversacional en coreano e inglés: el modelo puede mantener diálogos multi-turno con contexto de hasta 32K tokens en configuraciones de consumo, adecuado para aplicaciones de atención al usuario en ambos idiomas.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: con el fichero Q4_K_S (18,7 GB) cabe en una RTX 4090 o RTX 3090 manteniendo 64K de contexto, lo que permite prototipado local sin infraestructura en la nube.
- Servicio de inferencia en servidor con una H100: el Q8_0 (30,7 GB) deja margen para 256K de contexto en 80 GB de VRAM, útil para procesar documentos largos o historiales extensos.
- Aceleración mediante decodificación especulativa: en escenarios de generación interactiva donde la latencia importa, el drafter DFlash2 permite reducir el coste por token generado frente a la decodificación estándar.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de KL y top-1 por nivel de cuantización, lo que facilita elegir el equilibrio precisión/memoria para un pipeline concreto.
- Investigación sobre modelos MoE bilingües: al ser Apache 2.0 y estar disponible en GGUF, sirve como base reproducible para estudios de eficiencia y calidad en cuantización.
- Integración en pipelines de CI/CD de inferencia: la compatibilidad con endpoints y llama-server permite levantar un servicio HTTP local para pruebas automatizadas de calidad de generación.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a los pesos MXFP8 dequantizados a BF16):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 30,69 GB | 0,005885 | 96,87% | 0,002753 | 97,90% | 0,002143 | 97,63% |
| Q6_K | 25,84 GB | 0,011122 | 95,37% | 0,004970 | 96,51% | 0,004166 | 96,25% |
| Q5_K_M | 22,18 GB | 0,020981 | 93,98% | 0,007163 | 95,96% | 0,006581 | 95,77% |
| Q4_K_M | 19,69 GB | 0,041563 | 91,79% | 0,013269 | 94,67% | 0,013405 | 93,86% |
| Q4_K_S | 18,68 GB | 0,042889 | 91,99% | 0,013977 | 94,77% | 0,013805 | 94,16% |
| IQ4_XS | 16,21 GB | 0,068845 | 89,61% | 0,022003 | 93,08% | 0,023784 | 92,20% |
| Q3_K_M | 15,34 GB | 0,119215 | 86,88% | 0,033337 | 92,12% | 0,041540 | 89,77% |
| Q2_K | 13,14 GB | 0,279278 | 79,29% | 0,087519 | 86,59% | 0,122242 | 82,98% |

Las métricas se calculan sobre los primeros 40 fragmentos de 512 tokens de WikiText-2 y los primeros 20 de Chat y Held-out.

## Requisitos de hardware

- VRAM estimada: desde 13,14 GB (Q2_K) hasta 30,69 GB (Q8_0) solo para pesos; el contexto consume memoria adicional para KV cache.
- RTX 4090 / RTX 3090 (24 GB): Q4_K_S (18,7 GB) con 64K de contexto en f16.
- RTX 5090 (32 GB): Q6_K (25,8 GB) con 64K de contexto.
- RTX 6000 Ada o 2 × 24 GB (48 GB): Q8_0 con 256K de contexto.
- H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB), B200 (192 GB), Mac Studio M5 Ultra (256/512 GB), B300 (288 GB HBM3e): Q8_0 con 256K de contexto.
- Cabe en GPU de consumo: sí, con Q4_K_S o inferiores en 24 GB; Q6_K en 32 GB.
- Despliegue: llama.cpp (bifurcación krafton-ai, rama `raon-1-mini`, commit e1647091 o posterior), compilando `llama-server` con `-DGGML_CUDA=ON` para NVIDIA.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash2 está orientada a mejorarlos, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas que permitan una comparación rigurosa con otros modelos MoE de tamaño similar. La model card referencia "rivals" en BENCHMARKS.md, pero dicha información no se incluye en el material proporcionado.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1-mini GGUF (Xylolabs) | 678 M según safetensors (inconsistente) | 32K–256K | Apache 2.0 | GGUF en HF |
| KRAFTON/Raon-1-mini | no disponible | no disponible | no disponible | Pesos base en HF |
| Alternativas MoE comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Inconsistencia de parámetros: el dato de safetensors (677.776.640) no cuadra con el tamaño de los ficheros GGUF; planificar el hardware según los tamaños de fichero publicados, no según el recuento de parámetros.
- Requiere una bifurcación no estándar de llama.cpp; el llama.cpp upstream puede no cargar el modelo correctamente.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación publicada de factualidad.
- Sesgos: no se documentan análisis de sesgo; al entrenarse presumiblemente con datos coreanos e ingleses, pueden aparecer sesgos culturales y lingüísticos.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Las cuantizaciones Q3_K_M y Q2_K muestran degradación notable (KL 0,119 y 0,279 en WikiText-2; top-1 86,88% y 79,29%), por lo que no se recomiendan para producción sensible a la calidad.
- El contexto de 256K solo es alcanzable con hardware de gama alta y KV cache en f16; en configuraciones de consumo se limita a 64K o menos.
- Fecha de creación del repositorio (2026-11-25) y actualización (2026-12-11): verificar la vigencia de los enlaces y del commit de llama.cpp indicado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Bifurcación de llama.cpp: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Licencia: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
