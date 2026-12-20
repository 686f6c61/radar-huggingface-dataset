# sl-hapy/Salist-Pocket-2B

## Resumen
Salist-Pocket-2B es un modelo multimodal de tipo image-text-to-text desarrollado por Salist Labs (sl-hapy), orientado a ejecución en dispositivo (on-device) y dispositivos móviles. Su pipeline es image-text-to-text y está etiquetado como multimodal y de visión, con soporte declarado para tool calling, modo thinking (etiquetas think) y conversación. El modelo se distribuye en formato GGUF y con soporte declarado para LiteRT-LM, lo que lo orienta a despliegue local en móvil y entornos con recursos limitados.

El modelo tiene 1.881.825.088 parámetros según los metadatos del Hub (aproximadamente 1,9B) y está especializado en persa (fa) e inglés (en). Su relevancia radica en cubrir el nicho de modelos pequeños, multimodales y con capacidad de razonamiento y uso de herramientas para persa, un idioma con escasa representación en modelos open source de este tamaño. El repositorio ocupa 27,7 GB, lo que sugiere la coexistencia de múltiples variantes o cuantizaciones en el mismo repo.

La licencia es Polyform Strict 1.0.0, una licencia restrictiva que no equivale a una licencia open source permisiva y que condiciona el uso comercial. Los datos de arquitectura, entrenamiento y benchmarks publicados en la model card no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline image-text-to-text; multimodal con visión) |
| Parametros totales | 1.881.825.088 (aprox. 1,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribución en GGUF; variantes concretas no detalladas) |
| Idiomas soportados | persa (fa), inglés (en) |
| Licencia | Polyform Strict 1.0.0 (license: other) |
| Formato de pesos | GGUF (con soporte declarado para LiteRT-LM) |

## Arquitectura y entrenamiento
No se ha publicado información detallada sobre la arquitectura interna en la model card disponible. Los metadatos indican un pipeline image-text-to-text con capacidades multimodales y de visión, además de soporte para tool calling y modo thinking (etiquetas think). El número de parámetros (1,88B) y la distribución en GGUF con soporte LiteRT-LM apuntan a un diseño optimizado para inferencia en dispositivo y móvil, pero no se especifica si se trata de un transformer denso, híbrido u otra variante.

Tampoco hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Se referencia el dataset sl-hapy/salist-persian-benchmarks, que parece orientado a evaluación en persa, pero no se detalla su contenido ni su uso en el entrenamiento. No se describen innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades
- Generación de texto conversacional en persa e inglés.
- Comprensión de imágenes y texto (pipeline image-text-to-text, capacidades de visión).
- Soporte de tool calling / function calling, según las etiquetas del modelo.
- Modo thinking con etiquetas think para razonamiento explícito.
- Capacidades de agente y razonamiento multi-paso, declaradas mediante las etiquetas tool-calling y thinking.
- Ejecución on-device y en móvil, con soporte declarado para LiteRT-LM y formato GGUF.
- Capacidades multilingües limitadas a persa e inglés.
- No se declaran capacidades de audio ni de generación de imagen.

## Casos de uso
- Asistente móvil offline en persa: el modelo puede ejecutarse en dispositivo vía LiteRT-LM o GGUF y atender consultas conversacionales sin conexión, aprovechando su tamaño de 1,9B para caber en memoria de un smartphone de gama media-alta.
- Descripción y análisis de imágenes en local: al ser image-text-to-text, puede procesar capturas o fotos del usuario y generar descripciones o respuestas en persa, útil en apps de accesibilidad o soporte visual sin enviar datos a la nube.
- Agente de automatización con tool calling: integrar el modelo en un asistente que invoque funciones (calendario, recordatorios, consultas locales) mediante function calling, con razonamiento multi-paso en modo thinking.
- Atención al cliente en persa: desplegar un chatbot que gestione conversaciones multi-turno en persa para negocios locales, con la ventaja de ejecución local y bajo coste de infraestructura.
- Traducción y asistencia bilingüe fa-en: usar el modelo para tareas de traducción, resumen o reescritura entre persa e inglés en entornos con requisitos de privacidad.
- Prototipado de investigación en PLN persa: emplear el modelo como base para experimentos de evaluación con el dataset salist-persian-benchmarks y para comparar el rendimiento en persa de modelos pequeños multimodales.
- Aplicaciones de visión asistida en campo: en escenarios sin conectividad (inspección, agricultura, educación), el modelo puede analizar imágenes y responder en persa en tiempo casi real en dispositivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card referencia el dataset sl-hapy/salist-persian-benchmarks, pero no se incluyen métricas concretas (MMLU, HumanEval, GSM8K u otras) en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 1,88B parámetros, una cuantización de 4 bits requeriría del orden de 1-1,5 GB de memoria, y en 8 bits del orden de 2 GB, aunque estos valores son estimaciones y no datos publicados.
- GPU recomendadas: no disponible. Por su orientación on-device y formato GGUF/LiteRT-LM, el despliegue previsto es en CPU/GPU integrada de móviles y equipos de consumo, no en GPU de datacenter.
- Cabe en GPU de consumo: previsiblemente sí en GPUs de consumo con 4-8 GB de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: GGUF (compatible con llama.cpp y derivados), LiteRT-LM para móvil; no se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparativa se limita a características declaradas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Salist-Pocket-2B | 1,88B | no disponible | fa, en | Polyform Strict 1.0.0 | GGUF, LiteRT-LM |
| Alternativas de ~2B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables concretos con los que contrastar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no se documenta evaluación de sesgos.
- Riesgo de alucinación: no cuantificado; como modelo de 1,9B, cabe esperar mayor propensión a errores factuales que modelos de mayor tamaño, aunque no hay datos publicados.
- Limitaciones de contexto e idioma: solo se declaran persa e inglés; la longitud de contexto no está disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Polyform Strict 1.0.0 es una licencia restrictiva; no es open source permisiva y el uso comercial está condicionado. Es imprescindible revisar el archivo LICENSE antes de cualquier despliegue en producción.
- Caveats para producción: no hay benchmarks publicados, ni datos de arquitectura, ni de entrenamiento; el repositorio de 27,7 GB sugiere múltiples variantes cuya calidad individual no está documentada. La ausencia de métricas dificulta validar el modelo frente a alternativas.
- Soporte de despliegue limitado a GGUF y LiteRT-LM según la documentación; no se declara soporte para servidores de inferencia de datacenter.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sl-hapy/Salist-Pocket-2B
- README en inglés: https://huggingface.co/sl-hapy/Salist-Pocket-2B/blob/main/README_EN.md
- Dataset de benchmarks: https://huggingface.co/datasets/sl-hapy/salist-persian-benchmarks
- Repositorio GitHub: https://github.com/sl-HapY/salist-pocket
- Space de demostración: https://huggingface.co/spaces/sl-hapy/Salist-Pocket
- Sitio web: https://salist.ir
- Canal de Telegram: https://t.me/salistai
- Página de apoyo financiero: https://daramet.com/salist
