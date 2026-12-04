# pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q8-0

## Resumen

Ministral-3-14B-Instruct-2512 es un modelo de lenguaje conversacional de 13.506.073.600 parámetros desarrollado por Mistral AI, publicado originalmente en formato BF16 y distribuido aquí como cuantización GGUF Q8_0 por PBH Applied Systems, LLC. El repositorio documenta una evaluación conductual comparativa entre el artefacto BF16 de referencia y la cuantización Q8_0, con el objetivo de verificar que la compresión a 8 bits no degrada el rendimiento en tareas agénticas y de instrucciones.

El modelo resuelve tareas de generación de texto, razonamiento multi-paso, JSON estructurado, tool calling y conversación con seguimiento de estado a lo largo de varios turnos. Su relevancia actual radica en que es una de las variantes de la familia Ministral 3 de Mistral AI orientada a despliegue local y en servidor, con licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

La ficha se centra en el artefacto GGUF Q8_0 (14.359.315.456 bytes de pesos evaluados), pensado para inferencia con llama.cpp y derivados. La longitud de contexto, la composición del dataset de entrenamiento y los idiomas soportados no están documentados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: mistralai/Ministral-3-14B-Instruct-2512-BF16) |
| Parámetros totales | 13.506.073.600 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (este repo); también F16, Q4_K_M y Q5_K_M en repositorios hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0); pesos evaluados: 14.359.315.456 bytes |
| SHA-256 del artefacto evaluado | 6f81ceb2916fa2863de1ceed25678e9a0045118a8012a45770b0cd24af7547b8 |
| Tamaño del repositorio | 14,4 GB |
| Etiquetas | gguf, quant-eval, pbh-applied-systems, q8_0, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. El nombre y el tamaño (13.506 millones de parámetros) corresponden a la familia Ministral 3 de Mistral AI, pero no se detalla si emplea atención completa, atención con ventana deslizante, mezcla de expertos ni ninguna otra innovación concreta. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones.

La información disponible se limita al proceso de cuantización y evaluación: PBH Applied Systems convirtió el checkpoint BF16 a GGUF Q8_0 y ejecutó una evaluación conductual con el framework quant_eval v7.22.45, comparando el artefacto cuantizado contra una línea base BF16 congelada (origen `Ministral_3_14B_Instruct_2512_20261109_233107`, SHA-256 `7db6f03afa0e496129e3721265d03e291881d16e9e43f0a1579f6032f8b96f09`). La evaluación usa un contrato canónico de tareas agénticas con ocho familias de 200 casos cada una y un replay exógeno de fuzz de 200 casos como diagnóstico secundario.

## Capacidades

- Generación de texto conversacional multi-turno, con seguimiento de estado entre turnos (familia `stateful_followup`).
- Producción de JSON estructurado, tanto en un solo paso como en variantes multi-paso (`json`, `json_multistep`, `mixed_brief_json`).
- Tool calling y function calling, con y sin texto adicional en la respuesta (`toolcall`, `toolcall_only`).
- Respuesta a preguntas de opción múltiple (`mcq`).
- Razonamiento agéntico en entornos con estado y contratos de parseo definidos.
- Robustez ante entradas ruidosas o adversariales, medida mediante la familia `fuzz` (evidencia solo de regresión).
- Capacidades multilingües: no disponibles en la documentación.
- Modo de razonamiento explícito, visión o audio: no disponibles en la documentación.

## Casos de uso

- Asistentes conversacionales con memoria de sesión: el modelo mantiene el estado a lo largo de dos turnos con una tasa del 99,5 % en la evaluación `stateful_followup`, lo que lo hace adecuado para diálogos donde el contexto previo condiciona la respuesta siguiente.
- Generación de JSON para APIs: la familia `json` y `json_multistep` evalúan la producción de estructuras parseables, útil para rellenar payloads de integración, extraer entidades o construir respuestas de backend con esquema fijo.
- Orquestación de herramientas en agentes: con un 95 % en `toolcall` y un 90,5 % en `toolcall_only`, el modelo puede decidir qué función invocar y emitir los argumentos en el formato esperado dentro de pipelines de automatización.
- Clasificación y triaje automatizado: la familia `mcq` alcanza el 100 % en el rango de dificultad probado, lo que respalda su uso en tareas de selección entre opciones predefinidas, como enrutado de tickets o etiquetado de documentos.
- Despliegue local en estaciones de trabajo: al estar en GGUF Q8_0 (14,4 GB), puede servirse con llama.cpp u Ollama en máquinas con suficiente memoria, sin depender de una API externa, lo que facilita prototipado y pruebas de integración.
- Evaluación de regresiones tras cuantizar: el repositorio incluye el SHA-256 del artefacto y las métricas por familia, de modo que un equipo puede verificar que su propia copia coincide con la evaluada antes de desplegarla en producción.
- Sistemas de respuesta con contrato estricto: la evaluación separa el cumplimiento del contrato de parseo de la corrección semántica, lo que permite usar el modelo en flujos donde la salida debe ajustarse a un esquema verificable.

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino una evaluación conductual propia de PBH Applied Systems con el framework quant_eval v7.22.45. Se comparan el artefacto BF16 de referencia y la cuantización Q8_0 sobre ocho familias de 200 casos cada una.

| Familia | BF16 | Q8_0 | Delta (puntos), IC 95 % | p bruto | p Holm | Veredicto |
|---|---:|---:|---|---:|---:|---|
| json | 46,0 % | 47,5 % | +1,5 [-3,2, +6,1] | 0,453125 | 1 | preservado dentro del margen |
| json_multistep | 58,5 % | 58,5 % | +0,0 [-2,5, +2,5] | 1 | 1 | preservado dentro del margen |
| stateful_followup | 99,5 % | 99,5 % | +0,0 [-3,3, +3,3] | 1 | 1 | preservado, techo del rango probado |
| mixed_brief_json | 61,0 % | 60,0 % | -1,0 [-6,8, +4,8] | 0,774414 | 1 | no concluyente |
| mcq | 100,0 % | 100,0 % | +0,0 [-2,5, +2,5] | 1 | 1 | preservado, techo del rango probado |
| toolcall | 95,0 % | 95,0 % | +0,0 [-2,5, +2,5] | 1 | 1 | preservado, techo del rango probado |
| toolcall_only | 90,0 % | 90,5 % | +0,5 [-2,4, +3,4] | 1 | 1 | preservado dentro del margen |
| fuzz | 60,0 % | 57,0 % | -3,0 [-8,2, +2,3] | 0,109375 | 0,875 | no concluyente |

Replay exógeno secundario: BF16 45,0 %, Q8_0 42,5 %, con veredicto `secondary_diagnostic_only`. Este resultado no forma parte de la familia Holm primaria y no se agrega con el fuzz adaptativo.

Lectura de los datos: en las familias con techo alcanzado (`mcq`, `toolcall`, `stateful_followup`) la métrica no distingue más allá del rango de dificultad probado. Las familias `mixed_brief_json` y `fuzz` quedan como no concluyentes, lo que significa que no se puede afirmar preservación en esos casos. El autor advierte explícitamente que la preservación se basa en el margen pareado registrado y no en la mera ausencia de significación estadística.

## Requisitos de hardware

- VRAM estimada para Q8_0: el artefacto pesa 14.359.315.456 bytes (aproximadamente 14,4 GB), por lo que se necesita al menos esa cantidad de memoria más el espacio para el contexto y el estado de inferencia; en la práctica, entre 16 y 20 GB para ventanas de contexto moderadas.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para Q8_0. Para GPUs de 16 GB conviene usar Q4_K_M (8.239.072.256 bytes) o Q5_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con Q8_0; en GPUs de 16 GB o menos, con cuantizaciones menores.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Verificación: el autor recomienda comprobar el SHA-256 tras la descarga para confirmar que el artefacto coincide con el evaluado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Ministral-3-14B-Instruct-2512 (Q8_0, este repo) | 13.506 M | no disponible | Apache-2.0 | GGUF Q8_0 | Evaluación conductual propia con datos pareados BF16 vs Q8_0 |
| Ministral-3-14B-Instruct-2512 (BF16, original) | 13.506 M | no disponible | Apache-2.0 | safetensors BF16 | Checkpoint de referencia de Mistral AI |
| Ministral-3-14B-Instruct-2512 (Q4_K_M, repo hermano) | 13.506 M | no disponible | Apache-2.0 | GGUF Q4_K_M | 8.239.072.256 bytes, menor huella de memoria |
| Ministral-3-14B-Instruct-2512 (Q5_K_M, repo hermano) | 13.506 M | no disponible | Apache-2.0 | GGUF Q5_K_M | Punto intermedio de cuantización |

No se dispone de datos de benchmarks estándar ni de comparaciones con modelos de otros fabricantes en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el modelo no incluye mecanismos de verificación factual y la evaluación realizada no mide veracidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la documentación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de licencia y el SHA-256 del artefacto evaluado.
- Alcance de la evaluación: los resultados de `mcq`, `toolcall` y `stateful_followup` están limitados por el techo del rango de dificultad probado y no implican cero fallos ni capacidad fuera de ese rango. La evidencia de `stateful_followup` se limita a un diseño de dos turnos.
- Familias no concluyentes: `mixed_brief_json` y `fuzz` no permiten afirmar preservación tras la cuantización; el fuzz es solo evidencia de regresión.
- Reproductibilidad: la línea base BF16 se generó una sola vez y se reutilizó en las tres precisiones, por lo que no constituye tres réplicas independientes.
- Compatibilidad de comparación: la agregación directa de resultados exige el mismo contrato, hash de fixtures y split; la etiqueta de versión por sí sola no basta.
- Producción: la evaluación mide el contrato de parseo y el oráculo declarado, no la adecuación absoluta en producción ni el cumplimiento completo del protocolo.

## Enlaces

- Repositorio Hugging Face (Q8_0): https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q8-0
- Modelo base BF16: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio F16: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-F16
- Repositorio Q4_K_M: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q4-K-M
- Repositorio Q5_K_M: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q5-K-M
- Resumen de evaluación (JSON): https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q8-0/blob/main/evaluation_summary.json
- Resultados del modelo: https://pbhappliedsystems.com/models/ministral-3-14b-instruct-2512
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Sitio del autor: https://pbhappliedsystems.com
