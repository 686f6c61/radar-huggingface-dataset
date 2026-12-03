# openbmb/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa desarrollado por OpenBMB (ModelBest), quinta generación de la familia MiniCPM. Cuenta con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos de alta densidad de capacidad con un coste de inferencia propio de un modelo mucho más pequeño. Está diseñado específicamente para agentes que se ejecutan en dispositivo (on-device agents), es decir, en teléfonos y ordenadores personales, manteniendo los datos privados del usuario en local.

El modelo resuelve el problema de desplegar capacidad de agente y razonamiento de nivel frontera en hardware de consumo con restricciones de memoria. Según el autor, alcanza 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con un uso de unos 3 GB de memoria, gracias a una técnica de prefetch-routing de expertos (LES 1.0) entrenada de forma nativa. Está pensado para integrarse en arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.

Es relevante ahora porque combina tres factores poco habituales en la franja sub-20B: capacidades de agente y tool calling, contexto largo y un rendimiento en razonamiento matemático que el autor certifica con medalla de oro en la CMO 2026 (123/126) y una puntuación de 32 en la IMO 2026 (por encima del corte de oro de 29). La versión publicada en este repositorio es la cuantización GGUF del modelo base, distribuida bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) dispersa, con prefetch-routing nativo (LES 1.0) |
| Parámetros totales | 15.002.556.640 |
| Parámetros activos | ~2.500 millones (A2.5B) |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantización | GGUF (el repositorio es la versión cuantizada; niveles concretos no disponibles) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 55,1 GB); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos dispersa con 15.000 millones de parámetros totales y unos 2.500 millones activos por token. La innovación técnica destacada por el autor es el prefetch-routing nativo, construido sobre LES 1.0, que mejora la precisión de predicción del prefetch de expertos en torno a un 11 % de media. Este mecanismo permite anticipar qué expertos se van a necesitar y cargarlos desde memoria antes de que la ruta de cómputo los requiera, lo que reduce la latencia efectiva en hardware con ancho de banda de memoria limitado, como teléfonos y PCs.

El entrenamiento se apoya en un conjunto de datasets propios de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets específicos de SFT de agente y de RL sugiere un pipeline de post-entrenamiento orientado a comportamiento agéntico y a razonamiento, aunque el número exacto de tokens de entrenamiento y la composición detallada del dataset no están disponibles en la información proporcionada. El informe técnico de la familia está referenciado en el arXiv 2506.07900.

## Capacidades

- Generación de texto conversacional y de propósito general en inglés y chino.
- Razonamiento matemático de alto nivel: certificación de medalla de oro en la CMO 2026 (123/126) y puntuación de 32 en la IMO 2026 según autoevaluación del autor.
- Capacidades de agente de trabajo general y de agente de programación (coding agent).
- Soporte de tool calling / function calling, etiquetado explícitamente en el repositorio.
- Integración con arneses de agente: Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Razonamiento multi-paso orientado a tareas agénticas.
- Contexto largo (long-context), aunque la longitud exacta no está disponible.
- Inferencia en dispositivo (on-device / edge-ai) con datos que permanecen en local.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Agente de programación en local: el modelo puede integrarse en arneses como Claude Code o Codex para asistir en edición de código, refactorización y generación de parches directamente en el portátil del desarrollador, sin enviar el código a un servicio externo, gracias a su naturaleza on-device y a sus capacidades de coding agent.
- Asistente personal en teléfono: con unos 3 GB de memoria y 30 tokens/s en un iPhone 18 Pro Max, puede gestionar conversaciones multi-turno y tareas de agente (consultas, resúmenes, organización) manteniendo los datos privados en el dispositivo.
- Automatización de tareas con tool calling: al soportar function calling, puede orquestar llamadas a APIs locales o herramientas del sistema en flujos de agente multi-paso, por ejemplo para consultar calendarios, ficheros o servicios internos.
- Tutoría y resolución de problemas matemáticos: su nivel de razonamiento (medalla de oro en CMO 2026 según el autor) lo hace adecuado para asistencia educativa en matemáticas, con explicaciones paso a paso en inglés o chino.
- Procesamiento de documentos largos: la ventana de contexto largo permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Despliegue en entornos con privacidad estricta: en sectores como sanidad o legal, donde no se permite enviar datos a la nube, la ejecución local en GGUF con llama.cpp u Ollama permite usar el modelo sin salida de datos.
- Prototipado rápido en edge: la versión GGUF facilita probar el modelo en CPUs y GPUs de consumo con llama.cpp u Ollama antes de decidir un despliegue mayor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia / comparación |
|---|---|---|
| AA-Index | 11 | Primero entre modelos sub-20B según el autor |
| CMO 2026 (final oficial) | 123 / 126 | Certificación de medalla de oro |
| IMO 2026 (autoevaluación) | 32 | Corte de medalla de oro: 29 |
| Comparación global | — | Supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parámetros totales |

No se han publicado en la información disponible resultados numéricos de MMLU, HumanEval, GSM8K u otros benchmarks estándar. Las cifras anteriores proceden de la model card del autor y deben tratarse como afirmaciones del mismo hasta su verificación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada por cuantización; el repositorio GGUF ocupa 55,1 GB, lo que corresponde a la suma de todas las variantes publicadas, no a un único fichero.
- Uso de memoria en dispositivo móvil: unos 3 GB según el autor, alcanzando 30 tokens/s en un iPhone 18 Pro Max.
- Rendimiento sin restricción de memoria: 52 tokens/s en iPhone 18 Pro Max.
- GPU recomendadas: no especificadas en la información proporcionada. Por el tamaño total (15B) y los ~2,5B activos, las variantes GGUF cuantizadas de menor tamaño podrían caber en GPUs de consumo tipo RTX 4090, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: llama.cpp y Ollama son los entornos naturales para GGUF; el modelo base es compatible con transformers y con endpoints. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: solo se dispone de las cifras móviles citadas (52 y 30 tokens/s); no hay datos de throughput en servidor.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B / ~2,5B | no disponible (long-context) | Apache 2.0 | Primero en AA-Index sub-20B según el autor; enfoque on-device |
| Qwen3.6-35B-A3B | 35B / ~3B | no disponible | no disponible | Superado por MiniCPM5 en capacidad global según el autor, con más del doble de parámetros totales |
| Qwen3.5-35B-A3B | 35B / ~3B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Gemma-4-26B-A4B-it | 26B / ~4B | no disponible | no disponible | Alternativa MoE de mayor tamaño activo |
| LFM2.5-24B-A2B | 24B / ~2B | no disponible | no disponible | Comparable en parámetros activos |
| Nemotron-Lightning-30B-A3B | 30B / ~3B | no disponible | no disponible | Incluido en el radar comparativo del autor |

Los datos de los modelos competidores provienen únicamente de las gráficas comparativas de la model card; no se dispone de sus especificaciones detalladas ni de resultados numéricos independientes en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino están declarados oficialmente; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto: aunque se etiqueta como long-context, no se especifica la cifra exacta, lo que dificulta planificar despliegues que dependan de ventanas muy amplias.
- Riesgo de alucinación: como todo LLM, puede generar contenido plausible pero incorrecto; los benchmarks matemáticos son autoevaluaciones o certificaciones del autor y no sustituyen una validación en el dominio de uso.
- Cifras de rendimiento del autor: los resultados de AA-Index, CMO e IMO proceden de la model card y no se han verificado de forma independiente en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de los datasets y de las dependencias del ecosistema (arneses de agente) antes de un despliegue en producción.
- Formato GGUF: el repositorio contiene únicamente pesos cuantizados; para ajuste fino o experimentación con precisión completa habría que acudir al modelo base en safetensors.
- Memoria en dispositivo: las cifras de 3 GB y 30 tokens/s corresponden a un hardware concreto (iPhone 18 Pro Max); en dispositivos con menos memoria el rendimiento puede degradarse de forma significativa.
- Madurez: el repositorio tiene muy pocas descargas (7) y pocos likes (15) en el momento de la consulta, lo que indica una adopción todavía incipiente y escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF/blob/main/README-cn.md
- Informe técnico MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Referencia arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
