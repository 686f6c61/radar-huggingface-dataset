# peasantsmith/Qwen4-35B-A3B-FITQ

## Resumen

Qwen4-35B-A3B-FITQ es una cuantización en formato FITQ 1.0 del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) con capacidades multimodales (image-text-to-text) desarrollado originalmente por el equipo Qwen. Esta versión la publica el usuario peasantsmith e incluye tanto el modelo objetivo cuantizado a 4.0 bits por peso como un drafter DFlash2 opcional a 6.00 bpw para decodificación especulativa, todo en un único repositorio de 30,6 GB.

El problema que resuelve es el de servir un modelo MoE de 35B parámetros con contexto de 128K en hardware de consumo: la cuantización FITQ 1.0 reduce el checkpoint a 30,17 GB en disco, de los cuales 10,56 GB corresponden a una tabla de embeddings n-gram que reside en RAM del sistema y nunca en VRAM. Según la model card, el modelo completo se ejecuta en una RTX 3090 de 24 GB con contexto de 128K y caché KV de 8 bits ocupando aproximadamente 19,6 GiB de VRAM.

La relevancia actual radica en que combina cuantización selectiva por capas y por experto (códigos trellis t3 a t6 elegidos según sensibilidad medida), cabezal MTP integrado para drafting y un drafter externo DFlash2, logrando velocidades de decodificación de 155 a 246 tok/s en una GPU consumer. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, Gated DeltaNet, hyper-connections y torre de visión; cuantización FITQ 1.0 |
| Parametros totales | 35B (34,0B en parámetros de texto según la model card) |
| Parametros activos | A3B (aproximadamente 3B activos por token, según la nomenclatura del modelo base) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | FITQ 1.0: trellis t3-t6 por capa y experto enrutado (4,16 bits/peso medio en texto), 8 bpw en proyecciones de atención y Gated DeltaNet, BF16 exacto en shared experts, mixers, routers y norms, 8 bpw en cabeza de salida y embeddings, 4 bpw en tabla n-gram y cabezal MTP; drafter a 6 bpw trellis |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (`model.fitq` y `drafter.fitq`), activaciones INT8 en servicio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE que combina mecanismos de atención con capas Gated DeltaNet, hyper-connection mixers y una torre de visión para entrada image-text-to-text. La cuantización FITQ 1.0 preserva en BF16 exacto los componentes críticos (shared experts, routers, normas, mixers y proyecciones PLE) mientras aplica códigos trellis de 3 a 6 bits a las capas y expertos enrutados, seleccionando la precisión por capa y por experto a partir de sensibilidad medida. Las activaciones se sirven en INT8.

El proceso de calibración usó 632 filas de 2.048 tokens (1,29M tokens) en formato chat de Qwen4, con prompts de datasets públicos respondidos por el propio modelo BF16 original (675K tokens de sus propias respuestas), cubriendo chat, código, tool calls, tareas agénticas, razonamiento, multilingüe, salida estructurada y contexto largo, con thinking activado y desactivado. La evaluación de precisión se hizo sobre un conjunto retenido de 164 filas de 4.096 tokens (135.985 posiciones), nunca usado en calibración. El drafter DFlash2 consta de 5 capas causales GQA (hidden 2.048, 16 cabezas query, 2 cabezas KV), bloque de 8 (1 ancla + 7 propuestas) y taps de las capas 19, 23, 27, 31 y 35 del objetivo, compartiendo embedding, cabeza de salida y tokenizer con el modelo principal.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Razonamiento con modo thinking activable y desactivable (etiquetas think).
- Generación de código, incluyendo tool calls y tareas agénticas según la composición del dataset de calibración.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión cuantizada a 8 bpw.
- Soporte de salida estructurada (structured output) para integración en pipelines.
- Capacidades multilingües presentes en el dataset de calibración (idiomas concretos no disponibles).
- Decodificación especulativa mediante cabezal MTP integrado o drafter DFlash2 externo, con verificación de cada token por el modelo objetivo.
- Razonamiento multi-paso y uso de herramientas para flujos agénticos.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un IDE o CLI con contexto de 128K para razonar sobre repositorios completos, generar parches y ejecutar tool calls, beneficiándose de la decodificación especulativa para reducir latencia en una RTX 3090.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (hasta 128K tokens) y salida estructurada para extraer datos de tickets, con la ventaja de ejecutarse en una sola GPU consumer.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios combinados con texto largo en un mismo contexto.
- Pipelines agénticos de automatización: el soporte de tool calling y tareas agénticas permite orquestar llamadas a APIs y razonamiento multi-paso en entornos donde no se quiere depender de la nube.
- Análisis de código y revisión de PRs: con 128K de contexto puede ingerir diffs extensos y ficheros relacionados, y su calibración en código y tool calls favorece respuestas estructuradas.
- Generación de documentación técnica multilingüe: la calibración incluye datos multilingües y salida estructurada, útil para generar documentación en varios idiomas desde una sola instancia.
- Prototipado de investigación en cuantización: el repositorio incluye métricas de fidelidad frente a BF16 (top-1, KLD, perplejidad) y scripts de verificación de integridad, lo que facilita evaluar el impacto de la cuantización en tareas propias.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad frente al modelo BF16 original y velocidades de decodificación en una RTX 3090.

| Metrica | FITQ 4.0 bpw | BF16 batch 2 (suelo de ruido) |
|---|---|---|
| Mismo token top-1 que BF16 | 95,47% | 97,61% |
| KLD media | 0,0372 | 0,0116 |
| KLD percentil 95 | 0,161 | 0,055 |
| KLD percentil 99 | 0,629 | 0,210 |
| Perplejidad (BF16: 1,3266) | 1,3552 (+2,16%) | +0,03% |

| Velocidad en RTX 3090 (128K contexto) | DFlash2 | Cabezal MTP |
|---|---|---|
| Decodificación, código | 246,5 tok/s | 226,4 tok/s |
| Decodificación, prosa | 188,7 tok/s | 177,8 tok/s |
| Decodificación, lista | 155,0 tok/s | 174,4 tok/s |
| Lectura de prompt de 100K tokens | 4.615 a 5.212 tok/s | 4.297 a 4.886 tok/s |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,6 GiB en una RTX 3090 con contexto de 128K y caché KV de 8 bits, según la model card.
- La tabla n-gram de 10,56 GB reside en RAM del sistema, no en VRAM; hay que reservar esa memoria adicional.
- GPU recomendadas: RTX 3090 (24 GB) validada por el autor; GPUs con 24 GB o más de VRAM son el mínimo práctico para el contexto completo. Para GPUs con menos VRAM no hay datos publicados.
- Cabe en GPU consumer: sí, en RTX 3090 según la model card; no hay datos para otras consumer.
- Opciones de despliegue: exclusivamente `tensorfold-native serve` con una build de TensorFold que soporte los ficheros FITQ de Qwen4-35B-A3B (familia Flash Next). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 155 a 246 tok/s y lectura de prompts de 4.297 a 5.212 tok/s en RTX 3090 con 128K de contexto, según la tabla anterior.
- Descarga: `hf download peasantsmith/Qwen4-35B-A3B-FITQ --local-dir .` (todo) o con `--include "Qwen4-35B-A3B-FITQ-4.0bpw/*"` solo el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ (este) | 35B (A3B) | 128K | FITQ 1.0, 4,0 bpw | Apache 2.0 | TensorFold |
| Qwen4-35B-A3B (BF16 original) | 35B (A3B) | no disponible | BF16 | Apache 2.0 | depende del runtime |
| Qwen4-35B-A3B DFlash2 (drafter) | no es modelo autónomo | no aplica | FITQ 6,00 bpw | Apache 2.0 | TensorFold (con objetivo) |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables en la información proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del modelo base, hereda los sesgos de este.
- Riesgo de alucinación: no cuantificado en la model card; la cuantización introduce una divergencia del 4,53% en top-1 respecto a BF16, lo que puede amplificar errores en tareas sensibles.
- Limitaciones de contexto o idioma: contexto máximo de 131.072 tokens; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y del drafter RadixArk/Qwen4-35B-A3B-Dflash2.
- Dependencia de runtime: requiere una build específica de TensorFold (familia Flash Next a las anchuras de Qwen4); no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- El drafter DFlash2 no es un modelo autónomo: solo funciona junto al objetivo y TensorFold verifica cada token propuesto, por lo que no altera las salidas.
- La perplejidad reportada (1,3552) es baja porque se mide sobre respuestas que el propio modelo generó, no sobre texto externo; no debe interpretarse como calidad absoluta.
- La tabla n-gram de 10,56 GB debe residir en RAM del sistema; en máquinas con poca RAM el despliegue puede fallar aunque haya VRAM suficiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peasantsmith/Qwen4-35B-A3B-FITQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio FITQ (formato, conversor y decodificador de referencia): https://github.com/Morrowmake/fitq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
