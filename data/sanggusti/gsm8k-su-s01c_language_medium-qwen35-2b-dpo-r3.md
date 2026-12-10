# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3` es un modelo de lenguaje derivado de la familia Qwen 3.5 (identificador de arquitectura `qwen3_5_text` en el Hub), con 1.881.825.088 parámetros reales según los pesos en safetensors. El autor del repositorio es el usuario `sanggusti` y el modelo se ha publicado como un ajuste fino mediante DPO (Direct Preference Optimization) empleando la librería TRL, según las etiquetas del repositorio. El nombre sugiere un experimento de alineación sobre un modelo base de aproximadamente 2B de parámetros, orientado a tareas de razonamiento matemático (la cadena "gsm8k" alude al conjunto de evaluación GSM8K) y con una variante de idioma etiquetada como "su" y dificultad "medium".

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 3,9 GB, lo que es coherente con pesos en precisión de 16 bits para un modelo de ~1,88B de parámetros. La model card es la plantilla automática de Hugging Face y no contiene información sustantiva: no se documentan datos de entrenamiento, hiperparámetros, licencia, idiomas ni resultados de evaluación. Por tanto, la mayor parte de las especificaciones de esta ficha deben considerarse no disponibles y la ficha se limita a lo que puede inferirse de los metadatos del repositorio.

La relevancia de este modelo es limitada y de carácter experimental: se trata de un checkpoint de investigación de un autor individual, con cero descargas y cero "likes" en el momento de la consulta, sin model card completada y sin licencia declarada. Resulta útil como ejemplo de pipeline de DPO sobre un modelo Qwen 3.5 pequeño, pero no es recomendable como base para producción sin una evaluación propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer decoder-only de la familia Qwen 3.5, segun el tag de arquitectura del Hub) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (solo pesos safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el nombre incluye "su", posible referencia a sundanes, pero no se documenta) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Finetuning | DPO con TRL (segun tags) |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen3_5_text`, lo que sitúa al modelo dentro de la familia Qwen 3.5 de Alibaba, en su variante exclusivamente de texto (sin torre de visión). Con ~1,88B de parámetros y pesos en safetensors de 3,9 GB, el checkpoint corresponde presumiblemente a un modelo denso (no MoE) en precisión de 16 bits. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención ni sobre la longitud de contexto nativa, ya que la model card no los documenta.

En cuanto al entrenamiento, las únicas pistas son las etiquetas `trl` y `dpo`, que indican que el modelo se ha sometido a una fase de alineación por preferencias con Direct Preference Optimization sobre un modelo base (probablemente un Qwen 3.5 de ~2B). El nombre del repositorio incluye "gsm8k", lo que sugiere que el conjunto de preferencias o la evaluación se centró en problemas matemáticos de primaria/secundaria del benchmark GSM8K, y "s01c_language_medium" apunta a una variante de configuración experimental concreta. No se documentan el número de tokens de entrenamiento, la composición del dataset de preferencias, la tasa de aprendizaje, el número de épocas ni si hubo fases previas de SFT. Tampoco se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que el modelo está formateado para diálogo multi-turno.
- Razonamiento matemático: el nombre del repositorio referencia GSM8K, por lo que el ajuste DPO se orientó presumiblemente a mejorar la resolución de problemas aritméticos y de razonamiento de varios pasos.
- Generación de texto general: pipeline `text-generation` estándar de transformers.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede desplegarse en Inference Endpoints de Hugging Face.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible; el sufijo "su" podría indicar entrenamiento o evaluación en sundanes, pero no se confirma.
- Modo "thinking" explícito: no disponible.
- Visión o audio: no, la arquitectura es `qwen3_5_text` (solo texto).

## Casos de uso

- Evaluación de pipelines de DPO: el modelo sirve como checkpoint de referencia para estudiar cómo afecta una fase de DPO sobre un Qwen 3.5 de ~2B en tareas de razonamiento; útil en investigación sobre alineación.
- Experimentos académicos de razonamiento matemático: dado el nombre "gsm8k", puede emplearse para reproducir o comparar curvas de mejora en problemas tipo GSM8K frente al modelo base sin DPO.
- Prototipado rápido en local: con ~1,88B de parámetros y pesos de 3,9 GB, cabe en GPUs de consumo con 8-12 GB de VRAM en fp16, lo que permite iterar en estaciones de trabajo sin clúster.
- Generación de texto conversacional de bajo coste: para demos y pruebas de concepto de chatbots donde no se requiere alta calidad ni garantías de licencia.
- Fine-tuning posterior como base: al ser un modelo pequeño y en safetensors estándar, puede servir de punto de partida para SFT adicional con TRL en tareas específicas.
- Análisis de sesgos y robustez en modelos pequeños alineados con DPO: útil como caso de estudio en auditorías de modelos de investigación.
- No recomendable para atención al cliente en producción, generación de código crítica ni aplicaciones reguladas, dada la ausencia de licencia, documentación y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, GSM8K, HumanEval ni ninguna otra, y no se han encontrado evaluaciones externas del checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,8-4,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 6-8 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~2-2,5 GB de pesos; en 4 bits (si se generan GGUF propios): ~1,2-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, L4, A10). Para mayor throughput, A100 o H100 aunque el modelo es pequeño y no las aprovecha bien.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y GPUs Apple Silicon con 16 GB o más de memoria unificada.
- Opciones de despliegue: transformers (nativo), vLLM y TGI (compatibles con arquitecturas Qwen), llama.cpp/Ollama solo si se convierten los pesos a GGUF (no se publican cuantizaciones oficiales).
- Latencia y throughput estimados: no disponibles; al no haber benchmarks publicados no se pueden dar cifras fiables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3 | ~1,88B | no disponible | no disponible | Hub (0 descargas) | Checkpoint experimental DPO, sin model card |
| Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 tokens | Apache 2.0 | Hub, muy extendido | Alternativa documentada y con licencia permisiva |
| Qwen2.5-3B-Instruct | ~3,09B | 32.768 tokens | Qwen Research License | Hub | Mayor capacidad, licencia mas restrictiva |
| SmolLM2-1.7B-Instruct | ~1,71B | 8.192 tokens | Apache 2.0 | Hub | Modelo pequeno de Hugging Face, bien documentado |

La comparación con Qwen2.5 y SmolLM2 es aproximada: no se dispone de datos de benchmarks del modelo evaluado para contrastar rendimiento real. Se recomienda tratar esta tabla como referencia de categoría (modelos densos de 1,5-3B para texto) y no como comparación de calidad.

## Limitaciones y advertencias

- Model card vacía: no se documentan datos de entrenamiento, hiperparámetros ni evaluación, lo que impide auditar el modelo.
- Licencia no declarada: no hay permiso explícito de uso comercial; en la práctica, el uso en producción es jurídicamente arriesgado.
- Idiomas no documentados: el sufijo "su" sugiere un posible sesgo hacia sundanes, pero se desconoce el comportamiento en castellano.
- Riesgo de alucinación: al ser un modelo de ~1,88B ajustado con DPO sobre datos presumiblemente matemáticos, es esperable una tasa alta de alucinación en dominios generales.
- Sin benchmarks: no hay evidencia pública de calidad en GSM8K, MMLU ni código, pese a la referencia a GSM8K en el nombre.
- Cero tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusiones que permitan detectar problemas conocidos.
- Contexto desconocido: no se puede garantizar el soporte de conversaciones largas ni de documentos extensos.
- Riesgo de sesgos: no evaluados; los modelos pequeños alineados con DPO sobre datasets no documentados pueden amplificar sesgos del corpus de preferencias.
- No apto para producción sin evaluación propia: se recomienda validar en el dominio objetivo antes de cualquier despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3
- Paper de TRL (referencia del ecosistema de entrenamiento): no disponible en la informacion proporcionada
- Paper de DPO (Rafailov et al., 2023): no disponible en la informacion proporcionada
- Documentacion de Qwen 3.5: no disponible en la informacion proporcionada
- Calculadora de impacto de carbono (Lacoste et al., 2019), citada en la model card: https://mlco2.github.io/impact#compute
- Paper de Lacoste et al. (2019) referenciado en los tags: https://arxiv.org/abs/1910.09700
- Demo o espacio asociado: no disponible en la informacion proporcionada
