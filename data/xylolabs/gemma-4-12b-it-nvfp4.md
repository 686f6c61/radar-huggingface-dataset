# Xylolabs/gemma-4-12B-it-NVFP4

## Resumen

Xylolabs/gemma-4-12B-it-NVFP4 es una versión cuantizada del modelo multimodal google/gemma-4-12B-it, publicada por Xylolabs. La cuantización emplea el formato NVFP4 (grupo de 16, FP4 E2M1) mediante ModelOpt y el algoritmo OBS/GPTQ, aplicado sobre 328 proyecciones lineales del modelo original. El resultado es un checkpoint de aproximadamente 8,25 GB que mantiene la pipeline image-text-to-text del modelo base, es decir, sigue aceptando entradas de imagen y texto para generar respuestas conversacionales.

El interés de esta ficha reside en que permite ejecutar un modelo de 12B parámetros multimodales con un peso en disco notablemente reducido frente a BF16, manteniendo una fidelidad medida frente al original. La model card reporta métricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, un conjunto de chat y un conjunto de texto retenido, lo que permite evaluar la pérdida de calidad introducida por la cuantización.

La licencia declarada es Apache 2.0. No se especifican en la información disponible los idiomas soportados, la longitud de contexto, el número exacto de parámetros ni los detalles del entrenamiento del modelo base, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles |
| Parametros totales | no disponible (el nombre indica 12B; el recuento no esta verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt, grupo de 16, FP4 E2M1), W4A16; 328 proyecciones lineales cuantizadas con OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B-it, un modelo multimodal de tipo image-text-to-text. Esta versión no reentrena el modelo: aplica cuantización post-entrenamiento sobre los pesos originales (commit 43c9d014). La cuantización cubre 328 proyecciones lineales y usa el esquema NVFP4 de ModelOpt con grupos de 16 elementos y formato FP4 E2M1, con activaciones en 16 bits (W4A16). El algoritmo de cuantización es OBS/GPTQ, que ajusta los pesos para minimizar el error de reconstrucción capa a capa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones de arquitectura específicas más allá de lo que aporta el modelo original de Google. La model card únicamente detalla el proceso de conversión y cuantización, no el entrenamiento.

## Capacidades

- Generación de texto conversacional en formato instruct (sufijo -it del modelo base).
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text): descripción de imágenes y respuesta a preguntas sobre contenido visual.
- Razonamiento y respuesta multi-turno, heredado del modelo base.
- Capacidades de código y matemáticas del modelo original (no cuantificadas de forma específica en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia conversacional multimodal: el modelo puede recibir una imagen junto con una pregunta y devolver una respuesta en lenguaje natural, lo que lo hace adecuado para interfaces de chat que aceptan capturas, fotos o diagramas.
- Descripción y etiquetado de imágenes a escala: al ocupar unos 8,25 GB en NVFP4, permite procesar lotes de imágenes en una sola GPU para generar descripciones o metadatos.
- Extracción de información de documentos escaneados: combinando entrada visual y texto, puede responder preguntas sobre facturas, formularios o capturas de pantalla.
- Prototipado en hardware con memoria limitada: la reducción de tamaño frente a BF16 facilita desplegar un modelo de 12B multimodal en GPUs de gama alta para consumo o en entornos de investigación con recursos acotados.
- Evaluación de cuantización en pipelines de investigación: sirve como referencia para medir la degradación de calidad (KL, top-1) frente al modelo BF16 en tareas de texto y chat.
- Despliegue en servicios de inferencia con transformers: al mantener el formato safetensors y la librería transformers, se integra en stacks existentes basados en PyTorch sin conversión adicional.
- Base para ajuste fino ligero o evaluación comparativa: al ser un checkpoint cuantizado, puede usarse para comparar el comportamiento de un modelo multimodal cuantizado frente a su versión completa en tareas concretas.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente a BF16 medidas en NVIDIA H200 con PyTorch y transformers 5.27.0 (W4A16):

| Metrica | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| KL divergence | 0.732602 | 0.593912 | 0.875730 |
| Top-1 agreement | 68.25% | 73.14% | 66.28% |

| Metrica adicional | Valor |
|---|---|
| Tamano del checkpoint | 8.25 GB |
| Answer check | 7/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este checkpoint cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 8,25 GB en disco; en memoria se requiere espacio adicional para activaciones, caché KV y overhead del runtime. Con cuantización W4A16, una estimación razonable es de 10-14 GB de VRAM para contexto moderado, aunque no se dispone de una cifra oficial.
- GPU recomendadas: la model card cita NVIDIA H200 para las mediciones. Por tamaño, debería caber en GPUs con 16 GB o más de VRAM (por ejemplo, RTX 4080/4090, A100 40 GB, H100), aunque no se confirma oficialmente.
- Cabe en GPU de consumo: probablemente sí en modelos con 16 GB o más, sujeto a verificación.
- Opciones de despliegue: transformers (librería declarada). No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI; el formato NVFP4 es específico de ModelOpt y requiere kernels compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-NVFP4 | 12B (no verificado) | no disponible | NVFP4 W4A16 | apache-2.0 | Hugging Face |
| google/gemma-4-12B-it (BF16) | 12B (no verificado) | no disponible | BF16 | no disponible en esta ficha | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 12B (no verificado) | no disponible | varias | segun autor | no disponible |

No se dispone de datos de rendimiento de alternativas en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: la divergencia KL frente a BF16 llega a 0,875730 en el conjunto held-out y el acuerdo top-1 baja al 66,28% en ese mismo conjunto.
- El formato NVFP4 requiere soporte específico de kernels y runtime; no es un formato universal y puede no funcionar en todos los backends de inferencia.
- No se documentan sesgos conocidos del modelo base ni de esta versión cuantizada.
- Riesgo de alucinación inherente a los modelos generativos; no se aportan evaluaciones específicas de factualidad.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe adecuado.
- Longitud de contexto no disponible; conviene verificar en el modelo base antes de usarlo en tareas de contexto largo.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene revisar las condiciones del modelo base de Google, ya que los términos de uso del original pueden imponer restricciones adicionales.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4/blob/main/BENCHMARKS.md
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
