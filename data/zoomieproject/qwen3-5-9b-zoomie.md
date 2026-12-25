# ZoomieProject/Qwen3.5-9B-Zoomie

## Resumen

Qwen3.5-9B-Zoomie es un paquete de pesos cuantizados del modelo base Qwen/Qwen3.5-9B publicado por el usuario ZoomieProject el 20 de diciembre de 2026. No se trata de un modelo entrenado desde cero ni de un ajuste fino, sino de una conversión del checkpoint original de Qwen a los formatos propietarios de Zoomie (`model.zoomie`), una herramienta de despliegue de inferencia que organiza los pesos en "packs" por variante. El repositorio contiene dos variantes cuantizadas: NVFP4 (6,46 GiB) y NVFP4-Compact (5,36 GiB), además de un modelo draft para decodificación especulativa (DFlash, 0,92 GiB).

La relevancia de esta ficha radica en que ofrece una vía alternativa para ejecutar Qwen3.5-9B en hardware con memoria limitada mediante cuantización FP4 de NVIDIA (NVFP4), reduciendo el peso del checkpoint de aproximadamente 18 GB en FP16/BF16 a menos de 7 GiB. La licencia Apache 2.0 del modelo base se mantiene en la conversión, lo que permite uso comercial sin restricciones adicionales.

El modelo base Qwen3.5-9B pertenece a la familia Qwen3.5 de Alibaba, con arquitectura transformer densa y 9.000 millones de parámetros. Los datos de arquitectura detallada, longitud de contexto e idiomas del checkpoint original no se incluyen en la información disponible de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-9B); detalles de capas y atención no disponibles |
| Parametros totales | 9B (según el nombre del modelo base); recuento exacto no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | NVFP4 y NVFP4-Compact (formato compressed-tensors); pesos completos no cuantizados no incluidos en el repo |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.zoomie` (formato propietario de Zoomie); también etiquetado como safetensors y compressed-tensors en los metadatos del repo |

Variantes incluidas en el repositorio:

| Carpeta | Variante | Tamaño del pack | Descripción |
|---|---|---|---|
| `nvfp4/` | NVFP4 | 6,46 GiB | Cuantización NVFP4 estándar |
| `nvfp4-compact/` | NVFP4-Compact | 5,36 GiB | Variante NVFP4 con mayor compresión |
| `dflash/` | DFlash (drafter) | 0,92 GiB | Modelo draft para decodificación especulativa |

Tamaño total del repositorio: 28,7 GB (incluye pesos, checkpoints sin pesos y metadatos de las tres carpetas).

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros publicado por Alibaba. Esta conversión no modifica la arquitectura ni el entrenamiento del modelo base: Zoomie toma el checkpoint de Qwen y lo reempaqueta en su formato `model.zoomie`, registrando sin pesos el checkpoint de origen, la receta de conversión y el `build.toml` necesario para reconstruir la variante. Según la model card, cada carpeta de variante contiene el pack, el checkpoint de origen sin pesos, su receta y su tarjeta.

La innovación técnica de esta publicación es la cuantización NVFP4 (formato de punto flotante de 4 bits de NVIDIA) aplicada al checkpoint de Qwen3.5-9B, junto con una variante "Compact" aún más agresiva en compresión. Además, se incluye un drafter DFlash de 0,92 GiB que habilita decodificación especulativa: el drafter propone varios tokens simultáneamente y el modelo principal los verifica, lo que acelera la generación. Los detalles sobre datos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF/DPO) corresponden al modelo base Qwen3.5-9B y no se especifican en la información disponible de esta ficha.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-9B; las capacidades específicas no se detallan en la información disponible.
- Ejecución mediante packs Zoomie en variantes NVFP4 y NVFP4-Compact, pensadas para inferencia con huella de memoria reducida.
- Decodificación especulativa opcional con el drafter DFlash (0,92 GiB) para aumentar la velocidad de generación.
- Integración con el sistema de build de Zoomie mediante `build.toml` con la sección `[model] pack`.
- Soporte de tool calling, agentes, visión, audio o modo think: no disponible en la información proporcionada (depende del modelo base y no se documenta aquí).

## Casos de uso

- Despliegue de Qwen3.5-9B en GPUs con menos de 8 GB de VRAM: la variante NVFP4-Compact (5,36 GiB) permite ejecutar el modelo en tarjetas donde el checkpoint FP16/BF16 completo no cabría, aprovechando la cuantización FP4.
- Servicio de chat multiusuario con presupuesto de memoria ajustado: el pack NVFP4 (6,46 GiB) reduce la huella del modelo y, combinado con el drafter DFlash, puede mejorar el throughput por GPU en entornos de inferencia de baja latencia.
- Evaluación rápida de Qwen3.5-9B en entornos de I+D: los packs Zoomie permiten comparar la calidad del modelo base frente a la versión cuantizada usando las dos variantes incluidas, sin descargar el checkpoint original completo.
- Pipelines de generación acelerada con decodificación especulativa: el drafter DFlash se añade mediante la tabla `build.toml` correspondiente y complementa cualquiera de las dos variantes para reducir el tiempo por token generado.
- Integración en herramientas que consumen el formato Zoomie: proyectos que ya usan `build.toml` con `[model] pack` pueden apuntar `path` a estas carpetas para construir sus binarios de inferencia sin conversiones adicionales.
- Prototipado de aplicaciones sobre Qwen3.5-9B con licencia comercial permitida: la licencia Apache 2.0 del modelo base y de la conversión facilita el uso en productos derivados sin restricciones de atribución adicionales más allá de las estándar de Apache.
- Archivado reproducible de checkpoints: el repositorio registra el checkpoint de origen por su hash (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y las recetas, lo que facilita la trazabilidad de la conversión en auditorías de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye mediciones de calidad (MMLU, HumanEval, GSM8K, etc.) ni de latencia o throughput para las variantes NVFP4, NVFP4-Compact o DFlash.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,46 GiB para la variante NVFP4 y 5,36 GiB para NVFP4-Compact en pesos; la VRAM total necesaria debe añadir el espacio de activaciones, caché KV y overhead del runtime, que no se especifica.
- Drafter DFlash: 0,92 GiB adicionales si se habilita la decodificación especulativa.
- GPU recomendadas: las variantes NVFP4 están orientadas a GPUs NVIDIA con soporte de FP4 (generaciones recientes); no se detallan modelos concretos en la información disponible.
- ¿Cabe en consumer GPU?: por tamaño de pesos sí cabría en GPUs consumer con 8 GB o más, siempre que el runtime Zoomie y la GPU soporten el formato NVFP4; la compatibilidad concreta no está documentada.
- Opciones de despliegue: Zoomie (formato nativo `model.zoomie` con `build.toml`); no se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Zoomie (NVFP4) | 9B (base) | No disponible | NVFP4, 6,46 GiB, formato Zoomie | Apache 2.0 | Hugging Face (ZoomieProject) |
| Qwen3.5-9B-Zoomie (NVFP4-Compact) | 9B (base) | No disponible | NVFP4-Compact, 5,36 GiB, formato Zoomie | Apache 2.0 | Hugging Face (ZoomieProject) |
| Qwen/Qwen3.5-9B (original) | 9B | No disponible en esta ficha | Pesos completos (BF16/FP16 presumiblemente) | Apache 2.0 | Hugging Face (Qwen) |
| Otras cuantizaciones de Qwen3.5-9B (GGUF/AWQ/GPTQ) | 9B | No disponible | No disponible | Apache 2.0 (heredada) | No verificadas en la información disponible |

La comparativa directa en rendimiento no es posible porque no hay benchmarks publicados para esta conversión. La diferencia principal frente al checkpoint original es la reducción del tamaño de pesos (de un orden de magnitud superior en el original a ~6 GiB en NVFP4) a cambio de la dependencia del runtime Zoomie.

## Limitaciones y advertencias

- Riesgo de degradación por cuantización: las variantes NVFP4 y NVFP4-Compact reducen la precisión de los pesos a 4 bits; no hay métricas publicadas de la pérdida de calidad respecto al modelo base.
- Dependencia de un runtime específico: los packs `model.zoomie` requieren Zoomie y su `build.toml`; no se documenta compatibilidad con herramientas estándar como llama.cpp, vLLM, Ollama o TGI.
- Soporte de hardware: el formato NVFP4 depende de GPUs NVIDIA compatibles con FP4; no se ha verificado su funcionamiento en GPUs consumer ni en aceleradores de otros fabricantes.
- Idiomas no documentados: la model card no lista idiomas soportados; las capacidades multilingües dependen del modelo base y no están verificadas en esta conversión.
- Longitud de contexto no disponible: no se indica en la información proporcionada, por lo que no puede garantizarse el comportamiento en contextos largos.
- Riesgo de alucinación: inherente al modelo base Qwen3.5-9B; no se han publicado evaluaciones específicas de esta conversión.
- Repositorio sin adopción: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad o calidad.
- Licencia: Apache 2.0 permitida para uso comercial; se deben respetar las obligaciones estándar de la licencia (incluir aviso de copyright y licencia).
- Sesgos conocidos: no disponibles; deben asumirse los del modelo base Qwen3.5-9B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.5-9B-Zoomie
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyecto Zoomie en GitHub: https://github.com/dillon-blake/Zoomie
- Carpetas de variantes (relativas al repo): `nvfp4/README.md`, `nvfp4-compact/README.md`, `dflash/README.md`
