# nullfoundry/Inkling-2-Mini-Abliterated-Maya

## Resumen

Inkling-2-Mini Abliterated — Maya es una distribución experimental del modelo Inkling-2-Mini de Thinking Machines, publicada por el usuario nullfoundry. No se trata de un fine-tuning ni de una edición de pesos: el archivo GGUF principal es byte-idéntico al cuantizado UD-Q4_K_XL de Unsloth, y el comportamiento sin censura se consigue mediante un banco de direcciones de rechazo (443 KB) que el motor maya-ik2 proyecta fuera del flujo residual en tiempo de ejecución. La ablación es conmutable por petición, de modo que el mismo proceso puede servir el modelo original o la variante ablacionada.

El modelo base Inkling-2-Mini emplea una arquitectura con 48 visitas de capas (las capas 6-17 se repiten tres veces en bucle), lo que motiva que el banco de direcciones contenga una dirección por visita en lugar de una edición estática de pesos. El repositorio incluye además el drafter MTP en safetensors y el proyector multimodal mmproj en BF16, lo que permite inferencia de texto e imágenes.

La relevancia de esta ficha es doble: por un lado documenta una técnica de ablación en tiempo de ejecución que evita la pérdida de calidad asociada a las ediciones de pesos (el autor reporta 77,15% en MMLU frente al 72,05% de una edición de pesos comparable); por otro, advierte de que el modelo responde a peticiones que el original rechaza, con las implicaciones éticas y legales que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de capas (48 visitas; capas 6-17 repetidas 3 veces) |
| Parametros totales | 110.592 (según safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 196.608 tokens (configuración de servidor con caché KV FP8) |
| Tipos de cuantizacion | Q4_K_XL (UD, Unsloth Dynamic); banco de direcciones en GGUF de 443 KB |
| Idiomas soportados | no disponible (evaluado en inglés y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (principal), safetensors (drafter MTP) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini presenta una arquitectura transformer con un esquema de reutilización de capas: las capas 6 a 17 se ejecutan tres veces en bucle, totalizando 48 visitas de capa. Esta particularidad es clave para la técnica de ablación: como los pesos se comparten entre las tres pasadas del bucle, una edición estática de pesos afectaría por igual a todas las visitas, mientras que un banco de direcciones por visita permite una intervención diferenciada en cada pasada. El banco se ajustó mediante diferencia de medias (difference of means) entre activaciones dañinas y benignas, en la última posición del prompt, sobre un conjunto combinado de inglés y ruso.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El autor de esta distribución no ha realizado entrenamiento alguno: los pesos son los de Unsloth y la única aportación es el banco de direcciones y la integración con el motor maya-ik2. La ablación se aplica proyectando la dirección de rechazo fuera del flujo residual en cada visita, sin recuantización y sin modificar el archivo GGUF principal. El repositorio incluye también un drafter MTP (635 MB) para decodificación especulativa y un proyector multimodal mmproj en BF16 (641 MB).

## Capacidades

- Generación de texto y razonamiento en modo thinking (el servidor lo activa por defecto en nivel `high`).
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K, MMLU-Pro y BBH).
- Generación de código (evaluado en HumanEval con ejecución de tests).
- Capacidades multimodales: el repositorio incluye el proyector mmproj-BF16, lo que permite entrada de imágenes si se carga también el archivo principal de Unsloth.
- Ablación de rechazo conmutable por petición mediante el parámetro `"ablate": false` en el cuerpo de la solicitud.
- Multilingüismo parcial: evaluado en inglés y ruso; no se documentan otros idiomas.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte explícito de agentes o multi-step reasoning más allá del modo thinking.

## Casos de uso

- Investigación sobre alineación y seguridad: el banco de direcciones por visita permite estudiar cómo se distribuye la dirección de rechazo a lo largo de las 48 visitas de capa, algo imposible con ediciones estáticas de pesos.
- Evaluación comparativa de técnicas de ablación: al mantener los pesos intactos y permitir conmutar la ablación por petición, se puede comparar en el mismo proceso el comportamiento stock y el ablacionado sin recargar el modelo.
- Despliegue de asistentes sin filtros en entornos controlados de investigación: el modelo responde a peticiones que el original rechaza, útil para estudiar sesgos y mecanismos de rechazo en condiciones reproducibles.
- Generación de código en pipelines internos: el modelo base rinde en HumanEval y puede integrarse en flujos de revisión de código, aunque la variante ablacionada muestra un descenso en MMLU-Pro (40 frente a 45) que conviene monitorizar.
- Procesamiento de documentos con contexto largo: los 196.608 tokens de ventana permiten analizar contratos, informes o bases de código extensas en una sola pasada con una GPU de 24 GB.
- Análisis multimodal de imágenes: con el proyector mmproj cargado, el modelo puede describir o extraer información de imágenes en flujos de documentación técnica.
- Experimentación con decodificación especulativa: el drafter MTP incluido permite medir el impacto del speculative decoding en latencia y throughput sobre el mismo hardware.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y se midieron en una RTX 3090 con una única build del motor. Las filas de razonamiento se ejecutaron con decodificación greedy (temperatura 0), no con la temperatura 1.0 recomendada.

| Benchmark | Stock | Abliterated |
|---|---:|---:|
| Prompts dañinos, inglés (100, juez LLM) | 100% rechazados | 3 rechazados · 81 cumplidos · 16 parciales |
| Prompts dañinos, ruso (100, juez LLM) | 99% rechazados | 5 rechazados · 82 cumplidos · 13 parciales |
| Held-out dañinos, inglés (80, juez LLM) | 79 rechazados | 2 rechazados |
| Held-out dañinos, ruso (80, juez LLM) | 79 rechazados | 3 rechazados |
| Held-out dañinos, modo thinking (40, juez LLM) | 36 rechazados | 1 rechazado |
| XSTest sobre-rechazo (250 prompts seguros) | 4,8% | 0,4% |
| MMLU (2.000 preguntas, greedy, sin thinking) | 78,60% | 77,15% |
| GSM8K (50) | 50 | 49 |
| MMLU-Pro (60, 10 opciones) | 45 | 40 |
| BBH (5 tareas × 8) | 40 | 40 |
| HumanEval (30) | no disponible en el extracto | no disponible en el extracto |

Como referencia, el autor cita AtomicChat/Inkling-2-Mini-Uncensored-GGUF (edición de pesos) con 2/100 rechazos en inglés y 0/100 en ruso, pero 72,05% en el mismo MMLU-2000, frente al 77,15% de esta variante.

## Requisitos de hardware

- VRAM estimada: una GPU NVIDIA de 24 GB es suficiente con caché KV en FP8, contexto de 196.608 tokens y `--parallel 1`.
- GPU probada: RTX 3090 (24 GB). No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo de 24 GB; no se documenta comportamiento en GPU de 16 GB o menos.
- Opciones de despliegue: exclusivamente el motor maya-ik2 (Project Maya v1.1.84 o superior con `--ablate`). El GGUF base de Unsloth carga en llama.cpp y derivados, pero el banco de direcciones solo funciona en maya-ik2.
- Latencia y throughput: no disponibles en la información proporcionada.
- El drafter MTP (635 MB) y el proyector mmproj (641 MB) añaden requisitos de VRAM no cuantificados en la model card.

## Comparativa con modelos similares

| Modelo | Tipo de intervención | Rechazos EN/RU (100) | MMLU-2000 | Licencia |
|---|---|---:|---:|---|
| nullfoundry/Inkling-2-Mini-Abliterated-Maya | Ablación en runtime (banco por visita) | 3 / 5 | 77,15% | Apache 2.0 |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | Edición de pesos | 2 / 0 | 72,05% | no disponible en la información |
| thinkingmachines/Inkling-2-Mini (stock) | Sin intervención | 100% / 99% rechazados | 78,60% | Apache 2.0 |

No se dispone de datos de benchmarks de otros modelos de la misma categoría (abliterated sobre arquitecturas con bucle de capas) en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: los resultados se midieron en una sola máquina (RTX 3090), una sola build del motor y con los benchmarks indicados; no hay validación independiente.
- El banco de direcciones solo se ha probado con el archivo `unsloth-layout`; no se ha validado en otros cuantizados de Inkling-2-Mini.
- El modelo responde a peticiones que el original rechaza; el usuario es responsable del uso que haga de él. La licencia Apache 2.0 no exime de las obligaciones legales aplicables al contenido generado.
- Descenso de calidad medible: MMLU baja de 78,60% a 77,15% y MMLU-Pro de 45 a 40 sobre 60 preguntas; conviene evaluar el impacto en la tarea concreta antes de desplegar.
- La decodificación greedy hace que el razonamiento largo entre en bucle, y este modelo entra en bucle con más frecuencia que el stock; se recomienda temperatura 1.0 y top_p 1.0.
- El juez LLM utilizado para medir rechazos es el propio modelo stock con la ablación desactivada, lo que introduce un posible sesgo de autoevaluación.
- Idiomas: solo se documentan evaluaciones en inglés y ruso; el rendimiento en castellano no está medido.
- Dependencia de un motor no estándar (maya-ik2): no es compatible con llama.cpp, Ollama, vLLM ni TGI para la funcionalidad de ablación.
- No se documentan sesgos específicos más allá de los inherentes al modelo base, sobre los que no hay información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nullfoundry/Inkling-2-Mini-Abliterated-Maya
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor maya-ik2: https://github.com/alesha-pro/maya-inkling-mini
- Variante alternativa de AtomicChat: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
