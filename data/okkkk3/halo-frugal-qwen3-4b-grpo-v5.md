# okkkk3/halo-frugal-qwen3-4b-grpo-v5

## Resumen

Halo-Frugal Qwen3 4B GRPO v5 es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por el equipo liderado por @olegkhomenko (autor de Hugging Face okkkk3) para la competición White Circle Halo. El modelo está especializado en responder preguntas sobre documentación técnica (HTTPX, Click, pytest y Caddy) mediante el uso de dos herramientas: `search_docs` y `open_page`, que consultan un índice local de documentación. Su principal innovación no es tanto la precisión de las respuestas como la capacidad de abstenerse correctamente cuando la documentación no contiene evidencia suficiente.

El modelo parte de una arquitectura transformer densa de 4.000 millones de parámetros (Qwen3-4B-Instruct-2507) y se ha entrenado en dos fases: un ajuste supervisado con LoRA sobre 1.594 conversaciones y un posterior entrenamiento con GRPO (Group Relative Policy Optimization) sobre 1.922 prompts. El resultado es un modelo que mejora drásticamente las métricas de citación, multi-hop y abstención correcta respecto a la base, aunque con una ligera pérdida en tareas de razonamiento sin herramientas (GSM8K baja del 94% al 86%).

Es relevante ahora porque demuestra que el entrenamiento con RL (GRPO) puede enseñar a un modelo pequeño a reconocer sus propios límites y a citar fuentes de forma precisa, una capacidad crítica para sistemas RAG en producción. El modelo requiere un entorno de herramientas específico (Halo 1.3.0) para funcionar correctamente y solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4B (según el nombre del modelo base; recuento sin verificar) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer denso Qwen3-4B-Instruct-2507. El entrenamiento se realizó en dos etapas: primero un SFT con LoRA sobre 1.594 conversaciones del dataset `train/evidence_sft_v4.jsonl` (checkpoint 200), y después un entrenamiento online con GRPO sobre 1.922 prompts de `train/train_scaled.jsonl`, seleccionando el checkpoint 75 sobre 91 preguntas de validación. El entrenamiento se ejecutó con Halo 1.3.0, semilla 42, SFT en Modal y GRPO en Hugging Face Jobs, con verificación de trayectorias por parte de White Circle (que marcó 14 respuestas de la base y 0 del modelo entrenado en las 91 preguntas de validación).

La innovación principal es el uso de GRPO para reforzar comportamientos de abstención y citación: el modelo aprende a llamar a `search_docs` y `open_page`, citar la página consultada o declinar responder cuando falta evidencia. Los datos de entrenamiento y evaluación provienen del dataset `okkkk3/halo-frugal-open-docs` (snapshot `21630b28a8480b4e64c64f0cc2cd7273b8bb21b9`). No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las conversaciones y prompts citados.

## Capacidades

- Generación de texto en inglés con soporte de razonamiento multi-paso orientado a consulta de documentación.
- Uso de herramientas (tool calling) específicas: `search_docs` para buscar en un índice local de documentación y `open_page` para abrir una página concreta.
- Citación de fuentes: el modelo puede referenciar la página consultada en sus respuestas (precisión de citación del 44,38% en el holdout).
- Abstención correcta: capacidad de declinar responder cuando la documentación no contiene la evidencia necesaria (91,67% de acierto en abstención en el holdout).
- Razonamiento multi-hop sobre documentación técnica (21,50% de acierto en el holdout).
- Respuestas de troubleshooting sobre las herramientas cubiertas (HTTPX, Click, pytest, Caddy) con un 16,13% de acierto.
- No soporta visión, audio ni otros modos; no se menciona soporte de function calling genérico fuera del entorno Halo.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Asistente de documentación técnica con abstención: el modelo puede integrarse en un sistema de preguntas y respuestas sobre documentación de librerías (HTTPX, Click, pytest, Caddy) y declinar responder cuando la respuesta no está en el índice, reduciendo alucinaciones en producción.
- Soporte al desarrollador en herramientas CLI: un chatbot que consulte la documentación oficial de una librería y cite la página exacta para resolver dudas de configuración o uso, con trazabilidad de la fuente.
- Sistema RAG con citación verificable: el modelo genera respuestas acompañadas de la página consultada, lo que permite auditar la respuesta y cumple requisitos de transparencia en entornos corporativos.
- Detección de lagunas documentales: al entrenarse para abstenerse cuando falta evidencia, el modelo puede usarse para identificar qué preguntas de los usuarios no están cubiertas por la documentación existente.
- Evaluación de pipelines de recuperación: el modelo sirve como componente de generación en un pipeline RAG donde se mide la precisión de citación y la tasa de abstención correcta como métricas de calidad.
- Troubleshooting guiado sobre herramientas de desarrollo: para preguntas de diagnóstico (por qué falla una petición HTTP, cómo depurar un test de pytest), el modelo consulta la documentación y ofrece pasos concretos con referencia a la fuente.
- Investigación en RL para agentes: como caso de estudio reproducible de cómo GRPO mejora la abstención y la citación en modelos pequeños, útil para equipos que entrenan agentes con herramientas.

## Benchmarks y rendimiento

Resultados del holdout abierto de 113 preguntas (HTTPX, Click, pytest, Caddy), media de 3 semillas (0, 1, 2) en una H100 por ejecución emparejada:

| Métrica | Base | GRPO v5 |
|---|---:|---:|
| Selection-3 | 1,69% | 38,67% |
| Media de las cinco métricas | 2,11% | 35,31% |
| Parámetro exacto | 0,00% | 2,86% |
| Multi-hop | 5,07% | 21,50% |
| Abstención correcta | 0,00% | 91,67% |
| Precisión de citación | 2,25% | 44,38% |
| Troubleshooting | 3,23% | 16,13% |
| Tokens generados | 22.363,0 | 17.594,3 |
| Llamadas a herramientas | 208,0 | 310,7 |
| Llamadas malformadas | 2,0 | 0,0 |
| Límite de turnos alcanzado | 0,0 | 11,7 |
| Segundos transcurridos | 528,5 | 369,2 |

Comparación adicional tras SFT (semilla 0): Selection-3 pasó de 34,71% (SFT) a 37,55% (GRPO); las abstenciones correctas subieron de 21 a 22 de 24; el modelo rechazó más preguntas que sí tenían respuesta (de 7 a 14 de 89). En 100 prompts de GSM8K sin herramientas, la precisión cayó del 94% al 86%. En el split reservado de 80 preguntas, la media de Selection-3 subió de 6,02% a 54,37% (evidencia secundaria, split reutilizado entre versiones). En validación (91 preguntas), Selection-3 fue 6,38% para la base, 52,99% tras SFT y 59,27% tras GRPO.

## Requisitos de hardware

- El repositorio ocupa 8,1 GB en formato safetensors, lo que corresponde a pesos en precisión de 16 bits para un modelo de ~4B parámetros.
- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 4B en fp16 se necesitan aproximadamente 8-9 GB solo para pesos, más overhead de contexto y herramientas.
- GPU recomendadas: el autor documenta evaluación en una H100 y entrenamiento en dos H200; para inferencia, una RTX 4090 (24 GB) o A100 (40/80 GB) serían suficientes para el modelo en fp16, aunque no se confirma oficialmente.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) en fp16; en cuantización de 8 bits o 4 bits cabría en GPUs de 8-16 GB, aunque no se publican cuantizaciones.
- Opciones de despliegue: el modelo requiere el entorno Halo 1.3.0 con las herramientas `search_docs` y `open_page`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI de forma nativa.
- Latencia y throughput: en el holdout, 369,2 segundos de media por ejecución de 113 preguntas con 310,7 llamadas a herramientas y 17.594 tokens generados; no se publica throughput por token ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-Frugal Qwen3 4B GRPO v5 | 4B | no disponible | QA sobre documentación con herramientas y abstención | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Instrucción general | Apache-2.0 | Hugging Face |
| Modelos de la competición White Circle Halo | no disponible | no disponible | QA sobre documentación | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (modelos pequeños especializados en RAG con abstención) no está disponible en la información proporcionada. El único punto de comparación documentado es el modelo base, sobre el que GRPO v5 mejora Selection-3 de 1,69% a 38,67% y la abstención correcta de 0% a 91,67%, a costa de perder 8 puntos en GSM8K sin herramientas (94% a 86%).

## Limitaciones y advertencias

- El modelo requiere el entorno de herramientas Halo 1.3.0 con `search_docs` y `open_page`; sin él, su comportamiento especializado no funciona.
- Las respuestas a parámetros exactos siguen siendo poco fiables (2,86% de acierto en el holdout); el propio autor lo advierte.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La abstención es agresiva: el modelo rechazó 14 de 89 preguntas que sí tenían respuesta tras GRPO (frente a 7 antes), lo que puede degradar la experiencia en producción.
- Se alcanzó el límite de turnos en 11,7 ocasiones de media por ejecución, lo que indica que el bucle de herramientas puede agotarse en preguntas complejas.
- Pérdida de rendimiento en tareas sin herramientas: GSM8K cae del 94% al 86%.
- La licencia Apache-2.0 cubre el modelo, pero los documentos indexados y extractos del dataset tienen términos separados; es necesario revisar el inventario de licencias del dataset antes de uso comercial.
- Riesgo de alucinación en preguntas fuera del dominio cubierto (HTTPX, Click, pytest, Caddy) o cuando la documentación no está en el índice.
- El split de 80 preguntas se reutilizó entre versiones, por lo que su evidencia es secundaria y no independiente.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/okkkk3/halo-frugal-qwen3-4b-grpo-v5
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Dataset de documentación: https://huggingface.co/datasets/okkkk3/halo-frugal-open-docs
- Inventario de licencias del dataset: https://huggingface.co/datasets/okkkk3/halo-frugal-open-docs#source-license--attribution-inventory
- Repositorio de código (rama `work`): `olegkhomenko/halo` (no se proporciona URL completa)
- Configuración GRPO: `project/configs/grpo-qwen3-4b-v5.yaml` (dentro del repositorio de código)
