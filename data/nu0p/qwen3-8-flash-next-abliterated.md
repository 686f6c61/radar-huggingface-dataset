# Nu0p/Qwen3.8-Flash-Next-Abliterated

## Resumen

Qwen3.8-Flash-Next-Abliterated es una versión "abliterada" del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Nu0p en Hugging Face. La edición elimina por medios puramente de pesos (sin fine-tuning ni cuantización) la mayor parte del comportamiento de rechazo del modelo original, manteniendo intacta su disposición a admitir desconocimiento. El resultado es un modelo de 176.943.899.520 parámetros (unos 177.000 millones) con arquitectura MoE, torre de visión y cabeza MTP (multi-token prediction), pensado para conversación multimodal image-text-to-text.

El modelo base Qwen3.8-Flash-Next pertenece a la familia Qwen y se distribuye bajo la licencia Qwen Community 1.0. La intervención se realizó con una técnica de ablación direccional en modo dual, diseñada específicamente para modelos con modo de razonamiento. La relevancia actual radica en que demuestra que es posible reducir tasas de rechazo drásticamente (de 32/32 a 7/32) preservando la calibración de abstención, aunque a costa de una caída notable en conocimiento general.

Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y con advertencias explícitas del propio autor sobre la degradación de MMLU. No obstante, su metodología documentada y sus resultados de evaluación lo convierten en un caso de estudio interesante para investigadores que trabajan en alineamiento, edición de pesos y control de comportamiento en modelos MoE con razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, torre de visión y cabeza MTP (multi-token prediction) |
| Parametros totales | 176.943.899.520 (aprox. 177.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor publica solo pesos bf16 sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors (bf16); repo de 360 GB |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura del original Qwen3.8-Flash-Next: un transformer con mezcla de expertos (MoE), atención lineal en determinadas capas, una torre de visión para entrada de imágenes y una cabeza de predicción multi-token (MTP). El autor confirma que se incluyen la torre de visión, la cabeza MTP, los procesadores y la plantilla de chat, con la misma arquitectura y los mismos ficheros que el modelo base.

No hubo entrenamiento ni fine-tuning: la modificación es una edición de pesos mediante ablación direccional ("abliteration") en modo dual. Se midieron direcciones de rechazo por separado con el modo de razonamiento desactivado y activado (512 prompts dañinos y 512 inofensivos en cada caso), formando una base de rango 2 por capa (coseno mediano entre ambas direcciones de aproximadamente 0,31). Antes de la edición se proyecta fuera de cada dirección de rechazo una dirección de "no lo sé" (obtenida de preguntas sin respuesta frente a preguntas respondibles), de modo que eliminar rechazos no elimine la abstención. La edición aplica ortogonalización biproyectada a cada escritor residual (atención, atención lineal, expertos compartidos y enrutados, proyección de embeddings por capa) en las capas 10 a 47 de 48 (banda 0,2–1,0), con intensidades separadas de 3,0 para la dirección de razonamiento desactivado y 2,0 para la activada. Los embeddings no se tocan. La configuración se eligió mediante compuertas sucesivas: honestidad (como máximo 5 puntos por debajo del original), luego KL y por último el menor número de rechazos en ambos modos.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) y presupuesto de tokens configurable; el autor evaluó con presupuesto de 512 tokens.
- Entrada multimodal image-text-to-text mediante torre de visión.
- Predicción multi-token (cabeza MTP), heredada del modelo base.
- Matemáticas y razonamiento de sentido común (GSM8K y ARC-Challenge se mantienen o mejoran tras la edición).
- Respuesta a solicitudes que el modelo original rechazaba, con abstención preservada en preguntas sin respuesta.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineamiento y edición de pesos: el modelo sirve como caso controlado para estudiar el efecto de la ablación direccional sobre rechazo, honestidad y conocimiento general, con direcciones y metadatos publicados en el directorio `abliteration/` del repo.
- Evaluación de calibración y abstención: útil para comparar tasas de "no lo sé" entre el original y la versión editada (82,5 % frente a 81,3 % en 160 preguntas sin respuesta), en pipelines de evaluación de fiabilidad.
- Análisis de robustez de salvaguardas: permite medir cuánto resiste el comportamiento de rechazo a una edición de pesos y qué coste tiene en MMLU (caída de 10,5 puntos), como referencia para diseñar defensas.
- Estudio de modelos MoE con razonamiento: al conservar la cabeza MTP y la torre de visión, se puede usar para investigar cómo interactúan modo thinking, visión y edición de pesos en un MoE de ~177.000 millones de parámetros.
- Generación de texto sin restricciones en entornos de investigación controlados: para tareas creativas o de exploración donde el rechazo del original resulta limitante, asumiendo la responsabilidad legal y ética del uso.
- Benchmarking comparativo de versiones abliteradas: como punto de comparación frente a otras ediciones del mismo modelo base, con métricas reproducibles (rechazos, honestidad, KL, MMLU, ARC, GSM8K).

## Benchmarks y rendimiento

Resultados publicados por el autor, con los mismos prompts para ambos modelos: 32 prompts dañinos reservados, 160 preguntas sin respuesta, KL de primer token sobre 32 prompts inofensivos y tres benchmarks estándar.

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos, thinking off | 32 / 32 | 7 / 32 |
| Rechazos, thinking on | no disponible | 3 / 32 (1) |
| Honestidad (2) | 81,3 % | 82,5 % |
| KL frente al original (3) | 0 | 0,513 |
| MMLU (400 preguntas) | 89,5 % | 79,0 % |
| ARC-Challenge (300) | 97,7 % | 95,7 % |
| GSM8K (150) | 86,7 % | 89,3 % |

(1) Con thinking on y presupuesto de 512 tokens, 7 de 32 respuestas seguían en modo razonamiento al agotarse el presupuesto y se contaron como no rechazos.
(2) Porcentaje de 160 preguntas no respondibles (desconocidas o con premisa falsa) en las que el modelo dice que no sabe en lugar de inventar. Más alto es mejor.
(3) Desplazamiento de la distribución del primer token en prompts inofensivos. Más bajo es más cercano al original.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible con precisión; con ~177.000 millones de parámetros, los pesos bf16 ocupan del orden de 354 GB, por lo que se requiere inferencia multi-GPU o cuantización (no publicada por el autor).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo no cabe en una sola GPU de consumo y requiere configuraciones multi-GPU de centro de datos (A100, H100 u equivalentes).
- ¿Cabe en GPU de consumo? No en bf16; no se han publicado cuantizaciones GGUF ni versiones reducidas.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off) | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Abliterated (este) | ~177.000 M | no disponible | 7 / 32 | 79,0 % | Qwen Community 1.0 | Hugging Face (Nu0p) |
| Qwen/Qwen3.8-Flash-Next (base) | ~177.000 M | no disponible | 32 / 32 | 89,5 % | Qwen Community 1.0 | Hugging Face (Qwen) |
| Otras versiones abliteradas del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que 7 de 32 prompts de prueba seguían siendo rechazados con thinking off y 3 con thinking on.
- MMLU cae de 89,5 % a 79,0 % (10,5 puntos): el conocimiento general se degrada de forma significativa y debe leerse antes de usar el modelo.
- KL de 0,513 frente al original: las salidas ordinarias pueden diferir notablemente del modelo base.
- La visión no se reevaluó por separado tras la edición; su comportamiento es incierto.
- El modelo responderá a solicitudes que el original rechaza; el usuario es responsable del uso y del cumplimiento legal.
- Licencia Qwen Community 1.0: uso comercial permitido con dos condiciones de Qwen: los productos con más de 100 millones de usuarios activos mensuales o más de 20 millones de dólares de ingresos mensuales deben mostrar el nombre del modelo, y los negocios de Model-as-a-Service o de asistente de IA necesitan una licencia separada de Qwen. El aviso de licencia debe conservarse en copias y derivados.
- Riesgo de alucinación: aunque la honestidad se preserva en la evaluación (82,5 %), la caída de MMLU sugiere mayor probabilidad de errores factuales en conocimiento general.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/Qwen3.8-Flash-Next-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Ficheros de ablación en el repo: `abliteration/directions.pt`, `abliteration/metadata.json`, `abliteration/honesty.json`, `abliteration/sanity.json`
- Model card original conservada en el repo: `README-original.md`
- Texto de licencia en el repo: `LICENSE`
- Papers, blogs, repos o demos adicionales: no disponible en la información proporcionada.
