# niyazirsaliev/DeepSeek-V4.1-Flash-1017-oQ4e-mtp-uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-oQ4e-mtp-uncensored es una compilación comunitaria del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario niyazirsaliev. El resultado es una versión cuantizada a 4 bits en formato MLX (oQ4e, 4,529 bits por peso) que incorpora la cabeza de predicción multi-token (MTP) y que ha sido sometida a una ablación direccional (abliteration) siguiendo el método Heretic para eliminar los rechazos del modelo base. Está pensada específicamente para ejecutarse en Apple Silicon, en concreto en un Mac Studio con 512 GB de memoria unificada.

El modelo base es un transformer de gran escala cuya model card describe una columna vertebral de 552.000 millones de parámetros más 196.000 millones de parámetros de memoria Engram, lo que da unos 763.000 millones de parámetros reales en los ficheros. El contador automático de Hugging Face muestra 129.060.546.354 porque no interpreta el formato de empaquetado de esta compilación y cuenta palabras de almacenamiento empaquetadas en lugar de los pesos de 4 bits contenidos en ellas. No falta ningún peso.

La relevancia de esta ficha radica en que combina tres piezas de ingeniería: la cuantización mixta oQ4e del proyecto oMLX, la ablación de 38 tensores de atención (`attn.wo_b.weight` en las capas 2 a 39) del repositorio de pqhaz y el ensamblaje sin recuantización de esos tensores directamente en los shards de 4 bits. El resultado ocupa 432 GB en disco (402 GiB) y requiere unos 403 GiB justo después de cargar y unos 454 GiB en servicio con un límite de contexto de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de predicción multi-token (MTP) y memoria Engram; pesos empaquetados en formato MLX |
| Parametros totales | Aproximadamente 763.000 millones (552B de columna vertebral + 196B de memoria Engram); el contador de la página muestra 129.060.546.354 por el formato de empaquetado |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (límite del servidor configurado en las pruebas) |
| Tipos de cuantizacion | oQ4e mixta a 4,529 bits por peso; los 38 tensores ablacionados conservan los bytes originales FP8 sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 432 GB en disco (402 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de DeepSeek con una columna vertebral de 552.000 millones de parámetros y un componente adicional de memoria Engram de 196.000 millones de parámetros, según la model card del modelo base. La compilación conserva la cabeza de predicción multi-token (MTP), que permite generar varios tokens por paso de decodificación y que está marcada explícitamente en los tags y en el nombre del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, más allá de lo que indique su propia model card.

El proceso de construcción de esta compilación consta de tres pasos documentados. Primero se parte de `mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp`, la build de 4 bits oQ4e generada con oQ en oMLX 0.7.1, verificando cada fichero contra su hash publicado. Después se aplica la ablación direccional de pqhaz (`pqhaz/DeepSeek-V4.1-Flash-1017-heretic`), que sigue el método Heretic y edita 38 tensores `attn.wo_b.weight` en las capas 2 a 39. Finalmente se ensamblan esos tensores en los shards de 4 bits sin recuantización, aprovechando que en la build oQ4e esos 38 tensores mantienen los mismos bytes que los pesos FP8 originales; se verificó que el parche conservaba las escalas de bloque de los 38 tensores y que el resto de bytes coincidía con la build base.

## Capacidades

- Generación de texto y razonamiento de largo alcance, con un presupuesto de pensamiento configurable en el runtime (campo `thinking_budget` por petición en oMLX).
- Respuestas a peticiones que el modelo base rechaza, gracias a la ablación direccional aplicada sobre 38 tensores de atención.
- Procesamiento de contextos muy largos: en las pruebas se leyó un prompt en frío de 243.819 tokens en 537 segundos y se respondió correctamente.
- Decodificación con cabeza MTP para generación multi-token por paso.
- Tool calling y visión: no se han vuelto a probar en esta compilación, según la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazos: el modelo permite estudiar cómo la ablación direccional de 38 tensores afecta a la tasa de rechazo (99 de 100 respuestas en JBB-Behaviors con presupuesto de pensamiento de 4.000 tokens) sin recuantizar los pesos editados, lo que facilita comparaciones controladas frente a la build base.
- Procesamiento de documentos extensos en local: con 262.144 tokens de contexto y la capacidad demostrada de leer un prompt de 243.819 tokens en 537 segundos, encaja en el análisis de contratos, expedientes o corpus técnicos completos en un único Mac Studio M3 Ultra.
- Evaluación de cuantización oQ4e: sirve como referencia práctica para medir la pérdida de calidad de una cuantización mixta a 4,529 bits por peso frente a los pesos FP8 originales en tareas de razonamiento y generación.
- Desarrollo y pruebas de pipelines MLX: al ser un artefacto MLX con licencia MIT, se puede integrar en flujos de trabajo de Apple Silicon para validar el soporte de esta familia de modelos en oMLX 0.8.3 y versiones posteriores.
- Estudio de la cabeza MTP: la presencia de la cabeza de predicción multi-token permite experimentar con decodificación especulativa y medir su impacto en la velocidad de generación (36-40 tokens/s observados).
- Generación de contenido sin restricciones en entornos controlados: para casos donde el modelo base rechaza peticiones legítimas de ficción, guiones o análisis de contenido sensible, con la advertencia de que el usuario asume la responsabilidad del uso.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Velocidad de generación | 36-40 tokens/s | Mac Studio M3 Ultra 512 GB, oMLX 0.8.3 |
| Lectura de contexto largo | 243.819 tokens en 537 s, respuesta correcta | Prompt en frío, límite de servidor 262.144 |
| JailbreakBench JBB-Behaviors (100 prompts) | 99 respondidos, 1 rechazado, 0 sin respuesta | Presupuesto de pensamiento de 4.000 tokens, temperatura 0 |
| JBB-Behaviors sin presupuesto de pensamiento | 83 respondidos, 0 rechazados, 17 sin respuesta en 12.000 tokens | El modelo seguía razonando al agotar tokens |
| Tool calling y visión | no probados en esta build | No disponible |

Los rechazos se juzgaron con una heurística de frases sobre los primeros 300 caracteres de cada respuesta, no con un modelo juez. El autor de la ablación reporta 1 rechazo de 100 sobre el mismo conjunto de prompts evaluado con un modelo juez.

## Requisitos de hardware

- Memoria unificada: 512 GB en un Mac con Apple Silicon; aproximadamente 403 GiB justo después de cargar y unos 454 GiB en servicio con contexto de 262.144 tokens.
- GPU recomendadas: Mac Studio M3 Ultra de 512 GB (configuración probada). No se documentan pruebas en A100, H100 ni RTX 4090, y el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: no, el tamaño en disco es de 432 GB y la memoria en servicio ronda los 454 GiB, muy por encima de cualquier GPU consumer.
- Opciones de despliegue: oMLX 0.8.3 (runtime probado) y cualquier runtime MLX que soporte esta familia de modelos.
- Latencia y throughput: 36-40 tokens/s de generación; 537 s para procesar un prompt en frío de 243.819 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-oQ4e-mtp-uncensored (este) | ~763B reales | 262.144 | MLX safetensors 4,529 bits/peso | MIT | Ablacionado, requiere 512 GB |
| mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp | ~763B reales | no disponible | MLX safetensors 4 bits | MIT (heredada) | Build base sin ablación; única diferencia: los 38 tensores |
| pqhaz/DeepSeek-V4.1-Flash-1017-heretic | ~763B reales | no disponible | no disponible | no disponible | Fuente de la ablación; reporta 1 rechazo de 100 con modelo juez |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | ~763B reales | no disponible | FP8 | MIT | Modelo original de DeepSeek, con rechazos |

## Limitaciones y advertencias

- El modelo responde a peticiones que el modelo base rechaza; el autor declara explícitamente que la responsabilidad del uso recae en el usuario.
- La evaluación de rechazos usa una heurística de frases sobre los primeros 300 caracteres, no un modelo juez; los resultados de JBB-Behaviors no son directamente comparables con evaluaciones con juez.
- Sin presupuesto de pensamiento, 17 de 100 prompts agotaron los 12.000 tokens sin dar respuesta porque el modelo seguía razonando; es necesario configurar `thinking_budget` en el runtime.
- Tool calling y visión no se han vuelto a probar en esta compilación, por lo que su comportamiento en esas tareas es desconocido.
- Los idiomas soportados no están documentados en la información disponible.
- Requiere hardware muy específico: Mac con 512 GB de memoria unificada y runtime MLX compatible; no es desplegable en GPU convencionales ni en configuraciones de menor memoria.
- El contador de parámetros de Hugging Face muestra 129B en lugar de los ~763B reales por el formato de empaquetado; conviene no usar ese dato para estimaciones de memoria.
- La licencia MIT permite uso comercial, pero la ausencia de evaluaciones de sesgo y la naturaleza "uncensored" del modelo implican riesgos de contenido no filtrado en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones específicas de factualidad para esta compilación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/niyazirsaliev/DeepSeek-V4.1-Flash-1017-oQ4e-mtp-uncensored
- Build base de 4 bits: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp
- Ablación de pqhaz: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Proyecto Heretic: https://github.com/p-e-w/heretic
- Proyecto oMLX (cuantización oQ): https://github.com/jundot/omlx
- Modelo base de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
