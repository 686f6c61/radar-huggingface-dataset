# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit

## Resumen

Qwen4 35B A3B Hermes adapted · LayerFit MLX 5-bit es una cuantización de 5 bits en formato MLX del modelo Qwen4 35B A3B de la familia Qwen, con el adaptador Hermes de Harness Hub fusionado en los pesos. Lo publica NetProjects el 22 de diciembre de 2026 y está pensado para su ejecución en Apple Silicon mediante el runtime de Qwen4 incluido en oMLX 0.8.5.

El modelo base Qwen4 35B A3B es un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token (de ahí la nomenclatura A3B), lo que permite una inferencia mucho más económica que un modelo denso del mismo tamaño. El adaptador Hermes ajusta el modelo para operar como motor del agente Hermes de Nous Research en todos los niveles de esfuerzo de razonamiento (low, high y xhigh), reduciendo el número de tokens de salida por intento resuelto en tareas de ingeniería de software y terminal.

La cuantización LayerFit aplica precisión variable según la sensibilidad medida de cada capa: las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) se mantienen en 8 bits, los expertos enrutados en 5 bits y la tabla n-gram de 12,8 GB en 4 bits con posibilidad de memory-mapping. El resultado son 41,9 GB de pesos que, según el autor, conservan un 92,1 % de acuerdo top-1 con el modelo BF16 fusionado en texto y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atención lineal, expertos compartidos y hyper-connections; incluye cabeza MTP |
| Parametros totales | 35B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit MLX 5-bit (rutas siempre activas en 8-bit, expertos enrutados en 5-bit, tabla n-gram en 4-bit); existen builds de 2.5, 3, 4, 6 y 8 bits y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx); build GGUF disponible por separado |
| Tamano del repositorio | 41,9 GB |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen4-35B-A3B-hermes-adapted |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos por token. La arquitectura incorpora atención lineal, expertos compartidos (siempre activos) y hyper-connections, además de una cabeza MTP (multi-token prediction). El adaptador Hermes de Harness Hub se fusionó en los pesos BF16 de Qwen4 (revisión `e45bb952`, con los pesos MTP actualizados) mediante la fórmula W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atención que entrena el adaptador.

La cuantización LayerFit de NetProjects asigna bits según la sensibilidad medida de cada componente: atención, atención lineal, expertos compartidos y hyper-connections permanecen en 8 bits; los expertos enrutados bajan a 5 bits; la tabla n-gram de 12,8 GB se cuantiza a 4 bits y admite memory-mapping. Según el autor, frente al modelo BF16 fusionado con los mismos token ids, el acuerdo top-1 es del 92,1 % en texto y código (7.488 posiciones, KL media top-64 de 0,027) y del 92,7 % en respuestas de chat (451 posiciones, KL media de 0,053). No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni la composición del dataset.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text, etiqueta conversational).
- Entrada de imagen: el build incluye soporte de visión verificado con una pregunta sobre imagen.
- Tool calling y function calling estructurado: el paquete pasó una llamada a herramienta estructurada y el uso del resultado de la herramienta.
- Operación como agente: adaptado para el agente Hermes de Nous Research en los niveles de esfuerzo low, high y xhigh.
- Razonamiento multi-paso orientado a tareas de ingeniería de software (SWE-bench Pro) y terminal (Terminal-Bench 2.1).
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agente de ingeniería de software automatizado: el adaptador Hermes reduce entre un 24 y un 29 % los tokens de salida por intento resuelto en SWE-bench Pro con una precisión dentro de 3 puntos del modelo base, lo que abarata y acelera bucles de corrección de código en pipelines de CI.
- Automatización de tareas de terminal: en Terminal-Bench 2.1 el adaptador recorta entre un 12 y un 38 % los tokens de salida; adecuado para agentes que ejecutan comandos y verifican resultados en entornos de shell.
- Asistente de desarrollo local en Mac: con 41,9 GB de pesos y soporte de offload de expertos MoE (`moe_expert_offload_enabled`) y de la tabla PLE a SSD (`qwen4_ple_ssd_offload`), puede ejecutarse en equipos Apple Silicon con memoria unificada menor que el tamaño completo del modelo.
- Análisis de imágenes con preguntas en lenguaje natural: el pipeline image-text-to-text permite consultas sobre capturas, diagramas o documentos escaneados combinadas con tool calling para acciones posteriores.
- Chat con llamadas a herramientas en producción: el tool calling estructurado verificado permite integrar el modelo en asistentes que consultan APIs y devuelven respuestas a partir del resultado de la herramienta.
- Evaluación y prototipado de agentes en Apple Silicon: al estar empaquetado para oMLX 0.8.5 con un runner offline (`run_qwen4.py`), sirve para probar flujos de agente Hermes localmente sin GPU dedicada.
- Servido local con oMLX: el modelo puede servirse como endpoint mediante oMLX para aplicaciones locales que necesiten generación de texto y visión sin salida a la nube.

## Benchmarks y rendimiento

Los únicos datos publicados son los del adaptador Hermes sobre el modelo sin cuantizar, medidos por Harness Hub; el autor indica explícitamente que no ha evaluado el build cuantizado.

| Benchmark | Nivel de esfuerzo | Cambio de precisión vs. base | Reducción de tokens de salida |
|---|---|---|---|
| SWE-bench Pro | low | +2,6 puntos | 24–29 % |
| SWE-bench Pro | high | +2,6 puntos | 24–29 % |
| SWE-bench Pro | xhigh | −0,7 puntos | 24–29 % |
| Terminal-Bench 2.1 | low | −1,0 puntos | 12–38 % |
| Terminal-Bench 2.1 | high | −5,0 puntos | 12–38 % |
| Terminal-Bench 2.1 | xhigh | −1,5 puntos | 12–38 % |

Fidelidad de la cuantización frente al BF16 fusionado:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 92,1 % | 0,027 |
| Respuestas de chat (12 prompts) | 451 | 92,7 % | 0,053 |

No se han publicado resultados de benchmarks del build cuantizado en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 41,9 GB de pesos en disco; en Apple Silicon la memoria unificada debe cubrir los pesos más la caché KV y buffers de activación. El autor indica que las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten ejecutarlo en Macs más pequeños.
- GPU recomendadas: exclusivamente Apple Silicon (el formato MLX no es compatible con CUDA). Para el modelo completo se requiere un Mac con memoria unificada de al menos ~48–64 GB; con offload de expertos y de la tabla PLE a SSD puede funcionar en configuraciones inferiores.
- GPU consumer NVIDIA: no aplicable a este build; existe un build GGUF para llama.cpp como alternativa.
- Opciones de despliegue: oMLX 0.8.5 (instalación Homebrew `jundot/omlx/omlx`, runtime Qwen4), servidor oMLX o el runner offline incluido `run_qwen4.py`; para otras plataformas, el build GGUF del mismo modelo con el adaptador Hermes.
- Dependencias del runner offline: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit | 35B totales / 3B activos | no disponible | MLX 5-bit (LayerFit) | Apache 2.0 | Apple Silicon |
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B / 3B | no disponible | MLX 4-bit | Apache 2.0 | Apple Silicon |
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit | 35B / 3B | no disponible | MLX 8-bit | Apache 2.0 | Apple Silicon |
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B / 3B | no disponible | GGUF | Apache 2.0 | llama.cpp (CPU/GPU) |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | 35B / 3B | no disponible | BF16 sin cuantizar | Apache 2.0 | GPU/CPU |

No se dispone de datos de contexto ni de benchmarks comparativos entre estos builds en la información proporcionada; las diferencias conocidas son el nivel de cuantización, el tamaño resultante y la plataforma de ejecución.

## Limitaciones y advertencias

- El autor no ha evaluado el rendimiento del build cuantizado en benchmarks; los datos de SWE-bench Pro y Terminal-Bench 2.1 corresponden al modelo sin cuantizar con el adaptador Hermes.
- La cuantización introduce divergencia frente al BF16: ~92 % de acuerdo top-1, lo que implica que aproximadamente 1 de cada 12 tokens predichos difiere del modelo de referencia.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales de los modelos de lenguaje en tareas de agente.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Longitud de contexto: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el modelo no está afiliado a Alibaba Group, el equipo Qwen, Harness Hub ni Nous Research.
- El formato MLX limita el despliegue a Apple Silicon; para CUDA o CPU es necesario usar el build GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del build.
- El recuento de parámetros no está verificado por la plataforma; no deben inferirse tamaños de VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit
- Modelo base con adaptador Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del agente Hermes: https://github.com/NousResearch/hermes-agent
- Repositorio de LayerFit: https://github.com/internet-projects/layerfit
- Build LayerFit MLX 5-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build GGUF con adaptador Hermes: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Sitio de NetProjects: https://netprojects.com
