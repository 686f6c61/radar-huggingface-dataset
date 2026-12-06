# richardyoung/Qwen3.8-27B-SOM-heretic

## Resumen

Qwen3.8-27B-SOM-heretic es una variante afinada del modelo Qwen/Qwen3.8-27B, publicada por el usuario richardyoung en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text (acepta imagen y texto como entrada y genera texto), construido sobre la arquitectura qwen3_5 y distribuido en formato safetensors para la librería transformers. El sufijo "heretic" y las etiquetas uncensored, decensored y abliterated indican que el ajuste tiene como objetivo eliminar o atenuar los mecanismos de rechazo y alineación de seguridad del modelo base, de modo que responda a peticiones que el modelo original declinaría.

El modelo cuenta con 27.356.728.560 parámetros totales según los metadatos de safetensors (aproximadamente 27,4 mil millones), lo que lo sitúa en la franja de modelos densos de gran tamano orientados a despliegue en una o varias GPU de datacenter. El repositorio ocupa 54,8 GB, coherente con pesos en precisión de 16 bits. La ficha del modelo no proporciona información sobre longitud de contexto, composición del dataset de ajuste ni resultados de benchmarks.

La relevancia de esta ficha es doble: por un lado, documenta una práctica extendida en la comunidad open source (el "abliteration" o eliminación de direcciones de rechazo en el espacio de activaciones) y, por otro, advierte de que el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0, aunque las etiquetas incluyen también openrail++, lo que conviene verificar en la model card antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text) |
| Parametros totales | 27.356.728.560 (~27,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (etiquetas adicionales: openrail++) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 54,8 GB |
| Acceso | restringido (gated) |
| Descargas / likes | 92 / 0 |
| Fecha de creacion / actualizacion | 2026-11-05 / 2026-11-25 |

## Arquitectura y entrenamiento

La informacion disponible identifica la arquitectura como qwen3_5, la familia de transformers multimodal de Qwen empleada en el modelo base Qwen/Qwen3.8-27B. El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado a un decoder de lenguaje; sin embargo, la ficha no detalla la configuración exacta de capas, dimensiones ocultas ni el mecanismo de proyección visión-lenguaje. Tampoco se especifica si el modelo base incorpora mezcla de expertos, aunque el recuento de parámetros y la ausencia de la etiqueta MoE sugieren una arquitectura densa.

Respecto al entrenamiento, la etiqueta "heretic" y los términos uncensored, decensored y abliterated apuntan a una técnica de modificación de pesos orientada a suprimir la dirección de rechazo aprendida durante el alineamiento (RLHF/DPO) del modelo base. El procedimiento habitual consiste en calcular la diferencia media de activaciones entre prompts dañinos y benignos en capas intermedias y restar esa dirección de los pesos o de las activaciones. La ficha no publica el número de tokens de ajuste, la composición del dataset, ni si se empleó LoRA, fine-tuning completo o edición directa de pesos. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Procesamiento de imágenes junto con texto (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Respuestas a peticiones que el modelo base rechazaría, según la intención declarada del ajuste heretic/abliterated.
- Razonamiento y matemáticas: capacidad presumible del modelo base, no verificada en la información disponible.
- Generación de código: presumible por herencia del modelo base, sin datos específicos publicados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas no está relleno).
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como objeto de estudio para analizar cómo el abliteration altera las distribuciones de rechazo y qué efectos colaterales tiene sobre la calidad general de las respuestas, comparándolo con el Qwen3.8-27B original.
- Evaluación de robustez de filtros: permite a equipos de seguridad probar si sus capas de moderación externas (guardrails, clasificadores) siguen detectando contenido problemático cuando el modelo subyacente ha sido decensurado.
- Generación de descripciones de imágenes en dominios donde el modelo base aplica rechazos excesivos (por ejemplo, imágenes médicas o de anatomía), siempre con revisión humana y cumplimiento normativo.
- Prototipado de asistentes conversacionales con contexto visual para investigación interna, aprovechando el pipeline image-text-to-text y los 27,4 B de parámetros para respuestas de mayor calidad que modelos pequeños.
- Red teaming de productos: uso controlado para generar respuestas adversarias y entrenar clasificadores de seguridad propios antes de desplegar sistemas en producción.
- Estudio comparativo de cuantizaciones: al ser un modelo de ~27 B en safetensors (54,8 GB), es un banco de pruebas razonable para medir pérdida de calidad al pasar a 8 o 4 bits en pipelines de inferencia.
- Fine-tuning posterior para dominios específicos donde se requiera un modelo base sin sesgo de rechazo, con la cautela legal y ética correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 55 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 2×A100 80 GB, 2×H100 80 GB o una H200 141 GB.
- Cuantización a 8 bits: alrededor de 28-30 GB de pesos, viable en una A100 40 GB o una RTX 6000 Ada 48 GB.
- Cuantización a 4 bits: alrededor de 15-18 GB, potencialmente ejecutable en una RTX 4090 24 GB con contexto limitado.
- GPU consumer: solo con cuantización agresiva (4 bits) y ventanas de contexto reducidas; no cabe en 16 GB sin offloading.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM y TGI para serving de alto rendimiento (verificar compatibilidad con qwen3_5), llama.cpp/Ollama si se generan GGUF a partir de los pesos.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: al tratarse de un modelo multimodal, el codificador visual anade memoria y cómputo adicionales no cuantificados en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso |
|---|---|---|---|---|---|
| richardyoung/Qwen3.8-27B-SOM-heretic | ~27,4 B | no disponible | Si (image-text-to-text) | apache-2.0 / openrail++ | Restringido (gated) |
| Qwen/Qwen3.8-27B (base) | ~27,4 B | no disponible | Si | no disponible en esta ficha | no disponible |
| Otras variantes heretic/abliterated de la familia Qwen | variable | variable | variable | variable | variable |

La comparación con alternativas concretas no puede completarse con rigor porque la información proporcionada no incluye datos de benchmarks ni especificaciones del modelo base más allá del identificador. Se recomienda consultar la model card de Qwen/Qwen3.8-27B para obtener contexto, licencia y rendimiento de referencia.

## Limitaciones y advertencias

- El ajuste heretic/abliterated elimina o atenúa los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o sexualmente explícito; no es adecuado para aplicaciones de cara al público sin capas de moderación externas.
- Riesgo elevado de alucinación y de respuestas confiadas pero incorrectas, agravado por la ausencia de benchmarks publicados que validen la calidad tras el ajuste.
- El abliteration puede degradar capacidades generales (razonamiento, código, matemáticas) respecto al modelo base; no hay datos que cuantifiquen esa pérdida.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equivalente al del modelo original.
- Longitud de contexto no disponible, lo que impide planificar despliegues con ventanas largas.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de descargas.
- Licencia ambigua: se declara apache-2.0 pero también aparece la etiqueta openrail++; verificar los términos exactos antes de uso comercial, especialmente por la naturaleza del ajuste.
- El modelo base Qwen3.8-27B puede tener su propia licencia y condiciones de uso que se heredan; consultar la ficha original.
- Fecha de creación en 2026 y solo 92 descargas y 0 likes: ecosistema de validación muy limitado, sin evidencia de uso en producción.
- Responsabilidad legal del despliegue: el uso de un modelo decensurado puede incumplir normativas de contenido en la UE y otras jurisdicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-SOM-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper referenciado en las etiquetas: arxiv:2611.17846 (https://arxiv.org/abs/2611.17846)
- No se han encontrado en la información proporcionada otros enlaces a blogs, repositorios o demos.
