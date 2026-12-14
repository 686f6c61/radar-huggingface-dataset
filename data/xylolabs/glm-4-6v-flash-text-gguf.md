# Xylolabs/GLM-4.6V-Flash-Text-GGUF

## Resumen

GLM-4.6V-Flash-Text-GGUF es una cuantización en formato GGUF del modelo de texto derivado de zai-org/GLM-4.6V-Flash, publicada por Xylolabs. Se trata de una conversión "text-only" del modelo multimodal original de Zhipu AI (Z.ai), pensada para ejecutarse con llama.cpp en hardware de consumo. El repositorio incluye un abanico amplio de cuantizaciones (desde IQ1_S de 3,1 GB hasta Q8_0 de 10,0 GB), lo que permite desplegar el modelo en GPUs de 24 GB o incluso en equipos con menos memoria.

El modelo base pertenece a la familia GLM-V, descrita en el paper arXiv:2507.01006, que cubre GLM-4.5V y GLM-4.1V-Thinking. Con 9.400 millones de parámetros, esta variante Flash prioriza eficiencia sobre el modelo completo. La versión publicada aquí conserva únicamente la torre de texto, de modo que la entrada multimodal (visión) del modelo original no está disponible en estos ficheros GGUF.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de la familia GLM en local con llama.cpp, con licencia MIT y una cuantización IQ4_XS con imatrix que el autor reporta como la de mejor equilibrio tamaño/calidad. Los benchmarks de cuantización publicados (KL frente a BF16) permiten estimar la degradación introducida por la compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia GLM-4.x; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 9.400.279.040 (aprox. 9,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_M, IQ2_S, IQ2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, Q4_K_S, Q4_K_M, IQ4_NL, IQ4_XS (con imatrix), Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia GLM-V (paper arXiv:2507.01006, "GLM-4.5V and GLM-4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scalable Reinforcement Learning"). El modelo original es multimodal; esta conversión elimina la parte de visión y conserva solo el decodificador de texto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, aunque el título del paper sugiere el uso de aprendizaje por refuerzo escalable para el razonamiento.

La innovación técnica destacable de esta publicación es la cuantización con imatrix (importance matrix) generada a partir de datos propios, que el autor aplica a la variante IQ4_XS. El repositorio incluye el fichero `.imatrix` (11,02 MB) y una tabla de precisión frente a BF16 con métricas de divergencia KL y top-1 sobre WikiText-2 y un conjunto held-out. Las cuantizaciones marcadas como "pending" en la model card indican que sus tipos de tensor se ajustaron al tamaño de ficheros públicos de referencia y que, por tanto, deben tratarse con cautela hasta su validación.

## Capacidades

- Generación de texto conversacional en inglés y coreano (idiomas declarados).
- Razonamiento y respuesta multi-turno gracias a la ventana de contexto de 128K declarada en la tabla de hardware.
- Ejecución local con llama.cpp mediante `llama-cli` o servidor compatible, con soporte de plantillas Jinja (`--jinja`).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidades de visión del modelo original: no disponibles en esta conversión text-only.
- Tool calling / function calling: no confirmado en la información proporcionada.
- Modo thinking con etiquetas think: no confirmado para esta variante text-only.

## Casos de uso

- Asistente conversacional local en inglés o coreano: el modelo puede mantener diálogos multi-turno con contexto largo (hasta 128K según el autor) ejecutándose en una única RTX 4090 con la cuantización IQ4_XS de 5,3 GB.
- Procesamiento de documentos largos en local: con 128K de contexto y un fichero de 5,3 GB, es viable resumir o extraer información de contratos, informes o transcripciones sin enviar datos a la nube.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización IQ4_XS cabe holgadamente en 24 GB (RTX 3090/4090) y deja margen para el KV cache en contextos largos.
- Prototipado de pipelines de generación de texto: al ser GGUF compatible con llama.cpp y endpoints, sirve para validar flujos antes de migrar a un modelo mayor o a la versión multimodal completa.
- Inferencia en Apple Silicon: la tabla del autor incluye Mac Studio M5 Max y M5 Ultra con memoria unificada, lo que permite ejecutar el modelo en entornos macOS sin GPU dedicada.
- Evaluación de cuantizaciones: el repositorio publica métricas KL y top-1 frente a BF16, útil para equipos que necesitan decidir qué nivel de compresión toleran en producción.
- Aplicaciones de bajo consumo de memoria: las variantes IQ2 e IQ3 (3,1–5,0 GB) permiten ejecución en GPUs de 8–12 GB, aunque con mayor degradación de calidad.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ4_XS-imat | 5,262 GB | 0,019683 | 93,534% | 0,073105 | 92,078% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,1 GB (IQ1_S) hasta ~10,0 GB (Q8_0) solo para los pesos; hay que añadir el KV cache para contextos largos.
- GPU recomendadas según el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2×24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí; la IQ4_XS (5,3 GB) se ejecuta en RTX 3090/4090 con contexto de 128K según la tabla del autor.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256/512 GB).
- Opciones de despliegue: llama.cpp (build `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-cli -m <fichero> --jinja`; también servidor compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| GLM-4.6V-Flash-Text (esta ficha) | 9,4 B | 128K | MIT | GGUF | Text-only, cuantizado por Xylolabs |
| zai-org/GLM-4.6V-Flash (base) | 9,4 B | no disponible | MIT (segun esta ficha) | safetensors (presumible) | Multimodal completo |
| Alternativas de ~9 B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión text-only: se pierden las capacidades de visión del modelo base GLM-4.6V-Flash.
- Solo se declaran idiomas en y ko; el rendimiento en castellano no está verificado y podría ser deficiente.
- Varias cuantizaciones están marcadas como "pending" en la model card: sus tipos de tensor se ajustaron al tamaño de ficheros públicos de referencia, no a una validación propia; úsalas con cautela.
- Las cuantizaciones por debajo de 4,5 bpw (IQ1, IQ2, IQ3 y Q2_K) degradan la calidad de forma notable y el autor las recomienda solo para entornos con memoria limitada.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- La licencia MIT del repositorio de cuantización no exime de verificar la licencia del modelo base y de los datos de entrenamiento originales.
- El contexto de 128K figura en la tabla de hardware, pero no se confirma en la model card como límite oficial del modelo base; verifica el comportamiento real en tu build de llama.cpp.
- Tool calling y modo thinking no están confirmados para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Paper de la familia GLM-V: https://arxiv.org/abs/2507.01006
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks de cuantización del autor: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
