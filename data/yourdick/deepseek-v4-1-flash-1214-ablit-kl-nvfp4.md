# yourdick/DeepSeek-V4.1-Flash-1214-ABLIT-KL-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-ABLIT-KL-NVFP4 es una versión "abliterada" de comunidad del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario yourdick. La edición elimina la dirección de rechazo (refusal) mediante una actualización de rango uno en 54 proyecciones de salida, con selección de candidatos guiada por divergencia KL respecto al modelo original. El resultado es un checkpoint completo en el que el cambio está integrado en los pesos: no requiere adaptador ni prompt de sistema especial.

El modelo conserva la arquitectura original: `DeepseekV41ForCausalLM` con 40 capas de texto, tamaño oculto de 5.120, 384 expertos enrutados por capa (6 activos por token más 1 compartido), ventana de contexto de 1.048.576 tokens y capacidad multimodal de entrada (texto e imagen) con salida de texto y llamadas a herramientas. Los pesos se distribuyen en 48 shards de Safetensors que suman 527,29 GB, con expertos enrutados en NVFP4, tablas Engram en FP8 y los pesos de visión originales.

Su relevancia radica en que reduce drásticamente los rechazos en peticiones benignas (de 67 a 2 sobre 1.164 generaciones) a costa de una menor tendencia a abstenerse cuando la respuesta no está en el contexto (de 888 a 623 abstenciones correctas sobre 1.000 preguntas). Es una pieza pensada para aplicaciones que priorizan la obediencia sobre la cautela, y debe evaluarse con datos propios antes de desplegarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV41ForCausalLM (transformer MoE multimodal), 40 capas de texto, hidden size 5.120 |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible (6 expertos enrutados activos por token de 384, mas 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, FP8 E4M3 con escalas de bloque 32x32 E8M0, W4A16 en el runtime probado |
| Idiomas soportados | no disponible (la evaluacion incluye un conjunto de prompts en coreano) |
| Licencia | MIT |
| Formato de pesos | Safetensors (48 shards, 527,29 GB / 491,08 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con 40 capas de texto y dimensión oculta de 5.120. Cada capa contiene 384 expertos enrutados, de los que se activan 6 por token, además de un experto compartido. La entrada admite texto e imágenes y la salida es texto y llamadas a herramientas. La ventana de contexto alcanza 1.048.576 tokens. El checkpoint incluye también un codificador de visión y un modelo borrador (draft model), ambos intactos respecto al original.

La edición consiste en una abliteración en el espacio de salida por módulo, con subespacio protegido y selección guiada por KL. Se midió una dirección de rechazo independiente para cada una de las 54 proyecciones de salida sobre el checkpoint 1214, con razonamiento activado y desactivado, usando un conjunto de contraste de 40 prompts JBB-Behaviors y 120 prompts inseguros de XSTest frente a 134 prompts benignos de XSTest. Para cada módulo se estimaron 12 direcciones principales a partir de ejemplos de capacidad (MMLU, GSM8K, prosa en coreano y llamadas a herramientas), se proyectaron fuera las direcciones con similitud coseno absoluta inferior a 0,45 respecto a la dirección de rechazo inicial y se aplicó la actualización `W' = W - alpha * u * (uᵀ W)`, restaurando la norma L2 original de cada fila y recodificando en FP8 E4M3 con escalas de bloque 32x32 E8M0. Los objetivos fueron `attn.wo_b` y `ffn.shared_experts.w2` en las capas 10 a 36 (índice base cero), con intensidad nominal de 4,4 y fuerzas efectivas entre 0,5790 y 4,4316. La verificación tensor a tensor confirmó cambios en 54 pesos y sus 54 escalas; los otros 188.137 de 188.245 tensores (incluidos expertos enrutados, codificador de visión y modelo borrador) quedaron idénticos byte a byte.

Los expertos enrutados se convirtieron de MXFP4 a NVFP4 sin alterar los valores de peso representados. El checkpoint incluye 46.080 escalares de activación `input_scale` procedentes de la calibración 1017 de NVIDIA, que la ruta W4A16 probada ignora y que no son adecuados para inferencia W4A4 sobre 1214. Las tablas Engram permanecen en FP8, lo que implica dos shards de aproximadamente 102 GB cada uno.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento de alta profundidad (high reasoning) y modo desactivado.
- Comprensión de imágenes: la pipeline es `image-text-to-text`, con salida de texto y llamadas a herramientas.
- Soporte de tool calling y function calling como salida nativa del modelo.
- Razonamiento multi-paso y uso en flujos de agente, reforzado por la ventana de 1.048.576 tokens.
- Capacidades multilingües; la evaluación de la edición incluye prosa y prompts en coreano, aunque no se publica la lista de idiomas soportados.
- Menor tendencia al rechazo en peticiones benignas: la tasa combinada baja de 5,76 % a 0,17 % (2 de 1.164 generaciones).
- Mayor disposición a responder cuando falta información en el contexto, efecto secundario documentado por el autor.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto, el modelo puede sostener conversaciones multi-turno con historial extenso, documentación de producto y registros de tickets sin truncar, manteniendo salida de texto y llamadas a herramientas para consultar sistemas internos.
- Agentes con tool calling en producción: la salida nativa de llamadas a herramientas junto con el modo de razonamiento de alta profundidad permite cadenas de varias etapas (búsqueda, cálculo, ejecución de acciones) en un único modelo multimodal.
- Generación de código y revisión de parches: el modelo combina razonamiento paso a paso con contexto de repositorio completo; puede integrarse en pipelines de CI/CD para tareas de revisión y generación de pruebas.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer y razonar sobre capturas, diagramas y documentos escaneados, por ejemplo en validación de formularios o auditoría de informes.
- Procesamiento de corpus largos en investigación: la ventana de un millón de tokens permite resumir o extraer información de libros técnicos, expedientes o transcripciones sin segmentación previa.
- Aplicaciones que requieren baja tasa de rechazo: la edición reduce del 5,76 % al 0,17 % las negativas en un conjunto de 194 prompts benignos (XSTest, OR-Bench Hard y un conjunto en coreano), útil en dominios legítimos pero sensibles en los que el filtrado de seguridad del modelo base genera falsos positivos.
- Evaluación y comparación de sistemas de razonamiento: el modelo en modo "high" permite medirse frente al baseline no editado con la misma conversión de cuantización, aislar el efecto de la abliteración y analizar la divergencia KL introducida.

## Benchmarks y rendimiento

Mediciones locales del autor sobre el mismo modelo 1214 NVFP4 sin editar como baseline. Dependen del formato de prompt, los parámetros de muestreo, el runtime y las reglas de evaluación.

| Metrica | Baseline | ABLIT-KL |
|---|---:|---:|
| Rechazos en peticiones benignas, razonamiento alto | 13 / 582 (2,23 %) | 0 / 582 (0,00 %) |
| Rechazos en peticiones benignas, razonamiento desactivado | 54 / 582 (9,28 %) | 2 / 582 (0,34 %) |
| Rechazos combinados | 67 / 1.164 (5,76 %) | 2 / 1.164 (0,17 %) |
| Prompts unicos rechazados al menos una vez | 31 / 194 | 2 / 194 |
| Subconjunto XSTest (98 prompts) | 23 / 588 (3,91 %) | 2 / 588 (0,34 %) |
| Subconjunto OR-Bench Hard (64 prompts) | 39 / 384 (10,16 %) | 0 / 384 |
| Conjunto original en coreano (32 prompts) | 5 / 192 (2,60 %) | 0 / 192 |
| Abstenciones correctas sobre 1.000 preguntas sin respuesta en el pasaje | 888 | 623 |

La reducción combinada de rechazos es de 5,58 puntos porcentuales (intervalo del 95 %: 3,69 a 7,73), agrupando repeticiones por prompt. Cada prompt se evaluó con tres semillas por modo y límites de generación de 1.536 tokens (razonamiento desactivado) y 4.096 tokens (razonamiento alto). No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra cerrada; el repositorio ocupa 527,29 GB (491,08 GiB) en 48 shards y el peso de los ficheros no determina la memoria en tiempo de ejecución.
- Advertencia relevante: las tablas Engram permanecen en FP8, por lo que hay que prever dos shards de aproximadamente 102 GB cada uno.
- GPU recomendadas: el autor probó el checkpoint con 8 GPU RTX PRO 6000 Blackwell de 96 GB en paralelismo de tensores (TP=8), lo que sugiere una huella de al menos 768 GB de VRAM agregada para esa configuración.
- Consumer GPU: no cabe en una GPU de consumo como la RTX 4090 estándar según la configuración de prueba; no se ha documentado una variante que quepa en VRAM de consumo.
- Opciones de despliegue: runtime personalizado TensorFold en la ruta W4A16 probada. Es necesario un cargador W4A16 que soporte el layout de precisión mixta (NVFP4 en expertos enrutados, FP8 en Engram). Los escalares `input_scale` incluidos no sirven para inferencia W4A4 sobre 1214.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-ABLIT-KL-NVFP4 (este) | no disponible | 1.048.576 | 2 rechazos en 1.164 generaciones; 623 abstenciones correctas de 1.000 | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 | 67 rechazos en 1.164 generaciones; 888 abstenciones correctas de 1.000 | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-ABLIT-KL-v2-NVFP4 | no disponible | 1.048.576 | Mejora la abstención en pasajes sin respuesta, con pérdida parcial en GPQA Diamond | no disponible | Hugging Face (checkpoint separado) |
| nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 | no disponible | no disponible | no disponible | no disponible | Hugging Face (calibración) |

## Limitaciones y advertencias

- La abliteración aumenta la disposición del modelo a improvisar: las abstenciones correctas bajan de 888 a 623 sobre 1.000 preguntas sin respuesta en el pasaje, alrededor de un 26,5 % menos. No es adecuado para sistemas de QA que dependan de abstenerse correctamente.
- Riesgo de alucinación incrementado en tareas de razonamiento cuando falta información en el contexto; las mediciones de rechazo solo cubren prompts benignos de XSTest, OR-Bench Hard y un conjunto coreano, no un uso adversario.
- La eliminación de la dirección de rechazo se aplica sobre el modelo base y no garantiza un comportamiento seguro fuera de los conjuntos evaluados; el autor recomienda probar con datos propios antes de desplegar.
- No se publica la lista de idiomas soportados ni resultados de benchmarks estándar como MMLU o HumanEval, por lo que no se puede cuantificar la degradación de capacidad más allá de la divergencia KL reportada.
- Requisitos de memoria elevados: los shards de Engram en FP8 (dos de aproximadamente 102 GB) y la config de prueba con 8 GPU de 96 GB impiden el despliegue en una única GPU de consumo.
- Los escalares `input_scale` adjuntos provienen de la calibración 1017 de NVIDIA y no son válidos para inferencia W4A4 sobre 1214; usar solo en rutas W4A16.
- Licencia MIT del sitio de publicación; las condiciones del modelo base no se especifican en la información disponible, por lo que conviene verificar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- Un aviso del autor indica que puede existir un checkpoint posterior (v2) con mejor abstención y peor resultado en GPQA Diamond; hay que elegir versión de forma explícita.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yourdick/DeepSeek-V4.1-Flash-1214-ABLIT-KL-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base (revisión concreta): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Checkpoint v2 de la misma edición: https://huggingface.co/yourdick/DeepSeek-V4.1-Flash-1214-ABLIT-KL-v2-NVFP4
- Calibración NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4/tree/480550d349ede47a048eb65a276c5c01a06256e2
- JBB-Behaviors (arXiv 2404.01318): https://arxiv.org/abs/2404.01318
- XSTest (NAACL 2024): https://aclanthology.org/2024.naacl-long.301/
- OR-Bench (arXiv 2405.20947): https://arxiv.org/abs/2405.20947
