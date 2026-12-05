# netprojects/Arete-27B-MTP-MLX-2.5bit

## Resumen

Arete-27B-MTP-MLX-2.5bit es una conversión a formato MLX del modelo NousResearch/Arete-27B, un ajuste fino supervisado completo de Qwen3.8-27B orientado a respuestas factuales y directas sobre temas políticamente sensibles, manteniendo capacidades generales y agénticas. La conversión la publica el usuario netprojects y está pensada específicamente para ejecución en Apple Silicon mediante la librería mlx-lm y LM Studio. El modelo base lo desarrolla Nous Research.

Se trata de una cuantización mixta de aproximadamente 3,65 bits por peso: las proyecciones gate y up del MLP están a 2 bits, las proyecciones down a 3 bits, todas las proyecciones de atención y de atención lineal (Gated DeltaNet) a 4 bits, y el embedding de tokens y la capa de salida a 4 bits (afín, grupo 64). El resultado ocupa 11,8 GB en disco y requiere unos 13,8 GB de memoria pico con un prompt de 8K tokens, lo que lo sitúa en el rango de Macs con 24 GB o más de memoria unificada.

La particularidad de este build es que incluye una cabeza MTP (multi-token prediction) empaquetada que acelera la decodificación: aproximadamente 1,9 veces en código y 1,5 veces en prosa según las mediciones del autor. Es una build de solo texto (el codificador de visión se ha eliminado) y el autor la marca como superada por una versión posterior (LayerFit), aunque la mantiene publicada para configuraciones existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal Gated DeltaNet (familia Qwen3.8), cuantización mixta MLX |
| Parámetros totales | 27.745.371.136 (27,7 B) |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Mixta ~3,65 bits/peso: MLP gate/up 2-bit, MLP down 3-bit, atención y Gated DeltaNet 4-bit, embeddings y capa de salida 4-bit (afín, grupo 64); cabeza MTP a 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base Arete-27B es un ajuste fino supervisado completo de Qwen3.8-27B realizado por Nous Research, entrenado con datos de solo texto (el codificador de visión se mantuvo congelado) para mejorar la factualidad y reducir la propaganda en respuestas sobre temas políticamente sensibles en siete áreas, preservando habilidades generales y agénticas. La arquitectura subyacente es la de Qwen3.8-27B, que combina atención estándar con atención lineal Gated DeltaNet. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Esta build concreta aplica una cuantización por capas y por tipo de proyección (no uniforme), lo que permite mantener las proyecciones más sensibles (atención y embeddings) a 4 bits mientras comprime agresivamente las proyecciones MLP gate/up a 2 bits. Además, incorpora una cabeza MTP de Qwen/Qwen3.8-27B (revisión 37561816) cuantizada a 4 bits que actúa como modelo borrador integrado para decodificación especulativa. Como el config.json original de Arete-27B fija `mtp_num_hidden_layers` a 0, este build lo establece a 1 para que los cargadores detecten la cabeza empaquetada. La cabeza se entrenó contra el modelo base, no contra Arete, por lo que su tasa de aceptación es mayor en código que en prosa libre.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y respuestas factuales sobre temas sensibles (objetivo principal del ajuste de Nous Research).
- Generación de código: la build pasa 2 de 3 pruebas de código según la tabla del autor (frente a 3/3 en las builds de mayor precisión).
- Tool calling / function calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que mlx-lm expone como `tool_calls` compatibles con OpenAI.
- Modo thinking (etiquetas think) disponible a través de la plantilla de chat; Nous Research evaluó con thinking desactivado.
- Capacidades agénticas y razonamiento multi-paso (Terminal-Bench-2.1 reportado en 70 para el modelo original).
- Decodificación acelerada mediante cabeza MTP integrada.
- Sin capacidades de visión: esta build es de solo texto (codificador eliminado).
- Capacidades multilingües: no disponible en la información.

## Casos de uso

- Asistente factual en temas sensibles: el ajuste de Nous Research reduce la propaganda al 0,9 % frente al 22 % del modelo base en 803 prompts, lo que lo hace adecuado para aplicaciones donde la neutralidad y la precisión importan.
- Generación de código en local sobre Mac: con tool calling funcional y decodificación MTP que alcanza ~62 tok/s en código, puede integrarse en flujos de autocompletado o revisión de código en un Mac con 24 GB o más.
- Agentes locales con herramientas: el soporte de tool calls en formato OpenAI permite conectarlo a frameworks de agentes que ejecuten funciones, consultas o APIs desde un portátil Apple Silicon.
- Prototipado y experimentación en investigación: al ser una cuantización de 11,8 GB con licencia Apache 2.0, es útil para reproducir evaluaciones de factualidad o estudiar el efecto de la cuantización mixta en un modelo de 27B.
- Despliegue en LM Studio: la build está etiquetada para LM Studio y mlx-lm, lo que facilita su uso en entornos de escritorio sin infraestructura de GPU dedicada.
- Procesamiento por lotes de textos largos: con ~13,8 GB de memoria pico para prompts de 8K tokens, permite procesar documentos extensos en un Mac de gama alta.
- Evaluación comparativa de cuantizaciones: sirve como punto de referencia de baja precisión (84,6 % de mismo siguiente token que bf16) frente a las builds de 3, 4, 6 y 8 bits del mismo autor.

## Benchmarks y rendimiento

Datos publicados por el autor para el modelo original (Nous Research), no mediciones de esta build:

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9 % | 22 % |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Datos de esta build concreta (2.5-bit) según la tabla del autor:

| Métrica | Valor |
|---|---|
| Tamaño | 11,8 GB |
| Bits por peso | 3,65 |
| Mismo siguiente token que bf16 | 84,6 % |
| KL vs bf16 | 0,2417 |
| GSM8K (50 preguntas, thinking off, greedy) | 46/50 |
| Memoria pico (prompt 8K) | 13,8 GB |
| Mac recomendado | 24 GB+ |
| Tool call / coding / thinking / vision | pass / 2/3 / 2/2 / text-only |

Rendimiento de decodificación medido en la build de 4 bits (no en esta): 32,1 tok/s sin MTP y 62,2 tok/s con MTP en código (aceptación 84 %); 32,6 tok/s y 47,7 tok/s en prosa (aceptación 55 %). Las builds de 6, 3, 2.5 y bf16 no fueron cronometradas según el autor.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~13,8 GB de memoria pico con prompt de 8K tokens; contextos más largos requieren más.
- Mac recomendado: 24 GB o más de memoria unificada (el límite por defecto de GPU en macOS es aproximadamente dos tercios de la RAM hasta 36 GB y tres cuartos por encima).
- Cabe en Apple Silicon de gama alta (M-series Pro/Max/Ultra con 24 GB+); no está pensado para GPUs NVIDIA.
- Opciones de despliegue: mlx-lm (>= 0.32.2), mlx-vlm (para usar la cabeza MTP con `--draft-model` y `--draft-kind mtp`), LM Studio.
- Throughput: no cronometrado para esta build de 2.5 bits; como referencia, la build de 4 bits alcanza ~32 tok/s en decodificación simple y hasta ~62 tok/s con MTP en código.
- Prompt de 8K tokens: 13,8 GB de pico; planificar margen para contextos mayores.

## Comparativa con modelos similares

| Build | Tamaño | Bits/peso | Mismo token que bf16 | KL vs bf16 | GSM8K | Memoria pico 8K | Mac recomendado | Tool/coding/thinking/vision |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 8-bit | 29,9 GB | 8,63 | 99,1 % | 0,0005 | – | – | – | pass / 3/3 / 2/2 / pass |
| 6-bit (recomendada) | 23,1 GB | 6,66 | 98,7 % | 0,0018 | 46/50 | – | – | pass / 3/3 / 2/2 / pass |
| 4-bit | 16,3 GB | 4,70 | 95,5 % | 0,0232 | 47/50 | – | – | pass / 3/3 / 2/2 / pass |
| 3-bit | 13,8 GB | 3,91 | 90,1 % | 0,0986 | 49/50 | 14,6 GB | 24 GB+ | pass / 3/3 / 2/2 / pass |
| 2.5-bit (esta) | 11,8 GB | 3,65 | 84,6 % | 0,2417 | 46/50 | 13,8 GB | 24 GB+ | pass / 2/3 / 2/2 / text-only |
| bf16 | 55,6 GB | 16 | referencia | – | – | – | – | – / – / – / – |

Frente a la build de 3 bits, esta 2.5-bit ahorra 2 GB y 0,26 bits/peso pero pierde 5,5 puntos de fidelidad al siguiente token y una prueba de código. Frente a la de 4 bits, ahorra 4,5 GB pero baja del 95,5 % al 84,6 % de coincidencia con bf16. El autor recomienda la de 6 bits como equilibrio y señala la LayerFit como build más reciente del mismo tamaño.

## Limitaciones y advertencias

- Build superada: el propio autor indica que Arete-27B-LayerFit-MLX-2.5bit es la versión más reciente del mismo tamaño; esta se mantiene solo por compatibilidad.
- Fidelidad reducida: solo el 84,6 % de los siguientes tokens coinciden con bf16 y la divergencia KL es de 0,2417, la más alta de la familia de builds; puede degradar respuestas en tareas sensibles a la precisión.
- Código: pasa 2 de 3 pruebas de código, frente a 3/3 en las builds de 3, 4, 6 y 8 bits.
- Sin visión: el codificador visual se ha eliminado; no admite entrada de imágenes.
- Cabeza MTP prestada: proviene de Qwen3.8-27B, no de Arete, por lo que la aceptación de borradores es menor en prosa libre (55 %) que en código (84 %).
- Sin datos de benchmarks propios para esta build más allá de GSM8K y las pruebas cualitativas; los datos de factualidad y Terminal-Bench corresponden al modelo original de Nous Research.
- Sesgos y alucinaciones: no se documentan sesgos específicos en la información disponible; como todo modelo de lenguaje, puede alucinar, especialmente en la configuración de baja precisión.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe uniforme.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cabeza MTP de Qwen.
- Requiere hardware Apple Silicon; no es desplegable en GPUs NVIDIA sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Build LayerFit (sucesora): https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2.5bit
- Build de 6 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Build bf16: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-bf16
- Modelo Qwen3.8-27B (origen de la cabeza MTP): https://huggingface.co/Qwen/Qwen3.8-27B
