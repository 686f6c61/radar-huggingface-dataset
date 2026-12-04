# openharness/Qwen3.5-4B-CalibForge500-E5-20261125

## Resumen

Qwen3.5-4B-CalibForge500-E5-20261125 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-4B, publicado por el colectivo openharness. El modelo parte de la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` del Qwen3.5-4B original y se entrena sobre 500 trayectorias completas generadas por un profesor (deepseek-flash) en el conjunto de tareas CalibForge, orientado a interacción con herramientas y razonamiento agéntico.

El entrenamiento se realizó con 5 épocas y 80 actualizaciones del optimizador, supervisando únicamente las decisiones del asistente (9.595 en total), incluyendo el texto de razonamiento generado, las llamadas a herramientas con sus parámetros y el token de fin de secuencia. La torre de visión y el proyector multimodal permanecen congelados, por lo que las capacidades visuales heredadas del modelo base no se han modificado durante este ajuste.

El modelo es relevante porque documenta de forma exhaustiva el proceso de entrenamiento (hiperparámetros, hashes, manifiestos de datos, curvas de pérdida por actualización) y porque está especializado en el bucle agéntico con seis herramientas nativas (read, bash, edit, write, bash_job, finish). Su licencia Apache 2.0 y su tamaño de 4.539 millones de parámetros lo hacen desplegable en infraestructura moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; torre de visión y proyector congelados durante el SFT |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo de entrada en entrenamiento: 185.408 tokens; corte del tokenizador: 262.144 |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos en BF16/safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full SFT) del Qwen3.5-4B multimodal. Se congelan la torre de visión y el proyector multimodal, y se entrena el resto de parámetros con precisión BF16 y estados del optimizador AdamW en FP32. El entrenamiento usó ZeRO3 con offload a CPU, checkpointing de gradientes y FlashAttention 2. La pérdida se calcula como media global de tokens objetivo válidos a través de las réplicas de datos y la acumulación de gradientes (global valid-target-token mean).

El conjunto de datos son 500 trayectorias completas del dataset AweAI-Team/CalibForge (revisión `7d6fec0aa754826d9f778d7a08f7952fc0265fd1`), generadas por el profesor deepseek-flash con contrato de razonamiento "Thinking-high". Cada trayectoria produce una muestra completa sin segmentación ni truncamiento. Por época se procesan 14.809.989 tokens de entrada y 7.570.208 tokens supervisados. Se supervisan el texto de razonamiento del asistente, el salto de línea previo a la etiqueta de cierre think, el marcador de cierre, el texto ordinario, las llamadas a herramientas con parámetros y el token EOS; se enmascaran mensajes de sistema y usuario, observaciones de herramientas y tokens pre-rellenados por la plantilla. El prefill de la etiqueta think no es objetivo de pérdida. Hiperparámetros: learning rate 1e-5 con coseno y mínimo 1e-6, warmup 0.05, weight decay 0, batch efectivo 32 (DP2 × microbatch 1 × acumulación 16), 16 actualizaciones por época.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking) habilitado y preservado.
- Razonamiento agéntico de múltiples pasos con seis herramientas nativas: read, bash, edit, write, bash_job y finish.
- Llamada a herramientas (tool calling) con parámetros estructurados según el esquema de seis herramientas incluido en `configs/six-tool-schema.json`.
- Ejecución de comandos de shell y gestión de trabajos en segundo plano (bash_job).
- Edición y escritura de ficheros en el contexto de tareas de ingeniería de software.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de visión no se ha reentrenado.
- Capacidades multilingües: no disponible (no se declaran idiomas en la model card).

## Casos de uso

- Automatización de tareas de ingeniería de software: el modelo puede leer ficheros, ejecutar comandos, editar código y finalizar tareas de forma autónoma usando el bucle de seis herramientas, adecuado para pipelines de reparación de bugs o generación de parches.
- Agente de línea de comandos: con bash y bash_job puede orquestar procesos largos en segundo plano y consultar su estado, útil en entornos de CI/CD o servidores de desarrollo.
- Asistente de refactorización guiada: combinando read, edit y write, puede inspeccionar un repositorio, proponer cambios y aplicarlos con verificación intermedia.
- Evaluación de agentes en entornos controlados: el protocolo de evaluación congelado (SGLang, temperatura 1.0, top_p 0.95, top_k 20, min_p 0, presence_penalty 1.5, max_new_tokens 32.768) permite reproducir resultados sobre las 89 tareas de referencia.
- Generación de trayectorias de razonamiento para destilación o análisis: al preservar el texto de pensamiento y las decisiones intermedias, sirve para estudiar estrategias de resolución de tareas.
- Prototipado de asistentes con contexto largo: su ventana de entrenamiento de hasta 185.408 tokens permite manejar conversaciones o documentos extensos en una sola pasada.
- Investigación sobre SFT con pérdida global por tokens: el repo incluye curvas de pérdida por actualización y contratos de entrenamiento que facilitan la replicación experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la carpeta pública de evaluación (`evaluation/tb21-e5-e3-reference-n1-20261125`) para el seguimiento de resultados parciales y finales, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4.539 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16-24 GB para contextos largos.
- En cuantización de 8 bits: unos 4,5 GB de pesos; en 4 bits: unos 2,3 GB, aunque no se publican checkpoints cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para servir con SGLang y contextos de hasta 32.768 tokens nuevos; RTX 4090 (24 GB) viable para inferencia en BF16 con contextos moderados; GPUs consumer de 16 GB o más pueden funcionar con cuantización.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090 y similares con 24 GB; en GPUs de 16 GB probablemente solo con cuantización.
- Opciones de despliegue: SGLang (protocolo de evaluación congelado del autor), transformers con la plantilla incluida, y previsiblemente vLLM, llama.cpp u Ollama si se generan conversiones GGUF (no publicadas).
- Latencia y throughput: no disponibles. El protocolo de evaluación usa cuatro peticiones activas por GPU y un timeout de petición de 3.600 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-CalibForge500-E5 (este) | 4.539 M | 185.408 en entrenamiento / 262.144 corte | Apache 2.0 | Hugging Face, transformers | SFT agéntico sobre 500 trayectorias con seis herramientas |
| Qwen/Qwen3.5-4B (base) | ~4.500 M | No disponible | Apache 2.0 | Hugging Face | Modelo base multimodal sin especialización agéntica |
| Alternativas de 4B para agentes | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.5-4B y entrenarse sobre un dataset específico de tareas, puede heredar sesgos del modelo base y del profesor deepseek-flash.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el modo thinking puede producir razonamientos plausibles pero incorrectos, especialmente en tareas fuera de la distribución de CalibForge.
- Limitaciones de contexto: aunque el corte del tokenizador es 262.144, el máximo de entrada visto en entrenamiento es 185.408; contextos superiores no están validados.
- Idiomas: no se declaran idiomas soportados, por lo que el rendimiento multilingüe no está garantizado.
- Especialización estrecha: el ajuste se centra en el bucle de seis herramientas de OpenHarness; fuera de ese esquema el comportamiento puede degradarse.
- Uso comercial: permitido bajo Apache 2.0, pero el contenido de tareas de CalibForge está bajo CC BY 4.0 y requiere atribución según `data/ATTRIBUTION.md`.
- El profesor es un alias de API (`deepseek/deepseek-flash`) sin hash de pesos inmutable, lo que limita la reproducibilidad exacta de la recolección de datos.
- La evaluación publicada es n=1 sobre 89 tareas, sin intervalos de confianza, por lo que las cifras deben interpretarse con cautela.
- El checkpoint se publica independientemente de la evaluación TB2.1; el marcador `PUBLICATION_COMPLETE.json` solo se crea tras verificación de acceso público, tamaño y hash.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openharness/Qwen3.5-4B-CalibForge500-E5-20261125
- Carpeta de evaluación: https://huggingface.co/openharness/Qwen3.5-4B-CalibForge500-E5-20261125/tree/main/evaluation/tb21-e5-e3-reference-n1-20261125
- Dataset CalibForge: https://huggingface.co/datasets/AweAI-Team/CalibForge
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencia de entrenamiento con pérdida global por tokens: https://github.com/CoyeCHEN/openharness-sft/tree/feat/global-token-loss
- OpenHarness: https://github.com/RUCAIBox/open-harness2
- Harbor-RSI: https://github.com/CoyeCHEN/harbor-rsi
