# XDevvv/Qwen3.5-2B-MoE-A1.3B-abliterated-GGUF

## Resumen

XDevvv/Qwen3.5-2B-MoE-A1.3B-abliterated-GGUF es una conversión a formato GGUF del modelo luvette/Qwen3.5-2B-MoE-A1.3B-abliterated, un modelo de mezcla de expertos (MoE) derivado de la familia Qwen 3.5, con aproximadamente 1.888 millones de parámetros de pesos completos según los metadatos del Hub y 1.300 millones de parámetros activos por token (de ahí el sufijo "A1.3B"). El sufijo "abliterated" indica que se ha aplicado la técnica de abliteración para eliminar la dirección de rechazo en los pesos, con el objetivo de producir un modelo "uncensored" que responde a peticiones que el modelo base rechazaría.

La versión aquí documentada es una recopilación de cuantizaciones estáticas en formato GGUF generadas a partir del modelo base abliterado, con variedades que van desde Q2_K (1,1 GB) hasta f16 (3,9 GB), pasando por Q4_K_M, Q5_K_M y Q6_K, entre otras. El modelo está orientado a inferencia local en hardware modesto: con un tamaño de repositorio de 18,6 GB y cuantizaciones de 1-2 GB, es desplegable en GPUs de consumo e incluso en CPU con llama.cpp.

Es relevante porque combina tres tendencias activas en el ecosistema open source: arquitecturas MoE eficientes con pocos parámetros activos, modelos "sin censura" para investigación de alineación y evaluación de sesgos, y empaquetado estándar en GGUF para despliegue en herramientas como llama.cpp, Ollama o LM Studio. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo qwen3_5_moe con delta_net según metadatos del modelo |
| Parametros totales | 1.888.165.696 (según metadatos del Hub) |
| Parametros activos | 1.300 millones (según el nombre del modelo, sufijo A1.3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (GGUF estático) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors implícito en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de la familia Qwen 3.5, con etiquetas que indican componentes "qwen3_5_moe" y "delta_net" (posiblemente un mecanismo de atención o red delta). Los parámetros totales son 1.888.165.696 y los activos 1.300 millones, lo que implica que aproximadamente el 69 % de los parámetros se activan por token. No se dispone en la información proporcionada de detalles sobre número de expertos, número de expertos activos por token, dimensiones de capas o número de capas.

No se dispone de datos sobre el dataset de entrenamiento, número de tokens, composición, ni si se aplicaron fases de RLHF, DPO o similares. El modelo base luvette/Qwen3.5-2B-MoE-A1.3B-abliterated ha sido sometido a abliteración, una técnica de edición de pesos que identifica la dirección de rechazo en el espacio de activaciones y la proyecta fuera de los pesos, eliminando la tendencia del modelo a negarse a responder ciertas solicitudes. Esta versión GGUF es una cuantización estática generada por mradermacher (según los metadatos de la model card) y publicada por XDevvv. No se ha documentado ninguna innovación técnica adicional específica de esta conversión más allá del propio proceso de cuantización GGUF.

## Capacidades

- Generación de texto en inglés, orientada a conversación y uso libre.
- Modelo abliterado ("uncensored"): responde a peticiones que el modelo base rechazaría, útil para investigación de alineación y evaluación de sesgos.
- Arquitectura MoE con 1.300 millones de parámetros activos, diseñada para eficiencia en inferencia.
- Compatible con el ecosistema GGUF (llama.cpp, Ollama, LM Studio, entre otros).
- No hay evidencia en la información disponible de soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento (thinking mode).
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación de alineación y red teaming: el modelo abliterado permite estudiar cómo se distribuyen las respuestas sin rechazo frente a solicitudes sensibles, facilitando la evaluación de técnicas de seguridad en modelos MoE de pequeño tamaño.
- Evaluación de cuantizaciones GGUF: los distintos niveles (Q2_K a f16) permiten medir la degradación de calidad (perplejidad, coherencia) frente al modelo base en formato safetensors, siendo útil para calibrar estrategias de cuantización en modelos MoE.
- Despliegue local en hardware modesto: con cuantizaciones de 1,1-1,6 GB (Q2_K a Q5_K_M), el modelo puede ejecutarse en portátiles con GPU de 4-6 GB o incluso en CPU, para prototipos y pruebas de concepto.
- Generación de texto en inglés en entornos sin conexión: al estar en GGUF, puede integrarse en aplicaciones de escritorio o servidores sin acceso a APIs externas para tareas conversacionales generales.
- Investigación de sesgos y toxicidad: su condición de "uncensored" lo hace adecuado para estudiar cómo se manifiestan sesgos y contenido dañino en modelos pequeños sin filtros de rechazo.
- Benchmarking de eficiencia MoE: al tener 1.888 millones de parámetros totales y 1.300 millones activos, sirve para comparar el rendimiento de arquitecturas MoE frente a densas de tamaño similar en tareas de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,1 y 1,3 GB para Q2_K, 1,4 GB para Q4_K_M, 1,7 GB para Q6_K y 3,9 GB para f16, según los tamaños de los archivos GGUF. Hay que añadir el espacio de la caché KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones Q4/Q5/Q6. Para f16 se recomienda al menos 6-8 GB. Para concurrencia y mayor contexto, GPUs de 8-16 GB (RTX 3060, RTX 4070, RTX 4090) resultan adecuadas.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas con 4 GB o más de VRAM; también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. No se indica compatibilidad con vLLM, TGI o TensorRT-LLM para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| XDevvv/Qwen3.5-2B-MoE-A1.3B-abliterated-GGUF | 1.888 M | 1.300 M | no disponible | Apache 2.0 | GGUF | Abliterado, MoE, solo inglés |
| luvette/Qwen3.5-2B-MoE-A1.3B-abliterated | 1.888 M | 1.300 M | no disponible | Apache 2.0 | safetensors (base) | Modelo base sin cuantizar |
| mradermacher/Qwen3.5-2B-MoE-A1.3B-abliterated-i1-GGUF | 1.888 M | 1.300 M | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas/i1, mayor calidad que las estáticas |
| Qwen 3.5 MoE no abliterado (no disponible en la información) | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos proporcionados para comparar |

## Limitaciones y advertencias

- El modelo está abliterado ("uncensored"), lo que implica que puede generar contenido dañino, sesgado o inapropiado sin las salvaguardas habituales del modelo base. No se recomienda su uso en producción orientada a usuarios finales sin filtros adicionales.
- Riesgo de alucinación elevado por el tamaño reducido (1.888 millones de parámetros totales, 1.300 millones activos).
- Solo soporta inglés según la model card; no se ha verificado el comportamiento en castellano u otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.
- El tamaño del repositorio (18,6 GB) incluye múltiples cuantizaciones; no se recomienda descargarlo completo si solo se necesita una variante.
- La licencia Apache 2.0 permite uso comercial, pero el estado "abliterated" puede plantear problemas de responsabilidad legal según la legislación aplicable (por ejemplo, la Ley de IA de la UE).
- La model card original es de mradermacher (cuantizador) y no documenta datos de entrenamiento, benchmarks ni contexto; la información disponible es escasa para una evaluación rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/XDevvv/Qwen3.5-2B-MoE-A1.3B-abliterated-GGUF
- Modelo base: https://huggingface.co/luvette/Qwen3.5-2B-MoE-A1.3B-abliterated
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Qwen3.5-2B-MoE-A1.3B-abliterated-i1-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Qwen3.5-2B-MoE-A1.3B-abliterated-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
