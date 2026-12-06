# tawkeed-sa/gpt-t1-mini

## Resumen

GPT T1 Mini es un modelo de lenguaje multimodal (texto e imagen) publicado por Tawkeed bajo licencia Apache 2.0, concebido como el motor lingüístico del dispositivo Tawkeed T1 Mini, equipado con una única GPU NVIDIA RTX PRO 4500 o 5000 Blackwell (32 o 48 GB de memoria). No se trata de un entrenamiento propio: los pesos son una copia byte a byte del build NVFP4 de NVIDIA sobre Qwen/Qwen3.8-27B, fijado en la revisión `482ca0f3832238542f8f5295dde86b5f22711d80` del repositorio `nvidia/Qwen3.8-27B-NVFP4`. El único contenido original del repositorio es la model card.

El modelo subyacente es un transformer denso de 27.800 millones de parámetros según la model card, con una arquitectura híbrida de atención lineal y atención completa, y una ventana de contexto de 262.144 tokens. El recuento real de parámetros en los ficheros safetensors asciende a 18.164.649.200, una discrepancia que conviene tener en cuenta al planificar el despliegue. La cuantización es mixta: NVFP4 (4 bits) en las capas MLP y la cabeza de salida, y FP8 en las capas de atención, lo que da un repositorio de 21,9 GB.

Su relevancia actual es doble. Por un lado, ejemplifica el patrón de empaquetado de modelos para hardware de borde con memoria limitada, empleando formatos de precisión reducida nativos de Blackwell. Por otro, forma parte de una familia de tres modelos (gpt-t1-mini, gpt-t1 y gpt-t1-max) que cubre desde 32 GB hasta 384 GB de VRAM. Tawkeed anuncia un post-entrenamiento futuro en árabe dialectal saudí, aún no publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (lineal y completa) |
| Parametros totales | 27,8 B según model card; 18.164.649.200 en safetensors |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) en MLP y cabeza de salida; FP8 en capas de atención |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build NVFP4 de NVIDIA, generado con modelopt) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso que combina capas de atención lineal con capas de atención completa, un esquema habitual para reducir el coste computacional y de memoria en contextos largos sin renunciar a la recuperación exacta de información. El modelo procesa entradas de texto e imagen, lo que lo sitúa en la categoría image-text-to-text. La ventana de contexto declarada es de 262.144 tokens.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO, ya que la model card no los detalla y el repositorio no incluye documentación técnica propia. La innovación técnica destacable es la cuantización: NVIDIA aplica NVFP4 a las capas MLP y a la cabeza de salida, y FP8 a la atención, un reparto que preserva mayor precisión en los mecanismos de atención, más sensibles a la cuantización agresiva. El hardware de referencia empleado por NVIDIA para validar el build es GB300. Tawkeed no ha publicado ningún proceso de post-entrenamiento propio; el anuncio de ajuste en árabe saudí queda pendiente de publicación en el mismo repositorio.

## Capacidades

- Generación de texto conversacional en árabe e inglés.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text), lo que permite describir, interpretar o razonar sobre contenido visual.
- Razonamiento multi-turno con ventanas de hasta 262.144 tokens, adecuado para documentos largos o historiales extensos.
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.8-27B, aunque no documentadas de forma específica en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito con etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional en dispositivo local: el modelo está dimensionado para ejecutarse en una sola GPU de 32 o 48 GB dentro del dispositivo Tawkeed T1 Mini, lo que permite desplegar un asistente con contexto de 262.144 tokens sin depender de la nube.
- Análisis de documentos largos con imágenes: informes, contratos o manuales que combinan texto y figuras pueden procesarse en una única pasada gracias a la ventana de contexto y a la entrada multimodal.
- Atención al cliente bilingüe árabe-inglés: la cobertura declarada de ambos idiomas encaja con mercados del Golfo, aunque la calidad en árabe dialectal aún no está validada por el autor.
- Procesamiento de imágenes en el borde: al ejecutarse en hardware Blackwell local, resulta apto para tareas de inspección visual o extracción de información de capturas y fotografías en entornos con requisitos de privacidad.
- Prototipado de agentes con contexto extenso: la ventana de 262.144 tokens permite mantener historiales de herramientas y resultados intermedios sin truncamiento agresivo, siempre que se valide el soporte real de function calling.
- Evaluación de cuantización NVFP4 en producción: sirve como referencia práctica para medir el impacto de NVFP4 más FP8 frente al modelo original en tareas reales sobre GPUs Blackwell.
- Despliegue en estaciones de trabajo con una sola GPU: equipos con RTX PRO 4500 o 5000 Blackwell pueden alojar el modelo completo en 21,9 GB de pesos, lo que simplifica la infraestructura frente a alternativas de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo aún no se ha medido en un dispositivo T1 Mini.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21,9 GB solo para los pesos; hay que añadir memoria para caché KV y activaciones, por lo que se recomienda un margen de varios GB.
- GPU de referencia del dispositivo: una NVIDIA RTX PRO 4500 Blackwell (32 GB) o RTX PRO 5000 Blackwell (48 GB).
- Hardware de validación de NVIDIA para el build NVFP4: GB300.
- GPU de consumo: no se especifica compatibilidad con GeForce; NVFP4 requiere soporte de arquitectura Blackwell, por lo que las RTX 40xx y anteriores no pueden ejecutar este formato sin reconvertir los pesos.
- Opciones de despliegue: transformers según la librería declarada; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible, y llama.cpp no soporta NVFP4 de forma nativa.
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT T1 Mini (tawkeed-sa) | 27,8 B (18,16 B en safetensors) | 262.144 | NVFP4 + FP8 | Apache 2.0 | Hugging Face, 69 descargas |
| Qwen/Qwen3.8-27B | 27,8 B | 262.144 | Original en BF16/FP16 | Apache 2.0 | Hugging Face (modelo base) |
| nvidia/Qwen3.8-27B-NVFP4 | 27,8 B | 262.144 | NVFP4 + FP8 | Apache 2.0 | Hugging Face (origen idéntico de los pesos) |

La comparación relevante es directa: GPT T1 Mini no difiere de `nvidia/Qwen3.8-27B-NVFP4` salvo en la model card. Frente al Qwen3.8-27B original, la diferencia es la cuantización, que reduce el tamaño a 21,9 GB a cambio de una posible pérdida de precisión no cuantificada públicamente. No se dispone de datos de rendimiento para establecer comparaciones de calidad.

## Limitaciones y advertencias

- Los pesos no son un entrenamiento propio: cualquier limitación del modelo base Qwen3.8-27B se hereda íntegramente, incluidos sesgos y riesgos de alucinación.
- El ajuste en árabe dialectal saudí está anunciado pero no publicado; la calidad en árabe se limita a la del modelo base.
- Discrepancia entre los 27,8 B declarados y los 18,16 B de los safetensors: conviene verificar el recuento real antes de dimensionar infraestructura.
- El modelo no ha sido medido en el dispositivo T1 Mini, según reconoce el autor; no hay datos de latencia ni de calidad en producción.
- La cuantización NVFP4 más FP8 puede degradar tareas sensibles a la precisión numérica, como matemáticas o código, sin que existan evaluaciones publicadas.
- El formato NVFP4 restringe el despliegue a hardware Blackwell; no es portable a GPUs anteriores sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el fichero LICENSE y la atribución a Qwen y NVIDIA.
- El repositorio tiene un historial mínimo (69 descargas, 0 likes) y una única revisión documentada; no hay garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tawkeed-sa/gpt-t1-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Familia GPT T1: https://huggingface.co/tawkeed-sa/gpt-t1 y https://huggingface.co/tawkeed-sa/gpt-t1-max
- Sitio del autor: https://tawkeed.ai
