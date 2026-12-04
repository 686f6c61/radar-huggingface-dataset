# shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF

## Resumen

ApertureLine-12B es una colección de checkpoints en progreso (work in progress) publicada por el usuario shrugging-shoulders, derivada del modelo base google/gemma-4-12B-it. Se distribuye exclusivamente en formato GGUF y su propósito declarado es servir como material de prueba para experimentación, no como un modelo listo para producción. El nombre del repositorio incluye explícitamente la etiqueta WIP (work in progress), lo que indica que los pesos pueden ser inestables, incompletos o no representativos de una versión final.

El modelo cuenta con 11.907.350.576 parámetros totales (aproximadamente 11,9 mil millones), lo que lo sitúa en la gama de 12B. Al estar construido sobre gemma-4-12B-it, hereda la arquitectura y el ajuste conversacional del modelo instruct de Google, aunque la model card no documenta detalles sobre el proceso de ajuste adicional aplicado por el autor. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es limitada y debe entenderse en clave de advertencia: se trata de un checkpoint de prueba con muy poca tracción (752 descargas y 1 like en el momento de la consulta) y sin documentación técnica sustantiva. Resulta útil para quien quiera inspeccionar los GGUF publicados, pero no constituye una base recomendable para despliegues reales sin una evaluación previa exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-12B-it; no se detalla en la model card) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (los dos checkpoints publicados son Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura interna del modelo, más allá de que deriva de google/gemma-4-12B-it. No se documentan el número de capas, la dimensión de los embeddings, el tipo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se especifica si el modelo base emplea una arquitectura transformer densa o alguna variante híbrida.

Respecto al entrenamiento, no hay datos sobre el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado adicional sobre el modelo base. La única información concreta es la existencia de dos checkpoints publicados, identificados como "run 80" y "run 134", y cuyos archivos se denominan Checkpoint-182-Bf16-12B-Q8_0.gguf y Checkpoint-256-Bf16-12B-Q8_0.gguf respectivamente. La nomenclatura sugiere pasos o iteraciones de entrenamiento, pero no se aporta contexto sobre la metodología.

## Capacidades

- Generación de texto conversacional: al derivar de un modelo -it (instruct), se espera que mantenga la capacidad de mantener diálogos multi-turno, aunque no se ha verificado en esta versión WIP.
- Razonamiento y código: capacidades presumibles del modelo base gemma-4-12B-it, no confirmadas ni documentadas para este checkpoint.
- Tool calling / function calling: no disponible; la model card no lo menciona.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; los idiomas no están listados.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación comparativa de checkpoints: el modelo sirve para comparar el comportamiento de los dos GGUF publicados (run 80 y run 134) frente al modelo base, midiendo deriva en calidad conversacional.
- Pruebas de cuantización Q8_0: permite estudiar la pérdida de calidad de la cuantización Q8_0 sobre un modelo de ~12B en tareas de generación de texto.
- Investigación de ajustes incrementales: útil para analizar cómo evoluciona un fine-tuning entre pasos de entrenamiento (checkpoint 182 frente a 256).
- Docencia y experimentación con GGUF: adecuado en entornos académicos para ilustrar el flujo de publicación de checkpoints intermedios en formato GGUF.
- Validación de pipelines de inferencia: sirve como modelo de prueba para verificar que llama.cpp, Ollama u otros runners cargan correctamente GGUF de ~12B con cuantización Q8_0.
- Reproducción de resultados de terceros: quien necesite replicar experimentos que citen estos checkpoints concretos puede descargarlos, siempre asumiendo su carácter WIP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~11,9B en Q8_0 ocupa aproximadamente 12-13 GB de pesos, por lo que se necesitan en torno a 14-16 GB de VRAM para cargar el modelo con contexto moderado.
- GPU recomendadas: tarjetas con 16 GB o más de VRAM, como RTX 4080, RTX 4090, A6000, A100 o H100. En GPUs de 24 GB (RTX 3090/4090) cabe con holgura para contextos amplios.
- ¿Cabe en consumer GPU? Sí, en GPUs de gama alta con 16 GB o más. En tarjetas de 8-12 GB no cabría en Q8_0; sería necesario recurrir a cuantizaciones menores, que no se han publicado en este repositorio.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. No se ha confirmado compatibilidad con vLLM o TGI para este formato concreto.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ApertureLine-12B (este) | ~11,9B | no disponible | Apache 2.0 | GGUF (Q8_0) | Checkpoint WIP, sin benchmarks |
| google/gemma-4-12B-it | ~12B | no disponible | no disponible en esta ficha | safetensors (presumible) | Modelo base oficial de Google |
| Alternativas de ~12B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparación con alternativas de la misma categoría no puede completarse con rigor porque la información proporcionada no incluye especificaciones de otros modelos. Se recomienda consultar la ficha oficial de google/gemma-4-12B-it para contrastar contexto, licencia y rendimiento del modelo base.

## Limitaciones y advertencias

- Estado WIP: la propia model card advierte "Wet paint ahead!" y lo describe como una colección de checkpoints para pruebas. No debe usarse en producción sin validación exhaustiva.
- Sin benchmarks: no hay métricas publicadas que permitan estimar su calidad real frente al modelo base.
- Documentación mínima: se desconoce el proceso de entrenamiento, los datos utilizados y las capacidades exactas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin evaluación específica no puede acotarse.
- Sesgos: no documentados; al heredar del modelo base, podría arrastrar los sesgos de este, pero no se ha analizado.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar un rendimiento multilingüe adecuado.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de gemma-4-12B-it conviene verificar que los términos del modelo base sean compatibles con dicha licencia antes de explotarlo comercialmente.
- Cuantización única: solo se publican archivos Q8_0, lo que limita el despliegue en hardware con menos VRAM.
- Tracción mínima: 752 descargas y 1 like sugieren poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF
- Checkpoint run 80 (Checkpoint-182-Bf16-12B-Q8_0.gguf): https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Checkpoint-182-Bf16-12B-Q8_0.gguf
- Checkpoint run 134 (Checkpoint-256-Bf16-12B-Q8_0.gguf): https://huggingface.co/shrugging-shoulders/gemma-4-12B-ApertureLine-WIP-GGUF/blob/main/Checkpoint-256-Bf16-12B-Q8_0.gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
