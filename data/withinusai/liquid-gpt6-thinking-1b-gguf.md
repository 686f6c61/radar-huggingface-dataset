# WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF

## Resumen

Liquid.GPT6.Thinking.1B-GGUF es la cuantización Q8_0 en formato GGUF del modelo WithinUsAI/Liquid.GPT6.Thinking.1B, un fine-tune de tres fases sobre LiquidAI/LFM2.5-1.2B-Thinking (arquitectura `lfm2`, 1.170.340.608 parámetros) publicado por WithinUsAI. El modelo está orientado a generación de texto y razonamiento conversacional con una particularidad: el modo de razonamiento ("thinking") está permanentemente activo y no puede desactivarse, seleccionándose únicamente la profundidad mediante los modos `med`, `high` (por defecto), `xhigh` y `xhyper` en el chat template.

La relevancia de esta ficha radica en que se trata de una variante de 1B parámetros diseñada para caber en hardware modesto, con un archivo GGUF de 1.246.263.104 bytes (Q8_0, 93 tensores cuantizados y 55 en F32), lo que permite ejecutarla localmente en GPU de consumo o incluso en CPU con runtimes basados en llama.cpp que soporten `lfm2`. El modelo deriva del LFM Open License v1.0, por lo que su uso comercial está condicionado al umbral de 10 millones de dólares de ingresos anuales.

La versión actual (fix2, publicada el 28 de diciembre de 2026) sustituye a la anterior fix1 bajo el mismo nombre de archivo y fue entrenada con 6.800 ejemplos de un conjunto de 6.900 (100 reservados para validación), con una pérdida de validación que pasó de 2,2553 a 0,1588.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2` (Lfm2ForCausalLM): 16 capas (10 de convolución corta + 6 de atención completa), hidden 2048, vocab 65536, embeddings atados |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento fix2 no trunca a 8192 tokens, pero no se declara la ventana oficial) |
| Tipos de cuantizacion | Q8_0 (pesos 2D cuantizados Q8_0, normas y tensores pequeños en F32); 148 tensores totales (93 Q8_0 + 55 F32) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0; uso comercial condicionado a un umbral de 10M USD de ingresos anuales) |
| Formato de pesos | GGUF (`Liquid.GPT6.Thinking.1B-Q8_0.gguf`, 1.246.263.104 bytes, SHA-256 `3cc8cbbb997c56a1f2988e21f70d60f921d871aa88d52651073660168eb4e3a5`) |

Otros datos técnicos relevantes: tokenizador de longitud 64402 con BOS 1 / EOS 7 / PAD 0; `tokenizer.ggml.add_bos_token=true` con BOS único (el chat template no emite `bos_token`); generación siempre iniciada con la etiqueta think; archivo `chat_template.jinja` incluido en el repo. El repositorio ocupa 3,7 GB y tiene 831 descargas y 2 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura subyacente es `lfm2` (clase `Lfm2ForCausalLM`), un transformer híbrido de 16 capas en el que 10 son de convolución corta y 6 son de atención completa, con dimensión oculta de 2048, vocabulario de 65536 entradas y embeddings atados. Es un diseño derivado de LiquidAI/LFM2.5-1.2B-Thinking que WithinUsAI ha ajustado fino en tres fases. La cuantización se realizó con `convert_hf_to_gguf.py --outtype q8_0` de llama.cpp a partir del bf16 final; el script de conversión y publicación se incluye como `LiquidGPT6_GGUF_Publish_Kaggle_Cell.py`.

El entrenamiento de la fase final (fix2) se hizo con LoRA r64 fusionado sobre bf16, pérdida solo en las respuestas del asistente (incluyendo el contenido de razonamiento), sin truncamiento a 8192 tokens y semilla 1147. El conjunto fix2 consta de 6.900 ejemplos utilizables, de los que 6.800 se destinaron a entrenamiento y 100 a validación (1.038.113 tokens de pérdida), cubriendo 425/425 pasos. Los datos proceden de fuentes diversas: 2.500 filas adicionales de `openai/gsm8k` (MIT) con semilla 1147, disjuntas de las 2.000 usadas en fix1 y deduplicadas frente a benchmarks por coincidencia exacta, normalizada y de firma numérica; 1.600 ejercicios procedurales de clases de fallo aritmético (porcentaje inverso, escalado de tasas, edad y futuro, complemento de porcentaje, duración temporal, fracciones, medias, ratios y dinero); 1.600 problemas procedurales de corrección de código verificados por ejecución; 400 ejemplos de retención general y de profundidad de modo; 400 ejemplos de razonamiento de marca y 400 ejemplos de "adaptive meta-learning" de razonamiento (monitorizar, detectar un camino bloqueado o erróneo, cambiar de estrategia, autocorregirse, extraer una regla reutilizable y aplicarla a un caso nuevo). Conviene precisar que este "meta-learning adaptativo" es entrenamiento de comportamiento de razonamiento, no actualización de pesos en línea.

Los datos de ajuste fino proceden además de una serie de conjuntos del tipo traza de razonamiento y código (TeichAI/gpt-5-codex-1000x, TeichAI/gpt-5.1-codex-max-1000x, TeichAI/gpt-5.1-high-reasoning-1000x, Roman1111111/gpt-5.4-step-by-step-reasoning, empero-ai/gpt-5.6-luna-sft-900x, techfren/pelican-astra-trace, greghavens/gpt-5.6-sol-coding-and-debugging-traces, Kazuki1450/pb-traj-astra_6_3_xhigh/high/medium, zai-org/AgentInstruct, FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled y FVLabs/tiny-gpt6.2sol-distill-math). Las pérdidas de validación declaradas por fase son: fase 1, 1,6476 -> 1,4406; fase 2, 2,3226 -> 0,6540; fase 3, 2,3351 -> 1,9925 (los conjuntos de validación difieren entre fases, por lo que no son comparables entre sí).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo "thinking" permanentemente activo (sin opción de desactivarlo).
- Cuatro niveles de esfuerzo de razonamiento configurables por el chat template: `med` (pensamiento breve y directo), `high` (por defecto; pensamiento exhaustivo con verificación del resultado), `xhigh` (alternativas, casos límite y autocrítica) y `xhyper` (máxima profundidad multirronda). Los valores inválidos, incluido `"off"`, provocan error por diseño.
- Razonamiento matemático y aritmético tras el entrenamiento procedural de clases de fallo: porcentajes, ratios, promedios, fracciones, duraciones, dinero y edades. Aplica estrategias de planificación-ejecución-verificación.
- Corrección y depuración de código mediante los ejemplos procedurales verificados por ejecución y las trazas de código de los datasets de ajuste.
- Comportamiento autorregulado de razonamiento: monitorizar la trayectoria, detectar bloqueo o error, cambiar de estrategia y autocorregirse (entrenado con 400 ejemplos).
- Integración en runtimes GGUF con soporte `lfm2` (llama.cpp, y otros que lo implementen).
- Capacidad de tool calling, agentes, visión, audio o multilingüismo: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portátil o estación de trabajo con GPU de consumo: al ser un Q8_0 de aproximadamente 1,25 GB, el modelo puede cargarse en llama.cpp y usarse como asistente de razonamiento offline sin depender de API externas ni de conexión a internet.
- Resolución de problemas aritméticos y financieros: el entrenamiento procedural específico en porcentajes inversos, escalado de tasas, complementos porcentuales y dinero lo hace apto para cálculos de facturación, tipos impositivos o conversiones financieras con verificación explícita de pasos.
- Depuración asistida de código: los 1.600 ejemplos procedurales verificados por ejecución y las trazas de código del ajuste sirven de base para revisiones de código y detección de errores en scripts modestos, con la advertencia de que no hay benchmarks públicos que confirmen su rendimiento.
- Prototipado de asistentes conversacionales con profundidad de razonamiento configurable: en una plataforma que soporte kwargs en el chat template, el operador puede seleccionar `med` para consultas rápidas y `xhigh` o `xhyper` para análisis complejos sin cambiar de modelo.
- Evaluación de técnicas de razonamiento auto-corregido: los comportamientos de monitorización, cambio de estrategia y autocorrección lo convierten en banco de pruebas para estudiar razonamiento en modelos de 1B parámetros.
- Investigación sobre cuantización GGUF de modelos `lfm2`: el repo incluye el script de conversión y documenta SHA-256 y estructura de tensores (93 Q8_0 + 55 F32), útil para reproducir pipelines de cuantización y verificar resultados.
- Entornos con requisitos estrictos de privacidad o sin acceso a red: el reducido tamaño y la ejecución local permiten desplegarlo en dispositivos aislados, siempre respetando las condiciones de la licencia LFM v1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con métricas estándar (MMLU, HumanEval, GSM8K o similares). La model card indica explícitamente que las cifras de pérdida de validación por fase "no son una declaración de benchmark" y remite a los resultados de "smoke benchmark" verificados (se mencionan "smoke 12/12" y "EOS 12/12"), cuyos valores concretos no se detallan en la información proporcionada.

| Metrica | Valor |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Perdida de validacion fix2 | 2,2553 -> 0,1588 (conjunto de 100 ejemplos, no comparable con benchmarks) |
| Smoke tests | 12/12 y EOS 12/12 (sin detalle numerico) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,25 GB solo para el archivo Q8_0 de pesos, más el estado de la caché KV; con contexto no declarado, la cifra total no puede precisarse, pero para secuencias medias cabe cómodamente en 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM o superior; no se publican requisitos mínimos oficiales, por lo que no disponible.
- GPU de consumo: por tamaño de archivo (1,25 GB) es esperable que quepa en tarjetas de consumo como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y similares, así como en sistemas con gráfica integrada que compartan memoria; no hay confirmación oficial por parte del autor.
- Despliegue: llama.cpp con soporte de arquitectura `lfm2` (o cualquier runtime GGUF que implemente `lfm2`). Compilaciones antiguas sin soporte `lfm2` rechazan la carga. No se mencionan vLLM, Ollama ni TGI en la información proporcionada.
- Configuración de runtime: activar `tokenizer.ggml.add_bos_token=true` para evitar BOS duplicado o ausente, ya que el chat template no emite `bos_token`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF (Q8_0) | 1.170.340.608 | no disponible | LFM v1.0 (uso comercial condicionado a 10M USD) | Hugging Face, GGUF via llama.cpp |
| LiquidAI/LFM2.5-1.2B-Thinking | no disponible | no disponible | no disponible en la informacion | Hugging Face (citado como base y fuente de la arquitectura) |
| WithinUsAI/Liquid.GPT6.Thinking.1B (bf16) | 1.170.340.608 | no disponible | LFM v1.0 | Hugging Face, safetensors bf16 |

El modelo base LiquidAI/LFM2.5-1.2B-Thinking comparte arquitectura y licencia de origen (LFM v1.0 según la model card del GGUF), aunque sus especificaciones detalladas no se incluyen en la información disponible. El bf16 original conserva el mismo número de parámetros pero ocupa más espacio y requiere conversión a GGUF para los runtimes de inferencia local; el Q8_0 es equivalente en comportamiento con cuantización de pesos 2D y tensores sensibles en F32. No se dispone de comparaciones con otros modelos de 1B parámetros en la información proporcionada.

## Limitaciones y advertencias

- El modo "thinking" es permanente: no existe forma legítima de desactivarlo, y pasar `"off"` o cualquier valor inválido en `reasoning_effort` provoca un error por diseño. Esto implica un coste de tokens de salida siempre mayor que un modelo sin razonamiento visible.
- La ventana de contexto oficial no está declarada; aunque el entrenamiento fix2 no trunca a 8192 tokens, no puede asumirse que el modelo sostenga contextos largos de forma fiable.
- Los idiomas soportados no están documentados en la model card, por lo que no hay garantía de comportamiento multilingüe; el uso en producción debería validarse empíricamente en el idioma objetivo.
- Riesgo de alucinación: no hay benchmarks publicados que verifiquen tasas de exactitud en dominios abiertos, y el ajuste se apoya en trazas sintéticas y datos procedurales, lo que puede sesgar el modelo hacia estilos de razonamiento específicos.
- Sesgos: no se documentan sesgos conocidos, pero el modelo hereda el comportamiento de LFM2.5 y de los conjuntos de datos de trazas de terceros; conviene auditar salidas en aplicaciones sensibles.
- Licencia restrictiva: el uso comercial está condicionado al umbral de 10 millones de dólares de ingresos anuales según la LFM Open License v1.0; la redistribución exige mantener la atribución. Los datasets de terceros conservan sus propias licencias (por ejemplo, gsm8k es MIT).
- Requerimiento de runtime: solo funciona en versiones de llama.cpp (u otro runtime GGUF) con soporte `lfm2`; builds anteriores rechazan la carga.
- La versión fix2 reemplazó al archivo fix1 bajo el mismo nombre; cualquier descarga previa debe verificarse contra el SHA-256 `3cc8cbbb...` para asegurar que se ejecuta la build final.
- Las métricas de pérdida de validación entre fases no son comparables entre sí ni equivalen a performance en benchmarks; no deben usarse como indicadores de calidad generalizada.
- La etiqueta `license: other` en los metadatos del Hub apunta a `lfm1.0`; en entornos con procesos de cumplimiento normativo, debe revisarse el archivo `LICENSE` del repositorio base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF
- Modelo base bf16: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B
- Modelo original de Liquid AI (LFM2.5-1.2B-Thinking): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Dataset GSM8K (MIT): https://huggingface.co/datasets/openai/gsm8k (referencia en la model card)
- Repositorio llama.cpp (runtime `lfm2`): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible
