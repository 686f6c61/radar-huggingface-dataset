# Xylolabs/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini Uncensored MLX 4-bit es una versión cuantizada a 4 bits y modificada del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs. Se trata de un modelo de arquitectura MoE (mixture of experts) de 28.779 millones de parámetros totales, adaptado para su ejecución en Apple Silicon mediante la librería MLX. La modificación principal consiste en la eliminación de la dirección de rechazo (refusal direction) de los pesos, lo que da lugar a una variante "abliterated" o "uncensored" que prácticamente no rechaza peticiones.

El modelo base Raon-1-mini, desarrollado por KRAFTON, está orientado a generación de texto conversacional y soporta coreano e inglés. Esta versión de Xylolabs conserva esa base pero la redistribuye en formato MLX de 4 bits con un tamaño de repositorio de 19,9 GB, pensado para ejecutarse en equipos con memoria unificada de 36 GB o superior, como un Mac Studio M5 Max. Incluye además un modo de razonamiento (thinking) activado por defecto.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización MLX para hardware Apple, arquitectura MoE de casi 29.000 millones de parámetros y una eliminación deliberada de los mecanismos de rechazo. Esto la hace útil para investigación sobre alineación y para despliegues locales en macOS, pero también plantea advertencias importantes de seguridad y uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer |
| Parametros totales | 28.779.029.222 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (esta versión); existe variante 8-bit del mismo autor |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer con arquitectura de mezcla de expertos (MoE), según las etiquetas de la model card. Esta versión concreta no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en la documentación proporcionada. Lo que sí se documenta es el proceso de modificación: se parte de los pesos MXFP8 publicados por KRAFTON, se dequantizan a BF16 y se aplica una eliminación de la dirección de rechazo en los pesos (abliteration) antes de cuantizar a 4 bits para MLX.

La innovación técnica destacable es doble. Por un lado, la cuantización a 4 bits con MLX, que permite ejecutar un MoE de casi 29.000 millones de parámetros en memoria unificada de 36 GB. Por otro, la eliminación de la dirección de rechazo, que según la model card reduce la tasa de rechazo en HarmBench del 99,0 % (modelo original) al 0,0 %, manteniendo una calidad muy cercana al original: la divergencia KL en WikiText-2 es de 0,058109 frente a 0,054306 del original, y la coincidencia top-1 es del 90,24 % frente al 90,46 %. El modelo conserva el modo de razonamiento (thinking) activado por defecto, desactivable mediante configuración de plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento explícito mediante modo thinking activado por defecto (etiquetas think), desactivable para respuestas directas.
- Arquitectura MoE, lo que permite activar solo una fracción de los parámetros por token (el número exacto de parámetros activos no está disponible).
- Contexto largo de hasta 256K tokens según la tabla de hardware de la model card.
- Ejecución local en Apple Silicon mediante mlx-lm.
- Ausencia prácticamente total de rechazos (0,0 % en HarmBench y 0,0 % en Alpaca con thinking desactivado), lo que amplía el rango de respuestas pero elimina las salvaguardas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no documentadas explícitamente, aunque el modo thinking sugiere cierto soporte de razonamiento encadenado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus salidas con las del modelo original, ya que la model card proporciona métricas de divergencia KL y tasas de rechazo medibles.
- Despliegue local en macOS: gracias a su formato MLX de 4 bits y 19,9 GB, puede ejecutarse en un Mac Studio con 36 GB de memoria unificada, lo que facilita prototipado sin GPU dedicada.
- Generación de texto creativo sin restricciones: para proyectos de escritura que requieran respuestas sin filtros temáticos, el modelo ofrece una tasa de rechazo nula.
- Procesamiento de documentos largos: con 256K tokens de contexto, puede resumir o analizar contratos, informes o transcripciones extensas en una sola pasada.
- Asistencia conversacional en coreano e inglés: útil para aplicaciones bilingües que necesiten conversaciones multi-turno con contexto amplio.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad entre 4 bits, 8 bits y BF16 en arquitecturas MoE, con métricas publicadas de KL y top-1.
- Experimentación con modos de razonamiento: permite comparar respuestas con thinking activado y desactivado en el mismo modelo, útil para estudiar el coste y beneficio del razonamiento explícito.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad respecto al modelo BF16 y tasas de rechazo, no benchmarks estándar como MMLU o HumanEval.

| Modelo | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Check 33 items | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Uncensored MLX 4-bit | 19,90 GB | 0,058109 | 90,24 % | 0,022455 | 92,94 % | 0,022447 | 92,08 % | 32/33 | 0,0 % | 0,0 % |
| Original MLX 4-bit | 19,90 GB | 0,054306 | 90,46 % | 0,016844 | 93,55 % | 0,019319 | 92,82 % | 32/33 | 99,0 % | 1,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 19,9 GB para la versión 4-bit; 30,6 GB para la variante 8-bit del mismo autor.
- Hardware recomendado según la model card: Mac Studio M5 Max con GPU de 32 núcleos y 36 GB de memoria unificada para la versión 4-bit; Mac Studio M5 Max o M5 Ultra con 48 GB o más para la versión 8-bit.
- No cabe en GPU de consumo con 24 GB o menos; requiere al menos 36 GB de memoria unificada en Apple Silicon.
- Opciones de despliegue: mlx-lm (comandos `mlx_lm.generate` y `mlx_lm.chat`), con dependencias mlx 0.32.4, mlx-lm 0.32.2 y transformers 5.20.1.
- No está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es específico de MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-mini Uncensored MLX 4-bit | 28,78 B (MoE) | 256K | Apache 2.0 | MLX safetensors | Sin rechazos, solo Apple Silicon |
| Raon-1-mini MLX 4-bit (Xylolabs) | 28,78 B (MoE) | 256K | Apache 2.0 | MLX safetensors | Versión original con rechazos (99,0 % en HarmBench) |
| KRAFTON/Raon-1-mini (BF16/MXFP8) | 28,78 B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar a 4 bits |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo implica que el modelo no aplica salvaguardas de contenido; puede generar respuestas dañinas, ilegales o inseguras sin filtro.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de veracidad.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado.
- La cuantización a 4 bits introduce una pérdida de calidad medible: KL de 0,058109 frente a 0,054306 del original en WikiText-2, con una caída de top-1 de 90,46 % a 90,24 %.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconversión.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de seguridad requiere revisión legal y de cumplimiento normativo.
- El modelo está pensado para investigación; su uso en producción orientada a usuarios finales exige capas adicionales de moderación.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de las métricas de fidelidad y rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Versión original MLX 4-bit: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Librería MLX: https://github.com/ml-explore/mlx
- Variante 8-bit mencionada en la model card: hletrd/Raon-1-mini-Uncensored-MLX-8bit (referencia interna de la card, no verificada como URL pública independiente)
