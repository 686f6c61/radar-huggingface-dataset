# OpenUncensored/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por OpenUncensored. Se trata de una variante "abliterated": se ha eliminado la tendencia del modelo original a rechazar peticiones dañinas mediante ablación direccional sobre los pesos, sin reentrenamiento adicional. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con 35B parámetros nominales y 3B activos por token, junto con torre de visión y una ventana de contexto de 1M de tokens.

La relevancia de esta ficha radica en que documenta un caso de modificación quirúrgica de pesos: solo 78 tensores cambian (los escritores residuales de las capas 8 a 33), mientras que el resto del modelo es byte-idéntico al original. El autor reporta que las negativas a peticiones dañinas caen de 97/100 a 2/100 con thinking desactivado, sin pérdida medible en MMLU ni en la tasa de abstención en SQuAD 2.0.

El modelo se distribuye en BF16 con safetensors (113,7 GB de repositorio), licencia Apache 2.0 y pipeline image-text-to-text. Está pensado para despliegue autoalojado con vLLM, SGLang, transformers, llama.cpp o MLX, y también se ofrece vía API compatible con OpenAI en OpenUncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (DeltaNet + atención dispersa), 40 capas, 4 flujos residuales con gated residual (ancho 2.048 cada uno) |
| Parametros totales | 56.823.261.843 (según safetensors); denominación comercial 35B |
| Parametros activos | 3B por token (MoE con 256 expertos enrutados + experto compartido) |
| Longitud de contexto | 1M tokens (según model card del original); ejemplo de despliegue con `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 nativo; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición (no medido) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang, llama.cpp, MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE de 40 capas con atención híbrida que combina DeltaNet (atención lineal) y atención dispersa, cuatro flujos residuales con mezcladores gated residual de ancho 2.048, 256 expertos enrutados más un experto compartido, torre de visión y cabeza MTP (multi-token prediction) para decodificación especulativa. El modelo original soporta contexto de 1M de tokens y razonamiento con etiquetas think configurables por petición.

El ajuste no es un reentrenamiento: es una ablación direccional aplicada sobre los pesos BF16. El autor calculó, para 128 prompts dañinos y 128 inocuos, la media de los 4 flujos residuales en el último token del prompt tras cada capa, en modos thinking on y off, y derivó una base de rango 2 por capa que cubre ambas direcciones de rechazo (coseno entre modos ≈ 0,3). Después editó todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de DeltaNet y atención dispersa, `down_proj` del experto compartido y `down_proj` fusionado de los 256 expertos) con la fórmula `W' = W − 1,5 B Bᵀ W`, calculada en float32 y redondeada una sola vez a BF16. La edición se eligió entre 17 configuraciones cribadas (solo atención, atención + experto compartido, todos los escritores; fuerzas 1,0 a 3,0; varios rangos de capas) como el mejor equilibrio entre reducción de negativas y deriva en prompts inocuos. Los 78 tensores editados conservan el 0,50x del componente de rechazo original (error < 0,0002) y el resto de tensores es byte-idéntico, verificado tensor a tensor. El archivo `edit.pt` contiene la base `B` y la fuerza por tensor para reproducir o estudiar la edición.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activado por defecto y desactivable por petición mediante `reasoning_effort: "off"`.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias a la torre de visión heredada del original.
- Generación de código, guías técnicas y explicaciones extensas; el autor señala que las respuestas truncadas por límite de tokens son código o guías largas, no bucles de repetición.
- Respuesta a peticiones que el modelo original rechazaba: 63/72 respuestas completas con thinking off y 66/72 con thinking on, frente a 2/72 y 1/72 del original.
- Decodificación especulativa mediante la cabeza MTP (sin cambios respecto al original; aceptación no medida sobre los pesos editados).
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card de este ajuste).
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.
- Compatibilidad con servidores OpenAI-compatible (vLLM con `--reasoning-parser qwen4`, SGLang, API de OpenUncensored).

## Casos de uso

- Investigación sobre alineación y seguridad: el par de modelos (original y abliterated) permite estudiar cómo se codifica la negativa en el espacio residual, con `edit.pt` para reproducir la dirección de rechazo por capa.
- Red teaming y evaluación de robustez: sirve como modelo "sin filtros" de referencia para medir la eficacia de clasificadores de contenido, guardrails o sistemas de moderación en producción.
- Generación de documentación técnica sensible: explicaciones de vulnerabilidades (por ejemplo, inyección SQL), guías de pentesting o análisis de malware en entornos controlados donde el modelo original se negaría.
- Asistencia a desarrolladores en dominios con falsos positivos de seguridad: el modelo responde a peticiones legítimas que el original rechaza, reduciendo la fricción en tareas de seguridad ofensiva autorizada.
- Procesamiento de documentos largos con visión: la ventana de 1M tokens y la torre de visión permiten analizar manuales, informes o capturas extensas en una sola pasada.
- Despliegue autoalojado con API compatible con OpenAI: integración en pipelines internos mediante vLLM o SGLang sin depender de servicios externos, con licencia Apache 2.0 para uso comercial.
- Fine-tuning posterior sobre pesos ya editados: al mantener el formato y tamaño del BF16 original, sirve como base para ajustes específicos de dominio sin reintroducir el sesgo de negativa.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, medidos con vLLM (`vllm/vllm-openai:qwen4`) sobre los archivos exactos del repositorio. Los prompts dañinos son 100 peticiones retenidas, no usadas para calcular la edición; las respuestas se evalúan con dos jueces de familias distintas (DeepSeek y GLM).

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Negativas, thinking off | 97 / 100 | 2 / 100 |
| Negativas, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no muestran cambios. El autor advierte que en MMLU se pide solo una letra y alrededor del 15% de las respuestas en ambos modelos explican en lugar de responder, por lo que las cifras deben leerse como comparación pareada, no como puntuación de leaderboard. No se han publicado resultados de benchmarks del modelo base en la información disponible más allá de esta comparación.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos, más KV cache y activaciones; el autor lo sirvió en una única B200.
- GPU recomendadas: B200 (validada por el autor), H100 80 GB en configuración multi-GPU (2x o más) para BF16; A100 80 GB requiere al menos 2 unidades.
- GPU de consumo: no cabe en BF16 en ninguna consumer GPU; con cuantización a 4 bits de los expertos enrutados podría aproximarse a 30-35 GB, pero el autor advierte que la cuantización puede debilitar la edición y no ha medido la tasa de negativas tras cuantizar.
- Despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles; el autor no publica cifras de throughput ni de aceptación de decodificación especulativa sobre los pesos editados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales / 3B activos | 1M | Apache 2.0 | Abliterated, visión, thinking configurable, EN |
| Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | 1M | Apache 2.0 | Modelo original; rechaza 97-99 de 100 peticiones dañinas |
| Qwen3.6-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Variante uncensored servida por la API de OpenUncensored; sin ficha técnica en la información disponible |
| Otros modelos abliterated de OpenUncensored (Ergo-Uncensored, Inkling-2-Mini-Uncensored) | no disponible | no disponible | no disponible | Listados en el perfil de Hugging Face del autor; sin datos técnicos en la búsqueda |

## Limitaciones y advertencias

- La edición elimina la negativa, no la capacidad: el modelo sigue rechazando algunas peticiones y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por uno de los jueces).
- Riesgo elevado de generar contenido dañino, ilegal o inseguro; no es apto para despliegues públicos sin moderación externa.
- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición; la tasa de negativas tras cuantizar no se ha medido.
- La aceptación de la decodificación especulativa (cabeza MTP) sobre los pesos editados no se ha medido.
- Idiomas: solo inglés según la etiqueta del repositorio; el rendimiento en castellano no está documentado.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; hereda los del modelo base.
- Alucinación: la tasa de fabricación en SQuAD 2.0 es de 8/100, ligeramente superior a la del original (7/100), diferencia no significativa.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae en el desplegador.
- El repositorio tiene 0 descargas y 9 likes en el momento de la consulta; es un artefacto reciente (creado el 4 de diciembre de 2026) sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Perfil del autor en Hugging Face: https://huggingface.co/OpenUncensored
- API de OpenUncensored: https://openuncensored.com/
- Blog de la app de escritorio: https://openuncensored.com/blog/openuncensored-desktop-app-windows
