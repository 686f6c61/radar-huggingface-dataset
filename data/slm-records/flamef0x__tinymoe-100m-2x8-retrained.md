# SLM-Records/FlameF0X__TinyMoE-100m-2x8-retrained

## Resumen

TinyMoE-100m-2x8-retrained es un modelo de lenguaje causal basado en arquitectura de mezcla dispersa de expertos (Sparse Mixture of Experts) construido sobre la implementación Mixtral/Mistral de Transformers. Lo publica el usuario SLM-Records en Hugging Face, aparentemente derivado del trabajo previo de FlameF0X, y está orientado a investigación, aplicaciones en el borde y entornos con recursos muy limitados.

El modelo cuenta con 99.817.344 parámetros totales según los metadatos del Hub, de los cuales aproximadamente 22,5 millones se activan por token gracias a un enrutado que selecciona 2 de 8 expertos locales en cada capa. Su ventana de contexto es de solo 1024 tokens, lo que lo sitúa en la categoría de modelos experimentales de nicho más que en un asistente conversacional de propósito general.

Su relevancia radica en ser un ejemplo didáctico y reproducible de MoE de escala muy pequeña (alrededor de 100 millones de parámetros), con licencia MIT y entrenado sobre subconjuntos del corpus SmolLM (cosmopedia-v2 y fineweb-edu-dedup). Es interesante para estudiar enrutado de expertos, eficiencia de activación y despliegue en hardware modesto, no como alternativa competitiva a modelos frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts dispersa (MoE) sobre Mixtral/Mistral For Causal LM, transformer causal con 10 capas |
| Parametros totales | 99.817.344 (metadatos del Hub); 99.809.280 según la model card |
| Parametros activos | 22.544.640 por token (8 expertos por capa, 2 activos por token) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repositorio: 0,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue el esquema Mixtral/Mistral For Causal LM con 10 capas y una configuración MoE con 8 expertos locales por capa, de los cuales 2 se enrutan por token (`num_experts_per_tok: 2`). El desglose de parámetros publicado por el autor es: 24.576.000 en embeddings de entrada y LM Head, 4.423.680 en los bloques de atención, 30.720 en los routers MoE y 70.778.880 en los expertos (de los cuales se activan aproximadamente 17,6 millones por token). Los embeddings, la atención y los routers se activan siempre.

El entrenamiento se realizó sobre los subconjuntos `cosmopedia-v2` y `fineweb-edu-dedup` del corpus HuggingFaceTB/smollm-corpus. La model card no documenta el número de tokens procesados, la composición exacta del dataset, ni si hubo fases de ajuste por refuerzo (RLHF o DPO). El autor indica que el 5 de julio de 2026 se actualizaron los pesos, por lo que existen al menos dos versiones con las mismas etiquetas; no se especifica qué cambió entre ellas ni si las evaluaciones publicadas corresponden a la versión actual.

## Capacidades

- Generación de texto autoregresiva en inglés, con vocabulario en inglés y entrenamiento orientado a contenido educativo y web filtrado.
- Razonamiento básico y respuesta a prompts cortos, limitado por el tamaño del modelo y la ventana de contexto.
- Capacidad de enrutado MoE: activa solo 2 de 8 expertos por token, reduciendo el coste computacional en inferencia respecto a un denso equivalente en parámetros totales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidad multilingüe: no; el modelo está etiquetado únicamente como inglés.
- No se documentan modos especiales como thinking mode, visión o audio.
- Compatibilidad declarada con `text-generation-inference` y `endpoints_compatible` según los tags del Hub.

## Casos de uso

- Estudio experimental de enrutado MoE: el modelo permite analizar el reparto de tokens entre expertos con solo 10 capas y 8 expertos por capa, un coste de cómputo bajo para experimentos de interpretabilidad y visualización de routing.
- Entrenamiento educativo y prototipado de pipelines: sirve para validar scripts de `transformers` y `AutoModelForCausalLM` en un modelo de 0,4 GB de repositorio, sin necesidad de infraestructura GPU de gran escala.
- Evaluación de técnicas de eficiencia de inferencia: con 22,5 millones de parámetros activos por token, es un banco de pruebas barato para comparar decodificación especulativa, cuantización y batching frente a su activación teórica.
- Aplicaciones de borde con hardware muy restringido: los pesos caben en 0,4 GB y activan una fracción mínima por token, adecuado para demos en CPU o GPUs de gama baja con requisitos de baja latencia de memoria.
- Generación de texto corto en inglés como complemento de bajo coste: textos de hasta 1024 tokens, por ejemplo autocompletado o resúmenes muy breves en entornos con presupuesto de cómputo casi nulo.
- Benchmarking de pipelines de despliegue: compatible con `text-generation-inference` y con el servidor estándar de Hugging Face, útil para probar configuraciones de despliegue y monitorización antes de escalar a modelos mayores.
- Investigación sobre preentrenamiento a escala pequeña: reproduce un entrenamiento con corpus SmolLM (cosmopedia-v2 y fineweb-edu-dedup) para comparar curvas de pérdida frente a modelos densos de similar presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye únicamente fragmentos cualitativos de generación; se observa que el modelo produce texto gramaticalmente aceptable en inglés pero con incoherencias factuales y de coherencia discursiva en la muestra aportada, lo cual es esperable en un modelo de ~100 millones de parámetros totales y 22,5 millones activos.

## Requisitos de hardware

- VRAM estimada en inferencia: el repositorio de pesos ocupa aproximadamente 0,4 GB en safetensors. Con precisión de punto flotante estándar y el overhead de la caché KV (1024 tokens de contexto, 10 capas), la ocupación residente realista ronda 1-1,5 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Se puede ejecutar en GPUs de gama media como GTX 1660, RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí; además es viable en CPU con llama.cpp si se convierte a GGUF, aunque no se distribuyen pesos GGUF oficiales.
- Opciones de despliegue: `transformers` (soporte oficial en la model card), `text-generation-inference` (tag `text-generation-inference`), y APIs compatibles con endpoints del Hub. Para CPU, conversión manual a GGUF mediante `llama.cpp` (no documentada por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño de activación (22,5 millones de parámetros activos por token) se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyMoE-100m-2x8-retrained | 99,8M | 22,5M | 1024 tokens | MIT | Hugging Face |
| SmolLM-135M | ~135M (denso) | ~135M | 2048 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | ~1.100M (denso) | ~1.100M | 2048 tokens | Apache 2.0 | Hugging Face |
| Mixtral 8x7B | ~46.700M | ~12.900M | 32.768 tokens | Apache 2.0 | Hugging Face |

Notas: los modelos comparables citados son referencias de la misma familia de arquitectura o categoría de tamaño; no se dispone de datos de benchmarks del modelo evaluado para comparar rendimiento numéricamente. TinyMoE-100m-2x8 es el único de los listados con arquitectura MoE a escala de 100 millones de parámetros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse sobre `cosmopedia-v2` y `fineweb-edu-dedup` hereda los sesgos de dichos corpora en inglés.
- Riesgo de alucinación: alto para un modelo de esta escala; la propia muestra de la model card contiene afirmaciones factuales incorrectas y texto incoherente.
- Limitación de contexto: solo 1024 tokens, insuficiente para conversaciones largas, documentos extensos o tareas de resumen realistas.
- Limitación de idioma: únicamente inglés; no hay evidencia de capacidad multilingüe.
- Restricciones de licencia: MIT permite uso comercial sin restricciones significativas; conviene conservar el aviso de copyright.
- Advertencia de versionado: el autor señala que el 5 de julio de 2026 actualizó los pesos; no hay detalle del cambio ni evaluación de la nueva versión. Antes de producción, conviene fijar un commit específico del repositorio.
- Sin datos de evaluación: no hay benchmarks publicados; cualquier decisión de uso en producción debe ir precedida de evaluación propia.
- Advertencia de reproducibilidad: el tamaño de parámetros difiere ligeramente entre los metadatos del Hub (99.817.344) y la model card (99.809.280); conviene verificar el recuento real al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/FlameF0X__TinyMoE-100m-2x8-retrained
- Corpus de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Subconjunto `cosmopedia-v2`: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus/blob/main/cosmopedia-v2.md
- Subconjunto `fineweb-edu-dedup`: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus/blob/main/fineweb-edu-dedup.md
- Imágenes de entrenamiento enlazadas en la model card: https://cdn-uploads.huggingface.co/production/uploads/6615494716917dfdc645c44e/nIbUDUKq0tcpCn2MeUCQ2.png, https://cdn-uploads.huggingface.co/production/uploads/6615494716917dfdc645c44e/bpDSESVkhFtSXY7AkMU2d.png, https://cdn-uploads.huggingface.co/production/uploads/6615494716917dfdc645c44e/PsEMFu1mlUGX75YvACaXF.png y https://cdn-uploads.huggingface.co/production/uploads/6615494716917dfdc645c44e/VVxKDepVkCE5lQI7jqGK8.png
