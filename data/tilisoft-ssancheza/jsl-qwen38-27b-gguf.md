# tilisoft-ssancheza/jsl-qwen38-27b-GGUF

## Resumen

`jsl-qwen38-27b-GGUF` es una cuantización en formato GGUF del modelo Qwen3.8-27B afinado por el usuario tilisoft-ssancheza para generar código en JsLite, un lenguaje o dialecto propietario del autor del que no se ofrecen especificaciones publicadas. El modelo parte de `Qwen/Qwen3.8-27B`, del que hereda la arquitectura y el conocimiento general, y se distribuye como un único archivo de 16,7 GB en cuantización Q4_K_M, lo que permite ejecutarlo en una GPU de consumo de gama alta como la RTX 5090 citada en la model card.

La relevancia es limitada por ahora: el repositorio tiene 3 descargas y 0 likes, se creó el 28 de diciembre de 2026 y se actualizó el 30 de diciembre de 2026, y no incluye datos de evaluación ni documentación del proceso de afinado. Resulta útil como ejemplo de pipeline de especialización y cuantización de un modelo de ~27.000 millones de parámetros para un dominio de código concreto, pero no hay evidencia pública de su calidad frente al modelo base.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; todo dato ausente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (derivada de Qwen/Qwen3.8-27B; el autor no detalla la arquitectura) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones, según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (formato GGUF); no se publican otras variantes |
| Idiomas soportados | No disponibles (el campo de idiomas del Hub está vacío) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamaño del repositorio: 16,7 GB) |
| Modelo base | Qwen/Qwen3.8-27B |
| Tarea (pipeline) | text-generation |
| Tipo de repositorio | Cuantizado (base_model:quantized) del modelo base |
| Compatibilidad con endpoints | Sí (tag `endpoints_compatible`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. El repositorio es una cuantización del checkpoint `Qwen/Qwen3.8-27B`, con 26.895.998.464 parámetros según los metadatos del Hub, por lo que cabe esperar las características arquitectónicas del modelo base de Qwen, aunque el autor no las documenta y no deben darse por confirmadas sin consultar la model card original de Qwen3.8-27B.

Respecto al entrenamiento, la model card solo indica que se trata de "Qwen3.8-27B afinado para generar código JsLite". No se detallan el número de tokens de afinado, la composición del dataset, si hubo técnicas de alineación como RLHF o DPO, ni la metodología de cuantización empleada para producir el Q4_K_M. Tampoco se especifica qué es JsLite ni se enlaza una gramática, especificación o corpus de referencia, lo que impide evaluar la cobertura del lenguaje objetivo.

## Capacidades

- Generación de texto en formato conversacional (el repositorio incluye el tag `conversational`).
- Generación de código en JsLite, objetivo declarado del afinado.
- Capacidad general de generación de texto y razonamiento heredada del modelo base Qwen3.8-27B, aunque no se documenta explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponibles en la información proporcionada.
- Ejecución local mediante servidor HTTP: la model card describe un script de instalación que levanta un servidor en `127.0.0.1:18000`.

## Casos de uso

- Generación de código JsLite en un entorno local: el modelo está afinado para emitir código en este lenguaje y se distribuye en GGUF Q4_K_M, por lo que puede cargarse con llama.cpp en una máquina con RTX 5090 para autocompletar o traducir fragmentos de otros lenguajes a JsLite sin depender de la nube.
- Asistente de desarrollo integrado en el editor: al ser un modelo conversacional de ~27B cuantizado, puede servir como backend de un servidor HTTP local (`127.0.0.1:18000`) al que se consulte desde extensiones que expliquen o sugieran código JsLite.
- Migración de código legado: el afinado sobre el lenguaje objetivo permite pedirle la conversión de funciones escritas en otro lenguaje del mismo dominio a JsLite, revisando después el resultado manualmente dado que no hay benchmarks publicados.
- Documentación técnica asistida: generación de comentarios y documentación para módulos JsLite existentes, aprovechando la capacidad conversacional del modelo base.
- Prototipado de pipelines de cuantización: el repositorio sirve como referencia reproducible para especializar un modelo de ~27B con afinado y publicarlo en GGUF Q4_K_M, replicando el flujo en otros dominios.
- Evaluación de licencia permisiva para entornos corporativos: la licencia Apache 2.0 permite uso comercial sin restricciones de atribución adicionales más allá de las estándar de la licencia, aunque deben revisarse también las condiciones del modelo base Qwen.
- Pruebas de inferencia offline en equipos de desarrollo: con 16,7 GB de pesos, cabe en un único acelerador de gama alta, lo que permite experimentar con JsLite en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, evaluación de generación de código JsLite ni comparaciones con el modelo base Qwen3.8-27B.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,7 GB solo para los pesos en Q4_K_M; añadiendo caché KV y overhead del runtime, se recomienda reservar entre 18 y 22 GB de VRAM según la longitud de contexto configurada (la ventana real no está documentada).
- GPU recomendadas: la model card menciona explícitamente una RTX 5090 con Ubuntu 24.04. GPUs con 24 GB o más de VRAM (RTX 4090, RTX 5090, A6000, L40S, A100, H100) son las más adecuadas por margen de memoria.
- ¿Cabe en GPU de consumo? Sí, en tarjetas de gama alta con al menos 24 GB de VRAM. En GPUs de 16 GB o menos no cabe en su totalidad y requeriría división CPU/GPU o cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: el autor proporciona un script `instalar_llama.sh` que instala llama.cpp y levanta un servidor en `127.0.0.1:18000`. El formato GGUF también es compatible con llama.cpp, Ollama (requiere generación de Modelfile) y otros runtimes que lo soporten; vLLM y TGI no cargan GGUF de forma nativa en sus configuraciones habituales.
- Latencia y throughput estimados: no disponibles. No se publican cifras de tokens por segundo ni tiempos de primera token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jsl-qwen38-27b-GGUF | ~26,9 mil millones (26.895.998.464) | No disponible | No se han publicado benchmarks | Apache 2.0 | Hugging Face, GGUF Q4_K_M de 16,7 GB |
| Qwen/Qwen3.8-27B (modelo base) | ~27 mil millones | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en los datos proporcionados | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables documentados en la información proporcionada; la comparación natural es con su modelo base Qwen/Qwen3.8-27B, pero no hay datos de rendimiento de ninguno de los dos en este contexto.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay ninguna evidencia cuantitativa de que el afinado para JsLite haya mejorado la calidad del modelo base ni de su tasa de acierto en generación de código JsLite.
- Lenguaje objetivo sin especificar: JsLite no se define en la model card, ni se enlaza su gramática o documentación; existe riesgo de que el modelo invente sintaxis plausible si el corpus de afinado no cubre todos los constructos.
- Riesgo de alucinación: como ocurre en modelos cuantizados y afinados en dominios cerrados, puede generar código JsLite sintácticamente aceptable pero semánticamente incorrecto. No se ha publicado evaluación alguna.
- Licencia: se distribuye con Apache 2.0, pero debe verificarse que el modelo base Qwen/Qwen3.8-27B tenga una licencia compatible (no se ha indicado en la información disponible); la licencia de un derivado no puede ser más permisiva que la del modelo original.
- Contexto e idiomas desconocidos: no se documentan la longitud máxima de contexto ni los idiomas soportados, por lo que no se recomienda su uso en producción con ventanas largas ni en tareas multilingües sin validación previa.
- Repositorio sin adopción: 3 descargas y 0 likes en el momento de la consulta, sin discusiones ni reportes de la comunidad que permitan contrastar su calidad o mantenimiento.
- Instalación mediante script descargado de GitHub: el procedimiento recomendado ejecuta un script que instala dependencias y levanta un servidor local; conviene revisar su contenido antes de ejecutarlo en máquinas de producción.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/tilisoft-ssancheza/jsl-qwen38-27b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la utilidad de instalación referenciada en la model card: https://github.com/tilisoft-ssancheza/jsl-llama
- Script de instalación: https://github.com/tilisoft-ssancheza/jsl-llama/releases/latest/download/instalar_llama.sh
