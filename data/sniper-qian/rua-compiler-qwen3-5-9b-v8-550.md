# sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-550

## Resumen

RUA-Compiler-Qwen3.5-9B-V8-550 es un ajuste fino (SFT) de Qwen/Qwen3.5-9B publicado por el usuario sniper-qian en Hugging Face el 26 de diciembre de 2026. El modelo esta especializado en robotica, concretamente en el benchmark RoboTwin y en tareas de generacion de acciones/compilacion de planes (pipeline etiquetado como robotics y tool-use). Se trata de un checkpoint final (paso 800, epoca 10) entrenado sobre 450 trayectorias internas y 100 trayectorias oficiales de Fast-RUA.

El modelo resuelve el problema de traducir instrucciones en lenguaje natural a secuencias de acciones ejecutables por un robot dentro del ecosistema Fast-RUA/RoboTwin. Es relevante como ejemplo de especializacion de un LLM general de ~9.400 millones de parametros hacia un dominio de control robotico mediante SFT sobre datos de trayectoria auditados, manteniendo el backbone congelado en la parte de vision.

El repo pesa 18,8 GB en safetensors, con 9.409.813.744 parametros segun metadatos del Hub, licencia Apache 2.0 y sin descargas registradas en el momento de la consulta (1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (backbone del LLM con vision congelada), ajuste fino supervisado |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se entrena con SFT en precision BF16, usando FlashAttention 2, optimizador AdamW, batch global de 64 y learning rate maximo de 1e-5. La parte de vision se mantiene congelada durante el ajuste, de modo que solo se actualiza el modulo de lenguaje. El entrenamiento consta de 10 epocas y 800 pasos sobre un split combinado de 450 trayectorias internas y 100 trayectorias oficiales Fast-RUA, con 5.060 objetivos de entrenamiento en total. La validacion usa 174 objetivos procedentes de una demostracion completa y 29 prefijos auditados.

La curva de validacion (loss de tokens) muestra sobreajuste claro tras la epoca 2: 0,479843 en el paso 80 (epoca 1), 0,450872 en el paso 160 (epoca 2, minimo), 0,452677 en el paso 240, y un ascenso progresivo hasta 0,956623 en el paso 800 (epoca 10). El autor publica solo el checkpoint final, e indica que el minimo de validacion se reporta unicamente a efectos comparativos. Todo el detalle (metricas, CSV de validacion y sumas SHA256) esta en el repositorio.

## Capacidades

- Generacion de texto y razonamiento orientados a robotica y planificacion de acciones (pipeline declarado: robotics).
- Uso de herramientas (tool-use) segun las etiquetas del repo.
- Traduccion de instrucciones a secuencias de acciones compatibles con Fast-RUA/RoboTwin.
- Aprovecha el backbone Qwen3.5-9B, del que hereda capacidades generales de texto y vision (vision congelada durante el ajuste).
- Capacidad multilingue: no disponible (idiomas no especificados en la informacion).
- No se documentan modos especiales (thinking, audio, etc.) en la model card.

## Casos de uso

- Planificacion de manipulacion robotica en RoboTwin: el modelo recibe una instruccion y el estado de la escena y emite secuencias de acciones en el formato esperado por el entorno, aprovechando el ajuste directo sobre trayectorias auditadas.
- Compilacion de instrucciones en lenguaje natural a acciones Fast-RUA: sirve como capa de compilacion entre consignas de alto nivel y primitivas ejecutables, dado el nombre y el conjunto de datos de entrenamiento.
- Generacion de datos sinteticos de trayectoria: puede producir prefijos y objetivos de validacion en el mismo formato que el dataset FlyCole/RoboTwin-Fast-RUA-SFT-45-V8-Pure, util para aumentar el split de entrenamiento.
- Evaluacion reproducible de agentes roboticos: el repo incluye CSV de validacion, logs y sumas SHA256 que permiten reproducir el proceso de entrenamiento y auditar resultados.
- Integracion en pipelines de simulacion: al ser un modelo de ~9.4 B en safetensors y Apache 2.0, se puede desplegar en entornos de laboratorio con servidores de inferencia tipo vLLM para generar acciones en bucle con el simulador.
- Investigacion en SFT sobre datos de trayectoria: sirve como referencia para estudiar como evoluciona la loss de validacion con epocas en dominios de robotica y detectar sobreajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se facilitan metricas de validacion (loss de tokens) por paso:

| Paso | Epoca | Loss de validacion (tokens) |
|---:|---:|---:|
| 80 | 1 | 0,479843 |
| 160 | 2 | 0,450872 |
| 240 | 3 | 0,452677 |
| 320 | 4 | 0,513318 |
| 400 | 5 | 0,633122 |
| 480 | 6 | 0,741883 |
| 560 | 7 | 0,846034 |
| 640 | 8 | 0,897190 |
| 720 | 9 | 0,948711 |
| 800 | 10 | 0,956623 |

No se aportan resultados de MMLU, HumanEval, GSM8K ni de problemas de robotica tipo RoboTwin success rate.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: al menos ~19 GB solo para pesos (9,41 B parametros a 2 bytes), por lo que se requiere GPU de 24 GB o superior.
- VRAM estimada en cuantizacion de 8 bits: ~10-11 GB; en 4 bits: ~6-7 GB (estimaciones teoricas; no se han publicado configuraciones probadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16; RTX 3090/4080/4090 para cuantizacion 4-8 bits.
- Cabe en GPU consumer: si, en RTX 3090/4080/4090 con cuantizacion (no en BF16 con 16 GB).
- Opciones de despliegue: vLLM o TGI para BF16 en servidor; llama.cpp/Ollama si se generan cuantizaciones GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Rendimiento |
|---|---|---|---|---|---|
| RUA-Compiler-Qwen3.5-9B-V8-550 | 9,41 B | no disponible | Robotica/RoboTwin | Apache 2.0 | Solo loss de validacion (0,4509 minimo) |
| Qwen/Qwen3.5-9B (base) | 9 B aprox. | no disponible | Generalista | Apache 2.0 | no disponible |
| Fast-RUA (referencia oficial) | no disponible | no disponible | Robotica/RoboTwin | terminos de datos propios | no disponible |

La comparativa cuantitativa con otros modelos de robotica no disponible.

## Limitaciones y advertencias

- Sobreajuste: la loss de validacion minima esta en la epoca 2 (0,4509) y el checkpoint final (epoca 10) marca 0,9566; el modelo publicado no es el mejor en validacion.
- Especializacion estrecha: el ajuste se limita a 5.060 objetivos de 550 trayectorias; fuera del dominio Fast-RUA/RoboTwin el comportamiento heredado de Qwen3.5-9B puede degradarse.
- Vision congelada durante el SFT: la parte multimodal no se adapta al dominio, lo que puede limitar la precision con entradas visuales de robots.
- Idiomas no especificados; no hay garantia de cobertura multilingue en el ajuste.
- Riesgo de alucinacion en instrucciones fuera de distribucion: el modelo puede generar acciones sintacticamente validas pero no ejecutables.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte de respetar los terminos de los datos originales Fast-RUA y RoboTwin, que pueden restringir el uso derivado.
- Sin benchmarks publicados ni evaluaciones de exito en tareas roboticas; 0 descargas y 1 like indican poca validacion comunitaria.
- Metadatos de contexto no disponibles; no se puede asumir la ventana de contexto de Qwen3.5-9B sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-550
- Dataset: https://huggingface.co/datasets/FlyCole/RoboTwin-Fast-RUA-SFT-45-V8-Pure (revision f476b285fdd9d06c0fb6a892471768ad7e80625b)
- Dataset: https://huggingface.co/datasets/Haodong082399/Fast-RUA-SFT-Action
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Logs y validacion (relativos al repo): metrics/metrics.zip, metrics/validation.csv, SHA256SUMS, LICENSE
