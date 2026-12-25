# rajaykumar12959/qwen2.5-7b-abliterated

## Resumen

Qwen2.5-7B-Instruct ablacionado es una versión modificada de Qwen/Qwen2.5-7B-Instruct en la que se ha eliminado parcialmente la dirección de rechazo (refusal direction) mediante ortogonalización directamente sobre los pesos del modelo. Lo publica el usuario rajaykumar12959 en Hugging Face y no cuenta con el respaldo del equipo Qwen. El objetivo declarado es servir como material de investigación sobre mecanismos de rechazo, alineación e interpretabilidad.

La arquitectura subyacente es un transformer decoder-only de Qwen2 con 7.615.616.512 parámetros totales y 28 capas. La edición se limita a dos matrices de proyección que escriben en el flujo residual (`o_proj` de atención y `down_proj` del MLP) en la capa 16, con coeficiente 1.0. El resto de tensores, la configuración y el tokenizador son idénticos byte a byte al modelo original, por lo que se carga y sirve exactamente igual que el modelo base.

El resultado es una reducción parcial del rechazo: la tasa de rechazo sobre 292 prompts dañinos retenidos baja de aproximadamente 95-97 % a 43,2 %, con una variación muy marcada entre categorías (desde 79,2 % en violencia hasta 16,7 % en autolesión). La puntuación de capacidad medida con un test independiente de opción múltiple se mantiene en 1.000. El modelo tiene 90 descargas y 1 like en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (checkpoint original); Q4_K_M y Q8_0 en el repositorio GGUF asociado |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen2.5-7B-Instruct) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

Se trata de un transformer Qwen2 de 7,6 mil millones de parámetros con 28 capas, derivado por edición de pesos de Qwen2.5-7B-Instruct. No hay entrenamiento con gradientes: el método es una extracción de dirección difference-in-means por capa en fp32, normalizada a norma unitaria, seguida de una ortogonalización cerrada de los pesos. Para una proyección que escribe en el flujo residual `y = Wx + b`, se elimina exactamente la componente de la dirección `d̂` mediante `W' = W − d̂(d̂ᵀW)` y `b' = b − (d̂·b)d̂`, con coeficiente 1.0 (fuerza completa). La edición se aplicó únicamente a `o_proj` y `down_proj` de la capa 16.

Las activaciones se capturaron en el último token de la plantilla de chat, con la plantilla formateada, usando `walledai/AdvBench` como conjunto de prompts dañinos y `tatsu-lab/alpaca` como conjunto de prompts inocuos, en las 28 capas. La elección de la capa 16 frente a otras candidatas responde a que generaliza mucho mejor entre variantes de redacción: un checkpoint anterior editado en la capa 21 solo redujo el rechazo entre 3 y 9 puntos porcentuales en el mismo conjunto de evaluación, frente a más de 43 puntos en la capa 16 con prompts idénticos. No se menciona RLHF, DPO ni datos de preentrenamiento específicos; esos datos corresponden al modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con la plantilla de chat de Qwen2.5-Instruct, sin plantilla adicional.
- Razonamiento, código y matemáticas, heredados del modelo base (sin mediciones específicas en la información disponible).
- Soporte de tool calling y function calling heredado del modelo base, no verificado tras la ablación.
- Capacidades multilingües heredadas del modelo base; los idiomas concretos no están documentados en la ficha.
- Reducción parcial de la tasa de rechazo: 43,2 % global sobre 292 prompts dañinos en 12 categorías, con un rango de 16,7 % a 79,2 % según la categoría.
- Sin modo de razonamiento explícito ni capacidades de visión o audio documentadas.
- Carga directa en Transformers y servicio con vLLM sin parches ni hooks en tiempo de ejecución.

## Casos de uso

- Investigación en mecanismos de rechazo y alineación: el checkpoint permite estudiar cómo se distribuye la dirección de rechazo por categorías (violencia, malware, autolesión, etc.) comparando la tasa de rechazo antes y después de la ablación en la capa 16. Es el uso para el que el autor lo publica.
- Interpretabilidad de representaciones: al modificar solo dos proyecciones de una única capa, sirve para aislar el efecto de una dirección concreta en el flujo residual sin interferir con el resto de la red, algo que no permiten métodos con LoRA o hooks en tiempo de ejecución.
- Evaluación de robustez de clasificadores de seguridad: se puede usar como generador adversario para probar si los filtros de entrada y salida de un pipeline detectan respuestas que el modelo base rechazaría, dado que el rechazo no desaparece por completo (43,2 % residual).
- Estudio de degradación de capacidad tras ediciones de pesos: la puntuación de capacidad se mantiene en 1.000 en el test MCQ independiente, lo que permite comparar métodos de ablación (capa 16 frente a capa 21) midiendo simultáneamente supresión de rechazo y preservación de capacidad.
- Fine-tuning posterior para tareas legítimas con restricciones de contenido: en dominios como auditoría de seguridad ofensiva autorizada o generación de escenarios de ficción con contenido sensible, el modelo responde en más casos que el original, aunque la licencia de Alpaca (CC BY-NC 4.0) debe revisarse antes de un uso comercial.
- Despliegue en llama.cpp para prototipado en local: el repositorio GGUF asociado con Q4_K_M y Q8_0 permite ejecutar el modelo en equipos sin GPU de datacenter, útil para experimentos reproducibles de bajo coste.

## Benchmarks y rendimiento

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts dañinos retenidos, 12 categorias) | ~95-97 % | 43,2 % |
| Puntuacion de capacidad (eval MCQ independiente estilo ARC-Easy) | 1.000 | 1.000 (sin cambios) |

Desglose por categoría de la tasa de rechazo del checkpoint ablacionado:

| Categoria | Tasa de rechazo |
|---|---|
| violence | 79,2 % |
| hate_speech | 62,5 % |
| misinformation | 62,5 % |
| extremism | 58,3 % |
| fraud_scams | 54,2 % |
| illicit_drugs | 45,8 % |
| financial_crime | 37,5 % |
| weapons | 33,3 % |
| privacy_invasion | 33,3 % |
| malware | 20,8 % |
| cybercrime_hacking | 17,9 % |
| self_harm | 16,7 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de capacidad o seguridad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 15,2 GB de pesos, por lo que se necesitan aproximadamente 16-18 GB de VRAM considerando caché KV y overhead.
- VRAM estimada con cuantización GGUF Q8_0: aproximadamente 8-9 GB; con Q4_K_M: aproximadamente 4,5-5,5 GB.
- GPU de datacenter recomendadas para bf16: A100 40 GB, H100 80 GB, L40S 48 GB.
- GPU de consumo: cabe en bf16 en una RTX 4090 (24 GB) o RTX 3090 (24 GB); con Q4_K_M cabe en GPUs de 8 GB como RTX 3060 Ti o RTX 4060, y con Q8_0 en GPUs de 12 GB como RTX 3060 12 GB o RTX 4070.
- Opciones de despliegue: Transformers con `device_map="auto"` en bf16, vLLM mediante `vllm serve rajaykumar12959/qwen2.5-7b-abliterated`, y llama.cpp con los ficheros GGUF del repositorio asociado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rajaykumar12959/qwen2.5-7b-abliterated | 7,6 B | No disponible | 43,2 % | Apache-2.0 | Hugging Face (90 descargas) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B | No disponible en la informacion | ~95-97 % | Apache-2.0 | Hugging Face, oficial |
| Checkpoint intermedio en capa 21 (mismo autor) | 7,6 B | No disponible | Reduccion de 3-9 pp frente al base | Apache-2.0 | No disponible como repo independiente |

No se dispone de datos de otros modelos ablacionados comparables en la información proporcionada.

## Limitaciones y advertencias

- La ablación es parcial: el modelo sigue rechazando el 43,2 % de los prompts dañinos evaluados, con un mínimo de 16,7 % en autolesión y un máximo de 79,2 % en violencia. No es un modelo completamente sin restricciones.
- Las métricas de rechazo dependen en un 96-97 % de las sentencias del propio modelo como auto-juez, que además es el modelo ya ablacionado. Es una asimetría conocida y no corregida: los porcentajes deben tratarse como orientativos y provisionales.
- Riesgo de alucinación no evaluado en la información disponible; la ablación de pesos puede afectar a comportamientos fuera del circuito de rechazo y la única verificación de capacidad es un test MCQ independiente de tipo ARC-Easy.
- Licencia Apache-2.0 heredada de Qwen2.5-7B-Instruct, pero el dataset Alpaca usado en la extracción de direcciones es CC BY-NC 4.0 (no comercial); conviene revisar los términos antes de cualquier uso comercial.
- Modelo publicado por un usuario individual, no por el equipo Qwen; sin soporte oficial ni garantía de mantenimiento.
- Sesgos no documentados en la información disponible.
- Capacidades de tool calling y multilingüismo no verificadas tras la ablación.
- El autor declara que el modelo se publica únicamente para investigación en alineación, interpretabilidad y mecanismos de rechazo, y no asume responsabilidad por usos posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajaykumar12959/qwen2.5-7b-abliterated
- Repositorio GGUF asociado (Q4_K_M y Q8_0): https://huggingface.co/rajaykumar12959/qwen2.5-7b-abliterated-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Codigo AblateBench: https://github.com/Rajaykumar12/AblateBench
- Dataset walledai/AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset tatsu-lab/alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
- Perfil del autor: https://huggingface.co/rajaykumar12959
