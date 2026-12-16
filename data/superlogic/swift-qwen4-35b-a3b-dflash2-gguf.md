# SuperLogic/Swift-Qwen4-35B-A3B-Dflash2-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Dflash2-GGUF es un empaquetado de inferencia acelerada del modelo Swift-Qwen4-35B-A3B de UkisAI, una variante de razonamiento eficiente derivada de Qwen4-35B-A3B (Alibaba Cloud). El repositorio, publicado por SuperLogic, no contiene pesos nuevos: reorganiza los pesos cuantizados GSQ-RCO IQ3_XXS en una disposición trunk-40 y añade una cabeza borrador DFlash2 para que el motor propietario Flash2 pueda ejecutar el modelo en una GPU de portátil con 8 GB de VRAM.

El modelo subyacente es un transformer MoE de 35.037.607.040 parámetros totales (etiquetado A3B, es decir, aproximadamente 3B activos por token) con 262.144 tokens de contexto entrenados. Su rasgo diferencial es la eficiencia de razonamiento: según la model card original, consume un 54,2 % menos de tokens de pensamiento (mediana en Terminal-Bench 2.1) mientras mejora al base en código, matemáticas y tareas agénticas.

La relevancia de esta release es de infraestructura más que de modelado: demuestra un patrón de despliegue donde un MoE de 35B puede servirse a ~110 tok/s en chat y ~200 tok/s en edición de código sobre una RTX 4060 Laptop de 8 GB, siempre que se use el motor Flash2 con la configuración incluida. Con runtimes GGUF genéricos (llama.cpp, Ollama, LM Studio) el modelo carga y funciona, pero a velocidad ordinaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B) con cabeza borrador DFlash2 y drafter de copia de 24 gramos |
| Parametros totales | 35.037.607.040 |
| Parametros activos | ~3B (denominacion A3B; cifra exacta no disponible) |
| Longitud de contexto | 262.144 tokens (configurado en `llmserver-swift.json`; 300K reportados en pruebas, 247K tokens vivos) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (pesos trunk), IQ4_NL (tabla PLE / n-gram), Q4_0 (cabeza DFlash2), BF16 (proyector de vision) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (trunk-40 propietario para Flash2; shard GGUF estandar en `standard/`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y ~3B activos. Swift es un ajuste fino de UkisAI orientado a "razonamiento eficiente": fue entrenado para el nivel de esfuerzo `xhigh` y produce trazas de pensamiento más cortas que el base sin perder precisión en benchmarks de código, matemáticas y agentes. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La capa de aceleración añadida por SuperLogic combina tres mecanismos: (1) decodificación especulativa mediante la cabeza DFlash2 y un drafter de copia de 24 gramos que explota la reutilización de texto en ediciones de código; (2) una caché de expertos por capa guiada por `expert-profile-40x256.bin`, que mantiene residentes los expertos más usados en VRAM; y (3) una caché K/V en fp16 con 4096 celdas residentes y ventana WIN 16. El formato trunk-40 reorganiza los tensores para que el motor Flash2 los lea de forma nativa; estos ficheros no son intercambiables con los shards GGUF estándar.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de pensamiento eficiente (etiquetas think) entrenado para esfuerzo `xhigh`.
- Generación y edición de código, con soporte específico para edición por copia-pega acelerada mediante el drafter de 24 gramos.
- Matemáticas y resolución de problemas (mejoras reportadas de +1,3 pp en AIME 2026 sobre el base).
- Tareas agénticas de múltiples pasos (mejora reportada de +7,0 pp en Terminal-Bench 2.1).
- Capacidad de visión mediante el proyector `mmproj-BF16.gguf` heredado del modelo base.
- Servidor compatible con tres rutas de API: OpenAI chat, Anthropic messages y Responses.
- Integración con tool calling / function calling heredada de Qwen4 (no detallada en la model card de esta release).

## Casos de uso

- Edición de código asistida en IDE sobre portátil: el drafter de copia de 24 gramos y la cabeza DFlash2 están diseñados para reescrituras locales de código, alcanzando ~200 tok/s en una RTX 4060 Laptop de 8 GB, lo que hace viable la edición interactiva sin GPU de datacenter.
- Asistente de terminal y automatización agéntica: el modelo fue ajustado para Terminal-Bench, por lo que encaja en agentes que ejecutan comandos, interpretan salidas y encadenan pasos con contexto largo de hasta 247K tokens vivos.
- Análisis de repositorios completos: con 262.144 tokens de contexto configurados, se pueden cargar varios ficheros fuente y documentación en una sola ventana para tareas de revisión, refactorización o explicación de código.
- Razonamiento matemático con presupuesto de tokens controlado: el ajuste de razonamiento eficiente reduce la mediana de tokens de pensamiento un 54,2 %, útil en pipelines donde el coste por consulta y la latencia importan.
- Atención al cliente bilingüe inglés-chino: el soporte de en y zh y la ventana de contexto larga permiten conversaciones multi-turno con historial extenso e instrucciones de sistema detalladas.
- Despliegue en estaciones de trabajo con GPU consumer: el requisito de 8 GB de VRAM y 32 GB de RAM permite servir el modelo en equipos de desarrollo, prototipado o demos locales sin infraestructura cloud.
- Procesamiento de documentos con visión: el proyector BF16 permite tareas de imagen a texto (OCR, descripción de capturas) combinadas con el razonamiento del modelo.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks propia de esta release; cita las cifras del modelo base Swift de UkisAI:

| Benchmark | Swift vs. Qwen4-35B-A3B base |
|---|---|
| Terminal-Bench 2.1 | +7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| Tokens de pensamiento (Terminal-Bench 2.1, mediana) | -54,2 % |

Rendimiento medido del empaquetado DFlash2 en RTX 4060 Laptop (8 GB, sm_89):

| Escenario | Velocidad |
|---|---|
| Chat / prosa | ~110 tok/s |
| Edición de código (copia-pega) | ~200 tok/s |
| Contexto de 300K (247K tokens vivos) | ~111 tok/s |

Estas cifras corresponden al sobre de rendimiento del DFlash2 base, no a un benchmark específico de Swift; la model card indica que solo se ejecutaron pruebas de aplicación (carga, servicio de las tres rutas de API y respuestas correctas).

## Requisitos de hardware

- VRAM: 8 GB o más en GPU NVIDIA (sm_89 o superior probado). La caché de expertos ocupa ~3 GiB de VRAM tras el primer arranque, que tarda unos minutos en llenarse.
- RAM: 32 GB recomendados (caché K/V, expertos y page cache).
- Disco: ~30 GB para el repositorio completo (27,7 GB de tamaño de repo).
- GPU recomendadas: RTX 4060 Laptop (8 GB) es la referencia medida; cualquier NVIDIA con 8 GB y sm_89+ debería funcionar. Para el shard GGUF estándar en runtimes genéricos, los requisitos dependen de la cuantización y del offload.
- SO y Python: Windows 10/11 o Linux; Python 3.12 o superior.
- Opciones de despliegue: motor Flash2 (obligatorio para las velocidades anunciadas), con servidor Python que expone las rutas OpenAI chat, Anthropic messages y Responses en el puerto 18080. El shard `standard/` funciona en llama.cpp, Ollama, LM Studio, Unsloth, Strata o cualquier runtime compatible con Qwen4, pero sin aceleración.
- Latencia y throughput: ~110 tok/s en chat y ~200 tok/s en edición de código según las mediciones del autor en RTX 4060 Laptop; no se reportan latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Dflash2-GGUF (este) | 35B totales, ~3B activos | 262.144 | Apache-2.0 | GGUF + motor Flash2 | Empaquetado de inferencia acelerada; requiere motor propietario para las velocidades anunciadas |
| UkisAI/Swift-Qwen4-35B-A3B | 35B totales, ~3B activos | 262.144 (según base) | Apache-2.0 | Pesos originales en Hugging Face | Modelo fuente; sin drafter ni layout trunk-40 |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Apache-2.0 (Copyright 2026 Alibaba Cloud) | Pesos oficiales | Base de Swift; más tokens de pensamiento y menor puntuación en los benchmarks citados |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros MoE de ~30-40B) en la información proporcionada.

## Limitaciones y advertencias

- Las velocidades de ~110 y ~200 tok/s solo se obtienen con el motor Flash2 y su configuración; en llama.cpp, Ollama o LM Studio el rendimiento es el ordinario de un GGUF IQ3_XXS de 35B.
- Los ficheros raíz (trunk-40, packs, dflash2, expert-profile) no son intercambiables con los shards de `standard/`; mezclarlos impide la carga o la aceleración.
- El modelo solo declara soporte para inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización IQ3_XXS es agresiva: puede degradar la calidad respecto a los pesos originales en tareas sensibles, aunque no se publican evaluaciones de la pérdida de precisión.
- La model card advierte que solo se realizaron pruebas de aplicación; no hay benchmark independiente de Swift en este empaquetado.
- Riesgo de alucinación inherente a modelos de razonamiento de este tamaño; no hay datos específicos de tasas de alucinación.
- La licencia Apache-2.0 permite uso comercial, pero el motor Flash2 es un componente externo cuyo licenciamiento y soporte no se detallan en la información disponible.
- El primer arranque requiere varios minutos para llenar la caché de expertos (~3 GiB de VRAM); no es un fallo, pero afecta al tiempo de puesta en marcha.
- El drafter de copia de 24 gramos está optimizado para edición de código por copia-pega; su ventaja puede no trasladarse a otros tipos de generación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SuperLogic/Swift-Qwen4-35B-A3B-Dflash2-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Flash2: https://github.com/zgsndzq/qwen4-35b-flash2
