# unNyx/Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX

## Resumen

Muse Glimmer 1.5 30B Uncensored es una release cuantizada de forma independiente del modelo base Muse Glimmer 1.5 30B, publicada por el usuario unNyx (con referencias a benANONYMOUS en la model card) y derivada de los repositorios meta-models/Muse-Glimmer-1.5-30B y AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF. No se trata de un modelo entrenado desde cero, sino de una distribuación en formatos GGUF y MLX pensada para inferencia local en Linux y Apple Silicon, con variantes de cuantización mixta etiquetadas como IQ1, IQ3, Q3 y Q5.

El repositorio registra 27.854.794.240 parámetros en los metadatos del Hub (clase 30B) y un tamaño total de 126,2 GB, lo que refleja la suma de múltiples artefactos de cuantización en dos formatos distintos. La arquitectura exacta del modelo base no se detalla en la información disponible. La release se presenta como "uncensored", es decir, sin el filtrado de contenido habitual, y declara soporte para inglés, chino y japonés bajo licencia Unlicense.

Su relevancia radica en la disponibilidad de builds locales de bajo bit para hardware con memoria limitada, usando una técnica de cuantización híbrida que preserva mayor precisión en tensores sensibles y comprime más agresivamente el resto. El repositorio acumula 11.177 descargas y fue actualizado el 27 de diciembre de 2026. No se publican resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse Glimmer 1.5 30B; arquitectura no detallada en la información proporcionada) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; clase 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1, IQ3, Q3, Q5 (cuantización híbrida/mixta de precisión, con asignación sensible a la sensibilidad de cada tensor) |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja) |
| Licencia | Unlicense |
| Formato de pesos | GGUF y MLX (safetensors como formato de librería MLX) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Muse Glimmer 1.5 30B: no se especifica si es un transformer denso, un MoE, un modelo híbrido o de estado espacial, ni se detallan parámetros activos, cabezas de atención o longitud de contexto nativa. Tampoco se documentan los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas del modelo original.

Lo que sí documenta la model card es el proceso de cuantización aplicado en esta release. Se trata de un enfoque híbrido de precisión mixta articulado en cuatro pasos: asignación de precisión guiada por sensibilidad, preservación selectiva de mayor precisión en tensores o rutas consideradas más críticas, compresión agresiva en los pesos menos sensibles y validación de cada build publicado. La model card indica explícitamente que las asignaciones tensor a tensor, los bits por peso efectivos y las mediciones de calidad no se incluyen y no deben inferirse del nombre de la etiqueta de cuantización. También se menciona el uso de imatrix (etiqueta presente en el repositorio), habitual para calibrar cuantizaciones de bajo bit en llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés, chino y japonés (pipeline etiquetado como "conversational"; pipeline del Hub no disponible).
- Modelo de tipo "uncensored": la release elimina o reduce el filtrado de contenido del modelo base, lo que amplía el rango de respuestas generadas.
- Razonamiento y escritura general: capacidades esperables de un modelo conversacional de clase 30B, aunque no se documentan evaluaciones específicas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada (el tag "opencode" sugiere uso en entornos de codificación, pero no se detalla la capacidad).
- Capacidades multilingües: limitadas a los tres idiomas declarados (en, zh, ja).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Despliegue local en Linux vía GGUF (llama.cpp y runtimes compatibles) y en Apple Silicon vía MLX.

## Casos de uso

- Asistente conversacional local en Linux: el modelo puede servirse con `llama-server` desde un GGUF cuantizado IQ3 o Q5 y consumirse mediante una API compatible con OpenAI, lo que permite integrarlo en aplicaciones de chat sin depender de servicios en la nube.
- Inferencia en Apple Silicon: los artefactos MLX están pensados para equipos Mac con chip de la serie M; un modelo de clase 30B en cuantización Q3 o IQ3 puede ejecutarse en Mac con memoria unificada de 32 GB o superior, según el tamaño real del artefacto.
- Entornos con restricciones de memoria: la variante IQ1 ofrece la compresión más agresiva del lineup, adecuada para máquinas con poca VRAM o RAM donde prima mantener el modelo en memoria frente a la fidelidad máxima.
- Investigación sobre cuantización: el repositorio permite comparar el comportamiento de cuatro familias (IQ1, IQ3, Q3, Q5) sobre el mismo modelo base, útil para estudiar la degradación de calidad por nivel de bits en tareas conversacionales.
- Generación de contenido sin filtros: al ser una build "uncensored", encaja en escenarios de escritura creativa o investigación donde el filtrado del modelo base resulta limitante, siempre con las advertencias legales y éticas correspondientes.
- Asistencia de codificación en local: el tag "opencode" y el ecosistema de runtimes (Unsloth, llama.cpp) apuntan a su uso como asistente de código en editores o pipelines locales, aunque no se documenta soporte formal de tool calling.
- Pruebas de despliegue en infraestructura propia: con formatos GGUF y MLX se puede evaluar el modelo en servidores Linux y flotas de Mac antes de decidir un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no se publican cifras por cuantización; el repositorio ocupa 126,2 GB en total al contener múltiples artefactos (IQ1, IQ3, Q3, Q5 en GGUF y MLX). Un modelo de 27,85B parámetros en Q5 requiere del orden de 18-20 GB solo en pesos (estimación orientativa, no proporcionada por el autor), y en IQ1 la huella sería sustancialmente menor; consúltese el tamaño real de cada archivo en la pestaña Files.
- GPU recomendadas: la model card no especifica GPUs concretas; los formatos GGUF son compatibles con CUDA, Metal y CPU vía llama.cpp, y MLX está restringido a Apple Silicon.
- Compatibilidad con GPU de consumo: posible en GPUs de consumo con VRAM suficiente para el artefacto elegido (por ejemplo, variantes IQ3/Q3 en tarjetas de 24 GB como la RTX 4090), sujeto al tamaño exacto publicado; no confirmado por el autor.
- Opciones de despliegue: Unsloth como flujo preferido según la model card (donde esté soportado), llama.cpp (`llama-cli` y `llama-server` con `-hf`), y runtimes MLX en macOS. El tag "endpoints_compatible" indica compatibilidad con endpoints del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX (este modelo) | 27,85B | No disponible | Sin benchmarks publicados | Unlicense | GGUF + MLX, Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | Clase 30B (mismo base) | No disponible | No disponible | No disponible | Hugging Face |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (cuantización padre) | Clase 30B | No disponible | No disponible | No disponible | Hugging Face, solo GGUF |
| Alternativas de clase 30B (otras familias) | No disponible en la información disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo base y la cuantización de la que deriva, que comparten pesos y difieren en formatos disponibles (esta release añade MLX) y en el empaquetado de cuantizaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una build "uncensored" sobre un modelo base sin ficha detallada, el riesgo de sesgos y contenido inapropiado no mitigado es mayor.
- Alucinación: no se publican evaluaciones; los niveles IQ1 y Q3 implican degradación de calidad frente a precisión completa, y la propia model card advierte de que la etiqueta de cuantización no garantiza calidad ni velocidad.
- Idiomas: solo inglés, chino y japonés; sin soporte declarado para castellano.
- Licencia: Unlicense (dominio público efectivo); conviene verificar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B, no disponible en esta información, antes de uso comercial.
- Las asignaciones exactas tensor a tensor y los bits por peso efectivos no se publican; los tamaños y la calidad real de cada artefacto deben comprobarse en la pestaña Files.
- Los artefactos GGUF y MLX no son intercambiables; la elección depende de la plataforma (Linux/cross-platform frente a Apple Silicon).
- La model card contiene enlaces a un repositorio con otro nombre de usuario (benANONYMOUS) distinto del autor del repo (unNyx); verificar el origen de los archivos antes de producción.
- No se documenta longitud de contexto, soporte de tool calling ni capacidades de agente; no asumirlos en diseños de producción.

## Enlaces

- Repositorio principal: https://huggingface.co/unNyx/Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización padre: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Enlace alternativo citado en la model card: https://huggingface.co/benANONYMOUS/Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX
- Más enlaces (papers, blogs, demos): no disponible en la información proporcionada.
