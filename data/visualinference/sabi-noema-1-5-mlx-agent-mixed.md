# VisualInference/Sabi-Noema-1.5-MLX-Agent-Mixed

## Resumen

Sabi-Noema 1.5 MLX Agent Mixed es una cuantización en formato MLX (Apple Silicon) del modelo sabicap/sabi-noema-1.5, publicada por VisualInference como port independiente. El modelo conserva una arquitectura híbrida poco convencional: no es un transformer estándar, sino un decodificador con dos pasadas LoopRes sobre 64 capas físicas, donde la segunda pasada recorre las capas 16–47. El port ejecuta 96 visitas a capas con estados de atención y estados recurrentes separados para cada visita, algo que un cargador Qwen convencional no reproduciría.

La build "Agent Mixed" está calibrada específicamente para sesiones de código y uso de herramientas: cuantiza 96 matrices feed-forward a 3 bits y otras 96 a 4 bits, mantiene las proyecciones K/V de atención completa a 6 bits y el resto de matrices empaquetadas a 4 bits, con grupos afines de 64. Los pesos del decodificador ocupan 13,21 GiB y el repositorio completo 15,1 GB, incluyendo un codificador de visión opcional de 0,86 GiB.

Su relevancia práctica es acotada pero clara: es una de las pocas builds de Sabi-Noema preparadas para MLX con soporte de tool calling estructurado, modo de razonamiento configurable (low, medium, xhigh) y capacidad multimodal opcional, pensada para Macs con memoria unificada compartida entre varias aplicaciones. No hay datos publicados de benchmarks upstream en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido con LoopRes (dos pasadas sobre 64 capas físicas; la segunda recorre capas 16–47), atención completa y proyecciones recurrentes tipo DeltaNet |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card menciona conversaciones de 19.347 tokens y 16.522 tokens en pruebas, pero no declara el máximo configurado) |
| Tipos de cuantizacion | 4,22 bits/peso de media en esta build; mezcla de 3, 4 y 6 bits con grupos afines de 64; proyecciones DeltaNet de decaimiento y actualización sin cuantizar |
| Idiomas soportados | No disponibles (se mencionan pruebas de traducción a español y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm) |

## Arquitectura y entrenamiento

El decodificador se organiza en 64 capas físicas con dos pasadas LoopRes, de modo que la inferencia realiza 96 visitas a capas. Cada visita mantiene estados de atención y estados recurrentes propios, lo que implica que el cargador debe gestionar estado por visita y no un único estado por capa. La conversión a MLX reordenó los layouts de convolución, aplicó los offsets de RMSNorm en FP32 y mantuvo sin cuantizar las pequeñas proyecciones de decaimiento y actualización de DeltaNet. Las proyecciones K/V de atención completa se conservan a 6 bits para limitar la degradación, mientras que las matrices feed-forward se reparten entre 3 y 4 bits (96 de cada tipo).

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La plantilla de chat original admite niveles de esfuerzo de razonamiento `low`, `medium` y `xhigh` (por defecto `xhigh`) y etiquetas think para separar el razonamiento de la respuesta. El port incluye un codificador de visión separado con fusión multimodal y embeddings rotatorios multimodales, ejecutado en MLX tras el preprocesado en Transformers.

## Capacidades

- Generación de texto conversacional con plantilla de chat y niveles de razonamiento configurables.
- Tool calling estructurado: el modelo emite llamadas de asistente con argumentos en diccionario y consume resultados como mensajes `tool`; el cliente decide qué ejecutar.
- Ejecución de agentes multi-turno: la model card documenta una simulación de seis turnos con 14 llamadas a herramientas y recuperación de un ID mencionado antes.
- Razonamiento aritmético y de intervalos en modo de esfuerzo bajo.
- Traducción (se citan pruebas con español y chino).
- Edición de código en dos pasadas y validación de archivos JSON mediante API local.
- Capacidad de visión opcional: imágenes sueltas y secuencias de fotogramas de vídeo con FPS configurable, usando decodificación greedy con razonamiento desactivado.
- Modo de pensamiento desactivable (`enable_thinking=False`) para respuestas directas.

## Casos de uso

- Sesiones de programación en Mac compartido: la build está calibrada para uso prolongado con 13,21 GiB de pesos y 16,56 GiB de pico de memoria MLX en una simulación de 19.347 tokens, lo que permite mantener el modelo cargado junto a otras aplicaciones en máquinas de 32–36 GiB.
- Agentes locales con tool calling: el modelo emite llamadas estructuradas con argumentos en diccionario y consume resultados como mensajes `tool`, integrándose en clientes que ejecutan herramientas locales (sistemas de archivos, APIs internas) sin necesidad de nube.
- Automatización de edición de archivos: la model card documenta una prueba de API local que edita y valida un archivo JSON temporal, un patrón replicable para pipelines de mantenimiento de configuración.
- Asistencia de código en editor: con `reasoning_effort` en `low` o `medium` y pensamiento desactivado se obtienen respuestas rápidas para autocompletado y explicaciones, manteniendo coherencia en conversaciones multi-turno.
- Análisis de imágenes y fotogramas en local: el runner `run_vision.py` permite consultar una imagen o una secuencia de fotogramas (por ejemplo, con FPS 2) para tareas de descripción y detección de cambios, útil en inspección visual sin enviar datos a terceros.
- Evaluación y prototipado de arquitecturas LoopRes: al exponer explícitamente el cargador `noema.py` con 96 visitas y estados separados, sirve como referencia reproducible para investigar modelos recurrentes híbridos en MLX.
- Traducción y tareas multilingües ligeras: las pruebas locales cubren español y chino, suficiente para prototipos de traducción de textos cortos en entornos sin GPU dedicada.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica comparativas internas de cuantización medidas en un M5 Max con 36 GiB, usando como referencia los pesos BF16 originales en la misma implementación MLX:

| Build | GiB | Bits/peso | Short KL ↓ | Tool KL ↓ | Tool top-1 | Preguntas | Decode tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3-bit Mixed | 11,83 | 3,78 | 0,020368 | 0,002128 | 384/384 | 19/24 | 16,5 |
| **Agent Mixed** | 13,21 | 4,22 | 0,011682 | 0,001254 | 383/384 | 20/24 | 16,4 |
| 4-bit | 14,17 | 4,52 | 0,007019 | 0,001008 | 383/384 | 20/24 | 15,7 |
| 5-bit | 17,30 | 5,52 | 0,001830 | 0,000226 | 383/384 | 21/24 | 12,4 |
| 6-bit | 20,43 | 6,52 | 0,000525 | 0,000090 | 384/384 | 19/24 | 9,8 |
| 8-bit | 26,68 | 8,52 | 0,000212 | 0,000027 | 384/384 | 19/24 | 9,1 |

La KL mide la divergencia media sobre todo el vocabulario en nats por posición muestreada: 136 posiciones de respuesta corta y 384 posiciones de asistente en una conversación de herramientas de 16.522 tokens con continuaciones fijas. Las preguntas son 24 pruebas de cuatro opciones con pensamiento desactivado; BF16 obtuvo 20/24. La velocidad de decodificación se midió en un ejercicio Python de dos ediciones, excluyendo preprocesado y carga del modelo. El autor advierte que estas comprobaciones no establecen el rendimiento en los benchmarks upstream ni en la longitud de contexto completa configurada.

Además, todas las builds superaron pruebas de aritmética, razonamiento de intervalos en esfuerzo bajo, traducción a español y chino, recuperación de herramientas tras mover archivos, dos ediciones simuladas de Python y comprobaciones simples de color en imagen y fotogramas.

## Requisitos de hardware

- Pesos del decodificador: 13,21 GiB (build Agent Mixed); el repositorio completo ocupa 15,1 GB.
- Codificador de visión opcional: 0,86 GiB adicionales.
- Pico de memoria MLX medido: 16,56 GiB en una simulación de herramientas de 19.347 tokens, con 15,6 tokens/s de decodificación.
- Decodificación medida en una prueba de dos ediciones Python: 16,4 tokens/s en M5 Max de 36 GiB.
- Hardware objetivo: Apple Silicon con memoria unificada; el autor recomienda dejar margen para caché de prompt, búferes temporales, macOS y otras aplicaciones.
- Configuración de referencia: M5 Max con 36 GiB. No se documentan pruebas en otros chips (M1/M2/M3/M4) ni en GPUs NVIDIA.
- Despliegue: `mlx-lm` (versión 0.32.2) con `mlx==0.32.5` y `transformers==5.27.1`, Python 3.12; requiere `--trust-remote-code` y revisar `noema.py` antes de habilitarlo.
- Para visión: `torch==2.16.0`, `torchvision==0.29.2`, `pillow==13.0.0` y el runner `run_vision.py`.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No hay información en la model card sobre modelos comparables de la misma arquitectura o tamaño. La única comparación disponible es interna, entre las distintas builds de cuantización del mismo modelo (ver tabla de benchmarks). El modelo base `sabicap/sabi-noema-1.5` en BF16 sería la alternativa directa, pero no se documentan sus requisitos de memoria ni su rendimiento en benchmarks públicos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sabi-Noema 1.5 MLX Agent Mixed | No disponible | No disponible | Apache 2.0 | MLX, Apple Silicon |
| Sabi-Noema 1.5 (base, BF16) | No disponible | No disponible | Apache 2.0 | Safetensors |
| Otras builds MLX (3-bit a 8-bit) | No disponible | No disponible | Apache 2.0 | MLX, Apple Silicon |

## Limitaciones y advertencias

- Requiere ejecución de código personalizado (`custom_code`): el cargador `noema.py` ejecuta 96 visitas a 64 capas con estados separados. Cargar el decodificador como un Qwen plano omitiría la segunda pasada por las capas 16–47 y produciría resultados incorrectos.
- El autor recomienda revisar `noema.py`, `run_vision.py` y el cargador antes de habilitar código remoto.
- Las pruebas publicadas son limitadas (24 preguntas de cuatro opciones, trazas fijas de 136 y 384 posiciones) y no validan el rendimiento en benchmarks upstream ni en la longitud de contexto completa.
- Con pensamiento desactivado, las builds 3-bit Mixed y Agent Mixed devolvieron rangos correctos como objetos donde el verificador estricto esperaba pares.
- Las builds 6-bit y 8-bit fallaron una pregunta de ordenación que la referencia BF16 respondió correctamente.
- La ruta de visión usa decodificación greedy con pensamiento desactivado y requiere fotogramas de dimensiones iguales en orden cronológico.
- La generación de texto estándar con MLX-LM usa solo el decodificador; la visión necesita el runner específico.
- No hay información sobre sesgos, idiomas oficialmente soportados ni límites de contexto documentados.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluación exhaustiva hace recomendable validar en el caso de uso concreto antes de producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un port reciente sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-Agent-Mixed
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Revisión concreta del modelo base: https://huggingface.co/sabicap/sabi-noema-1.5/tree/5124b31c9d04218c82623a0bd963a4db5e16ef99
- Colección Apple Silicon MLX: https://huggingface.co/collections/VisualInference/sabi-noema-15-apple-silicon-mlx-6b25607b18ace0fdfd39400c
- Cargador personalizado: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-Agent-Mixed/blob/main/noema.py
- Runner de visión: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-Agent-Mixed/blob/main/run_vision.py
- Codificador de visión: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-Agent-Mixed/tree/main/vision
