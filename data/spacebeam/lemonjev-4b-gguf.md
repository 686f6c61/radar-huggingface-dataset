# Spacebeam/LemonJev-4B-GGUF

## Resumen

LemonJev 4B es un modelo de decisión en texto, distribuido en formato GGUF por el usuario Spacebeam a partir del modelo base inclusionAI/LemonDecider-4B-preview (identificador `lemonjev-4b-decision-20261202-v1`, protocolo de decisión `autojev-v1`). No es un modelo generativo: se trata de un clasificador de opción múltiple y puntuación que se consulta mediante un endpoint específico (`POST /v1/systemone`) en lugar de completions de chat.

El modelo emplea un backbone híbrido no causal de la familia Qwen3.5 con una cabeza de lectura lineal de 255 opciones (`cls.output.weight`) sobre el estado oculto del último token. Cada pregunta se evalúa de forma independiente en un único forward pass no causal, con temperatura de decisión fija en 1.0 y sin muestreo, lo que garantiza respuestas deterministas ante peticiones idénticas.

Su relevancia práctica radica en que ofrece un protocolo estructurado (tipos `choice`, `score` y `noul`) para tareas de enrutamiento, clasificación zero-shot y juicios binarios con probabilidades explícitas, empaquetado en GGUF para su despliegue con llama.cpp. La licencia es Apache-2.0 para los pesos y MIT para las porciones del protocolo de decisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida no causal Qwen3.5 (backbone con rutas GDN/SSM) con cabeza de lectura lineal de 255 opciones |
| Parámetros totales | No disponible (el nombre indica 4B; el recuento no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens por pregunta (los prompts superiores se rechazan, no se truncan); el ejemplo de lanzamiento usa `-c 8192` |
| Tipos de cuantización | BF16, F16, Q8_0 con 72 matrices GDN/SSM en F16 (`Q8_0-gdn-f16`). Q8_0, Q4_K_M, Q5_K_M y Q4_0 estándar fallan las puertas de identidad de decisión y no se distribuyen |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (pesos) y MIT (porciones del protocolo de decisión) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone híbrido no causal de Qwen3.5, con matrices asociadas a rutas GDN/SSM (`ssm_out`, `ssm_beta_alpha`, `attn_qkv_gate`) que deben mantenerse en F16 durante la cuantización para preservar el comportamiento de decisión. Sobre el estado oculto del último token se aplica una cabeza de lectura lineal de 255 opciones (`cls.output.weight`, mantenida en F32 en todos los artefactos distribuidos). La evaluación de cada pregunta se realiza en un único forward pass no causal, sin dependencia entre preguntas de una misma petición.

El protocolo `autojev-v1` aplica softmax sobre las 255 ranuras de lectura tras enmascarar los códigos de opción no utilizados, y después recorta y renormaliza al número de opciones de la pregunta. La temperatura de decisión es fija en 1.0 y no hay muestreo. Para `choice`, la confianza se calcula como `(p_best - 1/n) / (1 - 1/n)` acotada a [0, 1]; para `score`, la puntuación es el índice esperado `sum(i * p_i)` y la confianza es `1 - E|i - best| / mean|i - midpoint|` acotada a [0, 1]; para `noul`, el valor devuelto es `P(true)`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Clasificación zero-shot de opción múltiple (`choice`) con entre 1 y 255 opciones, cada una con clave y descripción.
- Puntuación ordinal (`score`) con entre 2 y 255 niveles ordenados, devolviendo índice esperado, leyenda y probabilidades por nivel.
- Juicio binario sin etiqueta (`noul`) que devuelve la probabilidad de verdadero.
- Evaluación de hasta 256 preguntas por petición, cada una independiente y en un solo forward pass.
- Salida determinista: peticiones idénticas devuelven respuestas idénticas (temperatura fija 1.0, sin muestreo).
- Contabilidad de uso: `usage.input_tokens` suma los tokens de prompt de todas las preguntas; `usage.output_tokens` es siempre 0.
- Soporte de contexto largo por pregunta: hasta 262.144 tokens, siempre que el prompt quepa en un único batch (`--ubatch-size`).
- No soporta generación de texto libre, tool calling, agentes, visión ni audio: es un modelo exclusivamente de decisión.

## Casos de uso

- Enrutamiento de intención en atención al cliente: el modelo recibe el mensaje del cliente como `state` y una pregunta `choice` con las intenciones posibles (reembolso, sustitución, envío); devuelve la opción más probable con probabilidades y confianza, lo que permite dirigir el ticket al flujo adecuado sin generar texto.
- Triaje de urgencia en tickets de soporte: una pregunta `score` con niveles ordenados (baja, media, alta) devuelve el índice esperado y la distribución de probabilidad, útil para priorizar colas de trabajo de forma reproducible.
- Moderación y filtros binarios: una pregunta `noul` sobre el contenido permite obtener `P(true)` para decidir si un mensaje cumple una política concreta, con umbral configurable por el operador.
- Clasificación zero-shot de documentos: con hasta 255 opciones por pregunta y 256 preguntas por petición, se pueden evaluar múltiples criterios sobre un mismo texto en una sola llamada, por ejemplo categoría, sentimiento y presencia de datos sensibles.
- Extracción de señales estructuradas en pipelines de datos: al no generar texto y devolver siempre JSON con probabilidades, encaja en procesos ETL donde se necesita una salida tipada y determinista para auditar decisiones.
- Evaluación automática de respuestas: preguntas `score` con rúbricas ordenadas permiten puntuar salidas de otros modelos de forma consistente y repetible, aprovechando el determinismo del protocolo.
- Análisis de documentos largos: el límite de 262.144 tokens por pregunta permite clasificar contratos, informes o hilos completos sin truncar, siempre que el prompt quepa en un único batch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una suite de validación de 55 fixtures que cubre recuentos de tokens, contabilidad de uso, argmax de `choice`/`score`, leyendas tipadas exactas, tolerancias de probabilidad y comprobaciones de repetición determinista, pero no se proporcionan métricas numéricas de rendimiento ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,43 GB para los artefactos BF16 y F16 (8.427.005.792 bytes) y aproximadamente 5,43 GB para el artefacto de producción `Q8_0-gdn-f16` (5.432.420.192 bytes), más el overhead de contexto y del servidor llama.cpp.
- GPU recomendadas: no se especifican en la documentación. Por tamaño de pesos, el artefacto Q8_0-gdn-f16 entra en GPUs consumer con 8 GB o más de VRAM; los artefactos BF16/F16 requieren al menos 12 GB para dejar margen al contexto.
- Cabe en GPU consumer: sí, con el artefacto Q8_0-gdn-f16 en tarjetas de 8 GB o superiores; los artefactos de referencia BF16/F16 necesitan tarjetas de 12 GB o más.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con soporte de modelo de decisión LemonJev y del endpoint `/v1/systemone`. El ejemplo de lanzamiento usa `-ngl 99 -c 8192 -b 8192 -ub 8192 --parallel 1 --timeout 120 --no-cache-prompt --cache-ram 0 --metrics --no-ui --no-slots`.
- Latencia y throughput estimados: no disponibles. Cada pregunta se evalúa en un único forward pass no causal y debe caber en un solo batch (`--ubatch-size`), lo que condiciona la latencia según la longitud del prompt.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de LemonJev 4B ni de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa. A nivel estructural, el modelo se diferencia de los LLM generativos de tamaño similar en que no produce texto libre y expone un protocolo de decisión tipado (`choice`, `score`, `noul`) con salidas deterministas.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonJev 4B (GGUF) | No disponible (nombre indica 4B) | Hasta 262.144 tokens por pregunta | Clasificación zero-shot y decisión estructurada | Apache-2.0 (pesos) y MIT (protocolo) | GGUF en Hugging Face |
| inclusionAI/LemonDecider-4B-preview | No disponible | No disponible | Modelo base de decisión | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es exclusivamente de decisión: no genera texto y no debe consultarse mediante chat completions, sino a través de `POST /v1/systemone`.
- Solo soporta inglés; el rendimiento en otros idiomas no está documentado.
- Las cuantizaciones estándar Q8_0, Q4_K_M, Q5_K_M y Q4_0 fallan las puertas de identidad de decisión (regresión de rango, argmax y lado `noul`), por lo que solo deben usarse los artefactos distribuidos, en particular `Q8_0-gdn-f16` en producción.
- Requiere una build de llama.cpp con soporte específico de modelo de decisión LemonJev y del endpoint `/v1/systemone`; las builds estándar no son suficientes.
- Los prompts de más de 262.144 tokens por pregunta se rechazan en lugar de truncarse, y cada prompt debe caber en un único batch (`--ubatch-size`).
- Los valores de confianza no están garantizados como calibrados para datos del usuario; deben validarse antes de usarlos como umbrales en producción.
- Las respuestas dentro de una misma petición son independientes entre sí: no hay razonamiento encadenado entre preguntas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.
- Riesgo de sesgo y alucinación: no hay información publicada sobre sesgos conocidos; al ser un clasificador, los errores se manifiestan como probabilidades mal calibradas o argmax incorrectos, no como texto inventado.
- Restricciones de licencia: Apache-2.0 para los pesos y MIT para las porciones del protocolo de decisión; deben revisarse `LICENSE`, `LICENSE.code` y `NOTICE` antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spacebeam/LemonJev-4B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Repositorio llama.cpp (soporte de LemonJev y `/v1/systemone`): no disponible en la información proporcionada
