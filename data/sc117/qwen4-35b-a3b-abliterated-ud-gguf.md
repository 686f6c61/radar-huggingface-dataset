# SC117/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

SC117/Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF de la variante "abliterated" del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, publicado por el usuario SC117 sobre el modelo base `unsloth/Qwen4-35B-A3B-GGUF`. La modificación "abliterated" elimina los mecanismos de rechazo del modelo original, orientándolo a tareas de red-teaming y generación sin filtros de contenido.

El repositorio ofrece cuantizaciones dinámicas (UD-GGUF) en nueve niveles, etiquetadas como "all 9 tiers", junto con un LoRA P3 activo, y está pensado para inferencia local mediante llama.cpp. El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada de imagen y texto, y el modelo se distribuye bajo licencia Apache-2.0 con soporte de inglés y chino.

Su relevancia radica en que combina un modelo MoE de contexto largo con cuantizaciones optimizadas para consumo de memoria reducido, lo que permite desplegarlo en hardware de consumo, aunque con las advertencias propias de una versión sin censura y de una cuantización no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles de capas y atención no disponibles |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | No disponible (etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinámico (UD-GGUF) en 9 niveles; nombres de niveles no disponibles |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, orientado a llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. El pipeline `image-text-to-text` indica que acepta entradas multimodales de imagen y texto. El modelo base es `unsloth/Qwen4-35B-A3B-GGUF`, una cuantización GGUF del Qwen4-35B-A3B original.

La variante "abliterated" se obtiene mediante una técnica de ablación de direcciones de rechazo en los pesos, que suprime el comportamiento de negativa del modelo base. El repositorio menciona además "tensor-transplant", "dynamic" y un LoRA P3, lo que sugiere una combinación de trasplante de tensores y ajuste fino con LoRA para la versión sin censura. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en el modelo original; esta información no está disponible en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento, con etiqueta "reasoning" en el repositorio.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Capacidades de contexto largo (etiqueta "long-context", sin cifra publicada).
- Soporte multilingüe limitado a inglés y chino.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Comportamiento sin filtros de contenido (abliterated/uncensored), orientado a red-teaming.
- Modo de razonamiento con etiquetas think: mencionado de forma indirecta por la etiqueta "reasoning"; no se detalla su funcionamiento.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo, al estar abliterated, permite generar respuestas sin filtros para probar la robustez de sistemas de moderación y detectar vulnerabilidades en pipelines de IA antes de desplegarlos.
- Inferencia local en equipos de consumo: las cuantizaciones UD-GGUF en nueve niveles permiten ejecutar un MoE de 35B en GPU con VRAM limitada mediante llama.cpp, seleccionando el nivel de cuantización según la memoria disponible.
- Asistencia multimodal en escritorio: el pipeline image-text-to-text permite describir imágenes, extraer texto de capturas o responder preguntas sobre contenido visual en aplicaciones locales sin depender de la nube.
- Procesamiento de documentos largos en inglés y chino: la etiqueta de contexto largo y el soporte bilingüe lo hacen adecuado para resumir o analizar documentos extensos en esos dos idiomas.
- Investigación sobre cuantización dinámica: el repositorio documenta nueve niveles UD-GGUF, lo que permite comparar el impacto de la cuantización en calidad y latencia dentro de un mismo modelo.
- Generación de contenido creativo sin restricciones: para proyectos de ficción o guiones donde se requiere explorar temas sensibles sin que el modelo se niegue a responder.
- Prototipado de aplicaciones de razonamiento: la etiqueta "reasoning" y la arquitectura MoE permiten experimentar con cadenas de razonamiento en entornos locales con coste reducido por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamaño del repositorio es de 488,6 GB, pero incluye los nueve niveles de cuantización, por lo que el tamaño de cada archivo individual no se detalla. El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del nivel de cuantización elegido, que no se especifica.
- Opciones de despliegue: llama.cpp (etiqueta `llama-cpp`); compatibilidad con vLLM, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos (MoE) | No disponible | Apache-2.0 | Hugging Face, GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / ~3B activos (MoE) | No disponible | No disponible | Hugging Face, GGUF |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / ~3B activos (MoE) | No disponible | Apache-2.0 | Hugging Face, GGUF |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B totales / ~3B activos (MoE) | No disponible | No disponible | Hugging Face |

El modelo se compara principalmente con sus propias variantes del mismo autor (GSQ-RCO, Strata, Basalt, Swift) y con el modelo base de unsloth. Los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- La versión abliterated elimina los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o sensible sin restricciones; su uso en producción requiere moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones que cuantifiquen la fiabilidad del modelo.
- El recuento de parámetros está sin verificar y no debe usarse para estimar VRAM ni tamaño de pesos.
- Soporte de idiomas limitado a inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización GGUF introduce pérdida de precisión respecto al modelo original; el impacto de cada nivel no está cuantificado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo derivado hereda las advertencias de la modificación abliterated.
- La información sobre contexto, benchmarks, hardware y despliegue es escasa; conviene validar el comportamiento antes de usarlo en entornos críticos.
- El repositorio ocupa 488,6 GB, lo que exige planificar el almacenamiento al descargar los distintos niveles.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Perfil del autor: https://huggingface.co/SC117
- Sitio del autor: https://sc117.org/zh/
- Ficha en OpenModelStats: https://openmodelstats.com/models/sc117/qwen4-35b-a3b-abliterated-ud-gguf
- Página de soporte del autor: https://sc117.org/support/
