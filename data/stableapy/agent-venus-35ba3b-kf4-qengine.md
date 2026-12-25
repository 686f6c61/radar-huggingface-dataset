# Stableapy/Agent-Venus-35BA3B-KF4-QEngine

## Resumen

Agent Venus 35BA3B KF4 QEngine es una conversión comunitaria cuantizada del modelo multimodal inclusionAI/Agent-Venus-35BA3B, publicada por el usuario Stableapy. Se trata de un modelo de mezcla de expertos (MoE) orientado a tareas de agente, uso de herramientas (tool calling) y entrada de imagen y texto, con arquitectura Qwen4 y una ventana de contexto declarada de 196.608 tokens en la configuración de despliegue del autor.

La relevancia de esta ficha radica en que el formato de pesos es específico de QEngine, un runtime alternativo que permite ejecutar un modelo de 35.000 millones de parámetros totales con unos 3.000 millones activos en una única GPU de 24 GiB (RTX 3090), algo imposible en BF16. El autor publica mediciones reales de rendimiento (tokens/s en decodificación, prefill y throughput por lotes) y un pequeño conjunto de evaluaciones propias, lo que permite estimar el comportamiento en producción.

El modelo está pensado para desarrolladores que necesitan un agente multimodal con contexto largo y function calling en hardware de consumo o en dos GPUs de gama alta, aceptando la dependencia de un runtime no estándar y la ausencia de soporte en Transformers, vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo Qwen4, multimodal image-text-to-text |
| Parametros totales | 35B (según el nombre del modelo; no verificado) |
| Parametros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | 196.608 tokens en la configuración de despliegue del autor (límite por petición de 786.432 en la prueba de historiales largos) |
| Tipos de cuantizacion | KF4 (formato propio de QEngine, 8-bit según tags); existe una variante INT6 del mismo autor |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos específicos de QEngine (no compatibles con Transformers, vLLM ni GGUF); repo de 46,1 GB |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Agent-Venus-35BA3B, una arquitectura de mezcla de expertos de la familia Qwen4 con capacidad multimodal (procesa texto e imágenes) y entrenada para uso de herramientas y flujos de agente. Esta conversión parte de la revisión BF16 `f24ab44072b4ab86b52c4c4ea2d2571aaf64b403` y aplica cuantización GPTQ con ordenación de activaciones y escala estática mediante el conversor de QEngine r6.1 (objetivo `qwen4:a-kf`, modo `quality`). Los assets de plantilla y calibración provienen del repositorio bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. En el plano de inferencia, el runtime QEngine incluye decodificación especulativa (MTP), paralelismo tensorial (TP2) y una tabla n-gram residente en host que forma parte de los 46,16 GB de archivos, por lo que el tamaño en disco no predice directamente el uso de VRAM ni de RAM del sistema.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto muy larga (hasta 196.608 tokens configurados).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text, soporte de visión activado con `--vision 1`).
- Function calling y tool use, con llamadas de herramienta en dos pasos verificadas en las pruebas del autor.
- Razonamiento multi-paso y modo de pensamiento opcional (etiquetas think), desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Generación de código JavaScript y scripts de Blender, salidas estructuradas y páginas web.
- Recuperación en contexto largo (long-context retrieval) y tareas de escritura.
- Capacidades multilingües limitadas a inglés y chino según la model card; el autor reporta pruebas con prompts en francés.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`).

## Casos de uso

- Agente de atención al cliente con historial largo: el modelo puede mantener conversaciones multi-turno de decenas de miles de tokens gracias a la ventana de 196.608 tokens y a la reutilización de prefijos en caché (49.152 tokens reutilizados por cliente en la prueba de seis rondas), reduciendo el coste de reprocesar el historial.
- Automatización de flujos con herramientas: su soporte de function calling y llamadas en dos pasos permite integrarlo como planificador en pipelines que consultan APIs externas, bases de datos o sistemas internos.
- Análisis de documentos e imágenes en escritorio: con visión activada y una sola RTX 3090, se puede desplegar localmente para extraer información de capturas, diagramas o páginas web renderizadas.
- Generación de código y scripts en producción: el autor verifica tareas de JavaScript, salidas estructuradas y scripts de Blender; encaja en pipelines de CI/CD que necesiten un modelo con contexto largo para revisar repositorios o generar artefactos.
- Procesamiento por lotes de historiales largos en dos GPUs: en TP2 con 16 clientes simultáneos y contextos de unos 49K tokens, el modelo sostiene 87,5 tok/s por flujo (KF4) y 1.291 tok/s de throughput agregado, adecuado para tareas de resumen o extracción masiva.
- Asistente de escritura y creación de contenido: el modo directo (sin pensamiento) obtiene 4/7 en las tareas creativas evaluadas por el autor, suficiente para borradores y generación de texto estructurado.
- Investigación sobre cuantización y runtimes alternativos: al publicar checksums, registro de conversión y mediciones comparadas KF4 frente a INT6, sirve como referencia reproducible para estudiar el impacto de la cuantización en modelos MoE multimodales.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son mediciones de inferencia y una evaluación propia en francés.

Rendimiento en RTX 3090 (tokens/s):

| Configuración | Solo | 8 flujos | 16 flujos | 32 flujos | 16 total | Prefill 32K |
|---|---:|---:|---:|---:|---:|---:|
| KF4 · 1 GPU | 218,8 | 106,0 | 70,8 | 43,5 | 985,8 | 8.102,1 |
| KF4 · TP2 | 281,2 | 144,3 | 101,0 | 56,3 | 1.401,4 | 11.649,8 |
| INT6 · TP2 | 258,4 | 134,6 | 95,6 | 53,8 | 1.337,8 | 11.166,8 |

Evaluación propia en francés (tareas superadas):

| Configuración | High / 20 | Xhigh / 20 | Direct / 7 |
|---|---:|---:|---:|
| KF4 · 1 GPU | 11 | 15 | 4 |
| KF4 · TP2 | 12 | 13 | 4 |
| INT6 · TP2 | 11 | 15 | 6 |

Historiales largos en TP2 (16 historiales de ~49K tokens, seis rondas): 87,5 tok/s por flujo con KF4 y 82,2 con INT6; throughput mediano por lotes de 1.291 y 1.193 tok/s respectivamente. El autor advierte que la evaluación es pequeña, de un solo intento por tarea, sin referencia BF16 ni test de equivalencia estadística.

## Requisitos de hardware

- VRAM: el autor ejecuta KF4 en una RTX 3090 de 24 GiB y en dos RTX 3090 en paralelo tensorial; no se publica el pico exacto de VRAM. El contenedor se limita a 72 GiB de RAM de sistema (52 GiB en la ejecución INT6).
- RAM de sistema: el host de pruebas tenía 128 GB; la tabla n-gram residente en host forma parte de los 46,16 GB de archivos, por lo que el tamaño en disco no determina la memoria necesaria.
- GPU recomendadas: RTX 3090 (probado); dos RTX 3090 en TP2 (probado); otras GPUs con al menos 24 GiB y soporte CUDA son compatibles en principio, pero no están verificadas.
- Cabe en GPU de consumo: sí, en una RTX 3090 de 24 GiB con el runtime QEngine.
- Despliegue: exclusivamente QEngine (imagen Docker `ghcr.io/bpx03/qengine:2.6.1-vision`); incompatible con Transformers, vLLM, TGI, llama.cpp y Ollama.
- Latencia y throughput: 218,8 tok/s en decodificación con un solo flujo en una RTX 3090; 281,2 tok/s en TP2; prefill de 8.102 tok/s (1 GPU) y 11.649,8 tok/s (TP2) con un prompt de 32,7K tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Agent Venus 35BA3B KF4 QEngine (este) | 35B totales / 3B activos (no verificado) | 196.608 tokens | Apache 2.0 | Solo QEngine | HF, conversión comunitaria |
| inclusionAI/Agent-Venus-35BA3B (BF16) | 35B totales / 3B activos (no verificado) | No disponible | Apache 2.0 | Transformers y otros | HF, modelo base oficial |
| Stableapy/Agent-Venus-35BA3B-INT6-QEngine | 35B totales / 3B activos (no verificado) | 196.608 tokens | Apache 2.0 | Solo QEngine | HF, variante INT6 del mismo autor |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales / 3B activos (no verificado) | No disponible | No disponible | Solo QEngine | HF, fuente de plantilla y calibración |

La comparativa se limita a variantes del mismo modelo base y a la referencia de calibración; no se dispone de datos de benchmarks frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- Dependencia total de QEngine: los pesos no cargan en Transformers, vLLM ni GGUF, lo que limita la portabilidad y obliga a usar Docker con soporte NVIDIA.
- Licencia Apache 2.0 en la conversión, pero la licencia y condiciones del modelo base deben verificarse por separado antes de uso comercial.
- Idiomas oficiales limitados a inglés y chino; el resto de idiomas no están garantizados (las pruebas en francés son del autor y no implican soporte formal).
- Riesgo de alucinación no cuantificado: no hay benchmarks estándar ni comparación con BF16 que permitan medir la degradación introducida por la cuantización KF4.
- La evaluación propia del autor es pequeña (un intento por tarea), sin significación estadística; un render correcto no garantiza calidad visual y una tarea de escritura solo comprueba finalización.
- El contexto máximo efectivo depende del pool KV compartido entre peticiones concurrentes; el runtime informa del contexto efectivo al arrancar, y el límite de 196.608 tokens no es garantizable con muchas conexiones simultáneas.
- El uso completo del techo de 786.432 tokens por petición en la prueba de historiales largos no fue verificado por el autor.
- Tamaño de descarga elevado (46,16 GB) y necesidad de RAM de sistema abundante (72 GiB en contenedor, 128 GB en host de pruebas).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversión reciente y sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stableapy/Agent-Venus-35BA3B-KF4-QEngine
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Revisión BF16 de origen: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/tree/f24ab44072b4ab86b52c4c4ea2d2571aaf64b403
- Variante INT6: https://huggingface.co/Stableapy/Agent-Venus-35BA3B-INT6-QEngine
- Registro de conversión: https://huggingface.co/Stableapy/Agent-Venus-35BA3B-KF4-QEngine/blob/main/qengine_convert.json
- Checksums: https://huggingface.co/Stableapy/Agent-Venus-35BA3B-KF4-QEngine/blob/main/SHA256SUMS
- Runtime QEngine: https://github.com/bpx03/QEngine
- Documentación del conversor: https://github.com/bpx03/QEngine/blob/main/docs/convert.md
- Assets de plantilla y calibración: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine/tree/93d42a4a509a2ef71987ef459be52c59ba9e51c9
