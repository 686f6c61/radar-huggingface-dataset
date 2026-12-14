# OVRLab/granite-jev-1b-sampling

## Resumen

Granite-Jev 1B Sampling es un artefacto de investigación publicado por OVRLab que implementa un procedimiento de inferencia denominado Selective Answer Replacement (SAR), en su variante con verificador Jev (SAR-Jev). No se trata de un modelo entrenado: reutiliza sin modificar los pesos de IBM Granite 4.0-1B (1.000 millones de parámetros, arquitectura transformer densa) y añade un runner en Python serial que genera dos respuestas con los mismos pesos y selecciona entre ellas mediante un verificador externo alojado por TypeSafe.

El problema que aborda es el coste de mejorar la precisión de modelos pequeños sin reentrenar: en lugar de ajustar finos o destilar, el paquete explota cómputo adicional en inferencia (inference-time compute). Primero produce una respuesta greedy, después una muestra independiente con temperatura 0,7, top-p 0,95 y top-k 50, y solo si ambas difieren envía el par anónimo junto con el prompt visible al verificador Jev 1.13.0. La respuesta muestreada se conserva únicamente si su puntuación supera la nativa en estrictamente más de 0,05.

Es relevante ahora porque documenta ganancias medibles sobre benchmarks estándar con un backbone congelado de 1B y porque hace explícito el contrato de verificación (rúbricas de tarea, hashes de entrada y de payload, semillas reproducibles), algo poco habitual en artefactos de investigación de este tipo. El paquete no incluye pesos nuevos, adaptadores ni cambios de routing, y no es un checkpoint `AutoModel` ni un plugin de vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (IBM Granite 4.0-1B, pesos congelados); runner Python serial con verificación externa |
| Parámetros totales | 1.000 millones (backbone Granite 4.0-1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens de contexto total; salida limitada a 2.048 tokens por rama (por defecto 1.024) |
| Tipos de cuantización | no disponible; el runner usa FP32 y no cuantiza silenciosamente |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | pesos originales de IBM Granite (revisión `6a7381ba1f54d684ff508d991aeb7dc580157103`); el paquete distribuye código, no pesos |

## Arquitectura y entrenamiento

El backbone es Granite 4.0-1B de IBM, un transformer denso de 1.000 millones de parámetros que se carga sin modificaciones desde el repositorio de IBM en la revisión fijada. Sobre él se ejecuta un procedimiento de dos ramas: una generación greedy determinista y una muestra independiente con temperatura 0,7, top-p 0,95 y top-k 50, con caché separada y semilla reproducible específica de la entrada. Si los dos textos son exactamente iguales, se devuelve la respuesta nativa sin invocar al verificador; en caso contrario, Jev 1.13.0 puntúa el par anónimo contra la tarea visible, sin referencias.

No hay entrenamiento, RLHF, DPO ni ajuste de adaptadores en este artefacto: la "mejora" proviene íntegramente del cómputo adicional en inferencia y de la selección por verificador. La innovación técnica destacable es el contrato de verificación: rúbricas de tarea predefinidas (`instruction`, `math`, `reasoning`, `code`, `code_output`, `safety`, `grounding`), hash canónico de la entrada, hash del payload exacto enviado al verificador y registro durable de tokens candidatos, uso conocido y fallos explícitos. El runner es síncrono, serial y de un solo request por proceso, y no ejecuta código generado.

## Capacidades

- Generación de texto y razonamiento sobre el backbone Granite 4.0-1B, con selección entre dos candidatos mediante verificador externo.
- Rúbricas de verificación específicas para instrucciones, matemáticas, razonamiento, código, salida de código, seguridad y grounding.
- Reproducibilidad: semilla específica de entrada, réplicas fijas (3701, 3702, 3703) y hashes de entrada y payload registrados en la salida.
- Modo nativo sin verificador ni clave de API, útil para comparativas y para verificar el artefacto.
- Ejecución en CPU o CUDA, con FP32 y sin truncado silencioso del prompt.
- Registro durable de ejecuciones interrumpidas, con inspección previa al reintento.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Evaluación de técnicas de inference-time compute: el runner permite comparar de forma controlada la respuesta greedy frente a la selección SAR-Jev sobre el mismo backbone congelado, con réplicas fijas y métricas auditables.
- Investigación en verificación de respuestas: el contrato de rúbricas y hashes facilita reproducir experimentos y auditar por qué se eligió una rama frente a otra en cada pregunta.
- Preguntas de opción múltiple y sentido común: los benchmarks del paper (ARC-Challenge, CommonsenseQA) muestran el escenario donde el método reporta ganancias, con pares de respuestas cortas y parser estricto de elección final.
- Tareas de matemáticas simples con respuesta numérica: la rúbrica `math` y el límite de tokens por rama encajan con preguntas del estilo "¿cuánto es 9 + 6?" que solo requieren el número.
- Generación de código con verificación de salida: las rúbricas `code` y `code_output` permiten seleccionar entre dos candidatos sin ejecutar el código generado, adecuado para entornos donde la ejecución no está permitida.
- Auditoría de seguridad en respuestas: la rúbrica `safety` permite puntuar pares de respuestas ante prompts sensibles, con registro del payload exacto enviado al verificador.
- Grounding sobre material visible: la rúbrica `grounding` selecciona la respuesta mejor anclada al material fuente incluido en el prompt, útil en tareas de extracción o respuesta documental.
- Despliegue en CPU para pruebas: el runner soporta ejecución en CPU (más lenta) sin clave de API en modo nativo, lo que permite validar el flujo antes de pasar a CUDA y al verificador alojado.

## Benchmarks y rendimiento

Resultados del paper de noviembre de 2026, con precisión en porcentaje, parser estricto de elección final registrado, ganancias absolutas en puntos porcentuales e intervalos de confianza del 95% pareados:

| Benchmark | Backbone Granite | Greedy | SAR-Jev | Ganancia absoluta [IC 95%] |
|---|---|---:|---:|---:|
| ARC-Challenge | 4.0-1B | 66,23 | 71,25 | +5,02 [4,02; 6,05] |
| ARC-Challenge | 4.2-3B standard | 83,91 | 86,81 | +2,90 [2,12; 3,74] |
| CommonsenseQA | 4.0-1B | 48,89 | 52,99 | +4,10 [3,22; 5,02] |
| CommonsenseQA | 4.2-3B standard | 73,05 | 75,10 | +2,05 [1,28; 2,84] |

Hay 1.069 preguntas de ARC-Challenge y 1.221 de CommonsenseQA por backbone, cada una con tres extracciones pareadas que comparten la respuesta greedy; no son tres conjuntos de datos independientes. Las cuatro comparaciones tienen p ajustada por Holm < 0,001. Las filas de 3B corresponden a experimentos separados del paper y no a este paquete de 1B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el runner usa FP32 sobre un backbone de 1B, lo que en la práctica requiere del orden de varios GB solo para pesos, más caché de dos ramas y contexto de hasta 32.768 tokens.
- GPU recomendadas: no disponible en la información proporcionada; el runner acepta `--device cuda` en una GPU "adecuada" sin especificar modelos.
- GPU de consumo: no confirmado; al no cuantizar y usar FP32, el margen en tarjetas de consumo es limitado y depende del contexto y del tope de tokens de salida.
- Opciones de despliegue: runner propio en Python 3.12 con PyTorch 2.8.0 y Transformers 4.57.1 fijados; no es compatible como checkpoint `AutoModel`, ni como widget de chat de Hugging Face, ni como plugin de vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se sabe que ambas generaciones de Granite se pagan siempre, incluso cuando se omite la verificación, y que el verificador añade una llamada síncrona al proveedor cuando las respuestas difieren.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-Jev 1B Sampling (este) | 1B (congelado) | 32.768 tokens | Dos ramas + verificador Jev externo | MIT | Hugging Face + repo de código |
| IBM Granite 4.0-1B (base) | 1B | no disponible | Generación directa, sin verificación | no disponible | Hugging Face (IBM) |
| Granite-Jev 1B Research | 1B | no disponible | Propuesta entrenada, experimento preservado distinto | no disponible | Hugging Face (OVRLab) |

La comparación con alternativas de la misma categoría (modelos de 1B con decodificación guiada o verificación en inferencia) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: no hay pesos entrenados, adaptadores ni cambios de routing; cualquier ganancia depende del verificador y del cómputo extra.
- Dependencia de un proveedor externo: la selección SAR-Jev requiere una clave propia de TypeSafe, acceso al modelo Jev fijado y asume los costes del proveedor; sin clave solo funciona el modo nativo.
- Las puntuaciones de Jev son falibles y no están establecidas como probabilidades de corrección calibradas.
- El prompt del usuario se envía a Jev solo cuando las dos respuestas discrepan, lo que introduce una consideración de privacidad en producción.
- Coste doble de generación: ambas ramas de Granite se pagan siempre, incluso si la verificación se omite por textos idénticos.
- Restricciones operativas: runner serial de un request por proceso, API síncrona (no invocable dentro de un event loop de asyncio activo), sin ejecución de código generado y sin cuantización silenciosa.
- Límites duros: 2.048 tokens de salida por rama (1.024 por defecto) y 32.768 tokens de contexto total.
- Las réplicas 3701, 3702 y 3703 son extracciones independientes de muestra y verificación, no un best-of-three.
- Los campos extra como respuestas de referencia se rechazan, lo que impide evaluación con referencias en el propio runner.
- Sesgos conocidos y limitaciones de idioma: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el verificador no genera tokens y su selección no garantiza corrección factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OVRLab/granite-jev-1b-sampling
- Instrucciones de descarga fijadas por versión: https://huggingface.co/OVRLab/granite-jev-1b-sampling/blob/main/INSTALL.md
- Repositorio del paper (Selective Answer Replacement in Frozen Language Models): https://github.com/OVRLab/Granite-Jev---Improving-Small-Language-Models-with-Selective-Verification
- Código de investigación (jev-guided-decoding): https://github.com/OVRLab/jev-guided-decoding
- Artefacto previo de propuesta entrenada: https://huggingface.co/OVRLab/granite-jev-1b-research
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
