# Nirekjetti1/gpt-oss-20b

## Resumen
El repositorio Nirekjetti1/gpt-oss-20b es una réplica o copia subida por un tercero del modelo gpt-oss-20b, publicado originalmente por OpenAI como parte de su serie de modelos de pesos abiertos gpt-oss. Se trata de un modelo de generación de texto de tipo transformer con arquitectura Mixture-of-Experts (MoE), con 21.000 millones de parámetros totales y 3.600 millones activos, pensado para casos de uso locales, de baja latencia o especializados. El modelo destaca por su licencia Apache 2.0 permisiva, su capacidad de razonamiento configurable (bajo, medio, alto) y su soporte nativo para tareas agénticas como function calling, navegación web y ejecución de código Python.

La relevancia de este lanzamiento radica en que OpenAI libera pesos abiertos bajo una licencia permisiva, algo poco habitual en la compañía, y lo hace con cuantización MXFP4 aplicada durante el post-entrenamiento sobre los pesos MoE, lo que permite ejecutar el modelo en torno a 16 GB de memoria. El modelo se entrenó con el formato de respuesta harmony, que debe aplicarse obligatoriamente para obtener resultados correctos. Esta ficha se basa en la información disponible en el repositorio y en la model card del autor; el repositorio de Nirekjetti1 tiene 0 descargas y 0 likes, y un tamaño de 41,3 GB, lo que sugiere una copia no oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parámetros totales | 21B (según model card) |
| Parámetros activos | 3,6B |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 (8-bit), cuantización post-entrenamiento de pesos MoE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer con capas Mixture-of-Experts, con 21.000 millones de parámetros totales de los que 3.600 millones están activos por token. Los pesos MoE fueron cuantizados en MXFP4 durante el post-entrenamiento, lo que reduce el requisito de memoria hasta aproximadamente 16 GB y permite ejecutarlo en hardware de consumo. El modelo se entrenó con el formato de respuesta harmony de OpenAI, que estructura los turnos de conversación y las etiquetas think; la model card advierte que debe usarse exclusivamente con este formato, ya que de lo contrario el modelo no funciona correctamente.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo es completamente ajustable mediante fine-tuning de parámetros y que ofrece acceso completo a la cadena de pensamiento (chain-of-thought), lo que facilita la depuración y aumenta la confianza en las salidas, aunque no está pensado para mostrarse a usuarios finales. Se permite configurar el esfuerzo de razonamiento en tres niveles (bajo, medio, alto) según las necesidades de latencia.

## Capacidades
- Generación de texto conversacional y razonamiento con esfuerzo configurable (bajo, medio, alto).
- Acceso completo a la cadena de pensamiento mediante etiquetas think, útil para depuración.
- Soporte nativo de function calling y tool calling.
- Capacidades agénticas: navegación web y ejecución de código Python.
- Salidas estructuradas (Structured Outputs).
- Ajustable mediante fine-tuning de parámetros.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso
- Asistentes de razonamiento local: el modelo puede ejecutarse en un equipo con 16 GB de memoria y ofrecer respuestas razonadas con cadena de pensamiento visible, adecuado para entornos de desarrollo sin conexión a la nube.
- Agentes con function calling: integración en flujos agénticos donde el modelo invoque herramientas externas (APIs, bases de datos) mediante tool calling nativo, con esfuerzo de razonamiento ajustable según la latencia requerida.
- Ejecución de código Python en pipelines de análisis: el modelo puede generar y ejecutar código Python como parte de un agente, útil para tareas de automatización y prototipado.
- Navegación web automatizada: uso del modelo como agente que consulta páginas web y sintetiza información, aprovechando su soporte nativo de browsing.
- Generación de salidas estructuradas: producción de JSON u otros formatos estructurados para integración en sistemas backend, gracias a Structured Outputs.
- Fine-tuning para dominios especializados: al ser ajustable y tener licencia Apache 2.0, se puede adaptar a tareas concretas (soporte técnico, clasificación, extracción) sin restricciones copyleft.
- Despliegue en producción de baja latencia: con 3,6B parámetros activos, el modelo ofrece latencia reducida frente a modelos densos de tamaño similar, adecuado para servicios interactivos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 16 GB con cuantización MXFP4, según la model card.
- GPU recomendadas: no se especifican modelos concretos para el 20b; la model card menciona H100 o MI300X para el 120b, pero para el 20b solo indica que cabe en 16 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM (por ejemplo, RTX 4080/4090 o superiores), según el requisito de memoria indicado.
- Opciones de despliegue: Transformers (pipeline y `transformers serve`), vLLM (versión 0.10.1+gptoss con wheels específicos), Ollama (`ollama pull gpt-oss:20b`), LM Studio (`lms get openai/gpt-oss-20b`), PyTorch/Triton mediante implementaciones de referencia del repositorio gpt-oss.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b | 21B | 3,6B | No disponible | Apache 2.0 | Pesos abiertos en Hugging Face |
| gpt-oss-120b | 117B | 5,1B | No disponible | Apache 2.0 | Pesos abiertos en Hugging Face |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible en la información es con gpt-oss-120b, el modelo hermano de mayor tamaño (117B totales, 5,1B activos), orientado a producción y uso general con razonamiento alto, que cabe en una GPU de 80 GB. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- El modelo debe usarse exclusivamente con el formato de respuesta harmony; de lo contrario, no funciona correctamente.
- La cadena de pensamiento completa es accesible, pero no está pensada para mostrarse a usuarios finales.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de idioma.
- La longitud de contexto no está disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- El repositorio Nirekjetti1/gpt-oss-20b es una copia de terceros con 0 descargas y 0 likes; se recomienda usar el repositorio oficial openai/gpt-oss-20b para garantizar integridad y soporte.
- La licencia Apache 2.0 permite uso comercial sin restricciones copyleft, pero se debe verificar que la copia de terceros mantenga los términos y la procedencia correcta.
- El tamaño del repositorio (41,3 GB) es considerablemente mayor que el requisito de memoria de inferencia (16 GB), lo que puede deberse a pesos sin cuantizar o a artefactos adicionales; no se infiere el tamaño de los pesos a partir del recuento de parámetros.
- No se han publicado resultados de benchmarks, por lo que no se puede evaluar el rendimiento real frente a alternativas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Nirekjetti1/gpt-oss-20b
- Repositorio oficial de gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b
- Repositorio oficial de gpt-oss-120b: https://huggingface.co/openai/gpt-oss-120b
- Colección gpt-oss en Hugging Face: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Web oficial: https://gpt-oss.com
- Guías (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Paper / model card: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio GitHub de gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Lista de recursos gpt-oss: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
- Guía de Transformers: https://cookbook.openai.com/articles/gpt-oss/run-transformers
- Guía de vLLM: https://cookbook.openai.com/articles/gpt-oss/run-vllm
- Guía de Ollama: https://cookbook.openai.com/articles/gpt-oss/run-locally-ollama
- Documentación de Transformers Serve: https://huggingface.co/docs/transformers/main/serving
- Ollama: https://ollama.com/download
- LM Studio: https://lmstudio.ai/
