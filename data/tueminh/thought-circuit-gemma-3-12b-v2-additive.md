# tueminh/thought-circuit-gemma-3-12b-v2-additive

## Resumen

`tueminh/thought-circuit-gemma-3-12b-v2-additive` es un proyecto de interpretabilidad mecanicista sobre `google/gemma-3-12b-it` que entrena un autoencoder en lenguaje natural (NLA, *natural-language autoencoder*) con reconstrucción aditiva. El objetivo es construir un "circuito de pensamiento" cuyos nodos sean afirmaciones en inglés (*claims*) sobre lo que Gemma representa en un token, de modo que cada afirmación tenga su propio vector en el espacio de activaciones y pueda eliminarse o atribuirse como una característica de un SAE.

El sistema consta de dos componentes: un verbalizador de activaciones (AV) que lee 9 vectores de activación inyectados (capas 24 a 32 de Gemma) y escribe entre 1 y 4 afirmaciones, y un reconstructor aditivo (AR) que convierte cada afirmación en un vector por capa y los suma. Ambos se entrenaron con ajuste supervisado fino sobre explicaciones generadas por un profesor (`gpt-oss-120b`) y después con 275 pasos de RL (GRPO). El RL elevó la reconstrucción de ida y vuelta en posiciones reservadas de 0,264 a 0,472 FVE.

Es relevante porque documenta de forma inusualmente honesta tanto lo que funciona (la estimación lineal del efecto de una afirmación correlaciona 0,96-0,97 con la eliminación real) como lo que no (la atribución es débil frente a eliminar un vector aleatorio del mismo tamaño, y el 100 % de las explicaciones tras RL contienen dos o más afirmaciones sobre el token final). No es un modelo de propósito general: es un artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NLA sobre Gemma-3-12B-it: verbalizador (AV) + reconstructor aditivo (AR), ambos modelos de lenguaje; Gemma-3-12B-it tiene 48 bloques transformer con ancho residual d = 3840 |
| Parametros totales | no disponible (el repo ocupa 81,2 GB e incluye pesos del NLA y resultados; no se desglosa el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se trabaja con activaciones de capas 24-32 en posiciones concretas de documentos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las explicaciones del AV se escriben en ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El NLA se compone de dos modelos de lenguaje. El AV recibe 9 vectores de activación inyectados correspondientes a las capas 24 a 32 (centradas en la capa 28) de Gemma-3-12B-it y produce 1 a 4 afirmaciones autocontenidas separadas por líneas en blanco. El AR lee cada afirmación por separado y emite un vector por capa, u_{j,l}; la reconstrucción es una suma: R_l = μ_l + σ_l(B_l + Σ_j u_{j,l}), donde μ_l es la media por capa sobre las filas de entrenamiento, σ_l la escala por capa (desviación cuadrática media por coordenada) y B_l un sesgo aprendido. El residuo ε_l es lo que las afirmaciones no reconstruyen. Esta elección de diseño es la clave: al ser aditiva, "eliminar la afirmación j" equivale a restar u_j, con un significado bien definido.

Los datos provienen de 50.000 documentos web en inglés de `openbmb/Ultra-FineWeb`, con 10 posiciones por documento situadas a 50 tokens o más del inicio. Las activaciones se almacenan en bruto, sin normalizar, y la normalización se aplica en la inyección y en el cálculo de la pérdida. Los splits se hacen por documento: AV-SFT con 99.004 filas, AR-SFT con 99.001, RL con 128.000 filas (19.995 documentos) y test con 300 posiciones "gate" (las primeras 120 también se usan para las pruebas de afirmaciones). Las explicaciones profesor se generaron con `gpt-oss-120b` en esfuerzo de razonamiento alto, con un formato `additive2` que exige una afirmación sobre el tema o entidad del pasaje, tono o registro solo cuando decide el siguiente token, citas exactas, una afirmación final sobre el último token y unas 25 palabras por afirmación; se conservaron 198.994 de 200.926 respuestas. El entrenamiento combinó SFT supervisado y 275 pasos de RL con GRPO.

## Capacidades

- Verbalización de activaciones: el AV traduce 9 vectores de activación de las capas 24-32 de Gemma-3-12B-it en 1-4 afirmaciones en inglés sobre el contenido representado.
- Reconstrucción aditiva: el AR reconstruye las activaciones de las 9 capas a partir de las afirmaciones, con un vector independiente por afirmación y capa.
- Atribución por eliminación: restar el vector u_j de una afirmación hace que el AV deje de escribir esa afirmación.
- Estimación lineal del efecto: el cálculo con una sola pasada hacia atrás del efecto de una afirmación correlaciona 0,96-0,97 con la eliminación real.
- Análisis de circuitos: nodos son afirmaciones en un token y la salida de Gemma; las aristas miden cuánto cambia un nodo posterior al eliminar una afirmación en un token anterior, con la "cuota de error" (fracción del efecto que pasa por ε) reportada junto a cada resultado.
- No dispone de capacidades de generación de texto general, visión, tool calling ni agentes: es un artefacto de interpretabilidad, no un asistente.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar el NLA para obtener descripciones en lenguaje natural de lo que Gemma-3-12B-it representa en posiciones concretas de las capas 24-32, y comparar esas descripciones con características de SAE.
- Análisis de atribución por eliminación: restar el vector de una afirmación concreta (u_j) y medir el cambio en la salida de Gemma o en las afirmaciones de tokens posteriores, con la salvedad de que la atribución medida es débil frente a un vector aleatorio del mismo tamaño.
- Estudio de la reconstrucción de ida y vuelta: evaluar la calidad del par AV-AR con la métrica FVE en posiciones reservadas (0,472 tras RL frente a 0,264 antes), como referencia para futuros NLA aditivos.
- Reproducción de experimentos de circuitos: el repo contiene los resultados en bruto y el código en la rama `thought-circuit`, lo que permite reproducir las pruebas de "gate" sobre las 300 posiciones de test.
- Diagnóstico de fallos del propio método: los tres problemas abiertos documentados (atribución débil, el parche sobrescribe las 9 capas a la vez y las afirmaciones repetidas) sirven como lista de comprobación para quien diseñe un NLA similar.
- Comparación con el NLA de una sola capa de `kitft/natural_language_autoencoders` en la capa 32 de Gemma-3-12B: el proyecto es un fork de ese código y permite contrastar el enfoque aditivo multicapa con el de una sola capa.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| FVE de reconstrucción de ida y vuelta en posiciones reservadas, antes de RL | 0,264 |
| FVE de reconstrucción de ida y vuelta en posiciones reservadas, tras 275 pasos de RL (GRPO) | 0,472 |
| Correlación entre la estimación lineal (una pasada hacia atrás) del efecto de una afirmación y la eliminación real | 0,96-0,97 |
| Cuota del efecto de un token anterior que pasa por el error de reconstrucción (logit del siguiente token de Gemma) | 73-81 % |
| Explicaciones tras RL con dos o más afirmaciones sobre el token final | 100 % |
| Explicaciones tras RL con un par casi duplicado | 88 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 81,2 GB e incluye pesos del NLA y resultados en bruto; el modelo base Gemma-3-12B-it en precisión de 16 bits requiere del orden de 24 GB solo para los pesos, más el AV y el AR.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, se necesitan GPU de clase A100/H100 de 80 GB o, como mínimo, GPUs de 24 GB o más para el modelo base en 16 bits.
- Cabe en GPU de consumo: no disponible de forma explícita; el modelo base de 12B en 16 bits no cabe en GPUs de consumo de 8-12 GB sin cuantización, y no se documentan cuantizaciones.
- Opciones de despliegue: transformers (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tueminh/thought-circuit-gemma-3-12b-v2-additive` | no disponible (base 12B) | no disponible | NLA aditivo sobre capas 24-32 de Gemma-3-12B-it | gemma | Hugging Face, 0 descargas, 0 likes |
| NLA de una sola capa de `kitft/natural_language_autoencoders` (capa 32 de Gemma-3-12B) | no disponible | no disponible | NLA de una sola capa | no disponible | Hugging Face |
| `google/gemma-3-12b-it` (modelo base) | 12B | no disponible | Transformer denso, 48 bloques, d = 3840 | gemma | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Atribución débil: para el cómputo propio de Gemma, eliminar el vector de una afirmación no hace más que eliminar un vector aleatorio del mismo tamaño; entre el 73 % y el 81 % del efecto de un token anterior pasa por el error de reconstrucción.
- El parche sobrescribe las 9 capas a la vez: la eliminación sobrescribe las salidas de las 9 capas en un token, de modo que los cambios en capas inferiores nunca llegan a las superiores en ese token y la predicción del siguiente token solo ve la parte de la capa 32.
- Afirmaciones repetidas: tras RL, el 100 % de las explicaciones contienen dos o más afirmaciones sobre el token final y el 88 % contienen un par casi duplicado; parte de la mejora de reconstrucción proviene de esa repetición.
- Las explicaciones del AV están en inglés y el conjunto de datos es de documentos web en inglés de Ultra-FineWeb; no se documenta soporte multilingüe.
- Licencia `gemma`: hay que revisar los términos de la licencia de Gemma para uso comercial y redistribución.
- Es un artefacto de investigación con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026; no hay pipeline declarado ni garantías de producción.
- Algunas secciones de la model card marcadas como "AI suggestion" son propuestas de un asistente de código no probadas; no deben tomarse como resultados medidos.
- No se documentan cuantizaciones, longitud de contexto ni requisitos de hardware; cualquier despliegue en producción requeriría validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/tueminh/thought-circuit-gemma-3-12b-v2-additive
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Repositorio de código de referencia (fork): `kitft/natural_language_autoencoders` (rama `thought-circuit` en el proyecto)
- Paper de NLA citado en la model card: Bazzani & Mossing 2026, arXiv 2611.19507
- Dataset de texto: `openbmb/Ultra-FineWeb`
