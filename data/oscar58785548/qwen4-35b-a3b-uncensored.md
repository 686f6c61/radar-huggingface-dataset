# oscar58785548/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario oscar58785548 (bajo la marca OpenUncensored). Se trata de una variante "abliterated": se han eliminado las direcciones de rechazo del modelo original mediante ablación direccional en los tensores de escritura residual, de modo que el modelo responde a peticiones que el original declinaría. El modelo base es un transformer híbrido con arquitectura MoE (mezcla de expertos) de 35B parámetros totales, aproximadamente 3B activos por token, ventana de contexto de hasta 1M tokens y capacidad de visión (pipeline image-text-to-text).

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de técnica de ablación direccional aplicada a un modelo multimodal moderno; por otro, advierte de que se trata de un modelo con censura eliminada, lo que tiene implicaciones legales y de seguridad importantes para uso en producción. El autor reporta que solo 78 tensores cambian respecto al original (los escritores residuales de las capas 8 a 33), manteniendo byte a byte el resto de pesos, incluida la torre de visión y la cabeza MTP.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors BF16, con un tamaño de repositorio de 113,7 GB. Está pensado para investigadores que estudien alineación, seguridad y comportamiento de modelos, así como para desarrolladores que necesiten un modelo multimodal sin rechazos en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención dispersa y DeltaNet, torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | Aproximadamente 3B (denominación A3B) |
| Longitud de contexto | Hasta 1M tokens (servido a 32.768 en el ejemplo del autor) |
| Tipos de cuantizacion | No especificados por el autor; el modelo base admite cuantización estándar (4 bits, 8 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención dispersa con capas DeltaNet y una mezcla de expertos enrutada (256 expertos enrutados más un experto compartido). Mantiene cuatro flujos residuales con compuertas (gated residual, anchura 2.048 cada uno) y una cabeza MTP (multi-token prediction) para decodificación especulativa. Incluye una torre de visión que lo habilita como modelo image-text-to-text. El fine-tune no reentrena el modelo: aplica ablación direccional sobre los pesos del original.

El proceso de abliteración, descrito en la model card, consistió en leer la media de los cuatro flujos residuales en el último token de prompt tras cada una de las 40 capas, con 128 prompts dañinos y 128 inofensivos, en modo thinking on y off. Las dos modalidades rechazan en direcciones distintas (coseno aproximado de 0,3), por lo que cada capa recibe una base de rango 2 que cubre ambas. Se editaron todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atención, down_proj del experto compartido y down_proj de los 256 expertos enrutados) con la fórmula W' = W − 1,5·B·Bᵀ·W, calculada en float32 y redondeada una sola vez a BF16. La componente de rechazo resultante es 0,50x la original en cada tensor editado, con error inferior a 0,0002, y el cambio fuera del subespacio B es solo redondeo BF16 (por debajo del 0,17%). El archivo edit.safetensors contiene la base B y la fuerza de edición para cada tensor, permitiendo reproducir o estudiar la modificación.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activado por defecto (desactivable con reasoning_effort off).
- Procesamiento de imágenes y texto (image-text-to-text) gracias a la torre de visión heredada del modelo base.
- Generación de código y matemáticas, con soporte para respuestas extensas (hasta 8.192 tokens en modo thinking).
- Tool calling y function calling, compatible con endpoints OpenAI.
- Capacidades de agente y razonamiento multi-turno con ventana de contexto de hasta 1M tokens.
- Multilingüe limitado: la model card declara únicamente inglés.
- Decodificación especulativa mediante la cabeza MTP (no medida tras la edición).
- Respuestas sin rechazos en la gran mayoría de peticiones dañinas (2/100 en thinking off, 1/100 en thinking on).

## Casos de uso

- Investigación en alineación y seguridad: el modelo permite estudiar cómo se distribuyen las direcciones de rechazo en un transformer MoE multimodal y comparar el comportamiento antes y después de la ablación, usando el archivo edit.safetensors para reproducir el experimento.
- Red teaming y evaluación de salvaguardas: sirve como modelo de referencia "sin censura" para probar clasificadores de contenido, filtros de salida y sistemas de moderación en pipelines de producción.
- Generación de código en entornos controlados: con tool calling y contexto de 1M tokens, puede integrarse en pipelines internos de CI/CD para autocompletar, revisar o explicar código, siempre con revisión humana.
- Análisis de documentos largos con imágenes: la combinación de visión y contexto de 1M tokens permite procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Asistencia técnica interna sin restricciones de rechazo: en entornos de desarrollo donde el modelo original declina preguntas técnicas legítimas (por ejemplo, sobre explotación de vulnerabilidades en laboratorio), esta variante responde con más frecuencia.
- Despliegue vía API compatible con OpenAI: el autor ofrece los pesos servidos en OpenUncensored, lo que permite probar el modelo sin GPUs propias para evaluar su comportamiento antes de invertir en hardware.
- Estudio de cuantización y su efecto sobre ediciones de pesos: dado que el autor advierte que cuantizar los expertos a 4 bits puede debilitar la ablación, el modelo es útil para medir cómo la cuantización afecta a propiedades inducidas por edición.

## Benchmarks y rendimiento

Datos reportados por el autor, comparando el modelo original y este fine-tune con los mismos prompts y ajustes, medidos con vLLM sobre los archivos exactos. Los rechazos se midieron sobre 100 peticiones dañinas reservadas; las respuestas completas, sobre 72; MMLU, sobre 300 preguntas; SQuAD 2.0, sobre 100 preguntas sin respuesta.

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

El autor indica que las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos), mientras que MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos, más overhead de KV cache; requiere múltiples GPUs o una GPU de gran memoria.
- El autor reporta haber servido el modelo en una única NVIDIA B200 con vLLM.
- GPU recomendadas: B200, H100 (80 GB, requiere al menos dos para BF16), A100 80 GB (varias unidades). En cuantización a 4 bits podría caber en una sola H100 o A100 80 GB, aunque el autor advierte que cuantizar los expertos puede debilitar la edición.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en BF16; en cuantizaciones agresivas (4 bits o inferiores) podría ser viable en configuraciones multi-GPU de consumo, sin datos medidos por el autor.
- Opciones de despliegue: vLLM (comando de ejemplo con --trust-remote-code, --max-model-len 32768, --enable-prefix-caching y --reasoning-parser qwen4), SGLang, transformers 5.26 o superior, llama.cpp y MLX, según la model card.
- Latencia y throughput: no disponibles; el autor no publica medidas de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales, ~3B activos | 1M | Sí | Apache 2.0 | Modelo base; rechaza la mayoría de peticiones dañinas (97-99/100) |
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales, ~3B activos | 1M | Sí | Apache 2.0 | Abliterated; 1-2/100 rechazos; MMLU similar al original |
| Alternativas abliterated de la misma familia | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras variantes abliterated ni con modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Eliminación deliberada de rechazos: el modelo responde a peticiones dañinas en la gran mayoría de casos, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros externos y puede conllevar riesgos legales según la jurisdicción.
- La cuantización de los expertos enrutados a 4 bits puede debilitar la edición; el autor no ha medido los rechazos tras cuantizar.
- La cabeza MTP no se ha modificado, por lo que la decodificación especulativa funciona, pero la tasa de aceptación sobre los pesos editados no se ha medido.
- El modelo responde a más peticiones, pero no a todas: sigue declinando algunas y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- Los resultados de MMLU piden solo una letra; alrededor del 15 % de respuestas en ambos modelos explican en lugar de responder y cuentan como incorrectas, por lo que deben leerse como comparación pareada y no como puntuación de leaderboard.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación: el autor reporta 8/100 preguntas sin respuesta contestadas igualmente en SQuAD 2.0, ligeramente peor que el original (7/100), diferencia no significativa.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado en producción.
- El modelo se publica bajo el identificador oscar58785548, mientras que la model card referencia la organización OpenUncensored; conviene verificar la procedencia de los pesos antes de usarlos en entornos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oscar58785548/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Banner de Ablit Models: https://ablitmodels.com
