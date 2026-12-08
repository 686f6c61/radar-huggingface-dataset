# Xylolabs/gemma-4-31B-MLX-4bit

## Resumen

Gemma 4 31B MLX 4-bit es una cuantización en 4 bits de los pesos de texto del modelo google/gemma-4-31B, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer denso de 31B parámetros desarrollado por Google DeepMind, perteneciente a la familia Gemma 4, que combina arquitecturas densas y MoE en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B). Esta versión concreta elimina la torre de visión del modelo original y conserva únicamente los pesos de texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31B parámetros en equipos con memoria unificada de 32-36 GB, algo impensable con los pesos en BF16. El repositorio ocupa 17,8 GB y el autor reporta una divergencia KL media de 0,0313 frente a los pesos BF16 en WikiText-2, con una tasa de coincidencia top-1 del 93,3 %, lo que sitúa la pérdida de calidad en un rango aceptable para muchas tareas de generación.

El modelo base soporta ventanas de contexto de hasta 256K tokens, más de 140 idiomas, modos de razonamiento configurables y function calling nativo. Esta cuantización concreta está limitada a 32K de contexto según la guía de hardware del autor, y su licencia Apache 2.0 facilita el uso comercial sin las restricciones adicionales que arrastraban versiones anteriores de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4 31B) |
| Parametros totales | 30.697.345.280 (30,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K en el modelo base; 32K recomendado en esta cuantización según el autor |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | Más de 140 en el modelo base; no especificados para esta cuantización |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 17,8 GB |
| Libreria | mlx-lm 0.32.2 |
| Modalidad | Solo texto (torre de visión omitida) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 31B parámetros con atención estándar y ventana de contexto de hasta 256K tokens. Google DeepMind lo entrena con un corpus multilingüe que cubre más de 140 idiomas, e incorpora modos de razonamiento configurables (thinking modes) y soporte nativo del rol `system` en el chat template. La familia Gemma 4 incluye variantes densas y MoE; el 31B pertenece a las densas, por lo que activa la totalidad de sus parámetros en cada token generado.

Esta cuantización concreta aplica cuantización de 4 bits sobre los pesos de texto mediante el pipeline de Xylolabs (tensix-bfp-gptq), descartando la torre de visión del modelo original. El autor documenta una reconstrucción de los pesos el 2 de diciembre de 2026 que redujo la divergencia KL en WikiText-2 de 0,0681 a 0,0313. No se detalla en la información disponible la composición exacta del dataset de entrenamiento del modelo base, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto en más de 140 idiomas (heredado del modelo base).
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma.
- Function calling nativo para integración en pipelines de herramientas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Razonamiento multi-paso orientado a agentes autónomos.
- En esta cuantización: solo texto (sin visión, sin audio, sin vídeo).

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar y revisar código en un Mac Studio con 36 GB de memoria unificada, sin depender de la nube, gracias a los 17,7 GB de pesos en 4 bits y al soporte de function calling para invocar herramientas de desarrollo.
- Automatización de atención al cliente: conversaciones multi-turno con contexto de hasta 32K tokens permiten mantener el histórico de un cliente y documentos de referencia en la misma ventana, con el rol `system` fijando el tono y las políticas de la empresa.
- Procesamiento de documentación técnica en local: resumen y extracción de información de manuales largos (hasta 32K tokens) en equipos Apple Silicon, evitando enviar datos sensibles a APIs externas.
- Agentes autónomos de investigación: el modo de razonamiento configurable y el soporte multi-paso permiten encadenar búsquedas, lecturas y síntesis en un flujo controlado por el desarrollador.
- Generación de código en pipelines de CI/CD: integrable mediante `mlx-lm` en scripts de revisión automática de parches o generación de tests, con licencia Apache 2.0 que no impone restricciones adicionales al uso comercial.
- Prototipado multilingüe: útil para equipos que necesitan validar respuestas en varios de los 140 idiomas soportados antes de escalar a un modelo mayor o a un servicio gestionado.
- Chatbot de documentación interna: desplegable en un Mac Studio M5 Max de 32 GB, con contexto de 32K para indexar fragmentos de manuales y responder consultas del equipo.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos BF16 del mismo modelo, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---|---|
| Tamano | 17,735 GB | 32,600 GB |
| WikiText-2 KL | 0,031330 | 0,001769 |
| WikiText-2 top-1 | 93,275 % | 97,853 % |
| Raw chat KL | 0,026509 | 0,002050 |
| Raw chat top-1 | 93,784 % | 98,275 % |
| Held-out KL | 0,032655 | 0,002043 |
| Held-out top-1 | 93,255 % | 98,000 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,7 GB solo para pesos; el autor recomienda 32-36 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: Apple Silicon con GPU integrada; el autor documenta Mac Studio M5 Max (32 y 40 núcleos) y M5 Ultra.
- Cabe en consumer GPU: sí, en equipos Apple con memoria unificada de 32 GB o más; no está pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: `mlx-lm` 0.32.2 mediante `mlx_lm.generate`; no compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-4bit | 30,7B | 32K (recomendado) | MLX safetensors | Apache 2.0 | Hugging Face, 180 descargas |
| Xylolabs/gemma-4-31B-MLX-8bit | 30,7B | 32K (recomendado) | MLX safetensors | Apache 2.0 | Hugging Face |
| google/gemma-4-31B (base) | 31B | 256K | safetensors | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros autores no está disponible en la información proporcionada. Frente a la variante 8-bit del mismo autor, la 4-bit reduce el tamaño a la mitad (17,7 GB frente a 32,6 GB) a costa de una divergencia KL aproximadamente 17 veces mayor en WikiText-2 y una caída de top-1 de unos 4,5 puntos.

## Limitaciones y advertencias

- Solo texto: la torre de visión del modelo base se ha eliminado, por lo que no procesa imágenes, vídeo ni audio.
- Contexto efectivo limitado a 32K según la guía del autor, muy por debajo de los 256K del modelo base.
- Pérdida de fidelidad medible: KL de 0,0313 en WikiText-2 y top-1 del 93,3 % frente a BF16; puede degradar tareas sensibles a matices.
- Compatible únicamente con `mlx-lm` en Apple Silicon; no usable en GPUs NVIDIA ni en servidores x86 convencionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor no documenta mitigaciones específicas para esta cuantización.
- Sesgos: no se detalla en la información disponible la evaluación de sesgos del modelo base ni de esta cuantización.
- Idiomas: el modelo base cubre más de 140, pero no se especifica el rendimiento por idioma en esta cuantización.
- Licencia Apache 2.0 permite uso comercial; conviene revisar el archivo NOTICE por las modificaciones declaradas por el autor.
- El repositorio tiene pocas descargas (180) y ningún like, lo que sugiere validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Model card del modelo base (commit referenciado): https://huggingface.co/google/gemma-4-31B/blob/5bbc2fb1c1b2c611d06e3d9f23c170ba21659d89/README.md
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página de modelos de Google DeepMind: https://deepmind.google/models/gemma/
