# OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Heretic es una variante sin alineamiento de seguridad ("abliterated" o "decensored") del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por OS-Software. Se trata de un modelo denso de 52 capas y 29.776.626.688 parámetros (unos 30B) que procesa texto e imágenes (pipeline image-text-to-text) y que conserva la arquitectura, el tokenizador y la plantilla de chat del modelo original.

La modificacion se aplica de forma quirurgica: solo 44 de los 1.436 tensores del modelo han sido alterados, concretamente en las capas 21–25 y 27–43, mediante un fork propio de la herramienta Heretic (abliteration por Low-Rank Adaptation). El resto de tensores (1.392) son idénticos byte a byte a los del modelo base. El resultado es un modelo más permisivo con peticiones que el original rechazaría, empaquetado en BF16 (12 shards, 59,55 GB) y publicado bajo licencia Apache 2.0.

Es relevante porque ejemplifica el ecosistema de modelos "reducidos de seguridad" orientados a investigación de alineamiento y red-teaming, y porque el autor documenta el método técnico (fusión de LoRAs de rango 4 y 2 en un LoRA de rango 8) con un nivel de detalle inusual. Su público objetivo es investigación y experimentación, no despliegue en producción de cara al usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), 52 capas; familia muse_glimmer |
| Parametros totales | 29.776.626.688 (BF16) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BF16 (pesos publicados); versiones GGUF (NVFP4, INT4, entre otras) en repo separado |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 59,55 GB); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de meta-models/Muse-Glimmer-1.5-30B: un transformer denso de 52 capas con capacidades multimodales (entrada de imagen y texto, salida de texto) y alrededor de 29,8B de parámetros. La plantilla de chat original se mantiene sin cambios y emplea el parámetro `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`) en lugar de un interruptor de razonamiento binario.

No se trata de un modelo entrenado desde cero: es una edición de pesos. El proceso documentado por el autor consiste en (1) combinar un LoRA de rango 4 con dos actualizaciones de rango 2 en un LoRA de rango 8 sobre `self_attn.o_proj.weight` y `mlp.down_proj.weight` de las capas 21–25 y 27–43, ajustando cada actualización de rango 2 en el subespacio ortogonal a las direcciones de salida del rango 4 y mezclándolas con pesos de 0,5 y 0,25; (2) recopilar activaciones BF16 nuevas y reajustar la protección del lado de entrada y ambas actualizaciones de rango 2; y (3) sumar los deltas a los pesos originales en FP32, redondear una sola vez a BF16 y guardar los pesos fusionados. Se modificaron 44 tensores de un total de 1.436. La herramienta utilizada es un fork propio de Heretic, con activaciones extraídas de un GGUF BF16 de Unsloth.

El autor indica explícitamente que no ha publicado benchmarks del modelo BF16; los resultados que aparecen en la model card del repositorio GGUF corresponden únicamente a las cuantizaciones NVFP4 e INT4.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text).
- Modo de razonamiento configurable mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`, por defecto `xhigh`).
- Reducción de la alineación de seguridad: mayor predisposición a responder a peticiones que el modelo base rechazaría.
- Compatibilidad con el stack de transformers mediante `AutoModelForImageTextToText`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Generación de código, matemáticas y otras tareas de razonamiento: no disponible en la información proporcionada de forma explícita.

## Casos de uso

- Investigación de alineamiento: comparar las respuestas del modelo base y de esta variante sobre las mismas indicaciones para localizar dónde y cómo se manifiesta la reducción de alineación en las capas 21–25 y 27–43.
- Red-teaming y evaluación de salvaguardas: generar intentos de jailbreak o prompts adversarios para probar filtros de moderación en un pipeline de clasificación de contenido.
- Auditoría de seguridad de productos de IA: medir la robustez de filtros de entrada/salida frente a un modelo con alineación debilitada y calibrar umbrales.
- Estudio de técnicas de abliteration: reproducir el método de fusión de LoRAs de rango 4 y 2 documentado por el autor y comparar métricas de comportamiento antes y después de la edición de pesos.
- Análisis de sesgos y contenido sensible: examinar sistemáticamente respuestas a temas controvertidos en inglés y japonés para documentar sesgos y riesgos en investigación académica.
- Experimentos controlados de comparación cuantitativa: usar las cuantizaciones NVFP4 e INT4 del repositorio GGUF para estudiar cómo la cuantización afecta a la fidelidad de la reducción de alineación.
- Evaluación de modelos multimodales en entornos de laboratorio: probar respuestas a entradas imagen+texto en condiciones controladas, exclusivamente con fines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica expresamente que no ha evaluado el modelo BF16 y que los resultados publicados en la model card del repositorio GGUF corresponden solo a las cuantizaciones NVFP4 e INT4.

## Requisitos de hardware

- VRAM estimada en inferencia: los pesos BF16 ocupan aproximadamente 59,55 GB, por lo que se requiere del orden de 65–75 GB de VRAM para inferencia completa sin offloading (pesos más caché KV y activaciones).
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multigpu; H200/GB200 para mayor margen de contexto y concurrencia.
- Consumidores: no cabe un 30B en BF16 en una GPU de consumo. Con cuantizaciones GGUF (INT4/NVFP4) del repositorio aparte, el uso de memoria baja de forma sustancial y podría encajar en GPUs de 24 GB como la RTX 4090, aunque el autor no publica cifras de memoria ni de latencia concretas.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `device_map="auto"` (único método documentado); vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo en la información disponible, aunque las versiones GGUF permitirían, en principio, runtimes basados en llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Heretic (este) | 29,78B denso | No disponible | Sí (image-text-to-text) | Apache 2.0 | Hugging Face, 0 descargas, 1 like en el momento de la consulta |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29,78B denso | No disponible | Sí | Apache 2.0 | Hugging Face |
| Versiones GGUF del mismo autor (NVFP4, INT4) | 29,78B denso | No disponible | Sí | Apache 2.0 | Hugging Face (repo OS-Software/...-GGUF) |

No se dispone de datos de rendimiento comparativos ni de contexto entre el modelo base y esta variante en la información proporcionada.

## Limitaciones y advertencias

- Alineación de seguridad sustancialmente reducida: el propio autor advierte de que es más probable que el modelo genere contenido dañino, inexacto, sesgado u ofensivo que un modelo estándar.
- Uso previsto exclusivamente para investigación, estudios de alineamiento y red-teaming; el autor desaconseja desplegarlo en servicios públicos o de cara al usuario final.
- Riesgo elevado de alucinación y de respuestas incorrectas sin verificación independiente: todas las salidas deben tratarse como no confiables.
- Idiomas limitados a inglés y japonés; el rendimiento en castellano no está documentado.
- Longitud de contexto desconocida: no se puede dimensionar el uso para conversaciones o documentos largos.
- No hay benchmarks publicados del BF16 que acrediten qué se conserva y qué se degrada respecto al modelo base.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero los derechos y responsabilidades legales sobre el contenido generado recaen en el usuario.
- Frecuencia de actualización: 0 descargas y 1 like en el momento de la consulta; el modelo es reciente (creado el 24/12/2026) y no tiene comunidad ni validación externa.
- El autor declina toda garantía y responsabilidad por daños, pérdidas o consecuencias legales derivadas del uso.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versiones GGUF: https://huggingface.co/OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF
- Heretic (proyecto de ablitation): https://heretic-project.org
- Código de Heretic: https://github.com/p-e-w
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de Unsloth (activaciones y GGUF): https://huggingface.co/unsloth
