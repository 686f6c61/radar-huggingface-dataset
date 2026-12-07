# shreyabatra6/granite-3.3-2b-instruct-it-ticket-triage

## Resumen

El modelo `granite-3.3-2b-instruct-it-ticket-triage` es un ajuste fino (fine-tuning) del modelo base `ibm-granite/granite-3.3-2b-instruct` de IBM, publicado por la usuaria shreyabatra6 en Hugging Face. Su propósito es la clasificación y triaje automático de tickets de soporte técnico de TI: recibe el asunto y el cuerpo de un ticket y devuelve un objeto JSON estricto con una categoría (entre ocho posibles) y una prioridad (Low, Medium, High o Critical). El adaptador LoRA se ha fusionado en los pesos finales, de modo que no requiere la librería `peft` en inferencia.

El modelo parte de la familia Granite 3.3 de IBM, una arquitectura transformer densa de aproximadamente 2.500 millones de parámetros, y se ha entrenado mediante QLoRA sobre un conjunto de datos completamente sintético de tickets. La relevancia de esta ficha radica en que sirve como referencia práctica de ajuste fino de un modelo pequeño con evaluación rigurosa antes y después, incluyendo comparación contra una línea base clásica de TF-IDF más regresión logística.

El autor declara una mejora sustancial en la coincidencia exacta de ambas etiquetas (del 50,2 % en el modelo base en modo zero-shot al 73,0 % tras el ajuste), manteniendo una tasa de JSON válido del 100 %. La licencia Apache 2.0 facilita su reutilización, aunque el alcance previsto se limita a sugerencias de primera pasada en mesas de ayuda en inglés, siempre con confirmación humana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia IBM Granite 3.3), ajustado con LoRA fusionado |
| Parámetros totales | 2.533.539.840 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la longitud máxima de secuencia en entrenamiento fue de 512 tokens) |
| Tipos de cuantización | QLoRA 4-bit NF4 durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en `ibm-granite/granite-3.3-2b-instruct`, un transformer denso de la familia Granite 3.3 de IBM. Sobre él se aplicó un ajuste fino con QLoRA (cuantización 4-bit NF4 más adaptadores LoRA de rango 16, alpha 32 y dropout 0,05) apuntando a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El número de parámetros entrenables fue de 28.180.480, un 1,1 % del total. El adaptador resultante se fusionó posteriormente en los pesos del modelo base, de modo que la inferencia se realiza con un modelo estándar de transformers.

El entrenamiento se realizó sobre un conjunto de datos completamente sintético generado a partir de plantillas escritas a mano con huecos aleatorizados, distintos estilos de redacción (formal, casual, telegráfico, frustrado, móvil, no nativo), erratas y vocabulario cruzado entre categorías. El conjunto se dividió en 3.218 tickets de entrenamiento, 374 de validación y 404 de prueba, con separación por plantilla (StratifiedGroupKFold sobre categoría y prioridad) y verificación MinHash para eliminar casi duplicados (Jaccard ≥ 0,8). El entrenamiento duró 46,7 minutos en una única GPU Tesla T4 de 14,6 GB, con 200 pasos de optimizador, tasa de aprendizaje 0,0002 con programación coseno y 5 % de calentamiento, y selección del checkpoint por menor pérdida de validación (paso 200, pérdida 0,0478). La pérdida se calculó únicamente sobre la respuesta del asistente, enmascarando los tokens del prompt.

## Capacidades

- Clasificación de tickets de TI en ocho categorías: Hardware, Software, Network, Access/Accounts, Email, Security, Printer y Other.
- Asignación de prioridad en cuatro niveles: Low, Medium, High y Critical.
- Generación de salida en JSON estricto con las claves `category` y `priority`.
- Comprensión de texto en inglés con distintos estilos de redacción, erratas y vocabulario cruzado entre categorías.
- Manejo de solicitudes secundarias no relacionadas dentro del mismo ticket.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No se documentan capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés; el propio autor declara fuera de alcance los tickets en otros idiomas.

## Casos de uso

- **Triaje de primera pasada en mesas de ayuda de TI**: el modelo recibe asunto y cuerpo del ticket y devuelve una categoría y una prioridad sugeridas, que un agente humano confirma antes de enrutar. Es adecuado porque su salida es JSON válido en el 100 % de los casos según la evaluación del autor.
- **Enrutamiento automático a colas de soporte**: la categoría predicha permite dirigir el ticket al equipo correspondiente (red, correo, seguridad, etc.) sin intervención manual inicial, reduciendo el tiempo de asignación.
- **Priorización de la cola de incidentes**: la etiqueta de prioridad permite ordenar la cola de trabajo y destacar tickets Critical o High para atención inmediata, siempre con revisión humana.
- **Clasificación por lotes de tickets históricos**: al ser un modelo pequeño (2,5 mil millones de parámetros) puede ejecutarse sobre volúmenes grandes de tickets archivados para analítica y etiquetado retroactivo.
- **Referencia para ajuste fino de modelos pequeños**: el repositorio incluye código de generación de datos, entrenamiento y evaluación, lo que lo convierte en una plantilla reproducible para equipos que quieran adaptar un modelo de 2B a una tarea de clasificación concreta.
- **Filtro previo en pipelines de soporte**: puede integrarse como primer paso antes de un modelo mayor o de un sistema de reglas, descartando o clasificando tickets triviales y reservando los casos complejos para revisión especializada.
- **Detección de tickets de seguridad**: la categoría Security permite marcar posibles casos de phishing, malware o actividad sospechosa para su escalado, aunque el autor excluye explícitamente la respuesta a incidentes de seguridad del alcance previsto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de prueba de 404 tickets del conjunto sintético `shreyabatra6/it-ticket-triage`. Ninguno de los valores está verificado de forma independiente.

| Métrica | Valor |
|---|---|
| Category accuracy | 0,9975 |
| Category macro-F1 | 0,9977 |
| Priority accuracy | 0,7351 |
| Priority macro-F1 | 0,7266 |
| Exact match (ambas etiquetas) | 0,7327 |
| Valid JSON rate | 1,0 |

Según la model card, el ajuste fino eleva la coincidencia exacta del 50,2 % (modelo base en zero-shot) al 73,0 %, y la tasa de JSON válido del 99,8 % al 100,0 %. Una línea base de TF-IDF más regresión logística alcanza el 67,8 % de coincidencia exacta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; con 2,53 mil millones de parámetros, en fp16 se estiman alrededor de 5 GB de pesos, y en cuantización de 4 bits alrededor de 1,5 GB, aunque estas cifras no las proporciona el autor.
- **GPU recomendadas**: el entrenamiento se realizó en una única Tesla T4 de 14,6 GB; para inferencia son suficientes GPU de consumo con suficiente VRAM.
- **Cabe en GPU de consumo**: sí, previsiblemente en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB en cuantizaciones de 4 bits, aunque el autor no publica requisitos oficiales.
- **Opciones de despliegue**: transformers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-3.3-2b-instruct-it-ticket-triage | 2,53 B | no disponible | Triaje de tickets de TI (JSON) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.3-2b-instruct (modelo base) | 2,53 B | no disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| Línea base TF-IDF + regresión logística | no aplica | no aplica | Triaje de tickets de TI | no disponible | Referencia interna del autor |

El modelo base obtiene un 50,2 % de coincidencia exacta en zero-shot frente al 73,0 % del modelo ajustado, y la línea base clásica alcanza el 67,8 %. No se dispone de comparación con otros modelos ajustados para la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- **Datos sintéticos**: el entrenamiento se realizó exclusivamente con tickets generados a partir de plantillas; el rendimiento sobre tickets reales de una organización concreta puede diferir del reportado.
- **Sesgos de plantilla**: aunque se separaron plantillas entre entrenamiento y prueba, la diversidad lingüística del conjunto sintético es limitada en comparación con la de un helpdesk real.
- **Riesgo de alucinación controlado pero presente**: el modelo siempre responde con una de las etiquetas fijas, incluso cuando ninguna encaja, según advierte el propio autor; no existe una opción de "no clasificable".
- **Idioma**: solo inglés; los tickets en otros idiomas quedan fuera del alcance previsto.
- **Prioridad menos fiable que la categoría**: la precisión de prioridad (0,7351) es notablemente inferior a la de categoría (0,9975), por lo que las decisiones de prioridad requieren revisión humana.
- **Uso previsto restringido**: no debe usarse para decisiones finales de prioridad o SLA sin revisión, ni para respuesta a incidentes de seguridad.
- **Licencia Apache 2.0**: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos del sintético.
- **Métricas no verificadas**: todos los resultados del model-index están marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreyabatra6/granite-3.3-2b-instruct-it-ticket-triage
- Adaptador LoRA independiente: https://huggingface.co/shreyabatra6/granite-3.3-2b-instruct-it-ticket-triage-lora
- Conjunto de datos sintético: https://huggingface.co/datasets/shreyabatra6/it-ticket-triage
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-2b-instruct
- Repositorio de código (generación de datos, entrenamiento y evaluación): https://github.com/ShreyaBatra6/it-ticket-triage-lora
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Paper de LoRA: https://arxiv.org/abs/2106.09685
