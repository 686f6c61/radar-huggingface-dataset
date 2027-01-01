# sl-hapy/Salist-Pocket-0.8B

## Resumen

Salist-Pocket-0.8B es un modelo multimodal de tipo image-text-to-text desarrollado por sl-hapy (Salist Labs), distribuido en formato GGUF y con un total de 752.393.024 parámetros de pesos según los metadatos del Hub. Está orientado a despliegue en dispositivo (on-device y móvil), con soporte declarado de persa (fa) e inglés (en), y capacidades de búsqueda, RAG, resumen, visión y tool calling.

El modelo se publica bajo licencia PolyForm Strict 1.0.0 (etiquetada como "other" en el Hub) y se acompaña de un dataset de referencia propio, sl-hapy/salist-persian-benchmarks. Su relevancia actual radica en la combinación de tamaño reducido (sub-1B), multimodalidad y soporte nativo de persa, un idioma con menos cobertura en modelos abiertos pequeños.

No obstante, la ficha se basa únicamente en los metadatos del Hub y la model card disponible: la información sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa o inexistente, lo que se refleja explícitamente en las secciones siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline image-text-to-text; librería gguf) |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene ficheros GGUF; no se detallan los tipos) |
| Idiomas soportados | Persa (fa), inglés (en) |
| Licencia | PolyForm Strict 1.0.0 (etiquetada como "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna del modelo. Los metadatos indican que es un modelo multimodal de pipeline image-text-to-text, lo que implica un componente de codificación visual acoplado a un modelo de lenguaje. El tamaño de pesos completo (752.393.024 parámetros) sitúa al modelo en la categoría sub-1B, coherente con su orientación a dispositivos móviles y on-device.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona únicamente un dataset asociado (sl-hapy/salist-persian-benchmarks) y etiquetas que apuntan a capacidades de búsqueda, RAG, resumen, visión, tool calling y modo de razonamiento (etiquetas think), sin especificar detalles de ingeniería. No se describe ninguna innovación técnica concreta (decodificación especulativa, atención lineal, hibridación, etc.).

## Capacidades

- Generación de texto conversacional en persa e inglés.
- Procesamiento de imagen y texto conjunto (image-text-to-text), con capacidades de visión declaradas en las etiquetas.
- Búsqueda y RAG (recuperación aumentada) según las etiquetas del repositorio.
- Resumen de documentos.
- Tool calling / function calling.
- Modo de razonamiento con etiquetas think (según la model card).
- Orientación a despliegue on-device y móvil.

## Casos de uso

- Asistente móvil sin conexión para usuarios persa: el modelo, al ser sub-1B y estar en GGUF, puede ejecutarse en teléfonos o dispositivos de borde para resúmenes y preguntas sobre texto en persa sin enviar datos a la nube.
- Búsqueda aumentada (RAG) en aplicaciones persa: integración en pipelines de recuperación para responder preguntas sobre documentos locales, aprovechando las etiquetas de búsqueda y RAG del modelo.
- Resumen de documentos cortos en inglés y persa: útil en aplicaciones de lectura o gestión de correo en dispositivos con recursos limitados.
- Extracción de información desde imágenes con texto (OCR asistido por visión): el pipeline image-text-to-text permite describir o resumir capturas y documentos fotografiados.
- Agentes ligeros con tool calling: el soporte de function calling permite conectarlo a APIs locales (calendario, notas, búsqueda) en asistentes de escritorio o móviles.
- Prototipado e investigación en modelos multilingües pequeños: sirve como base para experimentos comparative entre persa e inglés en entornos con GPUs modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (los ficheros GGUF del repo, 4.3 GB en total, apuntan a variantes cuantizadas; el tamaño exacto por variante no se detalla).
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: por tamaño (≈0,75B parámetros) y formato GGUF, es plausible en GPUs de consumo y en CPU, aunque no hay cifras oficiales.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; compatibilidad con endpoints declarada en las etiquetas ("endpoints_compatible").
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Licencia PolyForm Strict 1.0.0: restringe el uso comercial de forma significativa; revisar los términos antes de cualquier despliegue en producción.
- Riesgo de alucinación: al no haber datos de benchmarks ni evaluación pública, el comportamiento real en tareas de razonamiento y factualidad es desconocido.
- Idiomas: solo persa e inglés; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada, lo que limita planificar aplicaciones de contexto largo.
- Ausencia de información sobre entrenamiento (datos, sesgos, filtros): no se pueden evaluar sesgos conocidos.
- Modelo reciente con 0 descargas y 0 likes en el Hub: escasa validación comunitaria y poca evidencia empírica de fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sl-hapy/Salist-Pocket-0.8B
- Dataset de benchmarks: https://huggingface.co/datasets/sl-hapy/salist-persian-benchmarks
- Repositorio GitHub: https://github.com/sl-HapY/salist-pocket
- Sitio web del autor: https://salist.ir
- Modelo hermano (2B): https://huggingface.co/sl-hapy/Salist-Pocket-2B
- Telegram: https://t.me/salistai
