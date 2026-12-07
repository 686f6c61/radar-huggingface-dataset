# OSINTelligence/Qwen3.5-122B-A10B-REAP-0.25-GGUF

## Resumen

Qwen3.5-122B-A10B-REAP-0.25-GGUF es una compilación cuantizada en formato GGUF del modelo Qwen3.5-122B-A10B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La compilación la firma OSINTelligence, que aplica una poda de expertos del 25% (de 256 a 192 expertos enrutados por capa, en las 48 capas) y una cuantización Q4_K_M con matriz de importancia calibrada sobre un corpus propio. El resultado se sirve en una única GPU de consumo de 12 GB.

El modelo resuelve el problema de ejecutar un MoE de 122.000 millones de parámetros en hardware asequible sin degradar la calidad de forma medible en la carga de trabajo del operador. La poda se realizó con el método REAP, adaptado a una arquitectura híbrida Gated-DeltaNet más MoE disperso, que los autores originales del método no contemplaban.

La relevancia actual reside en la asimetría que documenta el autor: la poda cuesta un 35,4% de perplejidad en texto web genérico (WikiText-2), pero solo un 2,70% en el corpus soberano empleado para calibrar. Es decir, el modelo retiene calidad en su dominio de despliegue y la pierde fuera de él. El autor es explícito: la poda no mejora nada, solo no degrada de forma medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido Gated-DeltaNet + sparse-MoE (48 capas, 256 expertos enrutados originales, podado a 192) |
| Parametros totales | 122.000 millones (modelo base); el GGUF podado reporta 451.290.864 en el campo de safetensors del repo, dato que no concuerda con el tamaño del artefacto sellado (56.621.826.816 bytes) |
| Parametros activos | 10.000 millones (A10B, según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (con imatrix); el modelo base sin podar se distribuye en UD-Q2_K_XL como referencia comparativa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos conjuntos: shards GGUF cargables y partes byte-level para verificación) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 122.000 millones de parámetros con 10.000 millones activos, construido sobre una arquitectura híbrida que combina capas Gated-DeltaNet con capas de mezcla de expertos dispersa. La poda REAP reduce los expertos enrutados de 256 a 192 por capa en las 48 capas (25% de reducción), preservando intacto el experto compartido. La puntuación de saliencia se calculó a partir de la propia salida de la compuerta del router sobre una mezcla de calibración de razonamiento general.

El proceso de poda se ejecutó en una sola tarjeta de 12 GB mediante procesamiento por bloques y guardado en streaming, con un tiempo de reloj de 23 horas y 17 minutos y cero eventos térmicos; ensamblar el modelo en memoria habría requerido unos 173 GB. La cuantización Q4_K_M usó una matriz de importancia calibrada sobre el corpus soberano del operador, calculada en un host Q8_0 en 2 horas y 4 minutos frente a las 118 horas medidas en BF16 directo (reducción de 29 veces), cubriendo 9.215 de 9.216 ranuras de expertos. El proyector multimodal se extrae del modelo base y se empareja con el tronco podado sin modificar, ya que la visión entra en la interfaz de embeddings ocultos, aguas abajo del proyector y aguas arriba del banco de expertos.

La adaptación del método REAP a esta arquitectura requirió cuatro ajustes documentados: un registro de observadores para el layout de compuerta no soportado, una rama de saliencia solo para expertos enrutados que lee directamente la compuerta del router, descarga por intercambio de tensores CPU mapeados en memoria y poda con guardado en streaming.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con modo de pensamiento (etiquetas think) activable en la evaluación desplegada.
- Razonamiento matemático: el autor reporta 94,00% en MATH-500 y 23,33% en AIME24 con el modelo podado y cuantizado.
- Razonamiento científico: 41,92% en GPQA diamond.
- Capacidades multimodales preservadas: el proyector de visión del modelo base se mantiene funcional tras la poda.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: el modelo cabe en una única tarjeta de 12 GB gracias a la combinación de poda del 25% y cuantización Q4_K_M, lo que permite servir un MoE de 122.000 millones en estaciones de trabajo sin hardware de centro de datos.
- Razonamiento matemático en producción: con 94,00% en MATH-500 y modo de pensamiento, es adecuado para asistentes de resolución de problemas y verificación de cálculos, siempre que se configure un presupuesto de tokens suficiente para evitar el truncamiento que el autor documenta.
- Procesamiento de documentos con visión: el proyector multimodal intacto permite tareas de comprensión de imágenes y documentos escaneados junto con el tronco podado, en un solo pipeline.
- Inferencia de bajas pulsaciones en local: con 16,65 tok/s en una tarjeta de 12 GB, sirve para asistentes interactivos y generación de borradores donde la latencia no sea crítica pero el coste de GPU sí.
- Sustitución de builds de 2 bits: el autor lo desplegó en producción en julio de 2026 en lugar de la compilación Q2 sin podar, con dos niveles de cuantización de mejor fidelidad a velocidad igual o superior.
- Evaluación de métodos de poda: el repositorio documenta la adaptación de REAP a arquitecturas híbridas Gated-DeltaNet más MoE, lo que lo convierte en referencia para investigadores que quieran replicar el método en arquitecturas no contempladas por sus autores.
- Verificación de integridad de artefactos: la doble publicación (shards cargables y partes byte-level) sirve como caso práctico de gestión de límites de 50 GB por archivo en Hugging Face y de verificación de sellos SHA-256.

## Benchmarks y rendimiento

Evaluación emparejada sobre la superficie de servicio desplegada, con modo de pensamiento activado, comparando el modelo podado en Q4_K_M con el modelo sin podar en UD-Q2_K_XL a memoria comparable:

| Benchmark | n (emparejado) | Podado Q4_K_M | Sin podar UD-Q2_K_XL | Delta (pp) | McNemar p |
|---|---|---|---|---|---|
| Matemáticas agrupadas (primario) | 80 | 67,50% | 65,00% | +2,50 | 0,7539 (PASS) |
| AIME24 | 30 | 23,33% | 16,67% | +6,67 | 0,6875 |
| MATH-500 | 50 | 94,00% | 94,00% | 0,00 | 1,000 |
| GPQA (diamond) | 198 | 41,92% | 40,91% | +1,01 | 0,9088 |

Perplejidad:

| Brazo | WikiText-2 PPL (genérico) | PPL soberano retenido |
|---|---|---|
| Podado Q4_K_M | 6,9618 | 12,4977 |
| Sin podar UD-Q2_K_XL | 5,1404 | 12,1696 |
| Ratio | 1,354 (+35,4%) | 1,027 (+2,70%) |

Fidelidad distribucional frente a una referencia podada Q8_0:

| Nivel | KL media | KL p95 | KL máx | Acuerdo top-1 | Delta PPL % |
|---|---|---|---|---|---|
| Q4_K_M (este archivo) | 0,0240 | 0,0882 | 3,227 | 93,21% | 1,47% |
| Umbral preregistrado | ≤ 0,05 | ≤ 0,5 | ≤ 7,6 | ≥ 90% | ≤ 5% |

Rendimiento: 16,65 tok/s frente a 15,60 tok/s del modelo sin podar en 2 bits en la misma tarjeta. El autor advierte que la ejecución estuvo limitada por truncamiento: las generaciones agotaron el presupuesto de tokens en prácticamente todos los ítems de GPQA y en cerca del 90% de los de matemáticas de competición, en ambos brazos, por lo que solo el delta emparejado tiene señal.

## Requisitos de hardware

- VRAM estimada: 12 GB para el artefacto Q4_K_M completo en una sola tarjeta de consumo; el autor confirma ejecución en una GPU de 12 GB.
- GPU recomendadas: cualquier GPU de consumo con 12 GB o más; el autor no especifica modelos concretos.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB.
- Opciones de despliegue: llama.cpp (carga nativa de los shards GGUF; apuntar al shard 1 y el resto se localiza automáticamente). Otras opciones no disponibles en la información proporcionada.
- Throughput: 16,65 tok/s medidos en la tarjeta de 12 GB del autor.
- Tiempo de poda y cuantización: 23 h 17 min de poda en una tarjeta de 12 GB; 2 h 04 min de cálculo de imatrix en un host Q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-122B-A10B-REAP-0.25 Q4_K_M (este) | 122.000 M totales, 10.000 M activos, 192 expertos por capa | no disponible | MATH-500 94,00%; GPQA 41,92%; 16,65 tok/s en 12 GB | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.5-122B-A10B sin podar UD-Q2_K_XL | 122.000 M totales, 10.000 M activos, 256 expertos por capa | no disponible | MATH-500 94,00%; GPQA 40,91%; 15,60 tok/s en 12 GB | Apache 2.0 | Hugging Face |
| Qwen3.5-122B-A10B base (BF16) | 122.000 M totales, 10.000 M activos | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La poda no mejora el modelo: el autor lo declara explícitamente. Los deltas favorables no son estadísticamente distinguibles de cero (McNemar p = 0,75, 0,91, 1,00); la afirmación preregistrada era retención, no ganancia.
- Asimetría de dominio: la perplejidad en texto web genérico sube un 35,4% frente al modelo sin podar. Fuera del corpus de calibración del operador, la degradación es sustancial.
- Sesgo de calibración: la matriz de importancia se calculó sobre el corpus soberano del operador, por lo que el modelo está optimizado para esa distribución y no para uso general.
- Truncamiento en evaluación: las generaciones agotaron el presupuesto de tokens en casi todos los ítems de GPQA y en cerca del 90% de los de matemáticas de competición, en ambos brazos; las puntuaciones absolutas subestiman a ambos modelos de forma simétrica.
- Integridad de artefactos: el GGUF sellado mide 56.621.826.816 bytes y supera el límite de 50 GB por archivo de Hugging Face. Los shards GGUF, al reensamblarse con `llama-gguf-split --merge`, devuelven un archivo 96 bytes mayor y el SHA-256 sellado no es rederivable; solo las partes byte-level restauran el artefacto bit a bit.
- Discrepancia de parámetros: el campo de safetensors del repo indica 451.290.864 parámetros, cifra que no concuerda con el tamaño del artefacto ni con la denominación del modelo base; conviene verificar antes de confiar en ese dato.
- Idiomas y contexto: no disponibles en la información proporcionada, lo que impide garantizar cobertura multilingüe o ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero al ser una compilación derivada conviene revisar las condiciones del modelo base Qwen3.5-122B-A10B.
- Alucinación y sesgos: no se documentan evaluaciones específicas en la información proporcionada.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta; el artefacto no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSINTelligence/Qwen3.5-122B-A10B-REAP-0.25-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Paper de REAP, blog, repositorio o demo: no disponible en la información proporcionada.
