# ray0rf1re/hyperNix.4.0.1-nano

## Resumen

hyperNix.4.0.1-nano es un modelo de lenguaje de 3.481.172 parámetros (~3,48 M) desarrollado por ray0rf1re, afinado para chat a partir del modelo base ray0rf1re/hyperNix.4.0.1-nano-core. Emplea la arquitectura propietaria HyperNix0xV3 y la librería de entrenamiento e inferencia `hypernix` (versión 0.73.3), con pesos publicados en formato safetensors y una copia adicional en formato Transformers. Está entrenado desde cero y orientado exclusivamente al inglés.

Aunque por tamaño se sitúa en la categoría de los modelos de juguete o de investigación, el interés de la ficha radica en que documenta de forma inusualmente detallada todo el proceso de entrenamiento: número de tokens, pasos, optimizador, hardware (una única GTX 1080 de 8 GB) y curvas de pérdida. Esto lo convierte en un caso de estudio reproducible para quienes investigan el preentrenamiento desde cero en recursos muy limitados y la destilación de estilos de chat con datasets pequeños.

El modelo resuelve la tarea de generación de texto conversacional con un presupuesto de cómputo mínimo, pero sus propios ejemplos no editados muestran que la calidad es muy baja: respuestas incoherentes, aritmética incorrecta y texto repetitivo. Es relevante ahora como referencia metodológica de entrenamiento, no como base para aplicaciones en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (librería `hypernix`, tipo transformer) |
| Parámetros totales | 3.481.172 (~3,48 M) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 1664 tokens (configuración de entrenamiento) |
| Tipos de cuantización | no disponible (el autor solo reporta inferencia en fp32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MITNC-1.0 (`LicenseRef-MITNC-1.0`, source-available, no aprobada por OSI) |
| Formato de pesos | safetensors (librería `hypernix`); copia en formato Transformers en `ray0rf1re/hyperNix.4.0.1-nano-hf` |

Datos adicionales del Hub: el repositorio ocupa 0.0 GB, con 0 descargas y 0 likes en el momento de la consulta. El modelo base es `ray0rf1re/hyperNix.4.0.1-nano-core`.

## Arquitectura y entrenamiento

El modelo implementa la arquitectura HyperNix0xV3, una arquitectura transformer propia accesible a través de la librería `hypernix` (Python, versión 0.73.3), no compatible de forma nativa con `transformers` sin `trust_remote_code=True` y la dependencia de HyperNix. No se dispone de detalles públicos sobre el número de capas, dimensiones ocultas, número de cabezas de atención ni tipo de activación. El contexto operativo documentado en el entrenamiento es de 1664 tokens, con 212.992 tokens por paso (batch en tokens).

El entrenamiento de esta etapa de chat consumió 385.089.536 tokens durante 1.808 pasos en 16,2 horas sobre una NVIDIA GeForce GTX 1080 (8 GB), con un procesador Intel Core i7-7700 y 32,8 GB de RAM, en fp32 bajo PyTorch 2.14.1+cu126 y CUDA 12.6. El optimizador es PressureCookerV7 en modo balanced, con momento en fp32 y una tasa de aprendizaje máxima de 0,0004. La pérdida sobre el conjunto de validación bajó de 4,556 a 4,306. El ajuste se realizó calculando la pérdida únicamente sobre los tokens del asistente. Los datos se sirvieron en streaming: 383.668.480 tokens de HuggingFaceTB/smoltalk2 (presupuesto de 365.750.000) y 1.421.056 tokens de scryptiam/anime-waifu-personality-chat (presupuesto de 19.250.000). El modelo padre se entrenó además con fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1.

No se documenta el uso de RLHF, DPO u otras técnicas de alineación posteriores, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés en formato de chat con etiquetas `im_start`/`im_end`.
- Conversación de turno único mayoritariamente; el formateo de diálogo está limitado a la plantilla de chat empleada en el entrenamiento.
- Comprensión básica de instrucciones simples, según los benchmarks de opción múltiple reportados (HellaSwag, ARC-E, ARC-C, PIQA).
- Aritmética muy limitada (ArithMark-4 y AM-2 sin resultados publicados; AM-3 en torno al 28-29 %).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta capacidad multimodal (visión, audio) ni multilingüe más allá del inglés.
- Tensores de entrenamiento disponibles en TensorBoard (`runs/`) para inspección del proceso.

## Casos de uso

- Estudio de preentrenamiento desde cero: reproducir el pipeline con `hypernix` y una GPU de 8 GB para entender el efecto del tamaño de corpus, el tamaño de lote en tokens y la longitud de contexto en modelos de millones de parámetros en lugar de miles de millones.
- Experimentación metodológica con optimizadores: comparar PressureCookerV7 con AdamW estándar manteniendo fijas las demás variables, usando la curva de pérdida publicada como referencia.
- Evaluación de técnicas de entrenamiento con pérdida enmascarada: medir el impacto de aplicar la pérdida solo a los tokens del asistente frente a toda la secuencia en un corpus reducido como smoltalk2.
- Docencia y divulgación: explicar con un caso real y verificable conceptos como tokens por paso, presupuesto de tokens, overfitting y degradación con muestras sin editar.
- Prototipado de pipelines de chat con la librería `hypernix.wrap`: validar la integración de `from_pretrained`, la tokenización y la generación antes de escalar a modelos mayores.
- Ajuste fino de estilos de personalidad: el uso del dataset anime-waifu-personality-chat demuestra un flujo de trabajo para mezclar datos de chat general con datos de personaje y evaluar el resultado.
- Generación de texto de baja fiabilidad en entornos sin conexión: con 3,48 M de parámetros, el modelo puede ejecutarse en CPU para tareas de prueba de carga o validación de despliegues, no para respuestas útiles.

## Benchmarks y rendimiento

Los resultados se obtuvieron en zero-shot, en fp32, con lm-evaluation-harness (métrica acc_norm) y los scripts ArithMark de AxiomicLabs, ejecutados localmente mediante `hypernix.wrap`.

| Modelo | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-4 | AM-3 | AM-2 |
|---|---|---|---|---|---|---|---|---|
| hyperNix.4.0.1-nano-core | n/a | 26,83 | 31,36 | 21,42 | 53,70 | n/a | 27,80 | n/a |
| hyperNix.4.0.1-nano | n/a | 26,99 | 33,46 | 22,10 | 53,70 | n/a | 28,70 | n/a |
| hyperNix.4-nano-core | n/a | 26,75 | 32,49 | 20,73 | 55,66 | n/a | 28,40 | n/a |
| hyperNix.4-nano | n/a | 26,41 | 31,99 | 22,10 | 55,06 | n/a | 29,20 | n/a |

Los valores son porcentajes de exactitud. El afinado de chat mejora ARC-E en 2,1 puntos y AM-3 en 0,9 puntos respecto al modelo core de la misma versión, con cambios mínimos en PIQA y una ligera caída en ARC-C y en el modelo de la versión anterior. No hay datos de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en fp32 ocupa aproximadamente 13,9 MB (3,48 M de parámetros × 4 bytes), más el estado de atención; en fp16 rondaría los 7 MB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 12.6, desde una GTX 1080 (8 GB), que fue la utilizada para el entrenamiento; también resulta viable en CPU.
- Cabe ampliamente en cualquier GPU de consumo y en integradas; el cuello de botella no es la memoria sino el rendimiento de entrada y salida y la madurez de la librería `hypernix`.
- Opciones de despliegue: `hypernix` (librería nativa, `hypernix.wrap.from_pretrained`), o `transformers` con la copia `ray0rf1re/hyperNix.4.0.1-nano-hf` usando `trust_remote_code=True`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no se ofrece formato GGUF.
- Latencia y throughput estimados: no disponibles. Dado el tamaño, las latencias serán muy bajas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | ARC-E | PIQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| hyperNix.4.0.1-nano | 3,48 M | 1664 tokens | 26,99 | 33,46 | 53,70 | MITNC-1.0 (source-available) | Hub, librería `hypernix` |
| hyperNix.4.0.1-nano-core | 3,48 M (est.) | 1664 tokens (est.) | 26,83 | 31,36 | 53,70 | MITNC-1.0 | Hub |
| hyperNix.4-nano | no disponible | no disponible | 26,41 | 31,99 | 55,06 | MITNC-1.0 | Hub |
| hyperNix.4-nano-core | no disponible | no disponible | 26,75 | 32,49 | 55,66 | MITNC-1.0 | Hub |

No se dispone de comparativas con modelos de otros autores de tamaño equivalente en la información proporcionada. Los valores de HellaSwag y ARC de esta familia están en el entorno del azar, lo que confirma que el modelo no supera umbrales útiles en esas tareas.

## Limitaciones y advertencias

- Calidad muy baja: el propio autor indica que es un modelo de investigación diminuto, con riesgo alto de hechos erróneos, código incorrecto y mal cálculo aritmético.
- Sin ajuste de seguridad: no se ha aplicado RLHF, DPO ni filtrado de contenido; el modelo puede producir contenido inapropiado o con sesgos.
- Alucinación elevada y respuestas incoherentes: las muestras sin editar del autor evidencian texto sin sentido en preguntas simples, como solicitar una suma (12 + 30) o consejos de programación.
- Contexto reducido de 1664 tokens, insuficiente para tareas multi-turno largas o documentos extensos.
- Solo inglés; no hay soporte multilingüe documentado. Dado el tamaño de los datos de chat no ingleses, el castellano será muy deficiente.
- Licencia MITNC-1.0: es source-available, no aprobada por OSI, con permisos tipo MIT salvo para las Partes Excluidas (incluye Anthropic, PBC y afiliadas), frente a las que se reservan derechos de minería de datos y texto. Revisar el archivo LICENSE antes de cualquier uso comercial.
- Los datasets de entrenamiento (smoltalk2, anime-waifu-personality-chat) y los componentes del modelo base mantienen sus propios términos, que la licencia no relicencia.
- El formato nativo `hypernix` obliga a instalar `hypernix==0.73.3`; la copia Transformers requiere `trust_remote_code=True` y la librería, lo que añade riesgo de ejecución de código del repositorio.
- El modelo no debe utilizarse en producción ni como base para aplicaciones con usuarios finales.
- Los benchmarks publicados son de opción múltiple y no miden calidad conversacional ni coherencia; las métricas cercanas al azar deben interpretarse como ausencia de capacidad real en esas tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano-core
- Versión anterior de referencia: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Copia en formato Transformers: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano-hf
- Dataset principal: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset de chat de personalidad: https://huggingface.co/datasets/scryptiam/anime-waifu-personality-chat
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
