# Xylolabs/gemma-4-31B-MLX-4bit

## Resumen

Gemma 4 31B es un modelo de lenguaje multimodal desarrollado por Google DeepMind dentro de la familia Gemma 4, publicada bajo licencia Apache 2.0. Esta ficha concreta corresponde a la cuantización MLX de 4 bits publicada por Xylolabs, pensada para ejecución local en hardware Apple Silicon mediante la librería `mlx-lm`. El modelo base es denso (no MoE), con aproximadamente 30.700 millones de parámetros y una ventana de contexto de hasta 256K tokens en la versión original; la cuantización de Xylolabs limita la guía de despliegue a 32K tokens de contexto.

El modelo resuelve tareas de generación de texto, razonamiento configurable (thinking modes), código, matemáticas y comprensión de imágenes, con soporte nativo de function calling y de rol `system`. La familia Gemma 4 se distribuye en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B), con variantes densas y MoE, y está diseñada para cubrir desde dispositivos móviles hasta estaciones de trabajo.

La relevancia de esta ficha radica en que ofrece los pesos del modelo en formato MLX cuantizado a 4 bits (17,7 GB), lo que permite ejecutar un modelo de 31B en equipos Apple Silicon con memoria unificada de 36 GB o superior, manteniendo una divergencia KL de 0,031 frente a los pesos BF16 de referencia y una tasa de acuerdo top-1 del 93,3 %. La torre de visión ha sido omitida en esta conversión, por lo que la entrada queda restringida a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + atención global completa) |
| Parametros totales | 30.697.345.280 (~31B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K en el modelo base; 32K según la guía de hardware de esta cuantización |
| Tipos de cuantizacion | 4 bits (esta ficha); existe variante 8 bits (32,6 GB) del mismo autor |
| Idiomas soportados | más de 140 idiomas según la model card del modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado a 4 bits) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer densa con un mecanismo de atención híbrido que intercala atención local de ventana deslizante con atención global completa, lo que reduce el coste computacional en contextos largos sin renunciar a la coherencia global. La familia Gemma 4 incluye también variantes MoE (26B A4B), pero esta ficha corresponde al modelo denso de 31B. El modelo es multimodal en origen (texto, imagen, vídeo y audio según variante), aunque la conversión de Xylolabs omite la torre de visión y deja únicamente los pesos de texto para `mlx-lm`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada. La model card del modelo base menciona el informe técnico en arXiv (2607.02770) como referencia, pero su contenido no está incluido en los datos disponibles. La cuantización de Xylolabs se ha reconstruido al menos una vez: la actualización del 2 de diciembre de 2026 sustituyó los pesos de 4 bits, reduciendo la divergencia KL en WikiText-2 de 0,0681 a 0,0313 y la de texto reservado de 0,0749 a 0,0327.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (thinking modes) definidos en el modelo base.
- Generación de código y resolución de problemas matemáticos, con mejoras notables en benchmarks de código según la model card original.
- Soporte nativo de function calling y de flujos agénticos multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidades multilingües en más de 140 idiomas (modelo base).
- Capacidades multimodales (imagen, vídeo, audio) en el modelo base; esta cuantización MLX no las incluye, ya que la torre de visión se ha omitido.
- Contexto largo: hasta 256K tokens en el modelo base, aunque la guía de hardware de esta conversión recomienda 32K.

## Casos de uso

- Asistencia y generación de código en local: el modelo puede completar funciones, explicar código y refactorizar en un Mac Studio con 36 GB o más, sin depender de la nube, gracias a los 17,7 GB de pesos a 4 bits.
- Automatización de agentes con function calling: su soporte nativo de tool calling y de rol `system` permite construir pipelines de agentes que invocan APIs y encadenan pasos de razonamiento.
- Procesamiento de documentos largos en local: con contexto de hasta 32K tokens en esta cuantización, es adecuado para resumir informes, extraer entidades o responder preguntas sobre contratos y manuales.
- Prototipado e investigación en razonamiento: los thinking modes configurables permiten comparar respuestas con y sin cadena de razonamiento explícita en experimentos controlados.
- Atención al cliente y asistentes conversacionales: el soporte del rol `system` y el multilingüismo del modelo base facilitan conversaciones multi-turno con instrucciones persistentes.
- Generación de contenido técnico y documentación: redacción de documentación, artículos y respuestas técnicas en varios idiomas con un modelo ejecutado íntegramente en hardware local.
- Evaluación y ajuste fino ligero en Apple Silicon: al estar en formato MLX, sirve como base para experimentos de LoRA o comparativas de cuantización sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad de la cuantización frente a los pesos BF16 del modelo base, no benchmarks de tareas:

| Metrica | WikiText-2 | Chat sin procesar | Texto reservado |
|---|---|---|---|
| Divergencia KL | 0,031330 | 0,026509 | 0,032655 |
| Acuerdo top-1 | 93,275 % | 93,784 % | 93,255 % |

El tamaño del archivo es de 17,735 GB. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 17,7 GB para los pesos a 4 bits; se recomienda un mínimo de 36 GB de memoria unificada para dejar margen a la caché KV y al contexto.
- Hardware recomendado por el autor: Mac Studio M5 Max (GPU de 32 o 40 núcleos) con 36, 48, 64 o 128 GB, y Mac Studio M5 Ultra con 96, 256 o 512 GB.
- Cabe en GPU de consumo: no aplica directamente, ya que el formato MLX está orientado a Apple Silicon; no se documenta soporte para GPUs NVIDIA o AMD en esta conversión.
- Despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-4bit | ~31B (denso) | 32K (guía de esta conversión) | MLX safetensors 4 bits | Apache 2.0 | Solo texto; 17,7 GB |
| Xylolabs/gemma-4-31B-MLX-8bit | ~31B (denso) | 32K | MLX safetensors 8 bits | Apache 2.0 | Solo texto; 32,6 GB, mayor fidelidad |
| google/gemma-4-31B | ~31B (denso) | 256K | safetensors BF16 | Apache 2.0 | Modelo base multimodal completo |
| Gemma 4 26B A4B | 26B totales, 4B activos (MoE) | 256K | safetensors | Apache 2.0 | Variante MoE de la misma familia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión se ha omitido: esta cuantización no procesa imágenes, vídeo ni audio, aunque el modelo base sea multimodal.
- La guía del autor limita el contexto a 32K tokens, muy por debajo de los 256K del modelo base; usar contextos mayores puede degradar el rendimiento o agotar la memoria.
- La cuantización a 4 bits introduce divergencia respecto a BF16 (KL de ~0,03 y acuerdo top-1 del ~93 %), aceptable para la mayoría de usos pero no despreciable en tareas de alta precisión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación en esta conversión.
- Sesgos conocidos: no documentados en la información disponible; se recomienda evaluar el modelo base para sesgos de género, idioma y dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el aviso NOTICE y la licencia del modelo base de Google antes de desplegar en producción.
- Solo se documenta compatibilidad con `mlx-lm==0.32.2`; otras versiones o frameworks pueden no cargar los pesos correctamente.
- El modelo tiene un número reducido de descargas (131) y ningún like en el momento de la consulta, lo que sugiere poca validación comunitaria de esta conversión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Informe técnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Repositorio GitHub: https://github.com/google-gemma
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
