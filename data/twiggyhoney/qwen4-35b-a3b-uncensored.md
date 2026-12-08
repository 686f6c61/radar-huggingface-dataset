# twiggyhoney/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario twiggyhoney bajo el paraguas del servicio OpenUncensored. Se trata de una variante "abliterated": se han eliminado las direcciones de rechazo (refusals) mediante ablación direccional sobre los pesos originales, manteniendo intacta la arquitectura, el tokenizador, la torre de visión y el resto de componentes del modelo base. El objetivo es obtener un modelo que responda a peticiones que el original declina, sin reentrenar ni alterar el comportamiento general.

El modelo base es un transformer de mezcla de expertos (MoE) con 35B de parámetros nominales (56.800 millones reales según los safetensors), 3B activos por token, ventana de contexto de hasta 1M tokens y capacidad de entrada de imagen. La edición afecta únicamente a 78 tensores (los escritores residuales de las capas 8 a 33), lo que permite conservar el rendimiento del original en tareas estándar mientras se reduce drásticamente la tasa de rechazos.

Es relevante para investigadores que estudian alineación, seguridad y técnicas de ablación, así como para desarrolladores que necesitan un modelo multimodal de contexto largo sin restricciones de contenido, siempre asumiendo los riesgos legales y éticos asociados. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención dispersa + DeltaNet) con torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (aproximado, según denominación A3B) |
| Longitud de contexto | Hasta 1M tokens (servido a 32.768 en el ejemplo de vLLM) |
| Tipos de cuantizacion | BF16 original; cuantización a 4 bits posible pero no medida tras la edición |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con 40 capas que combina atención dispersa y capas DeltaNet, cuatro flujos residuales con compuertas (gated residual, anchura 2.048 cada uno), 256 expertos enrutados más un experto compartido, torre de visión para entrada image-text-to-text y una cabeza MTP (multi-token prediction) para decodificación especulativa. No hay reentrenamiento: el ajuste consiste en una ablación direccional calculada en float32 y redondeada una sola vez a BF16.

El procedimiento de edición se basó en extraer las direcciones de rechazo a partir de 128 prompts dañinos y 128 inofensivos, con thinking activado y desactivado, tomando la diferencia de medias por capa con la media inofensiva proyectada fuera. Se identificaron dos direcciones (coseno aproximado de 0,3 entre modos) y se construyó una base de rango 2 por capa. La edición se aplicó como W' = W − 1,5·B·Bᵀ·W sobre los escritores residuales de las capas 8 a 33 (proyecciones de salida de atención, down_proj del experto compartido y down_proj de los 256 expertos enrutados), seleccionada entre 17 configuraciones evaluadas. El componente de rechazo resultante es 0,50× el original y el cambio fuera de la base B es solo redondeo BF16 (inferior al 0,17%). Los tensores no editados son idénticos byte a byte.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activable o desactivable por petición.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión.
- Generación de código y matemáticas, heredadas del modelo base.
- Tool calling y function calling, compatible con el parser de razonamiento qwen4 en vLLM.
- Capacidades de agente y razonamiento multi-paso con contexto de hasta 1M tokens.
- Decodificación especulativa mediante la cabeza MTP (sin medir la tasa de aceptación tras la edición).
- Respuestas a peticiones que el modelo original rechaza, con reducción de rechazos de 97/100 a 2/100 (thinking off) y de 99/100 a 1/100 (thinking on).
- Multilingüe limitado: la model card declara únicamente inglés.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo la ablación direccional afecta a la tasa de rechazos y al comportamiento general, con un conjunto de tensores editados documentado y reaplicable mediante `edit.safetensors`.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación y clasificadores de contenido frente a un modelo que responde a peticiones dañinas.
- Generación de documentación técnica sensible: explicaciones de vulnerabilidades (por ejemplo, inyección SQL) que el modelo original declinaría, en entornos controlados de formación en ciberseguridad.
- Análisis de imágenes con contexto largo: al conservar la torre de visión y la ventana de 1M tokens, puede procesar documentos escaneados extensos o múltiples imágenes con texto asociado.
- Asistencia en pipelines de agentes: con tool calling y contexto largo, puede integrarse en flujos multi-paso donde se requiera menor tasa de rechazo, como automatización de tareas de redacción o análisis.
- Despliegue vía API compatible con OpenAI: el servicio OpenUncensored expone estos pesos exactos, lo que permite prototipar sin GPU propia usando claves prepago.
- Estudio de cuantización post-ablación: comparar el comportamiento del modelo en BF16 frente a 4 bits para medir si la edición se degrada, tal como advierte la model card.

## Benchmarks y rendimiento

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. Los jueces son dos modelos de familias distintas (DeepSeek y GLM). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos, más caché KV y activaciones; se recomienda al menos 140-160 GB para contexto moderado.
- GPU recomendadas: una B200 (usada por el autor con vLLM), H100 80 GB en configuración multi-GPU, o A100 80 GB × 2.
- No cabe en GPU de consumo en BF16; en cuantización 4 bits podría aproximarse a 30-35 GB, aunque la model card advierte que cuantizar los expertos editados puede debilitar la ablación y no se ha medido.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX, con el mismo soporte que el modelo original.
- Ejemplo de servicio: `vllm serve ... --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | 1M | 97 / 100 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored | 56,8B totales / 3B activos | 1M | 2 / 100 | Apache 2.0 | Hugging Face y API OpenUncensored |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- La edición elimina rechazos, pero no garantiza respuestas correctas ni seguras: el modelo sigue declinando algunas peticiones y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- Riesgo elevado de usos dañinos: al responder a peticiones que el original rechaza, puede facilitar contenido ilegal o peligroso; el uso comercial debe evaluarse legalmente según jurisdicción.
- La cuantización a 4 bits de los expertos enrutados editados puede debilitar la ablación; no se ha medido la tasa de rechazos tras cuantizar.
- La cabeza MTP no se ha editado; la decodificación especulativa funciona, pero no se ha medido la tasa de aceptación en los pesos editados.
- Idiomas: solo se declara inglés, lo que limita su uso en castellano u otras lenguas.
- MMLU se midió pidiendo solo una letra; cerca del 15 % de respuestas en ambos modelos explican en lugar de responder y cuentan como incorrectas, por lo que las cifras deben leerse como comparación pareada, no como puntuación de leaderboard.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base, no evaluados aquí.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador la responsabilidad sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twiggyhoney/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
