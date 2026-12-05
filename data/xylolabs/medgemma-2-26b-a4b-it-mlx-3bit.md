# Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4, especializado en comprensión de texto e imagen de ámbito médico. Se distribuye como un checkpoint instruction-tuned de tipo Mixture-of-Experts con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, pensado para despliegues en servidores on-premise hospitalarios y nubes privadas. Su ventana de contexto alcanza los 256.000 tokens, lo que lo sitúa en la gama alta para tareas clínicas que requieren manejar historiales extensos o múltiples estudios de imagen.

La ficha que nos ocupa, sin embargo, no es el modelo original de Google, sino una cuantización afín a 3 bits realizada por Xylolabs para el ecosistema MLX de Apple (mlx-vlm / mlx-lm). El trabajo de cuantización emplea una técnica de calibración denominada Optimal Brain Surgeon (OBS) con Hessiano completo en dos pasadas y un refit acoplado de escala y sesgo mediante Gauss-Seidel, manteniendo los codificadores de visión y audio en BF16 sin cuantizar. El resultado es un payload de 12,953 GB que, según el autor, conserva el 82,44% de top-1 en la evaluación held-out frente al checkpoint BF16 original.

Este modelo resulta relevante para desarrolladores que necesitan ejecutar un modelo médico multimodal de gran tamaño en hardware Apple Silicon con memoria unificada limitada, manteniendo una fidelidad razonable respecto al original. Es una pieza de infraestructura, no un modelo nuevo: hereda todas las capacidades y limitaciones del MedGemma 2 26B-A4B-it subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), MoE con 128 expertos enrutados top-8 mas MLP denso; vision SigLIP; 30 capas |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4B por token (designacion A4B) |
| Longitud de contexto | 256.000 tokens (segun model card upstream) |
| Tipos de cuantizacion | 3 bits afín (MLX affine quantization), grupo con escala y sesgo; codificadores de vision y audio en BF16 |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (formato MLX, `format="mlx"`) |

## Arquitectura y entrenamiento

El modelo base sigue el diseño Gemma 4 26B Mixture-of-Experts (A4B): un transformer decoder-only de 30 capas con 128 expertos enrutados (top-8 por token) combinados con un MLP denso, más un codificador visual SigLIP para entrada de imagen. Google indica que no hay modificaciones sobre la arquitectura base de Gemma 4; el ajuste respecto a MedGemma 1 y 1.5 se centra en datos médicos y en pasar de pregunta-respuesta multimodal pasiva a modelos con capacidad de razonamiento para flujos clínicos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

La contribución específica de este repositorio es la cuantización. Xylolabs aplica una calibración con Hessiano de activaciones por prefijo cuantizado (128 x 2048 tokens de un corpus multilingüe, de código y técnico disjunto de las evaluaciones), ordenación de saliencia por grupo y dentro del grupo, y un refit de cuatro barridos de (escala, sesgo) por Gauss-Seidel con una guarda monótona por fila frente al método RTN estándar. Los codificadores de visión y audio permanecen en BF16. El resultado se empaqueta en el formato estándar de mlx-lm/mlx-vlm sin sobrecarga en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico.
- Comprensión de imagen médica (image-text-to-text) mediante el codificador SigLIP: interpretación de hallazgos en radiología y otras modalidades.
- Razonamiento multi-paso orientado a flujos de trabajo clínicos, según la descripción de Google para MedGemma 2.
- Procesamiento de contexto largo (hasta 256K tokens) para historiales, informes y múltiples estudios.
- Capacidades multilingües: no se detallan los idiomas concretos en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Modo thinking con etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Interpretación asistida de imágenes médicas en entorno local: el modelo recibe una radiografía o estudio y genera un resumen de hallazgos; su codificador SigLIP en BF16 preserva la calidad de la representación visual pese a la cuantización del LM.
- Resumen de historiales clínicos extensos: con 256K tokens de contexto puede ingerir informes, notas de evolución y resultados de laboratorio de un episodio completo y producir un resumen estructurado.
- Despliegue on-premise en hospitales con hardware Apple Silicon: el payload de 12,953 GB permite ejecutar el modelo en estaciones de trabajo Mac con memoria unificada alta, sin depender de GPU NVIDIA ni de la nube.
- Prototipado e investigación en MLX: sirve como base para experimentos de cuantización, evaluación de fidelidad y comparación de métodos (OBS frente a RTN) en el ecosistema mlx-vlm.
- Sistemas de apoyo a la decisión clínica en nube privada: el modelo puede integrarse en pipelines internos que requieran razonamiento multimodal sin exponer datos de pacientes a servicios externos.
- Educación médica y simulación: generación de explicaciones sobre casos clínicos con imágenes asociadas para formación de residentes, con la supervisión humana correspondiente.
- Extracción de información estructurada de informes: dada su ventana de contexto, puede procesar lotes de documentos y extraer entidades (diagnósticos, fármacos, dosis) para su integración en sistemas de registro.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para el modelo base ni para esta cuantización. El autor publica métricas de fidelidad de cuantización frente al checkpoint BF16 original, medidas en log-softmax FP32 exacto sobre 80 fragmentos de WikiText-2, 39 de chat y 40 held-out con contexto de 512:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 3bit (este repo) | 12,953 GB | 0,262191 (79,31%) | 0,318644 (82,16%) | 0,223417 (82,44%) |
| nativ-community RTN 4bit | 15,346 GB | 0,547502 (71,24%) | 0,539548 (76,59%) | 0,430959 (76,02%) |
| Xylolabs 4bit | 15,346 GB | 0,239316 (80,50%) | 0,286998 (83,30%) | 0,212312 (83,40%) |
| nativ-community RTN 6bit | 21,651 GB | 0,167966 (84,27%) | 0,125190 (89,33%) | 0,134481 (86,76%) |
| Xylolabs 6bit | 21,651 GB | 0,133846 (86,24%) | 0,101730 (90,50%) | 0,110569 (88,30%) |
| nativ-community RTN 8bit | 27,957 GB | 0,109541 (87,47%) | 0,086207 (91,67%) | 0,103028 (88,95%) |
| Xylolabs 8bit | 27,957 GB | 0,113084 (87,44%) | 0,071283 (92,26%) | 0,097301 (89,24%) |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el payload de pesos es de 12,953 GB; con overhead de ejecución (KV cache para contexto largo, estados intermedios) conviene reservar al menos 16-20 GB de memoria unificada para contextos moderados. Con 256K tokens de contexto la demanda de KV cache crece de forma notable y puede requerir bastante más.
- GPU recomendadas: el formato es MLX, por lo que el destino natural son chips Apple Silicon (series M1/M2/M3/M4, especialmente Max y Ultra con memoria unificada alta). No es directamente ejecutable en CUDA sin reconversión de formato.
- Cabe en GPU de consumo: sí, en equipos Apple con al menos 16-24 GB de memoria unificada para contextos cortos; no está pensado para GPUs NVIDIA de consumo en este formato.
- Opciones de despliegue: mlx-vlm y mlx-lm (comando `python -m mlx_vlm.generate`). Para vLLM, llama.cpp, Ollama o TGI sería necesario convertir los pesos a otro formato (GGUF, por ejemplo), lo que no se documenta en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it MLX 3bit (este) | 25,8B (≈4B activos) | 256K | MLX safetensors | HAI-DEF | Cuantización 3bit calibrada con OBS |
| Xylolabs medgemma-2-26B-A4B-it MLX 4bit | 25,8B (≈4B activos) | 256K | MLX safetensors | HAI-DEF | Misma técnica, 15,346 GB, mayor fidelidad |
| nativ-community RTN 4bit | 25,8B (≈4B activos) | 256K | MLX safetensors | HAI-DEF | Cuantización RTN estándar, menor fidelidad |
| google/medgemma-2-26B-A4B-it | 25,8B (≈4B activos) | 256K | Safetensors BF16 | HAI-DEF | Modelo original sin cuantizar |

No se dispone de comparación con modelos médicos multimodales de otros fabricantes (por ejemplo, variantes de LLaVA-Med o Qwen-VL médico) en la información proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF (Health AI Developer Foundations): restringe el uso a desarrolladores y exige cumplir los términos de Google; conviene revisar las condiciones para uso comercial y clínico antes de desplegar.
- Modelo de ámbito médico: no debe usarse como sustituto del juicio clínico ni para diagnóstico autónomo sin supervisión profesional.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en contexto sanitario; requiere validación humana.
- La cuantización a 3 bits introduce degradación medible: 82,44% de top-1 en held-out frente al BF16, con pérdida de fidelidad que puede afectar a tareas sensibles.
- Idiomas soportados no documentados; el rendimiento fuera del inglés puede ser inferior.
- El formato MLX limita el despliegue a hardware Apple Silicon salvo conversión previa.
- No se documentan sesgos específicos del modelo base en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Gemma 4: https://gemma.ai/models/gemma-4/
