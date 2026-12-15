# NeutronTech-AI/StudiOn-Edge0-35B

## Resumen

StudiOn-Edge0-35B es una conversión al formato GGUF del modelo Edge0-35B-A3B-preview, publicado por NeutronTech-AI para su uso en la aplicación StudiOn, que ejecuta el modelo de forma local en macOS. El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 34.660.610.688 parámetros totales, derivado a su vez de Qwen3.6-35B-A3B, y distribuido bajo licencia Apache 2.0.

La relevancia de esta publicación radica en que empaqueta los pesos en el formato propietario del motor de inferencia de Edge0 (tres ficheros GGUF: base, prerouter y lora, más tokenizer y plantilla de chat) con hashes SHA-256 verificables y un registro de procedencia. No se ha realizado ningún entrenamiento ni ajuste adicional: es una conversión de formato sin cambios en los pesos.

Al tratarse de una conversión de un modelo preview y no de un lanzamiento con documentación técnica propia, la información disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible (el sufijo A3B del modelo base sugiere aproximadamente 3B activos, dato no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; niveles de cuantizacion concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base.gguf, prerouter.gguf, lora.gguf) más tokenizer.json y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo es una conversión directa de Edge0/Edge0-35B-A3B-preview (revisión e21098e7faa916a00f5493795f12f20497d032bb), que a su vez se construye sobre Qwen3.6-35B-A3B. La arquitectura es de tipo mixture-of-experts, según las etiquetas del repositorio, con 34.660.610.688 parámetros totales en los metadatos del Hub. El sufijo "A3B" del nombre del modelo base apunta a un diseño con aproximadamente 3.000 millones de parámetros activos por token, aunque la model card no lo confirma explícitamente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. La conversión se realizó con las herramientas de assets de Edge0 (tools/assets/edge0_35b en el repositorio github.com/Edge0-AI/edge0) sin entrenamiento ni ajuste posterior. El repositorio incluye un fichero provenance.json que documenta el proceso de conversión y un assets.tsv con roles, tamaños y hashes.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como "conversational" e incluye chat_template.jinja.
- Razonamiento y código: capacidades esperables por herencia de Qwen3.6-35B-A3B, no documentadas específicamente en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local en macOS mediante la aplicación StudiOn, que descarga los ficheros en ~/Library/Application Support/StudiOn/Models/.

## Casos de uso

- Asistente conversacional local en macOS: StudiOn descarga el modelo en el primer arranque y lo ejecuta en el equipo del usuario, lo que permite conversaciones privadas sin enviar datos a la nube.
- Prototipado de aplicaciones de chat sin conexión: el paquete GGUF con tokenizer y plantilla de chat permite integrar el modelo en pipelines locales para pruebas de concepto.
- Evaluación de modelos MoE en hardware de consumo: con unos 3B de parámetros activos estimados, es un candidato para medir latencia y calidad en equipos con memoria unificada (Apple Silicon).
- Generación de texto y resúmenes en flujos de trabajo personales: el formato conversacional y la licencia Apache 2.0 facilitan su uso en herramientas internas.
- Investigación sobre cuantización y formatos GGUF: los hashes SHA-256 y el registro de procedencia permiten reproducir y auditar la conversión.
- Integración en entornos compatibles con endpoints: el repositorio está etiquetado como "endpoints_compatible", lo que facilita su despliegue en infraestructuras que sirvan modelos GGUF.
- Base para ajuste fino posterior: al ser Apache 2.0 y estar en GGUF, puede servir como punto de partida para adaptaciones, aunque requeriría reconvertir los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero base.gguf ocupa 21.749.830.528 bytes (aproximadamente 20,3 GiB); el conjunto completo del repositorio es de 22,0 GB. Con cuantización adicional o descarga parcial de expertos, el requisito podría reducirse, pero no hay datos publicados.
- GPU recomendadas: no disponible. El modelo está orientado a ejecución local en Mac (memoria unificada de Apple Silicon), según la model card.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño, requeriría GPUs con al menos 24 GB de VRAM en el formato actual.
- Opciones de despliegue: aplicación StudiOn (macOS) y el motor de inferencia de Edge0. Compatibilidad con llama.cpp, Ollama, vLLM o TGI no está documentada y el formato GGUF es específico del motor de Edge0 (ficheros base, prerouter y lora separados).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| StudiOn-Edge0-35B | 34,66B (MoE) | no disponible | Apache 2.0 | GGUF para StudiOn/Edge0 |
| Edge0-35B-A3B-preview | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Qwen3.6-35B-A3B | no disponible | no disponible | Apache 2.0 | Hugging Face (origen) |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una conversión de formato sin entrenamiento adicional: hereda cualquier limitación del modelo base Edge0-35B-A3B-preview, que es una versión preview.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- El formato GGUF está pensado para el motor de Edge0 y la aplicación StudiOn; no se garantiza compatibilidad con otras herramientas GGUF estándar.
- La licencia Apache 2.0 permite uso comercial, pero "Edge0" y "Qwen" son marcas de sus respectivos propietarios y StudiOn no está respaldado por ellos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- El tamaño de 22 GB limita su ejecución a equipos con memoria suficiente; no hay datos de cuantizaciones más pequeñas.
- La fecha de creación (2026-12-15) y el estado preview del modelo base aconsejan precaución en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NeutronTech-AI/StudiOn-Edge0-35B
- Modelo base: https://huggingface.co/Edge0/Edge0-35B-A3B-preview
- Repositorio de herramientas Edge0: https://github.com/Edge0-AI/edge0
