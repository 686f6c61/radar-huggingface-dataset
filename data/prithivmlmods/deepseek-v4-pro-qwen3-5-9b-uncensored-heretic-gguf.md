# prithivMLmods/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es una cuantizacion en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, publicada por el usuario prithivMLmods. El modelo original es una version "decensored" (abliterated) del fine-tune Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, un ajuste de razonamiento de 9B construido sobre Qwen3.5-9B y destilado de DeepSeek-V4-Pro en modo Max Effect sobre aproximadamente 250.000 muestras de matematicas y STEM. La ablacion de rangos arbitrarios (Arbitrary-Rank Ablation) se aplico en las capas 9 a 24 con Heretic v2.0.0.dev0.

El modelo resuelve el problema de disponer de un modelo de razonamiento matematico y cientifico de 9B con pesos abiertos, sin censura de rechazo y con soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP) integrado en los pesos. El repositorio incluye multiples cuantizaciones (desde IQ3_S de 4,53 GB hasta BF16 de 18,4 GB) pensadas para inferencia local con llama.cpp y llama-server.

Es relevante ahora porque combina tres tendencias recientes: destilacion de un modelo grande (DeepSeek-V4-Pro) en uno pequeno, tecnicas de abliteration para eliminar rechazos, y MTP GGUF que acelera la inferencia sin necesidad de un modelo borrador separado. El modelo base declara licencia Apache 2.0 y esta etiquetado como multimodal (image-text-to-text) en el pipeline, aunque la model card solo documenta capacidades de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5-9B, con cabezas MTP para decodificacion especulativa |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no es MoE pese a la etiqueta mixture-of-experts del repo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_M (y superiores segun repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo original es un fine-tune de razonamiento de 9B sobre Qwen3.5-9B, destilado de DeepSeek-V4-Pro en modo Max Effect sobre unas 250.000 muestras de matematicas y STEM. El entrenamiento consistio en una fase de SFT seguida de una etapa ligera de RL con GSPO (Group Sequence Policy Optimization, variante de optimizacion de politica). No se incluyeron datos de codigo en el entrenamiento, segun la model card.

La version aqui publicada aplica una ablacion de rangos arbitrarios (Arbitrary-Rank Ablation) en las capas 9 a 24 mediante Heretic v2.0.0.dev0, con una divergencia KL de 0,0422 respecto al original y una reduccion de rechazos de 100/100 a 3/100 segun el autor. La innovacion tecnica del GGUF es la integracion de cabezas Multi-Token Prediction (MTP) en los propios pesos, lo que permite decodificacion especulativa sin modelo borrador externo: el modelo predice varios tokens futuros en un unico forward pass, acelerando la inferencia local. Las cuantizaciones emplean calibracion por matriz de importancia (imatrix).

## Capacidades

- Generacion de texto y razonamiento paso a paso, con soporte de etiquetas think para modo de razonamiento.
- Razonamiento matematico y cientifico (STEM): resolucion de problemas de matematicas, fisica y quimica.
- Cumplimiento de formato de salida: la model card reporta respuesta de una sola letra el 97,2% de las veces frente al 37,3% de Qwen3.5-9B.
- Tool calling / function calling (etiquetado, aunque la card califica las mejoras como pequenas y preliminares).
- Capacidades multimodales declaradas por el pipeline image-text-to-text y el tag vision-encoder, aunque no documentadas en la card.
- Decodificacion especulativa via MTP para acelerar inferencia.
- Modelo "uncensored": baja tasa de rechazos (3/100 segun el autor).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Resolucion de problemas matematicos y de fisica en entornos educativos: el modelo esta entrenado sobre 250K muestras STEM y muestra alta conformidad de formato, lo que facilita su uso en sistemas de evaluacion automatica y tutoria.
- Evaluacion y generacion de problemas tipo MMLU-Pro: su rendimiento reportado en matematicas, fisica y quimica lo hace adecuado para generar y validar preguntas de examen con respuestas de formato controlado.
- Inferencia local en estaciones de trabajo con GPU consumer: las cuantizaciones IQ4_XS (5,39 GB) y Q4_K_M (5,78 GB) caben en GPUs de 8-12 GB de VRAM, permitiendo ejecucion offline de razonamiento STEM.
- Aceleracion de pipelines de generacion con llama-server: las cabezas MTP permiten decodificacion especulativa integrada, util para reducir latencia en servicios de generacion de texto de un solo modelo.
- Asistentes conversacionales sin filtros de rechazo: para aplicaciones de investigacion que requieren respuestas sobre temas sensibles sin denegaciones, con la advertencia de que la falta de alineacion aumenta el riesgo de contenido inapropiado.
- Prototipado de agentes con tool calling: integrable en flujos multi-paso donde se necesita function calling, aunque con validacion adicional por lo preliminar de estas capacidades.
- Despliegue en hardware Blackwell (RTX Pro 6000, B200, B300) con cuantizacion NVFP4 y decodificacion especulativa para maximizar throughput.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo original (no a esta version decensored), segun advierte la propia model card:

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K | 94,50% | Media de cuatro ejecuciones, NVFP4 sobre vLLM |
| MMLU-Pro (muestra 1.500 preguntas de Matematicas/Fisica/Quimica) | 90,53% de media | +0,93 puntos sobre Qwen3.5-9B, con 36% menos tokens de razonamiento por respuesta correcta |
| Conformidad de formato (respuesta de una letra) | 97,2% | Frente a 37,3% de Qwen3.5-9B |

No se han publicado resultados de benchmarks de esta version decensored en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere unos 18,4 GB; Q5_K_M ~6,64 GB; Q4_K_M ~5,78 GB; IQ4_XS ~5,39 GB; IQ3_S ~4,53 GB.
- GPU recomendadas: A100/H100 para BF16; RTX 4090 (24 GB) para Q5_K_M o superiores; GPUs de 8-12 GB para IQ4_XS o Q4_K_M. El repo menciona soporte explicito para NVIDIA Blackwell (RTX Pro 6000, B200, B300) con NVFP4.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 con cuantizaciones Q4/IQ4.
- Opciones de despliegue: llama.cpp, llama-cli, llama-server, text-generation-inference, vLLM (para NVFP4), Ollama (via GGUF).
- Latencia y throughput: no disponibles de forma concreta; la decodificacion especulativa MTP deberia reducir la latencia respecto a un GGUF sin MTP, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (este) | 9,2B | no disponible | GSM8K 94,50%, MMLU-Pro STEM 90,53% (modelo original) | Apache 2.0 | GGUF en HF |
| Qwen3.5-9B (base) | 9B | no disponible | MMLU-Pro STEM ~89,6% (0,93 pts por debajo del fine-tune) | no disponible | pesos abiertos |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (original sin decensurar) | 9B | no disponible | mismos benchmarks que el fine-tune | Apache 2.0 | safetensors en HF |

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion elimina rechazos, lo que aumenta el riesgo de generar contenido inapropiado, danino o inexacto sin advertencia. No recomendado para produccion orientada al publico sin filtros adicionales.
- La model card advierte que es un modelo de comunidad y que las salidas requieren verificacion independiente.
- Los benchmarks reportados corresponden al modelo original, no a esta version decensored; el proceso de ablacion puede degradar el rendimiento.
- Solo soporta ingles; no hay soporte multilingue documentado.
- No se entrenó con datos de codigo, por lo que su rendimiento en programacion es limitado.
- Las capacidades de tool calling y function calling se describen como pequenas y preliminares.
- La longitud de contexto no esta documentada.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados, especialmente en dominios fuera de STEM.
- La etiqueta mixture-of-experts del repo no se corresponde con un modelo MoE real (es denso de 9,2B); conviene no asumir routing de expertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo original: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Heretic (herramienta de abliteration): no disponible en la informacion proporcionada
- llama.cpp: no disponible en la informacion proporcionada
