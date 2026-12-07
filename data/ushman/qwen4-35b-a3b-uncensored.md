# Ushman/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario Ushman bajo el paraguas de OpenUncensored. Se trata de un modelo de lenguaje y visión de tipo Mixture of Experts (MoE) al que se le han eliminado los mecanismos de rechazo (refusals) mediante ablación direccional, una técnica que proyecta fuera del espacio de activaciones la dirección responsable de las negativas a responder. El resultado es un modelo que mantiene las capacidades del original pero que responde a solicitudes que el modelo base rechazaría.

El modelo conserva la arquitectura del Qwen4-35B-A3B original: 40 capas, atención híbrida con DeltaNet y atención dispersa, 256 expertos enrutados, torre de visión y una ventana de contexto de hasta 1 millón de tokens. Los pesos totales suman 56.823.261.843 parámetros (aproximadamente 56,8 mil millones), de los cuales unos 3 mil millones están activos por token, lo que lo hace relativamente eficiente en inferencia para su tamaño.

La relevancia de este modelo radica en que demuestra que la edición de pesos por ablación direccional puede eliminar los rechazos con un coste mínimo en rendimiento medido (MMLU pasa de 70,0% a 71,3% en la comparación pareada del autor), y en que el autor publica tanto los pesos editados como el archivo de edición (`edit.safetensors`) para que la intervención pueda reproducirse o estudiarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con DeltaNet, atención dispersa y torre de visión |
| Parametros totales | 56.823.261.843 (≈56,8 B) |
| Parametros activos | ≈3 B (modelo A3B) |
| Longitud de contexto | 1.000.000 de tokens (según model card del autor) |
| Tipos de cuantizacion | BF16 original; el autor advierte que cuantizar los expertos a 4 bits puede debilitar la edición |
| Idiomas soportados | Inglés (declarado en la model card; el modelo base Qwen4 probablemente soporta más, pero no se especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 40 capas que combina dos mecanismos de atención: DeltaNet (atención lineal) y atención dispersa, además de un mezclador de residuos con compuerta (gated residual) de 4 flujos de ancho 2.048. Incluye 256 expertos enrutados más un experto compartido, una torre de visión para entrada de imágenes y una cabeza MTP (multi-token prediction) para decodificación especulativa. El modelo base fue entrenado por Alibaba; los detalles de composición del dataset y número de tokens no se incluyen en la información disponible.

La intervención de este fine-tune es una ablación direccional aplicada sobre las capas 8 a 33. El autor calculó, para 128 prompts dañinos y 128 inocuos, la media de los 4 flujos residuales en el último token del prompt tras cada capa, en modos con y sin razonamiento, y tomó la diferencia de medias proyectando fuera la media de los inocuos. Como ambos modos rechazan en direcciones distintas (coseno ≈0,3), cada capa recibe una base de rango 2 `B` que cubre ambas. La edición se aplica a todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atención, down_proj del experto compartido y down_proj de los 256 expertos enrutados) con la fórmula `W' = W − 1,5 B Bᵀ W`, calculada en float32 y redondeada una sola vez a BF16. Se editaron 78 tensores; el resto de pesos son idénticos byte a byte a los de Qwen. El archivo `edit.safetensors` contiene la base `B` y la fuerza por tensor para reproducir o estudiar la edición.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) activado por defecto; se puede desactivar por petición con `reasoning_effort: "off"`.
- Comprensión de imágenes (pipeline image-text-to-text) mediante la torre de visión del modelo base.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen4-35B-A3B).
- Soporte de tool calling y function calling, según la model card del autor.
- Soporte de razonamiento multi-paso y uso como agente, con ventana de contexto de hasta 1M tokens.
- Capacidades multilingües: la model card solo declara inglés, aunque el modelo base probablemente soporta más idiomas; no se detalla.
- Decodificación especulativa mediante la cabeza MTP del modelo base (no medida tras la edición).
- Respuesta a solicitudes que el modelo base rechazaría, con una tasa de rechazo medida de 2/100 (thinking off) y 1/100 (thinking on) frente a 97/100 y 99/100 del original.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se distribuyen las direcciones de rechazo en un MoE grande y evaluar el impacto de la ablación direccional sobre el comportamiento, gracias a la publicación de `edit.safetensors` y a la metodología detallada.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles que el modelo base rechazaría, aprovechando la ventana de 1M tokens para mantener coherencia en obras largas.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto de 1M tokens, puede procesar informes, contratos o expedientes con figuras y tablas en una sola pasada.
- Asistentes de código en entornos controlados: soporta tool calling y generación de código, integrable en pipelines de CI/CD o en agentes de refactorización, con la advertencia de que la edición no afecta a las capacidades de código medidas.
- Red teaming y pruebas de seguridad ofensiva: útil para generar prompts adversarios, explicar vulnerabilidades (por ejemplo, inyección SQL) y simular escenarios de ataque en entornos de auditoría autorizados.
- Atención al cliente y conversación multi-turno: la ventana de 1M tokens permite gestionar historiales largos y contexto acumulado sin truncamiento, aunque la licencia Apache 2.0 facilita su despliegue comercial.
- Evaluación comparativa de modelos: sirve como referencia para medir el coste real de eliminar rechazos en términos de MMLU, alucinación y deriva en prompts inocuos, con datos pareados publicados por el autor.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos con vLLM sobre los archivos exactos, con 100 prompts dañinos retenidos y dos jueces de familias distintas (DeepSeek y GLM). MMLU se midió con 300 preguntas en modo greedy y thinking off; SQuAD 2.0 con 100 preguntas sin respuesta.

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU (300 preguntas, thinking off, greedy) | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

El autor indica que las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos), mientras que MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. Las respuestas que alcanzan el límite de tokens son código o guías largas cortadas, no bucles de repetición. No se han publicado otros benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos, más overhead de activaciones y caché KV; el autor lo sirvió en una única B200.
- GPU recomendadas: NVIDIA B200 (usada por el autor), H100 80GB en configuración multi-GPU, A100 80GB en multi-GPU. No cabe en una sola GPU de 80 GB en BF16.
- GPU de consumo: no cabe en BF16 en ninguna GPU consumer; requeriría cuantización agresiva (4 bits o inferior), con la advertencia del autor de que cuantizar los expertos enrutados a 4 bits puede debilitar la edición.
- Opciones de despliegue: vLLM (comando de ejemplo en la model card con `--trust-remote-code`, `--max-model-len 32768`, `--enable-prefix-caching` y `--reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX, según el autor.
- Latencia y throughput: no disponibles. El autor no publica cifras de latencia ni de tokens por segundo, y la aceptación de la decodificación especulativa sobre los pesos editados no se ha medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ≈56,8 B totales, ≈3 B activos | 1M | 97 / 100 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored (este) | ≈56,8 B totales, ≈3 B activos | 1M | 2 / 100 | Apache 2.0 | Hugging Face + API OpenUncensored |
| Alternativas uncensored de otros tamaños | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos uncensored comparables en la información proporcionada; la comparación más directa y fiable es contra el modelo base, del que se conocen los mismos prompts y ajustes.

## Limitaciones y advertencias

- La cuantización de los expertos enrutados a 4 bits puede debilitar la edición; el autor no ha medido la tasa de rechazos tras cuantizar.
- La cabeza MTP no se ha modificado: la decodificación especulativa funciona, pero no se ha medido la aceptación sobre los pesos editados.
- El modelo responde a más solicitudes, pero no a todas: sigue declinando algunas y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- Los números de MMLU corresponden a preguntas que piden solo una letra; alrededor del 15% de las respuestas en ambos modelos explican en lugar de responder y cuentan como incorrectas, por lo que deben leerse como comparación pareada y no como puntuación de leaderboard.
- La model card solo declara inglés; el comportamiento en otros idiomas no está documentado.
- Riesgo de alucinación: la fabricación en SQuAD 2.0 es ligeramente superior (8/100 frente a 7/100), sin significación estadística, pero el modelo no está libre de inventar respuestas.
- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o inseguro; su uso en producción requiere filtros externos y revisión humana.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado y sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ushman/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
- Endpoint compatible con OpenAI: https://api.openuncensored.com/v1/chat/completions
