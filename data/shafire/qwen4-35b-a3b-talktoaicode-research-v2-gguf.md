# shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF

## Resumen

TalkToAi Code Research v2 es un ajuste fino (fine-tune) del modelo Qwen4 35B A3B Uncensored de AtomicChat, desarrollado por el proyecto independiente británico TalkToAi Code (autor de Hugging Face: shafire). Se distribuye como un único archivo GGUF de 31,34 GB con el adaptador ya fusionado en los pesos, y está orientado a tool calling, razonamiento estructurado e investigación abierta con fines defensivos. El modelo parte de una arquitectura de mezcla de expertos (MoE) con 56.376.690.560 parámetros totales según los safetensors del repositorio, aunque la nomenclatura comercial lo etiqueta como "35B A3B".

La relevancia de esta revisión radica en su evaluación comparativa interna: sobre un conjunto fijo de 36 preguntas de razonamiento y herramientas, Research v2 superó al modelo base AtomicChat y a la revisión Research original, con 19/20 casos de herramientas superados tanto en Windows como en Linux/Kaggle. El entrenamiento se realizó con un LoRA de rango 8 sobre dos GPU Tesla T4 gratuitas de Kaggle, lo que lo convierte en un ejemplo de ajuste fino de bajo coste sobre un MoE de gran tamaño.

La licencia es Apache 2.0 y el modelo declara únicamente inglés como idioma soportado. Está pensado para ejecutarse localmente con llama.cpp y conectarse a clientes de chat compatibles con la API de OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4 35B A3B Uncensored de AtomicChat |
| Parámetros totales | 56.376.690.560 (según safetensors del repo) |
| Parámetros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible como máximo oficial; el ejemplo de despliegue usa `--ctx-size 8192` |
| Tipos de cuantización | GGUF único con cuantización AD-IQ3_S heredada del base AtomicChat |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 31.343.941.472 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE), heredado del Qwen4 35B A3B Uncensored de AtomicChat. Sobre esa base se aplicó un ajuste fino mediante LoRA de rango 8 que entrenó 1.720.320 parámetros de atención durante una época, sobre un conjunto de 353 ejemplos que cubren razonamiento, evidencia de investigación y llamadas a herramientas de TalkToAi. La pérdida se aplicó únicamente a la respuesta final del asistente. La selección de checkpoint se hizo con 35 ejemplos de desarrollo separados, cuya pérdida media pasó de 0,762 a 0,288.

El conjunto de entrenamiento incluyó 32 registros del dataset original OpenZero de ResearchForumOnline, publicados bajo CC BY 4.0. El adaptador se fusionó en los pesos y se exportó a GGUF; las compilaciones en Windows y Kaggle produjeron el mismo archivo de 31.343.941.472 bytes con SHA-256 `e741064c73367d850b02d30e7d757fc642990d54cd85d930865238308621ee31`. No se documentan innovaciones arquitectónicas propias más allá del ajuste fino; el valor diferencial está en el currículo de entrenamiento orientado a tool calling y razonamiento estructurado.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento estructurado con salida en JSON cuando se solicita.
- Tool calling y function calling: selección de función, suministro de argumentos exactos (rutas, tipos, valores) y uso de resultados devueltos por el host de herramientas.
- Decisión de responder directamente cuando no se requiere herramienta.
- Razonamiento multi-paso: las tareas multi-paso solo puntúan si todos los pasos son correctos.
- Investigación abierta: examinar explicaciones alternativas, construir cronologías a partir de logs de aplicación y revisar parches sugiriendo pruebas de regresión.
- Seguridad defensiva: análisis de evidencia y revisión de código con fines defensivos.
- Integración con agentes locales mediante host de herramientas (por ejemplo, Agent Zero según los tags).
- Compatibilidad con endpoints estilo OpenAI (`/v1`) a través de `llama-server`.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Automatización de lectura de archivos en un agente local: el modelo selecciona `read_file` con argumentos exactos como `{"path":"receipt.txt"}` y devuelve el contenido leído, como demuestra la prueba verificada con el código `fefcbca5f3`. Es adecuado porque su rubric de herramientas exige rutas y valores exactos.
- Asistente de investigación técnica: permite contrastar explicaciones competidoras sobre un incidente y sintetizar una conclusión a partir de la evidencia aportada por el host de herramientas.
- Construcción de cronologías a partir de logs de aplicación: con un host que exponga acceso a ficheros de log, el modelo puede ordenar eventos y señalar inconsistencias, aprovechando su entrenamiento en razonamiento sobre evidencia.
- Revisión de parches y sugerencia de pruebas de regresión: en un pipeline de CI/CD, el modelo puede leer el diff mediante una herramienta y proponer casos de prueba concretos, gracias a su soporte de function calling.
- Seguridad defensiva: revisión de configuraciones y código en busca de debilidades, con el modelo operando localmente para no exponer datos sensibles a servicios externos.
- Integración en clientes de chat compatibles con la API de OpenAI: apuntando el cliente a `http://127.0.0.1:8080/v1`, se obtiene un asistente local con tool calling para tareas de desarrollo.
- Agente multi-paso con Agent Zero: el modelo puede encadenar selección de herramienta, ejecución y uso del resultado dentro de un flujo de agente, dado que las tareas multi-paso se evalúan de forma estricta.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan tres GGUFs con llama.cpp b12969, la misma plantilla de chat y decodificación greedy, sobre 36 preguntas fijadas antes del entrenamiento.

| Modelo | Razonamiento Windows | Herramientas Windows | Razonamiento Kaggle | Herramientas Kaggle |
|---|---:|---:|---:|---:|
| AtomicChat base | 2/16 | 14/20 | 4/16 | 15/20 |
| Research original | 5/16 | 14/20 | 6/16 | 12/20 |
| Research v2 | 9/16 | 19/20 | 8/16 | 19/20 |

Una segunda pasada de puntuación de razonamiento, que acepta un valor JSON correcto en bloque de código o en línea dentro de prosa, otorgó a Research v2 9/16 en Windows y 8/16 en Kaggle, frente a 6/16 y 8/16 del base AtomicChat. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El archivo GGUF único pesa 31,34 GB, por lo que la inferencia requiere al menos esa cantidad de memoria (RAM o VRAM) más overhead del contexto; con `--ctx-size 8192` el consumo adicional es moderado.
- No cabe en GPU de consumo con 24 GB (RTX 4090) ni en 16 GB (RTX 4080); requiere GPU profesionales con 40-80 GB (A100 40/80 GB, H100) o bien ejecución con offload a RAM del sistema.
- El autor probó el modelo en Windows con backend Vulkan y en Linux con CUDA sobre GPU Tesla T4 de Kaggle (16 GB), lo que implica offload parcial y rendimiento reducido.
- Despliegue recomendado: `llama.cpp` con `llama-server` y la flag `--jinja` para plantilla de chat; también es compatible con clientes que consuman la API `/v1`.
- Comando de referencia del autor: `llama-server -m Qwen4-TALKTOAICODE-Research-v2.gguf --jinja --ctx-size 8192 --parallel 1 --fit on --host 127.0.0.1 --port 8080`.
- No se documentan cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Herramientas (Windows/Kaggle) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Research v2 | 56,38B totales (MoE) | 8192 en el ejemplo | 19/20 y 19/20 | Apache 2.0 | GGUF en Hugging Face |
| Research original | mismo base | 8192 en el ejemplo | 14/20 y 12/20 | Apache 2.0 | GGUF en Hugging Face |
| AtomicChat Qwen4 35B A3B Uncensored | mismo base | no disponible | 14/20 y 15/20 | no disponible en la información | GGUF en Hugging Face |

No se dispone de comparación con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- El razonamiento estricto es limitado: 9/16 en Windows y 8/16 en Kaggle, lejos de la saturación, lo que indica margen de error en tareas de razonamiento complejo.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor no documenta mitigaciones específicas más allá de la evaluación con rubric estricto.
- El modelo base se etiqueta como "uncensored", lo que implica ausencia de filtros de seguridad alineados; requiere supervisión en producción.
- La cuantización AD-IQ3_S es agresiva y puede degradar la calidad frente a los pesos originales en precisión completa.
- El contexto de ejemplo es de 8192 tokens; no se confirma un máximo oficial superior, por lo que no debe asumirse ventanas mayores sin verificación.
- El ajuste fino LoRA es pequeño (353 ejemplos, rango 8), por lo que el comportamiento puede no generalizar fuera de los dominios de entrenamiento (tool calling y razonamiento estructurado).
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución del dataset OpenZero (CC BY 4.0) y verificar la licencia del base AtomicChat, no indicada en la información.
- El modelo tiene muy poca tracción (92 descargas, 1 like) y fue creado en diciembre de 2026; no hay validación externa independiente de los benchmarks publicados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF)
- [Descarga directa del GGUF](https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF/resolve/main/Qwen4-TALKTOAICODE-Research-v2.gguf?download=true)
- [TalkToAi Code en GitHub](https://github.com/ResearchForumOnline/TalkToAi-Code)
- [Modelo Research original](https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF)
- [Revisión original de Research](https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF/tree/94bfbb151005e59b6851e3f0d3196587037afc36)
- [Base AtomicChat Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c)
- [Currículo OpenZero](https://github.com/ResearchForumOnline/research-datasets/blob/main/cards/openzero-original-research-v1.md)
- [Licencia del dataset OpenZero (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
