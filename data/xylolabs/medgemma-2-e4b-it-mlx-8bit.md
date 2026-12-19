# Xylolabs/medgemma-2-E4B-it-MLX-8bit

## Resumen

medgemma-2-E4B-it-MLX-8bit es una cuantizacion en 8 bits del modelo multimodal medico MedGemma 2 4B (E4B) de Google, publicada por Xylolabs para el ecosistema MLX de Apple (mlx-lm y mlx-vlm). El modelo base es `google/medgemma-2-E4B-it`, un checkpoint instruction-tuned de 4B parametros efectivos construido sobre la arquitectura Gemma 4 (transformer decoder-only denso, sin modificaciones en la arquitectura base) y disenado para despliegues en edge, moviles y entornos locales con ventana de contexto de hasta 128K tokens.

MedGemma 2 es una actualizacion de la coleccion MedGemma orientada a modelos con capacidad de razonamiento para flujos de trabajo clinicos reales, pasando de respuesta multimodal pasiva a razonamiento multi-paso. Esta variante cuantizada reduce el peso del modelo a 8.887 GB manteniendo los codificadores de vision y audio en BF16 sin cuantizar, lo que permite ejecutar un modelo medico multimodal en hardware Apple Silicon con una degradacion de calidad medida y acotada (KL de 0.015266 en WikiText-2 frente a BF16).

Su relevancia actual radica en que facilita la inferencia local de un modelo medico multimodal con licencia HAI-DEF en equipos de consumo con chip Apple, sin depender de servidores dedicados, y con metricas de fidelidad frente al modelo original publicadas por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 4 E4B), multimodal (texto, imagen y audio) |
| Parametros totales | 4B efectivos (variante E4B); recuento sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | 8-bit MLX (OBS, dos pasadas, con refit de escala y sesgo); codificadores de vision y audio en BF16 |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (MLX), repositorio de 8.9 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseno Gemma 4 E4B: un transformer decoder-only denso con componentes multimodales para procesar texto, imagenes (2D y 3D) y audio. La cuantizacion de Xylolabs se aplica exclusivamente al componente de lenguaje, mientras que los codificadores de vision y audio permanecen en BF16 sin cuantizar, preservando la fidelidad de las representaciones visuales y auditivas.

El post-entrenamiento del modelo base parte de Gemma 4 y utiliza un conjunto diverso de datos medicos desidentificados y con licencia: texto medico, pares de pregunta-respuesta medicos, datos FHIR de historiales clinicos electronicos, imagenes de radiologia 2D y 3D, histopatologia, oftalmologia y dermatologia. La cuantizacion emplea un metodo OBS de dos pasadas con refit de escala y sesgo. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento clinico multi-paso, orientado a flujos de trabajo medicos.
- Comprension de imagen y texto (pipeline image-text-to-text): radiologia 2D y 3D, histopatologia, oftalmologia y dermatologia.
- Procesamiento de audio mediante codificador dedicado mantenido en BF16.
- Conversacion multi-turno con ventana de contexto de hasta 128K tokens.
- Capacidad de razonamiento (thinking) propia de la familia MedGemma 2, segun describe la model card del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Ejecucion local en Apple Silicon mediante mlx-lm y mlx-vlm.

## Casos de uso

- Asistencia radiologica en local: el modelo puede analizar imagenes de radiologia 2D y 3D y generar resumenes de hallazgos (por ejemplo, "Summarize key imaging findings for pneumonia", segun el ejemplo de uso de la model card) ejecutandose en un Mac con Apple Silicon sin enviar datos de pacientes a la nube.
- Triaje y soporte a la decision clinica en entornos con recursos limitados: con 4B parametros efectivos y 8.887 GB de pesos, puede desplegarse en portatiles o estaciones de trabajo locales para responder consultas clinicas multi-turno con hasta 128K tokens de contexto.
- Analisis de histopatologia y dermatologia: el codificador de vision en BF16 permite procesar imagenes de tejidos y lesiones cutaneas para generar descripciones estructuradas y apoyar la revision preliminar.
- Procesamiento de historiales clinicos FHIR: el modelo base fue post-entrenado con datos FHIR de EHR, por lo que puede resumir y estructurar informacion de registros medicos electronicos en conversaciones largas gracias a su ventana de 128K.
- Aplicaciones de investigacion medica reproducibles: al ser una cuantizacion MLX con metricas de fidelidad publicadas frente a BF16, es adecuada para experimentos academicos en Mac que requieran comparar resultados con el modelo original.
- Prototipado de asistentes medicos multilingues o de accesibilidad con audio: el soporte de audio en BF16 permite construir interfaces de voz para consulta medica en entornos locales.
- Evaluacion de calidad de cuantizacion: el repositorio incluye BENCHMARKS.md con comparativas entre 3, 4, 6 y 8 bits, util para decidir el equilibrio entre tamano y precision en produccion.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 (PyTorch) sobre WikiText-2, chat y texto held-out (KL y acuerdo Top-1):

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 8bit | 8.887 GB | 0.015266 (95.88%) | 0.005897 (98.12%) | 0.012237 (96.51%) |
| Xylolabs MLX 6-bit | 7.021 GB | 0.034923 (93.37%) | 0.013198 (96.60%) | 0.023754 (94.56%) |
| Xylolabs MLX 4-bit | 5.139 GB | 0.161905 (84.03%) | 0.122656 (88.15%) | 0.160928 (84.60%) |
| Xylolabs MLX 3-bit | 4.568 GB | 0.342485 (76.84%) | 0.341373 (79.71%) | 0.334280 (77.44%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 8.887 GB en 8 bits; con overhead de contexto y KV cache, se requiere memoria unificada de al menos 12-16 GB para ventanas de contexto moderadas.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4 con memoria unificada); las metricas de fidelidad se midieron en NVIDIA H200 solo para comparar frente a BF16 en PyTorch, no para inferencia MLX.
- Cabe en GPU de consumo: si, en Mac con chip Apple Silicon y 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA/AMD de consumo en este formato.
- Opciones de despliegue: mlx-lm y mlx-vlm (libreria principal); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| medgemma-2-E4B-it-MLX-8bit (este) | 4B efectivos | 128K | MLX safetensors, 8.887 GB | HAI-DEF | Cuantizacion 8-bit con codificadores BF16 |
| medgemma-2-E4B-it-MLX-6bit | 4B efectivos | 128K | MLX safetensors, 7.021 GB | HAI-DEF | Menor tamano, Top-1 93.37% en WikiText-2 |
| medgemma-2-E4B-it-MLX-4bit | 4B efectivos | 128K | MLX safetensors, 5.139 GB | HAI-DEF | Menor tamano, Top-1 84.03% en WikiText-2 |
| google/medgemma-2-E4B-it (base) | 4B efectivos | 128K | Safetensors BF16 | HAI-DEF | Modelo original sin cuantizar |
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | No disponible | HAI-DEF | Variante MoE para servidores on-premise |

## Limitaciones y advertencias

- Licencia HAI-DEF: el uso esta sujeto a los terminos de Health AI Developer Foundations de Google; es necesario revisar las restricciones de uso comercial y clinico antes de desplegar en produccion.
- Modelo medico: no sustituye el juicio clinico profesional; los resultados deben validarse por personal sanitario cualificado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir afirmaciones clinicas incorrectas o inventadas, especialmente en imagenes atipicas o preguntas fuera de dominio.
- Idiomas soportados no especificados en la informacion disponible; el rendimiento multilingue no esta garantizado.
- La cuantizacion introduce degradacion medible: 95.88% de acuerdo Top-1 en WikiText-2 y 96.51% en held-out frente a BF16, con mayor desviacion en contextos de chat (98.12% Top-1).
- Formato MLX: la inferencia esta limitada al ecosistema Apple Silicon; no es directamente portable a CUDA sin reconversion.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos conocidos, soporte de tool calling ni datos de entrenamiento detallados (tokens, composicion, RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Coleccion MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Variantes cuantizadas: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit, https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit, https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Benchmarks: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
