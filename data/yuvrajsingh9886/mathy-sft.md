# YuvrajSingh9886/mathy-sft

## Resumen

Mathy SFT es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base SmolLM2-360M-Instruct, desarrollado por el usuario YuvrajSingh9886 y publicado en Hugging Face. El objetivo declarado es especializar un modelo pequeño de 361,8 millones de parámetros en la resolución de problemas matemáticos de primaria, concretamente el conjunto de datos GSM8K, mediante un formato de respuesta estructurado con etiquetas de razonamiento y respuesta. El entrenamiento se realizó en un Mac Mini M4 usando el backend MPS en precisión bf16 y con empaquetado de secuencias (packing).

La relevancia de esta ficha reside en que documenta un caso típico de ajuste fino de bajo coste sobre un modelo de arquitectura Llama muy pequeño, orientado a una única tarea. No se trata de un modelo generalista ni de una nueva arquitectura: hereda íntegramente la estructura y el tokenizador de SmolLM2-360M-Instruct. El repositorio ocupa 1,4 GB y contiene pesos en formato safetensors, con licencia Apache 2.0.

La información publicada por el autor es mínima: no hay pipeline declarado, no se especifican idiomas soportados, no se aportan resultados de benchmarks y no se detalla la composición exacta del conjunto de entrenamiento más allá de la referencia a GSM8K y a los artefactos del dataset Mathy. Por tanto, esta ficha distingue explícitamente entre los datos verificables del repositorio y los apartados en los que la información no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-360M-Instruct soporta hasta 8.192 tokens, segun su model card original) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser pesos safetensors en bf16, es convertible a GGUF y a cuantizaciones de 8 y 4 bits con herramientas estandar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,4 GB |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |
| Fecha de creacion | 2026-12-12 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del transformer decoder-only de SmolLM2-360M-Instruct, con atención causal estándar y sin modificaciones estructurales declaradas. El ajuste es de parámetros completos (full-parameter SFT), no LoRA ni QLoRA, según indica la model card. El entrenamiento se ejecutó en un Mac Mini M4 con el backend MPS de PyTorch en bf16, lo que sitúa el proceso en hardware de consumo y no en GPUs de centro de datos.

El corpus de entrenamiento es GSM8K, el conjunto de problemas matemáticos de primaria con soluciones paso a paso. El autor introduce un formato de respuesta con etiquetas de razonamiento y de respuesta (etiquetas `<reasoning>` / `<answer>` en la model card original), de modo que el modelo aprende a separar la cadena de razonamiento del resultado final. Se aplicó empaquetado de secuencias (packing) para mejorar la eficiencia del entrenamiento. No se especifican el número de tokens vistos, el número de épocas, la tasa de aprendizaje ni si hubo etapas posteriores de RLHF o DPO; tampoco se documenta ninguna innovación técnica adicional como decodificación especulativa o atención lineal. Los artefactos del proceso se publican en el dataset Mathy del mismo autor.

## Capacidades

- Generación de texto y razonamiento matemático de tipo GSM8K: el modelo está especializado en resolver problemas aritméticos de varios pasos y presentar el razonamiento separado de la respuesta final.
- Formato estructurado de respuesta: produce la cadena de razonamiento y la respuesta final en secciones etiquetadas, lo que facilita el parseo automático en pipelines.
- Razonamiento multi-paso: al haber sido ajustado sobre soluciones paso a paso, tiende a descomponer el problema antes de dar el resultado.
- Herencia de instrucciones: al partir de SmolLM2-360M-Instruct, conserva la capacidad básica de seguir instrucciones del modelo base, aunque el ajuste fino sobre una única tarea puede haberla degradado.
- Tool calling / function calling: no documentado; no hay evidencia de que el ajuste lo preserve o lo entrene.
- Capacidades de agente: no documentadas.
- Multilingüismo: no disponible; el autor no declara idiomas y GSM8K es un corpus en inglés.
- Modo de razonamiento explícito: sí, mediante las etiquetas de razonamiento descritas.
- Visión y audio: no soportados.

## Casos de uso

- Prototipado de tutores matemáticos: el modelo puede integrarse en una aplicación educativa que reciba un problema de primaria y devuelva el razonamiento y la respuesta por separado, aprovechando el formato de etiquetas para mostrar la solución paso a paso al estudiante.
- Generación de datos sintéticos de razonamiento: al producir cadenas de razonamiento estructuradas, puede usarse para generar ejemplos de entrenamiento o para aumentar un corpus matemático, con revisión humana posterior.
- Evaluación de pipelines de SFT: sirve como caso de referencia reproducible (hardware de consumo, bf16, packing) para comparar recetas de ajuste fino sobre modelos de 360M parámetros.
- Extracción de respuestas en sistemas de corrección automática: el parseo de la etiqueta de respuesta permite aislar el resultado numérico final y compararlo con la solución esperada en un corrector automático.
- Despliegue en dispositivos de borde: con 361,8M de parámetros y pesos en bf16, el modelo cabe en memoria de GPUs de consumo y en hardware Apple Silicon, lo que permite ejecutarlo localmente en entornos sin conectividad.
- Investigación sobre formatos de razonamiento: permite estudiar cómo un modelo pequeño aprende a separar razonamiento y respuesta y hasta qué punto generaliza fuera de GSM8K.
- Filtrado previo en pipelines de matemáticas: puede actuar como primer nivel que resuelve problemas sencillos y deriva los complejos a un modelo mayor, reduciendo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de exactitud sobre GSM8K ni comparaciones con el modelo base, por lo que no es posible cuantificar la mejora obtenida con el ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,7 GB solo para pesos (361,8M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 0,4 GB de pesos; en 4 bits, en torno a 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 lo ejecutan sin problema, aunque las GPU de centro de datos están sobredimensionadas para este tamaño.
- GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo moderna e incluso en iGPU con memoria unificada; el propio autor entrenó en un Mac Mini M4.
- Opciones de despliegue: transformers con PyTorch (CUDA, MPS o CPU), llama.cpp y Ollama tras conversión a GGUF, vLLM y TGI para servir en producción con batching.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera una latencia de decodificación de milisegundos por token en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mathy SFT (este modelo) | 361,8M | no disponible (base: 8.192) | GSM8K, formato razonamiento/respuesta | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-360M-Instruct | 361,8M | 8.192 (segun model card original) | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B-Instruct | 1.500M | 32.768 (segun model card original) | Matematicas y razonamiento | Apache 2.0 | Hugging Face |
| DeepSeek-Math-7B-Instruct | 7.000M | 4.096 (segun model card original) | Matematicas competitivas | Licencia propia de DeepSeek | Hugging Face |

La comparación con el modelo base es la más directa: Mathy SFT parte de SmolLM2-360M-Instruct y solo cambia el ajuste, por lo que la diferencia esperada está en el rendimiento en GSM8K y en el formato de salida, no en tamaño ni contexto. Frente a modelos matemáticos mayores como Qwen2.5-Math-1.5B o DeepSeek-Math-7B, la ventaja de Mathy SFT es el coste de despliegue, no la capacidad absoluta. No hay datos de rendimiento publicados que permitan afirmar cuál es superior en exactitud.

## Limitaciones y advertencias

- Sesgos: no documentados; al entrenar sobre GSM8K, hereda los sesgos y el estilo del corpus y del modelo base, no auditados por el autor.
- Alucinación: un modelo de 360M parámetros ajustado sobre una única tarea tiene riesgo alto de producir razonamientos plausibles pero incorrectos, especialmente fuera de la distribución de GSM8K.
- Contexto e idioma: no se declaran idiomas soportados; GSM8K está en inglés, por lo que el rendimiento en castellano es incierto. La longitud de contexto efectiva tras el ajuste no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de procedencia de los datos más allá de GSM8K y del dataset Mathy.
- Madurez del repositorio: 0 descargas y 0 likes, creado y actualizado el mismo día, sin pipeline declarado ni métricas; no hay evidencia de validación independiente.
- Degradación de capacidades generales: el ajuste de parámetros completos sobre una sola tarea puede degradar el seguimiento de instrucciones y el conocimiento general del modelo base.
- Formato de salida frágil: el parseo depende de que el modelo respete las etiquetas de razonamiento y respuesta; no se documenta el comportamiento ante prompts que no sigan el formato esperado.
- Uso en producción: sin benchmarks ni pruebas de robustez, no se recomienda como componente crítico sin una evaluación propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-sft
- Dataset Mathy (artefactos del entrenamiento): https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- GSM8K (paper original de OpenAI): https://arxiv.org/abs/2110.14168
