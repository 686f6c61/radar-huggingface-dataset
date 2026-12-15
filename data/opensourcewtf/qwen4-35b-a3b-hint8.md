# OpensourceWTF/Qwen4-35B-A3B-HINT8

## Resumen

Qwen4-35B-A3B-HINT8 es un paquete de cuantización en 8 bits del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen. Lo publica el usuario OpensourceWTF y utiliza HINT8, un formato de cuantización propio con rotación de Hadamard sobre bloques de 256 pesos, combinado con GPTQ para la selección de códigos. El resultado es un pack de 37,92 GB con 8,125 bits por peso que mantiene una divergencia KL media de 0,0252 respecto al modelo BF16 original.

El pack está pensado para ejecutarse en Apple silicon mediante el servidor mlx-serve y el plugin CommunityServe `qwen4_hint8`, que aprovecha los aceleradores neuronales (NAX) de los chips de la familia Apple M5. Una particularidad importante es que el modelo base incluye una tabla de búsqueda n-gram de 20.480 millones de valores por capa de embedding, que este repositorio ya no incluye: desde el 13 de diciembre de 2026 debe descargarse por separado desde el repositorio Qwen4-35B-A3B-NGRAM-HINT4XL (12,16 GB).

La relevancia de esta ficha radica en que documenta una cuantización de un modelo MoE de última generación para hardware Apple, con métricas de calidad publicadas y reproducibles, y con una dependencia crítica de software (plugin CommunityServe en un commit concreto o posterior) que condiciona su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con cabeza MTP y tabla n-gram por capa de embedding |
| Parametros totales | 35B segun el nombre del modelo base (recuento sin verificar por el autor del pack) |
| Parametros activos | A3B segun el nombre del modelo base (recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HINT8 (int8 con rotacion de Hadamard de 256 puntos, bloques de 256 pesos, escala f32 por bloque, 8,125 bits por peso); GPTQ para seleccion de codigos; tabla n-gram en HINT4XL (formato de fila L4G16M8-B128F) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 37,9 GB sin la tabla n-gram) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura del nombre. Incluye una cabeza MTP (multi-token prediction) y una tabla de búsqueda n-gram de 20.480 millones de valores asociada a las capas de embedding. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal de este pack es el formato HINT8: cada bloque de 256 pesos se multiplica por una matriz de Hadamard con signo de 256 puntos, se almacena un código int8 por peso y una escala f32 por bloque calculada como `s = max(a / 127, 1e-20)`, donde `a` es el valor absoluto máximo del bloque. Los kernels aplican la misma rotación a las activaciones de entrada, de modo que el producto equivale al de los pesos sin rotar. La selección de códigos se realizó con GPTQ a partir de las hessianas del modelo BF16 sobre texto de RedPajama. La tabla n-gram se ha movido a un repositorio separado en formato HINT4XL, donde ocupa 12,16 GB frente a los 40,96 GB de la tabla BF16 original.

## Capacidades

- Generación de texto autoregresiva con el modelo base Qwen4-35B-A3B (las capacidades específicas del base no están detalladas en la información disponible).
- Predicción multi-token mediante la cabeza MTP incluida en el pack.
- Recuperación de n-gramas mediante tabla de búsqueda por capa de embedding (requiere descargar el repositorio NGRAM-HINT4XL por separado).
- Inferencia cuantizada en 8 bits con kernels int8 acelerados por los NAX de Apple M5.
- Soporte de tool calling, agentes, razonamiento, código o visión: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local en Mac con Apple silicon: el pack está diseñado para ejecutarse con mlx-serve y el plugin CommunityServe `qwen4_hint8`, aprovechando los aceleradores neuronales de los chips M5 para servir el modelo MoE cuantizado en un equipo de escritorio o estación de trabajo.
- Evaluación de cuantizaciones en 8 bits: investigadores que comparen el impacto de HINT8 frente al modelo BF16 pueden reproducir las métricas de KLD (0,0252 de media), tasa de mismo top-1 (93,65 %) y ratio de perplejidad (0,9993) publicadas por el autor.
- Servicio de inferencia con presupuesto de memoria ajustado: el pack reduce el peso en disco a 37,92 GB (más 12,16 GB de la tabla n-gram en HINT4XL), lo que permite cargar un MoE de 35B en máquinas con 64 GB o más de memoria unificada.
- Integración en pipelines de generación de texto con requisitos de fidelidad: la tasa del 93,65 % de mismo token más probable respecto al BF16 lo hace adecuado para tareas donde pequeñas desviaciones de distribución son aceptables, como resúmenes, redacción asistida o clasificación.
- Prototipado de aplicaciones con predicción multi-token: la cabeza MTP incluida permite experimentar con decodificación especulativa o generación acelerada en entornos mlx-serve.
- Investigación sobre formatos de cuantización: el pack sirve como referencia práctica de HINT8 con rotación de Hadamard y escalas por bloque, útil para estudiar la interacción entre rotaciones ortogonales y cuantización int8 en modelos MoE.

## Benchmarks y rendimiento

| Metrica | HINT8 con tabla n-gram 4 bits | HINT8 con tabla n-gram BF16 |
|---|---:|---:|
| KLD media ± EE | 0,025170 ± 0,000606 | 0,024008 ± 0,000586 |
| Mismo token top-1 ± EE | 93,65 ± 0,11 % | 93,79 ± 0,12 % |
| Ratio de perplejidad ± EE | 0,999277 ± 0,000484 | 0,999203 ± 0,000519 |
| KLD p99 | 0,2650 | 0,2521 |
| KLD maxima | 7,722 | 6,808 |

Las métricas se midieron sobre el conjunto de test de Wikitext-2 en 36 ventanas de 8.192 tokens (294.876 posiciones evaluadas sobre el vocabulario completo), comparando las distribuciones del siguiente token del modelo BF16 (ejecutado en oMLX 0.8.5) frente al pack servido por el plugin `qwen4_hint8`. La velocidad no se midió en este pack; el autor indica que sí se midió en una build anterior del repositorio, pero no se incluyen los valores en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el pack ocupa 37,92 GB en disco sin la tabla n-gram; con la tabla HINT4XL (12,16 GB) el total ronda los 50 GB, por lo que se necesita memoria unificada de al menos 64 GB para cargar pesos y espacio de trabajo.
- GPU recomendadas: chips Apple M5-family con aceleradores neuronales (NAX), según el autor; las mediciones se realizaron en un M5 Ultra con 512 GB.
- GPU consumer: no está soportado en GPUs NVIDIA o AMD con este pack; el plugin `qwen4_hint8` está diseñado para Apple silicon.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (commit `a17e8340` o posterior) y TurboNAX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este pack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | No disponible | BF16 | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-HINT8 (este pack) | 35B totales / ~3B activos | No disponible | HINT8, 8,125 bits/peso | Apache-2.0 | Hugging Face (OpensourceWTF) |
| Qwen4-35B-A3B-NGRAM-HINT4XL | No disponible | No disponible | HINT4XL (tabla n-gram) | Apache-2.0 | Hugging Face (OpensourceWTF) |

La comparativa se limita a las variantes del mismo modelo base presentes en la información; no se dispone de datos de benchmarks de alternativas de otros fabricantes para comparar rendimiento.

## Limitaciones y advertencias

- Dependencia crítica de software: el plugin CommunityServe debe compilarse desde main en el commit `a17e8340` o posterior; versiones anteriores no leen la tabla n-gram en formato HINT4XL.
- La tabla n-gram no está incluida en este repositorio desde el 13 de diciembre de 2026; sin descargar Qwen4-35B-A3B-NGRAM-HINT4XL el modelo pierde esa componente y las métricas de calidad publicadas no aplican.
- Las métricas de KLD se midieron con la configuración integrada del plugin, que incluye rutas int8 en tiempo de ejecución (indexador de atención y router); no miden únicamente los pesos.
- El autor no midió la KLD en el commit `a17e8340` exacto, solo en commits previos de la rama que se fusionó en él.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo base y no está verificado por el autor del pack.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- Restricción de hardware: solo funciona en Apple silicon M5-family con mlx-serve; no hay soporte documentado para GPUs NVIDIA, AMD ni para servidores estándar como vLLM.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y las dependencias de software deben cumplir sus propias condiciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram HINT4XL: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
