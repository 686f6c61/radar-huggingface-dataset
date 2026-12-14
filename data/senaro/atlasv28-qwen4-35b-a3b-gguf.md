# senaro/atlasv28-qwen4-35b-a3b-GGUF

## Resumen

Atlas v28 — Qwen4-35B-A3B GGUF es una cuantización en formato GGUF del checkpoint de investigación Atlas v28, desarrollado por el usuario senaro a partir del modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de generación de texto con arquitectura Mixture of Experts (MoE), con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, según se desprende del sufijo A3B de su nombre. Los metadatos del Hub indican 55.518.065.792 parámetros en los pesos completos, cifra que no coincide con el tamaño nominal del nombre y que conviene tratar con cautela.

El modelo está pensado como checkpoint de investigación orientado a una cohorte concreta de usuarios, no como un modelo de propósito general listo para producción. La model card advierte explícitamente de que no ha sido evaluado en seguridad, de que por diseño no ofrece líneas de ayuda en crisis y de que no debe usarse en contextos clínicos o de crisis. Es relevante ahora porque permite ejecutar localmente un modelo MoE de gran tamaño en hardware de consumo mediante cuantización GGUF, con soporte para plantilla de chat integrada y compatibilidad con llama.cpp reciente.

La distribución se ofrece en dos cuantizaciones: Q8_0 (59 GB) y Q4_K_M (36 GB). La licencia declarada es Apache 2.0, aunque al derivar de un modelo base de Qwen conviene verificar las condiciones del modelo original antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles no disponibles |
| Parametros totales | 35B nominales (metadatos del Hub: 55.518.065.792) |
| Parametros activos | ~3B (según sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (59 GB), Q4_K_M (36 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un modelo MoE derivado de Qwen/Qwen4-35B-A3B, con nomenclatura que sugiere 35 mil millones de parámetros totales y unos 3 mil millones activos por token. No se detalla en la model card la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o mecanismos de atención lineal.

Lo que sí se documenta es el proceso de cuantización: el checkpoint original senaro/atlasv28-qwen4-35b-a3b se ha convertido a GGUF en dos variantes, Q8_0 y Q4_K_M, y requiere una compilación reciente de llama.cpp con soporte para Qwen4. La plantilla de chat va integrada en el propio archivo GGUF y debe activarse con el flag `--jinja`.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` y la pipeline `text-generation`.
- Ejecución local mediante llama.cpp con soporte de plantilla de chat integrada.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con infraestructuras de inferencia estándar.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación local en investigación: el modelo puede ejecutarse en estaciones de trabajo con llama.cpp reciente para estudiar el comportamiento de un MoE de 35B cuantizado a Q4_K_M, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales: la plantilla de chat integrada y el flag `--jinja` permiten montar rápidamente un chatbot de pruebas sobre llama.cpp, adecuado para validar flujos antes de pasar a un modelo de producción.
- Evaluación comparativa de cuantizaciones: al ofrecerse Q8_0 y Q4_K_M, sirve para medir la degradación de calidad y el ahorro de memoria entre ambas variantes en una misma tarea.
- Despliegue en hardware con VRAM limitada: la variante Q4_K_M (36 GB) permite cargar el modelo en GPUs de 48 GB o en configuraciones multi-GPU de consumo, algo inviable con el checkpoint original en precisión completa.
- Investigación sobre alineación y seguridad: al ser un checkpoint sin evaluar en seguridad y que deliberadamente no ofrece líneas de crisis, es útil como caso de estudio de comportamientos no alineados en entornos controlados.
- Pruebas de integración con endpoints compatibles: el tag `endpoints_compatible` facilita conectarlo a servidores de inferencia tipo OpenAI-compatible para validar pipelines de aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 36 GB en disco y requiere al menos esa cantidad de memoria (GPU o RAM) para cargarse; Q8_0 requiere 59 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para Q8_0; para Q4_K_M, una RTX 6000 Ada (48 GB) o dos RTX 4090 (24 GB cada una) con reparto de capas.
- En GPU de consumo: Q4_K_M no cabe en una sola RTX 4090; es viable en configuraciones multi-GPU o con offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (requiere compilación reciente con soporte Qwen4 y flag `--jinja`); otros motores como vLLM u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Atlas v28 Qwen4-35B-A3B GGUF | 35B (MoE, ~3B activos) | no disponible | Apache 2.0 | GGUF | Hugging Face (senaro) |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE, ~3B activos) | no disponible | no disponible | safetensors (presumible) | Hugging Face (Qwen) |
| senaro/atlasv28-qwen4-35b-a3b | 35B (MoE, ~3B activos) | no disponible | no disponible | no disponible | Hugging Face (senaro) |

La comparativa se limita a las variantes del mismo linaje, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo no ha sido evaluado en seguridad y que no es apto para uso en crisis o contextos clínicos.
- Por diseño, el modelo no ofrece líneas de ayuda en situaciones de crisis, lo que supone un riesgo relevante en aplicaciones de atención a personas.
- Es un checkpoint de investigación orientado a una cohorte concreta, no un modelo de propósito general validado para producción.
- No hay información sobre sesgos conocidos, riesgo de alucinación ni cobertura idiomática.
- Discrepancia entre los parámetros nominales del nombre (35B) y los metadatos del Hub (55.518.065.792), que conviene resolver antes de dimensionar infraestructura.
- Aunque la licencia declarada es Apache 2.0, al derivar de Qwen/Qwen4-35B-A3B deben revisarse las condiciones del modelo base para uso comercial.
- Requiere una compilación reciente de llama.cpp con soporte Qwen4; versiones antiguas no cargarán el modelo correctamente.
- No se dispone de datos de benchmarks que permitan estimar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senaro/atlasv28-qwen4-35b-a3b-GGUF
- Modelo base intermedio: https://huggingface.co/senaro/atlasv28-qwen4-35b-a3b
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
