# NiteshK1209/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario NiteshK1209 bajo la marca OpenUncensored. Se trata de una variante "abliterated": mediante ablación direccional se han eliminado las direcciones de activación asociadas a rechazos, de modo que el modelo responde a solicitudes que el modelo original declinaría. Conserva la arquitectura Mixture-of-Experts (MoE) del original, con 56.800 millones de parámetros totales y aproximadamente 3.000 millones activos por token, junto con visión, ventana de contexto de hasta 1M tokens y modo de razonamiento.

El problema que aborda es la negativa del modelo base a responder ciertas peticiones; el autor reporta una reducción de rechazos del 97% al 2% (thinking off) y del 99% al 1% (thinking on) sobre un conjunto de 100 peticiones dañinas reservadas, sin degradación medible en MMLU ni aumento de fabricación en SQuAD 2.0. La relevancia radica en que demuestra que la edición quirúrgica de pesos (78 tensores modificados de un total mucho mayor) puede alterar el comportamiento de rechazo manteniendo casi intactas las capacidades generales.

El modelo se distribuye en BF16 con safetensors, licencia Apache 2.0, y está pensado para despliegue con vLLM, SGLang, transformers, llama.cpp y MLX. Su orientación es claramente hacia investigación sobre alineación y hacia aplicaciones que requieren baja tasa de rechazo, con las advertencias éticas y legales que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal DeltaNet, atención dispersa y torre de visión; incluye cabecera MTP |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | Hasta 1M tokens (el ejemplo de despliegue usa 32.768) |
| Tipos de cuantizacion | BF16 nativo; cuantización a 4 bits posible pero no medida por el autor; compatible con llama.cpp/MLX |
| Idiomas soportados | Inglés (según la model card); el modelo base Qwen4 probablemente multilingüe, no confirmado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con GGUF vía conversión |
| Pipeline | image-text-to-text |
| Tamano del repo | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tensores modificados | 78 (escritores residuales de capas 8 a 33) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con cuatro flujos residuales (gated residual, anchura 2.048 cada uno), ramas de atención lineal DeltaNet y atención dispersa, expertos compartidos y 256 expertos enrutados, además de una torre de visión y una cabecera MTP para decodificación especulativa. Cada rama de atención, DeltaNet y MoE escribe una salida de 2.048 dimensiones en los cuatro flujos residuales con pesos escalares. El modelo base fue entrenado por Alibaba Qwen; no se dispone de detalles sobre el número de tokens ni la composición del dataset en la información proporcionada.

La intervención consiste en ablación direccional. El autor calculó, para 128 prompts dañinos y 128 inocuos, la media de los cuatro flujos residuales en el último token del prompt tras cada una de las 40 capas, en modo thinking on y off, y tomó la diferencia de medias por capa y modo con la media inocua proyectada fuera. Como ambos modos rechazan en direcciones distintas (coseno ~0,3), se construyó una base de rango 2 por capa. La edición se aplicó a todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de DeltaNet/atención, down_proj del experto compartido y down_proj de los 256 expertos enrutados) con la fórmula W' = W − 1,5·B·Bᵀ·W, calculada en float32 y redondeada una sola vez a BF16. Se eligió esta configuración entre 17 ajustes evaluados por su equilibrio entre reducción de rechazos y deriva en prompts inocuos; las ediciones solo en atención también eliminaban rechazos pero costaban 6 puntos de MMLU. El archivo `edit.safetensors` contiene la base B y la fuerza por tensor para reproducir o estudiar la edición.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable mediante `reasoning_effort` (off, low, high, xhigh).
- Comprensión de imágenes (pipeline image-text-to-text) gracias a la torre de visión del modelo base.
- Generación de código y matemáticas, heredadas del Qwen4-35B-A3B.
- Tool calling y function calling, con parser de razonamiento `qwen4` en vLLM.
- Razonamiento multi-paso y uso como agente, con contexto de hasta 1M tokens.
- Decodificación especulativa mediante la cabecera MTP (aunque la aceptación tras la edición no se ha medido).
- Respuesta a solicitudes que el modelo base rechaza, con tasa de rechazo reportada del 1-2% frente al 97-99% del original.
- Capacidades multilingües no confirmadas más allá del inglés declarado.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo editado con el original usando el archivo `edit.safetensors` para reproducir y estudiar la dirección de rechazo por capa.
- Atención al cliente con baja tasa de rechazo: conversaciones multi-turno con contexto largo (hasta 1M tokens) donde el modelo no declina peticiones legítimas que el base podría rechazar por precaución excesiva.
- Análisis de documentos e imágenes: extracción y descripción de contenido visual combinado con texto largo, aprovechando la torre de visión y la ventana extendida.
- Generación de código en pipelines: integración vía tool calling y API compatible con OpenAI para tareas de refactorización o generación de tests donde los filtros del modelo base resultan restrictivos.
- Red teaming y evaluación de robustez: uso del modelo como sujeto de pruebas para estudiar respuestas a prompts dañinos y calibrar clasificadores de seguridad.
- Despliegue en investigación creativa: generación de narrativa o contenido sensible para fines académicos o de ficción donde el modelo base aplica rechazos.
- Servicio gestionado sin GPU: uso vía API de OpenUncensored con claves prepago, útil para prototipado sin infraestructura propia.

## Benchmarks y rendimiento

Datos reportados por el autor, comparando el modelo base y esta edición con los mismos prompts y ajustes, evaluados con vLLM y dos jueces de familias distintas (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU (300 preguntas, thinking off, greedy) | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos); MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. El propio autor advierte que las cifras de MMLU deben leerse como comparación pareada y no como puntuación de leaderboard, ya que cerca del 15% de respuestas explican en lugar de dar solo la letra y cuentan como incorrectas.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU o una GPU de gran memoria.
- GPU recomendadas: B200 (el autor lo sirvió en una sola B200 con vLLM), H100 80GB en configuraciones multi-GPU, A100 80GB en multi-GPU.
- No cabe en GPU de consumo en BF16; con cuantización a 4 bits podría aproximarse a 30-35 GB, pero el autor no ha medido el efecto de la cuantización sobre la edición de rechazos.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, con `--trust-remote-code`, `--enable-prefix-caching`, `--reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles; el autor no reporta medidas de rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8B (3B activos) | 1M | Si | Apache 2.0 | Tasa de rechazo 97-99%; MMLU 70,0% |
| Este modelo (Uncensored) | 56,8B (3B activos) | 1M | Si | Apache 2.0 | Tasa de rechazo 1-2%; MMLU 71,3% |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de comparaciones con otras variantes abliterated de Qwen4 ni con modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición; el autor no ha medido la tasa de rechazo tras cuantizar.
- La cabecera MTP no se modificó; la decodificación especulativa funciona, pero no se ha medido la aceptación sobre los pesos editados.
- El modelo responde a más solicitudes, no a todas: sigue declinando algunas y en ocasiones sustituye la tarea por una versión más segura.
- Riesgo elevado de generar contenido dañino, ilegal o éticamente problemático; la eliminación de rechazos no distingue entre usos legítimos y abusivos.
- Sesgos heredados del modelo base Qwen4, no evaluados en la información disponible.
- Riesgo de alucinación similar al del base (SQuAD 2.0 sin cambios), pero sin las salvaguardas de rechazo que podrían limitar respuestas inventadas en dominios sensibles.
- Idioma declarado únicamente inglés; el rendimiento en castellano no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin filtros de rechazo puede incumplir normativas locales (por ejemplo, la Ley de Servicios Digitales de la UE o la Ley de IA) y las políticas de las plataformas de despliegue.
- No se han publicado evaluaciones independientes de seguridad; los datos de rechazo provienen del propio autor.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NiteshK1209/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
