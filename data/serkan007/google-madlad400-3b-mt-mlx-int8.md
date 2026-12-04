# Serkan007/Google-madlad400-3b-mt-mlx-int8

## Resumen

Google-madlad400-3b-mt-mlx-int8 es una conversión a formato MLX y cuantización INT8 del modelo MADLAD-400-3B-MT de Google, un sistema de traducción automática multilingüe basado en arquitectura T5. El autor de esta conversión es el usuario Serkan007, que publica los pesos en Hugging Face bajo licencia MIT. El modelo original resuelve traducción automática entre más de 400 idiomas, incluyendo muchos pares de bajos recursos, y esta versión busca hacerlo ejecutable en hardware Apple Silicon mediante el framework MLX.

La relevancia de esta ficha radica en que se trata de una conversión comunitaria con muy poca documentación: la model card únicamente declara la licencia, sin especificar parámetros, contexto, composición del dataset ni resultados de evaluación. El repositorio ocupa 3,3 GB, coherente con un modelo de aproximadamente 3 mil millones de parámetros cuantizado a 8 bits, pero el resto de especificaciones debe inferirse del modelo original de Google o marcarse como no disponibles.

Se recomienda tratar esta publicación como un artefacto de despliegue más que como un modelo con garantías documentadas: sirve para quien quiera probar MADLAD-400 en un Mac con MLX, pero no sustituye a los pesos originales para uso en producción sin una validación previa de calidad de traducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 (modelo original MADLAD-400-3B-MT); conversión MLX |
| Parametros totales | Aproximadamente 3 mil millones (según el nombre del modelo); no confirmado en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo original T5 admite secuencias de hasta 1024 tokens de entrada/salida) |
| Tipos de cuantizacion | INT8 (según el nombre del repositorio); no se documentan otras variantes |
| Idiomas soportados | No disponibles en la model card; el modelo original MADLAD-400 cubre más de 400 idiomas |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card de esta conversión no aporta información sobre arquitectura ni entrenamiento. Por el nombre del repositorio, se trata de una adaptación del modelo MADLAD-400-3B-MT de Google, que emplea una arquitectura Transformer encoder-decoder de la familia T5 con aproximadamente 3 mil millones de parámetros. El modelo original fue entrenado sobre un corpus multilingüe de gran escala (del orden de billones de tokens según la publicación de Google) con cobertura de más de 400 idiomas, incluyendo técnicas de filtrado y deduplicación para lenguas de bajos recursos.

Esta versión concreta aplica una conversión al framework MLX de Apple y una cuantización a 8 bits, lo que reduce el peso del repositorio a 3,3 GB. No se documentan en la model card detalles sobre el proceso de cuantización (por ejemplo, si es simétrica o por canales), ni sobre posibles pérdidas de calidad respecto a los pesos originales en float16 o bfloat16. Tampoco se indica si se ha realizado alguna evaluación posterior a la cuantización.

## Capacidades

- Traducción automática multilingüe: el modelo original cubre más de 400 idiomas, con especial énfasis en pares de bajos recursos.
- Traducción bidireccional entre lenguas de altos y bajos recursos, incluyendo idiomas con pocos hablantes.
- Generación de texto condicionada a la tarea de traducción (formato seq2seq).
- Ejecución en hardware Apple Silicon mediante MLX, con pesos en safetensors.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras capacidades multimodales.
- El soporte multilingüe concreto de esta conversión no está verificado en la model card.

## Casos de uso

- Traducción de documentación técnica a idiomas de bajos recursos: el modelo puede traducir manuales o guías a lenguas con poca presencia en otros sistemas, aprovechando la cobertura multilingüe de MADLAD-400; útil en proyectos de localización comunitaria.
- Traducción local en un Mac: al estar en formato MLX e INT8, permite ejecutar traducción sin conexión en un portátil Apple Silicon, adecuado para entornos con requisitos de privacidad.
- Prototipado de pipelines de traducción: sirve para validar flujos de preprocesado y postprocesado antes de invertir en infraestructura GPU, dado su bajo coste de despliegue.
- Investigación en lingüística computacional: permite experimentar con pares de idiomas poco estudiados sin depender de APIs externas.
- Traducción de contenido de usuario en aplicaciones pequeñas: con 3,3 GB de pesos, puede integrarse en herramientas de escritorio que necesiten traducción puntual.
- Evaluación comparativa de cuantización: útil para medir la degradación de calidad de INT8 frente a los pesos originales en tareas de traducción, aunque requiere que el investigador aporte su propio conjunto de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de aproximadamente 3 mil millones de parámetros en INT8, los pesos ocupan alrededor de 3 GB; se recomienda al menos 4-6 GB de memoria unificada libre para la inferencia con overhead.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M1, M2, M3, M4); no es directamente compatible con CUDA sin reconversión.
- Cabe en GPU de consumo: sí, en equipos Apple con 8 GB o más de memoria unificada; en el ecosistema NVIDIA requeriría conversión a otro formato (por ejemplo, GGUF o safetensors estándar) y una GPU con al menos 6-8 GB de VRAM.
- Opciones de despliegue: MLX (mlx-lm / mlx-examples) en macOS; para otros entornos habría que reconvertir los pesos a llama.cpp, vLLM o TGI, lo cual no está documentado en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta conversión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Google-madlad400-3b-mt-mlx-int8 (esta ficha) | ~3B | No disponible | No disponible (original: 400+) | MIT | Safetensors MLX INT8 |
| MADLAD-400-3B-MT (original de Google) | ~3B | 1024 tokens (T5) | 400+ | Apache 2.0 / mT5 (según publicación) | Safetensors / TF |
| NLLB-200 (Meta) | 600M a 54B (distintas variantes) | 512 tokens | 200 | CC-BY-NC 4.0 | Safetensors |
| M2M-100 (Meta) | 418M a 12B | 1024 tokens | 100 | MIT | Safetensors |

La comparación con el modelo original de Google es la más directa: esta conversión pierde precisión por la cuantización INT8 y cambia el ecosistema de ejecución a MLX, pero mantiene la licencia permisiva. Frente a NLLB-200, MADLAD-400 cubre más idiomas, aunque NLLB-200 tiene mejor documentación y variantes de mayor tamaño. M2M-100 queda limitado a 100 idiomas.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluación; no hay garantías de calidad para esta conversión concreta.
- Riesgo de alucinación y de traducciones incorrectas, especialmente en idiomas de bajos recursos y en dominios técnicos.
- La cuantización INT8 puede degradar la calidad respecto a los pesos originales; no se ha publicado ninguna comparación.
- El repositorio tiene muy poca tracción (16 descargas, 0 likes) y no hay evidencia de validación por parte de la comunidad.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a CUDA.
- Aunque la licencia declarada es MIT, conviene verificar la licencia del modelo original de Google antes de un uso comercial, ya que la model card de esta conversión no la reproduce.
- No se especifican los idiomas soportados en esta conversión; la cobertura de 400+ idiomas corresponde al modelo original y no está verificada aquí.
- No hay información sobre el proceso de conversión ni sobre posibles errores en los pesos publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/Google-madlad400-3b-mt-mlx-int8
- Modelo original MADLAD-400-3B-MT (Google): https://huggingface.co/google/madlad400-3b-mt
- Paper de MADLAD-400: https://arxiv.org/abs/2309.04662
- Framework MLX de Apple: https://github.com/ml-explore/mlx
- Repositorio mlx-examples: https://github.com/ml-explore/mlx-examples
