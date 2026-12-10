# Thanh34/Huihui-GLM-5.3-Flash-abliterated-GGUF

## Resumen

Huihui-GLM-5.3-Flash-abliterated-GGUF es una versión "abliterated" (sin mecanismos de rechazo) del modelo multimodal zai-org/GLM-5.3-Flash, publicada por el usuario Thanh34 y derivada del trabajo de huihui-ai y de las cuantizaciones de unsloth. El modelo base es un transformer multimodal de tipo image-text-to-text con 320.759.404.382 parámetros totales (unos 320,8 mil millones), lo que lo sitúa en la categoría de modelos masivos que requieren infraestructura de servidor para su ejecución completa.

La operación de abliteration se ha aplicado de forma parcial: solo las capas 15 a 35 (indexación basada en cero) han sido modificadas, mientras que el resto de capas y todos los módulos de expertos permanecen intactos. Esto sugiere una arquitectura con mezcla de expertos (MoE), aunque el número de parámetros activos no está disponible en la información proporcionada. El resultado es un modelo con filtrado de seguridad reducido que puede generar contenido sensible o controvertido.

La relevancia de esta ficha radica en que documenta un caso de uso muy específico: la modificación de un modelo de gran escala para eliminar rechazos, distribuido en formato GGUF para su ejecución con llama.cpp. El repositorio ocupa 1.559 GB, lo que refleja el conjunto completo de cuantizaciones disponibles. La licencia es MIT, lo que permite uso comercial según los términos de dicha licencia, aunque el autor advierte explícitamente contra su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), presumiblemente con mezcla de expertos (MoE) |
| Parametros totales | 320.759.404.382 (unos 320,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (según el ejemplo de llama-cli con `-c 262144`) |
| Tipos de cuantizacion | GGUF, incluyendo UD-Q4_K_XL (cuantización dinámica unsloth); otras variantes no detalladas |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (derivados de unsloth/GLM-5.3-Flash-GGUF); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-5.3-Flash es un transformer multimodal de tipo image-text-to-text, según la etiqueta de pipeline de Hugging Face. La presencia de "expert modules" en la descripción de la abliteration confirma que se trata de una arquitectura de mezcla de expertos (MoE), aunque no se especifica el número de expertos ni los parámetros activos por token. El tamaño total de 320,8 mil millones de parámetros y el contexto de 262.144 tokens lo sitúan en la gama alta de modelos de contexto largo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La modificación abliterated consiste en la eliminación de direcciones de rechazo en las capas 15 a 35 mediante la técnica de abliteration implementada en remove-refusals-with-transformers, que proyecta fuera del espacio de activaciones las direcciones asociadas a respuestas de rechazo. Al aplicarse solo a un subconjunto de capas y dejar intactos los módulos de expertos, el efecto sobre el comportamiento global es parcial y potencialmente inconsistente entre dominios.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de imágenes y texto combinados (image-text-to-text), lo que permite tareas de descripción de imágenes, VQA y razonamiento visual.
- Razonamiento de contexto largo gracias a la ventana de 262.144 tokens.
- Capacidad de generación de código y matemáticas (heredada del modelo base, aunque no verificada con benchmarks en esta ficha).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Modo "thinking" o etiquetas think: no mencionado en la model card.
- Filtrado de seguridad reducido: el modelo puede generar contenido que el base rechazaría, incluyendo material sensible o controvertido.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration parcial (solo capas 15-35) afecta a la tasa de rechazos y a la coherencia en tareas sensibles, comparando con el modelo base sin modificar.
- Análisis de sesgos y robustez: al eliminar parte de los mecanismos de rechazo, se puede evaluar qué tipos de contenido emergen y en qué capas se concentra la representación de negativas, útil para investigación en interpretabilidad.
- Generación de texto creativo sin restricciones: para proyectos de ficción, guiones o narrativa que requieran explorar temas oscuros o controvertidos, el modelo ofrece menos bloqueos que el base, aunque con revisión humana obligatoria.
- Procesamiento de documentos largos con imágenes: la ventana de 262.144 tokens y la capacidad multimodal permiten analizar informes extensos con figuras, tablas e imágenes en una sola pasada, útil en entornos de investigación controlados.
- Experimentación con cuantizaciones GGUF en llama.cpp: el repositorio sirve como banco de pruebas para evaluar el rendimiento de cuantizaciones UD-Q4_K_XL en un modelo MoE de 320B, midiendo latencia y calidad en hardware consumer de gama alta.
- Desarrollo de pipelines de evaluación de seguridad: integrado en un entorno aislado, el modelo puede usarse para generar conjuntos de datos adversarios que alimenten clasificadores de contenido o sistemas de moderación.
- Traducción y generación bilingüe inglés-chino: aunque limitado a esos dos idiomas, el modelo puede emplearse en tareas de traducción técnica o generación de contenido en ambos idiomas con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 320,8 mil millones de parámetros, incluso en cuantización Q4 se requieren aproximadamente 160-180 GB de VRAM o memoria unificada. La cuantización UD-Q4_K_XL divide el modelo en al menos 6 archivos (según el ejemplo de llama-cli con `00001-of-00006`), lo que confirma un tamaño en disco del orden de 160-200 GB para esa variante.
- GPU recomendadas: para ejecución completa en GPU se necesitan múltiples A100 de 80 GB (al menos 3-4), H100 de 80 GB o configuraciones con memoria unificada de gran capacidad. Para ejecución parcial con offloading a CPU se puede usar una RTX 4090 de 24 GB junto con RAM del sistema.
- Cabe en GPU consumer: no de forma completa. Solo es viable con offloading parcial a RAM del sistema, lo que reduce drásticamente el throughput. Una RTX 4090 o RTX 3090 puede alojar algunas capas, pero no el modelo completo.
- Opciones de despliegue: llama.cpp (con el PR de unslothai para glm5next), y presumiblemente otros runners compatibles con GGUF como Ollama o LM Studio, aunque no se confirman en la información. Para el modelo base en safetensors se requeriría vLLM o TGI con soporte para la arquitectura GLM-5.3-Flash, no confirmado.
- Latencia y throughput estimados: no disponibles. La ejecución con offloading en consumer probablemente se sitúe en el rango de pocos tokens por segundo, mientras que en un servidor con múltiples A100/H100 el throughput sería sustancialmente mayor, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-GLM-5.3-Flash-abliterated-GGUF | 320,8B | 262.144 | MIT | GGUF | Abliteration parcial (capas 15-35), multimodal, en/zh |
| zai-org/GLM-5.3-Flash (base) | 320,8B | no disponible | no disponible | safetensors | Modelo original con filtrado de seguridad completo |
| unsloth/GLM-5.3-Flash-GGUF | 320,8B | no disponible | no disponible | GGUF | Cuantizaciones del base sin abliteration |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~320B) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de contenido sensible: el filtrado de seguridad se ha reducido significativamente, por lo que el modelo puede generar material controvertido, inapropiado o potencialmente dañino. El autor recomienda revisión humana rigurosa.
- No apto para todas las audiencias: los outputs pueden ser inapropiados para entornos públicos, menores o aplicaciones que requieran alta seguridad.
- Responsabilidad legal y ética: el usuario es el único responsable del cumplimiento de las leyes locales y de las consecuencias del uso del modelo.
- Uso recomendado solo para investigación y entornos controlados: el autor desaconseja explícitamente su uso en producción o en aplicaciones comerciales de cara al público.
- Abliteration parcial e inconsistente: al aplicarse solo a las capas 15-35 y dejar intactos los módulos de expertos, el comportamiento puede ser errático; algunas solicitudes pueden seguir siendo rechazadas mientras otras pasan sin filtro.
- Idiomas limitados: solo inglés y chino, lo que restringe su uso en castellano u otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual para esta variante; al ser una modificación de un modelo de gran escala, la alucinación sigue siendo un riesgo inherente.
- Tamaño prohibitivo: 320,8B parámetros requieren infraestructura de servidor o configuraciones con offloading masivo, lo que limita su accesibilidad y su latencia en entornos consumer.
- Licencia MIT: permite uso comercial según los términos de la licencia, pero las advertencias del autor sobre contenido sensible y responsabilidad legal prevalecen como recomendaciones de uso.
- Sin garantías de seguridad por defecto: el autor declara que huihui.ai no asume responsabilidad por las consecuencias derivadas del uso del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Thanh34/Huihui-GLM-5.3-Flash-abliterated-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Técnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- PR de unslothai para llama.cpp (glm5next): https://github.com/unslothai/llama.cpp/tree/glm5next/upstream
- Ko-fi de huihui-ai: https://ko-fi.com/huihuiai
