# Xylolabs/EXAONE-4.5-33B-GGUF

## Resumen

EXAONE-4.5-33B-GGUF es la version cuantizada en formato GGUF de EXAONE 4.5, el primer modelo de lenguaje y vision (VLM) de pesos abiertos desarrollado por LG AI Research. Integra un codificador visual dedicado de 1,29B de parametros sobre la arquitectura del EXAONE 4.0, lo que da un total de 33,06B de parametros y una ventana de contexto que el autor de la cuantizacion reporta gestionable hasta 64K segun presupuesto de memoria. Esta publicacion concreta, obra de Xylolabs, ofrece pesos cuantizados con imatrix y un proyector visual independiente (`mmproj-EXAONE-4.5-33B-Q8_0.gguf`, 1,38 GB) para ejecutar el modelo con `llama.cpp` y `llama-mtmd-cli`.

Es relevante ahora porque el modelo original sale con licencia no comercial, y esta cuantizacion permite ejecutarlo en hardware de consumo y en estaciones de trabajo de 24 a 48 GB de VRAM, con mediciones publicas de degradacion de calidad por cuantizacion (KL media de 0,00156 en Q8_0 frente a 0,06068 en Q3_K_M). El modelo destaca en comprension de documentos y razonamiento contextual en coreano, y compite con modelos de su talla en benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador causal con codificador visual (hibrido de atencion sliding window y global) |
| Parametros totales | 33,06B (31,7B lenguaje + 1,29B vision; metadatos Hub: 33.063.614.784) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 64K segun presupuesto de memoria (32K con 24 GB, 64K con 32 GB o mas) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | No disponible (el modelo base enfatiza coreano e ingles) |
| Licencia | EXAONE AI Model License Agreement 1.2 - NC (solo investigacion y educacion) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

EXAONE 4.5 combina un modelo de lenguaje causal de 31,7B de parametros con un codificador visual de 1,29B. La dimension oculta es de 5.120, la dimension intermedia de 27.392 y se reparten 64 capas principales mas 1 capa MTP (multi-token prediction). El patron de atencion es hibrido: bloques de 3 capas con sliding window attention seguidas de 1 capa con atencion global, repetido 16 veces. Emplea "reordered norm", aplicando normalizacion despues de atencion y MLP y antes de la conexion residual. La atencion usa 40 cabezas Q y 8 cabezas KV (el resto de hiperparametros de atencion no se detalla en la informacion disponible).

El reporte tecnico (arXiv:2604.08644) y el blog de LG AI Research documentan el entrenamiento, pero los detalles concretos de volumen de tokens, composicion del dataset y metodos de alineacion (RLHF/DPO) no constan en la informacion proporcionada. La cuantizacion aqui presentada es de Xylolabs con imatrix, medida sobre NVIDIA DGX Spark (GB10) con `llama.cpp` b13270 y `-ngl 99`, comparando divergencia KL y acuerdo top-1 contra el modelo BF16 en WikiText-2, chat y texto retenido.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagen y texto (image-text-to-text), incluyendo descripcion de imagenes y lectura de imagenes como documentos (`llama-mtmd-cli --image`).
- Razonamiento contextual, con enfasis declarado en coreano y comprension de documentos.
- Capacidad multilingue: idiomas exactos no disponibles.
- Prediccion multi-token (1 capa MTP) en la arquitectura del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y flujo conversacional.
- Soporte de tool calling y agentes: no disponible explicitamente en la informacion, si bien la model card propone usar el modelo con agentes de codigo para ejecutarlo con `llama.cpp`.

## Casos de uso

- Investigacion academica en vision-lenguaje: el modelo permite experimentar con un VLM de 33B de pesos abiertos sin coste de licencia, siempre que la investigacion sea no comercial, usando las cuantizaciones Q4_K_M o Q6_K para ajustar al hardware disponible.
- Comprension de documentos escaneados: con el proyector visual `mmproj` y `llama-mtmd-cli`, se pueden extraer y resumir contenidos de imagenes de documentos; el modelo declara superar a modelos similares en document understanding.
- Prototipado de asistentes conversacionales multilingues con enfasis en coreano: su rendimiento declarado en razonamiento contextual en coreano lo hace adecuado para validar pipelines de atencion al cliente en fase de evaluacion, con la ventana de 64K para conversaciones multi-turno largas.
- Analisis de imagenes en laboratorio o educacion: descripcion automatica de imagenes para material pedagogico, creacion de datasets anotados asistidos o revision de figuras cientificas en entornos academicos.
- Evaluacion comparativa de tecnicas de cuantizacion: esta publicacion incluye medidas de KL, acuerdo top-1 y tamano de archivo para 7 niveles de cuantizacion, util para estudios sobre trade-offs calidad-memoria en `llama.cpp`.
- Despliegue local en estaciones de trabajo de 24-48 GB: con Q4_K_M (20,05 GB) y 64K de contexto en 32 GB, o Q8_0 (35,14 GB) en 48 GB o mas, se pueden ejecutar demos interactivas locales sin GPUs de datacenter.
- Research sobre modelos MTP y atencion hibrida: la arquitectura con capas MTP y patron sliding/global permite reproducir experimentos de inferencia especulativa o de memoria de KV cache en entorno GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo publica metricas de fidelidad de la cuantizacion frente al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 35,14 GB | 0,00043 | 0,00388 | 0,00036 | 0,00156 | 98,97% |
| Q6_K | 28,09 GB | 0,00140 | 0,00528 | 0,00115 | 0,00261 | 98,42% |
| Q5_K_M | 24,84 GB | 0,00403 | 0,01052 | 0,00331 | 0,00595 | 97,19% |
| Q4_K_M | 20,05 GB | 0,01826 | 0,03105 | 0,01496 | 0,02142 | 94,19% |
| IQ4_NL | 19,59 GB | 0,02032 | 0,03236 | 0,01762 | 0,02344 | 94,24% |
| IQ4_XS | 18,19 GB | 0,02253 | 0,03531 | 0,01973 | 0,02585 | 94,02% |
| Q3_K_M | 16,08 GB | 0,05661 | 0,07363 | 0,05180 | 0,06068 | 90,22% |

Medido en NVIDIA DGX Spark (GB10) con `llama.cpp` b13270, `-ngl 99`, contra BF16. Perdida notable de calidad a partir de Q3_K_M (top-1 90,22%) frente a Q4_K_M (94,19%) y Q8_0 (98,97%).

## Requisitos de hardware

- VRAM recomendada segun la tabla del autor: 24 GB con Q3_K_M (16,1 GB) y contexto 32K; 32 GB con Q4_K_M (20,0 GB) y contexto 64K; 48 GB o mas con Q8_0 (35,1 GB) y contexto 64K.
- El proyector visual `mmproj-EXAONE-4.5-33B-Q8_0.gguf` ocupa 1,38 GB adicionales, y el autor anade 1 GB de buffers al calculo de presupuesto.
- GPU: no se listan GPU recomendadas concretas; las mediciones se hicieron en NVIDIA DGX Spark (GB10). Cualquier GPU con 32-48 GB de VRAM deberia poder alojar Q4_K_M o Q8_0, aunque no se proporcionan datos de rendimiento en A100, H100 ni RTX 4090.
- En GPU de consumo: cabe en tarjetas de 24 GB solo con Q3_K_M y contexto 32K; en tarjetas de 32 GB (por ejemplo clase RTX 5090) cabe Q4_K_M con 64K.
- Despliegue: pensado para `llama.cpp` (`llama-mtmd-cli -hf ...`), con guia en Model Zoo de Xylolabs y llama.cpp. vLLM, TGI u Ollama: no se menciona soporte en la informacion disponible (los GGUF son compatibles con Ollama, pero no hay confirmacion del autor).
- Latencia y throughput: no disponibles; las metricas publicadas son de calidad, no de velocidad.
- Tamano total del repositorio: 163,4 GB, alojando todas las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-4.5-33B-GGUF (este) | 33,06B (31,7B lenguaje + 1,29B vision) | hasta 64K segun memoria | Si | EXAONE 1.2 - NC (solo investigacion) | GGUF en Hugging Face |
| LGAI-EXAONE/EXAONE-4.5-33B (base) | 33B | no disponible | Si | EXAONE 1.2 - NC | safetensors en Hugging Face |
| Otros VLM abiertos de ~30B (p. ej. familia Qwen) | 30-34B tipico | no disponible | Si | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a modelos rivales en la informacion proporcionada; la model card remite a `BENCHMARKS.md` dentro del repositorio, que no se ha podido leer.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia EXAONE 1.2 NC permite solo investigacion y educacion; prohibe el uso comercial del modelo y de sus salidas y su empleo para entrenar modelos que compitan con los de LG. Uso comercial no permitido.
- Cualquier derivado debe conservar el prefijo "EXAONE" en el nombre.
- Riesgo de alucinacion: no hay evaluaciones publicas de factualidad o tasa de alucinacion en la informacion disponible.
- Idiomas: la lista oficial de idiomas no esta disponible; el modelo destaca en coreano e ingles, y el comportamiento en castellano no esta documentado.
- Cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ4_XS) tienen degradacion medible (top-1 90-94%), por lo que conviene validar calidad por caso de uso.
- El presupuesto de contexto de 64K depende de la cuantizacion y del hardware; con 24 GB solo se garantizan 32K segun el autor.
- El dato de metadatos del Hub (33.063.614.784 parametros) incluye probablemente el codificador visual; no se desglosa activacion ni cabezas restantes en la informacion.
- Modelo recien publicado (diciembre de 2026) con 0 likes y 4477 descargas en la fecha de consulta; el ecosistema de herramientas y reportes de usuario es aun limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/EXAONE-4.5-33B-GGUF
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B
- Reporte tecnico: http://arxiv.org/abs/2604.08644
- Blog de LG AI Research: https://www.lgresearch.ai/blog/view?seq=641
- Repositorio GitHub: https://github.com/LG-AI-EXAONE/EXAONE-4.5
- Coleccion EXAONE 4.5: https://huggingface.co/collections/LGAI-EXAONE/exaone-45
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/exaone-4.5-33b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
