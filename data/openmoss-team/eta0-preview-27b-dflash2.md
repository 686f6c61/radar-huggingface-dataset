# OpenMOSS-Team/ETA0-preview-27B-DFlash2

## Resumen

ETA0-preview-27B-DFlash2 es un modelo borrador (*draft model*) de decodificación especulativa publicado por OpenMOSS-Team, diseñado para acompañar al modelo objetivo ETA0-preview-27B en un runtime de servicio compatible con DFlash2. No es un modelo generativo autónomo: es un artefacto auxiliar que propone tokens candidatos que el modelo objetivo verifica, con el fin de acelerar la inferencia sin alterar la distribución de salida en el caso ideal.

El borrador deriva de `incoai/Qwen3.8-27B-DFlash2` (revisión `015e7956`), adaptado originalmente contra un objetivo *fullmix step2500* congelado y reutilizado después con el objetivo *theme4 step6000* publicado como ETA0-preview-27B. Contiene aproximadamente 1.924 millones de parámetros en BF16, cinco capas de borrador y un tamaño de bloque de ocho, con una configuración evaluada de siete tokens especulativos.

Su relevancia es doble: por un lado, documenta una técnica de aceleración (decodificación especulativa con verificación por bloque) aplicada a un modelo de 27B; por otro, la propia model card advierte de una limitación de validación histórica: la comprobación de igualdad estricta de salida frente a decodificación ordinaria falló a 32K y 128K de contexto, por lo que la equivalencia exacta no está garantizada fuera del entorno evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (modelo borrador para decodificación especulativa sobre transformer Qwen3) |
| Parametros totales | 1.924.404.480 (~1,924B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; validación realizada a 32K y 128K con fallo de igualdad estricta |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (los activos de tokenizador y procesador los aporta el modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un único archivo, ~3,85 GB) |

## Arquitectura y entrenamiento

El artefacto implementa un borrador DFlash2 con cinco capas y un tamaño de bloque de ocho, acoplado a un objetivo de 64 capas. La configuración evaluada emplea `method: dflash` con `num_speculative_tokens: 7`, y el objetivo se sirvió en BF16 con paralelismo tensorial de dos. El borrador se adaptó a partir de `incoai/Qwen3.8-27B-DFlash2` contra un objetivo *fullmix step2500* congelado, y posteriormente se reutilizó con el objetivo *theme4 step6000* (ETA0-preview-27B). Los pesos y la configuración de servicio reparada se conservan exactamente del artefacto evaluado; no se trata de un borrador entrenado específicamente para el paso 6000.

No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La adaptación modifica los pesos originales; el tokenizador y los activos de procesador no se incluyen en este repositorio y deben tomarse del modelo objetivo.

## Capacidades

- Decodificación especulativa: propone tokens candidatos por bloque (tamaño de bloque 8) que el modelo objetivo verifica, con siete tokens especulativos en la configuración evaluada.
- Aceleración de inferencia: pensado para reducir la latencia por token del objetivo ETA0-preview-27B en runtimes DFlash2 compatibles.
- Integración como artefacto auxiliar: requiere carga conjunta con el modelo objetivo; no funciona de forma independiente.
- Generación de texto, razonamiento, código, matemáticas o visión: no disponible como capacidad propia, ya que la salida final la produce el modelo objetivo.
- Tool calling / function calling: no disponible (depende del objetivo).
- Soporte de agentes y razonamiento multi-paso: no disponible (depende del objetivo).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Servicio de inferencia de baja latencia sobre ETA0-preview-27B: desplegar el borrador junto al objetivo en un runtime DFlash2 para reducir el coste por token en cargas interactivas, aceptando la validación de equivalencia en el rango de contexto utilizado.
- Evaluación de decodificación especulativa en investigación: usar el artefacto como referencia reproducible de una configuración DFlash2 concreta (5 capas de borrador, bloque 8, 7 tokens especulativos) para comparar tasas de aceptación y ganancias de throughput.
- Despliegue con paralelismo tensorial en dos GPUs: reproducir la configuración evaluada (objetivo en BF16, TP=2) como punto de partida para benchmarks internos de latencia.
- Pruebas de regresión de runtimes de servicio: validar que un runtime DFlash2 candidato reproduce el comportamiento del artefacto evaluado antes de promoverlo a producción.
- Investigación sobre degradación en contexto largo: analizar por qué la igualdad estricta de salida falla a 32K y 128K y caracterizar el impacto en tareas de contexto extendido.
- Prototipado de pipelines de generación asistida: integrar el par borrador-objetivo en entornos de desarrollo para medir el ahorro de latencia antes de invertir en infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente registra una comprobación de humo codiciosa en contexto corto superada, y el fallo de igualdad estricta de salida frente a decodificación ordinaria a 32K y 128K de contexto, tanto para el borrador público como para el adaptado en esa configuración.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 3,85 GB en BF16 (tamaño del archivo safetensors); requiere además la memoria del modelo objetivo ETA0-preview-27B, que no se detalla en la información disponible.
- Configuración evaluada: objetivo en BF16 con paralelismo tensorial de dos, es decir, al menos dos GPUs para reproducir el entorno de referencia.
- GPU recomendadas: no disponible de forma explícita; la configuración TP=2 sugiere GPUs de centro de datos (A100, H100 o similares) para alojar el objetivo de 27B en BF16.
- ¿Cabe en GPU de consumo? El borrador por sí solo sí (unos 3,85 GB), pero el par completo borrador-objetivo no está documentado para GPUs de consumo.
- Opciones de despliegue: runtime compatible con DFlash2; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-preview-27B-DFlash2 (este) | Borrador de decodificación especulativa DFlash2 | ~1,924B | no disponible | Apache 2.0 | Hugging Face (62 descargas, 2 likes) |
| incoai/Qwen3.8-27B-DFlash2 | Borrador DFlash2 de origen | no disponible | no disponible | no disponible | Hugging Face |
| ETA0-preview-27B | Modelo objetivo (Qwen3, 64 capas) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: debe cargarse junto al objetivo ETA0-preview-27B en un runtime DFlash2 compatible; no incluye tokenizador ni procesador.
- Equivalencia de decodificación no garantizada: la igualdad estricta de salida frente a decodificación ordinaria falló a 32K y 128K de contexto en la validación histórica, tanto para el borrador público como para el adaptado. Es imprescindible validar el runtime y las longitudes de contexto concretas de cada aplicación.
- Desajuste de entrenamiento: el borrador se adaptó contra un objetivo *fullmix step2500* y se reutiliza con el objetivo *theme4 step6000*; no es un borrador entrenado específicamente para el paso 6000.
- Pesos modificados: la adaptación altera los pesos originales, por lo que el comportamiento puede diferir del borrador upstream.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluable de forma independiente; la salida final la determina el modelo objetivo.
- Limitaciones de idioma: no disponible.
- Licencia: Apache 2.0, que permite uso comercial; el repositorio incluye el texto de la licencia upstream. Verificar las condiciones del modelo objetivo antes de un despliegue en producción.
- Madurez: versión *preview* con muy baja adopción (62 descargas, 2 likes) y sin benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-DFlash2
- Modelo objetivo ETA0-preview-27B: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Borrador upstream: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Revisión del borrador upstream: `015e795645c74b1a0eeef3b570031fb62e769bc5`
