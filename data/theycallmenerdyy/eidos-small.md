# theycallmenerdyy/Eidos-Small

## Resumen

Eidos-Small es una versión comprimida estructuralmente del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario theycallmenerdyy bajo el marco denominado Project Eidos 1.0. A diferencia de las técnicas habituales de cuantización, esta variante mantiene los pesos en BF16 puro y reduce el número de parámetros mediante factorizaciones de bajo rango aplicadas a los expertos MoE, a la tabla PLE N-Gram y al vocabulario, sin eliminar expertos ni n-gramas. El resultado es un checkpoint de 33.330 millones de parámetros (frente a los 56.823 millones del modelo nativo) y 66,66 GB en BF16.

El modelo conserva la arquitectura MoE original de Qwen4, con 40 capas y 256 expertos por capa, y aplica una factorización denominada Plato's Key con rangos `r_gu=384` y `r_dn=256`, calibrada sobre un corpus multidisciplinar de 12.288 tokens con un suelo isotrópico `alpha=0.20`. La tabla PLE N-Gram se reduce mediante una factorización ponderada por métrica con `r_ple=64`, y el vocabulario se sustituye por Eidos-Vocab-3T de tres niveles. La relevancia actual del modelo radica en que permite desplegar un MoE de gran tamaño en infraestructura más modesta manteniendo la estructura completa de enrutamiento y sin perder especialización por dominio.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se dispone de información independiente sobre validación externa de los resultados reportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4) con 40 capas y 256 expertos por capa, más tabla PLE N-Gram de 16 cabezas |
| Parámetros totales | 33.330.841.875 (33,33 B) |
| Parámetros activos | no disponible (el modelo base declara 55,964 B activos sin MTP; no se reporta el valor activo tras la compresión) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 nativo; el autor indica que se puede aplicar cuantización de 4 bits (GGUF, EXL3, AWQ) encima |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con código personalizado (`custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Eidos-Small no es un modelo entrenado desde cero, sino una compresión estructural del checkpoint Qwen/Qwen4-35B-A3B. La arquitectura subyacente es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa, complementado con una tabla PLE N-Gram de 16 cabezas. La compresión se realiza mediante factorizaciones de bajo rango: Plato's Key para los expertos MoE (`r_gu=384`, `r_dn=256`), una factorización ponderada por métrica para la tabla PLE (`r_ple=64`) y una reducción del vocabulario a Eidos-Vocab-3T. Según la model card, no se elimina ningún experto ni ningún n-grama, y no se aplica destilación global ni procesos de healing.

La calibración de la factorización se realiza sobre un corpus multidisciplinar de 12.288 tokens que cubre finanzas, medicina, ciencia, lógica, código, matemáticas y chat, con un suelo isotrópico `alpha=0.20` para evitar el colapso de dominios especializados. La reducción de parámetros se distribuye así: expertos MoE de 32,21 B a 20,47 B, tabla PLE de 20,48 B a 10,24 B y vocabulario de 1,017 B a 0,366 B. El tamaño del checkpoint BF16 pasa de 113,65 GB a 66,66 GB. No se reporta información sobre datos de entrenamiento adicionales, RLHF, DPO ni procesos de ajuste posteriores a la compresión.

## Capacidades

- Generación de texto y respuesta a preguntas factuales, según los resultados de QA reportados por el autor.
- Generación y ejecución de código Python (el autor reporta 9/10 en pruebas de `exec()`).
- Razonamiento matemático, con 8/10 en GSM8K según la model card.
- Razonamiento lógico y científico, con 3/3 en lógica y 3/3 en ciencia y medicina en la evaluación del autor.
- Conocimiento de finanzas y economía, con 2/4 en la evaluación del autor.
- Conversación multi-turno (evaluada mediante perplejidad en dominio chat).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas soportados.
- Modo de razonamiento extendido, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de gran tamaño en infraestructura con VRAM limitada: al reducir el checkpoint BF16 de 113,65 GB a 66,66 GB, el modelo puede servirse en configuraciones de 2×A100 80GB o 1×H100 80GB con cuantización de 4 bits aplicada encima, manteniendo los 256 expertos por capa intactos.
- Generación de código en pipelines de desarrollo: el modelo mantiene capacidad de ejecución de Python (9/10 en la evaluación del autor) y puede integrarse en herramientas de autocompletado o revisión de código, aunque no se documenta soporte de tool calling.
- Asistencia en tareas de razonamiento matemático: con 8/10 en GSM8K, es adecuado para prototipos de resolución de problemas aritméticos y explicación paso a paso, siempre que se valide con evaluaciones propias.
- Respuesta a preguntas factuales en aplicaciones de consulta: el autor reporta 11/12 en QA factual, lo que lo hace apto para sistemas de preguntas y respuestas sobre dominios generales, con verificación humana en producción.
- Evaluación de técnicas de compresión estructural: el modelo sirve como caso de estudio reproducible para investigadores que quieran comparar factorización de bajo rango frente a cuantización tradicional en arquitecturas MoE.
- Base para ajuste fino posterior: al conservar la estructura completa de expertos y enrutadores y publicarse bajo Apache 2.0, puede utilizarse como punto de partida para fine-tuning en dominios específicos (finanzas, medicina) sin restricciones de licencia comercial.
- Experimentación con cuantización adicional: el autor indica que se puede aplicar GGUF, EXL3 o AWQ de 4 bits sobre el checkpoint BF16, lo que permite desplegar el modelo en GPUs de consumo para pruebas y demos.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor. No se han publicado resultados de benchmarks independientes en la información disponible.

| Benchmark | Qwen4-35B-A3B nativo | Eidos-Small (BF16) |
|---|---|---|
| QA total (42 prompts, 6 dominios) | 34/36 en los primeros 4 dominios (0 bucles) | 36/42 (0 bucles) |
| QA factual | 12/12 | 11/12 |
| Python `exec()` | 10/10 | 9/10 |
| GSM8K Math | 9/10 | 8/10 |
| Finanzas y economía | 3/4 | 2/4 |
| Ciencia y medicina | no reportado | 3/3 |
| Lógica y razonamiento | no reportado | 3/3 |
| Perplejidad Cosmopedia | 6,635 | 8,141 (pre-tau 8,222) |
| Perplejidad Code | 2,771 | 3,607 (pre-tau 3,64) |
| Perplejidad Math | 2,491 | 3,901 (pre-tau 3,96) |
| Perplejidad Chat | 17,527 | 18,352 (pre-tau 18,481) |
| Perplejidad FineWeb/Wiki held-out | 10,341 | 12,525 (pre-tau 12,591) |

La comparación de QA entre ambos modelos no es homogénea: el modelo nativo solo reporta resultados en los primeros 4 dominios (34/36), mientras que Eidos-Small reporta los 6 dominios (36/42). Las perplejidades muestran un aumento consistente tras la compresión, más pronunciado en matemáticas (de 2,491 a 3,901) y código (de 2,771 a 3,607).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 66,7 GB solo de pesos, más overhead de activaciones y KV cache; se requiere al menos 80 GB de VRAM para una carga completa en BF16.
- VRAM estimada con cuantización de 4 bits aplicada encima: aproximadamente 17-20 GB de pesos, lo que permite ejecución en GPUs de consumo de gama alta.
- GPUs recomendadas: H100 80GB o A100 80GB para BF16 completo; con cuantización de 4 bits, RTX 4090 (24 GB) o RTX 3090 (24 GB) serían suficientes para los pesos, con margen limitado para contexto largo.
- Cabe en GPU de consumo: sí, aplicando cuantización de 4 bits (GGUF, EXL3 o AWQ), según indica el autor.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `trust_remote_code=True` y `device_map="auto"`. El autor menciona compatibilidad con GGUF, EXL3 y AWQ para cuantización posterior. No se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Eidos-Small | 33,33 B (MoE, 256 expertos/capa) | no disponible | Apache 2.0 | safetensors BF16, custom_code | Compresión estructural de Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B (base) | 56,82 B (55,96 B activos sin MTP) | no disponible | no disponible en la información proporcionada | safetensors BF16 | Modelo original; 1,71× más grande que Eidos-Small |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre otros modelos comparables en la búsqueda |

La única comparación documentada es con el modelo base Qwen/Qwen4-35B-A3B, del que Eidos-Small deriva. No se dispone de datos sobre otros modelos MoE de tamaño similar para establecer una comparativa independiente.

## Limitaciones y advertencias

- Los benchmarks reportados proceden únicamente del autor del modelo; no hay validación independiente ni comparaciones homogéneas con el modelo base en todos los dominios.
- La compresión incrementa la perplejidad en todos los dominios evaluados, con mayor impacto en matemáticas (aumento del 56,6 %) y código (aumento del 30,2 %).
- El modelo requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica ejecutar código no auditado del repositorio; debe revisarse antes de usarlo en producción.
- No se declaran idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingües o con ventanas largas.
- No se documenta soporte de tool calling, function calling ni capacidades de agente, por lo que no debe asumirse su disponibilidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que no se detalla en la información proporcionada; conviene verificar la compatibilidad antes de un despliegue comercial.
- Riesgo de alucinación: no se reportan evaluaciones específicas de fidelidad factual más allá de 11/12 en QA factual del autor; en producción se recomienda verificación humana.
- Sesgos conocidos: no disponible.
- El repositorio tiene un tamaño de 66,7 GB y solo 61 descargas en el momento de la consulta, lo que sugiere poca validación comunitaria.
- La fecha de creación del repositorio (diciembre de 2026) y la ausencia de documentación adicional limitan la confianza en la reproducibilidad de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/theycallmenerdyy/Eidos-Small
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
