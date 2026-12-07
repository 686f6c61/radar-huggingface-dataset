# zackfairsldrfrst/ckpt-k3

## Resumen

ckpt-k3 es un checkpoint de pesos en formato safetensors publicado por el usuario zackfairsldrfrst en Hugging Face, derivado del modelo base Qwen/Qwen4-35B-A3B-FP8. Se trata de una variante cuantizada en FP8 de un modelo de la familia Qwen4 con arquitectura de mezcla de expertos (MoE), según indican las etiquetas del repositorio (`qwen4_exp`, `fp8`) y el nombre del modelo base, que sugiere 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. El checkpoint contiene 56.823.261.843 parámetros reales en safetensors, un recuento superior al que sugiere el nombre del modelo base, lo que apunta a que el checkpoint incluye pesos adicionales o a una discrepancia entre la denominación comercial y el contenido efectivo del repositorio.

El modelo se distribuye bajo licencia Apache 2.0, pero el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo. El repositorio ocupa 60,2 GB, un tamaño coherente con pesos en FP8 de un modelo de decenas de miles de millones de parámetros. No se ha publicado información sobre el pipeline, los idiomas soportados, la composición del dataset de entrenamiento ni resultados de benchmarks.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no presenta model card, no tiene descargas ni likes, y la información disponible se reduce a metadatos de Hugging Face. Cualquier evaluación de capacidades o rendimiento debe hacerse empíricamente tras obtener acceso, no a partir de documentación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según etiqueta `qwen4_exp` y nombre del modelo base; detalles no disponibles |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre del modelo base indica 35B |
| Parametros activos | Aproximadamente 3B según el nombre del modelo base (`A3B`); no confirmado en la información disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (formato del checkpoint); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La información disponible no permite describir la arquitectura con detalle. Las etiquetas del repositorio (`qwen4_exp`) y el nombre del modelo base (Qwen4-35B-A3B-FP8) indican una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, cuantizada en FP8. El checkpoint derivado conserva el formato FP8 y los pesos en safetensors.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF, DPO u otros ajustes de alineación, ni sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.). El recuento real de parámetros en safetensors (56.823.261.843) no coincide con los 35B del nombre del modelo base, lo que sugiere que el checkpoint puede incluir pesos adicionales, múltiples componentes o una nomenclatura imprecisa; no es posible determinarlo con la información proporcionada.

## Capacidades

- Generación de texto: capacidad esperable por tratarse de un modelo de la familia Qwen4, aunque no hay documentación específica en este repositorio.
- Razonamiento y matemáticas: no confirmado en la información disponible.
- Generación de código: no confirmado en la información disponible.
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación comparativa de checkpoints derivados: el modelo puede emplearse para comparar el efecto de un checkpoint intermedio o alternativo frente al modelo base Qwen4-35B-A3B-FP8 en tareas controladas, siempre que se obtenga acceso al repositorio.
- Investigación sobre cuantización FP8: al distribuirse en FP8, permite estudiar la degradación de calidad frente a pesos de mayor precisión en un modelo MoE de decenas de miles de millones de parámetros.
- Despliegue en infraestructura con memoria limitada: el formato FP8 reduce el espacio de pesos respecto a BF16, lo que facilita servir el modelo en GPUs con menos VRAM, aunque el tamaño de 60,2 GB sigue exigiendo hardware de gama alta.
- Experimentación académica con arquitecturas MoE: útil para analizar el comportamiento de un modelo con pocos parámetros activos por token en tareas de razonamiento o generación.
- Reproducción de pipelines de inferencia: sirve para validar configuraciones de vLLM, TGI u otros servidores con pesos FP8 y verificar compatibilidad de kernels.
- Base para ajuste fino supervisado: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para fine-tuning, sujeto a las condiciones de acceso del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 56,8 GB (60,2 GB de repositorio), por lo que se necesita al menos esa cantidad de memoria, más overhead de activaciones y caché KV.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU con GPUs de 40-48 GB (A100 40 GB, L40S, A6000) repartiendo los pesos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en una sola unidad; requeriría reparto multi-GPU o cuantización adicional a 4 bits, no disponible en este repositorio.
- Opciones de despliegue: vLLM y TGI son las opciones más plausibles para FP8 en GPUs de datacenter; llama.cpp y Ollama no soportan FP8 de forma nativa y requerirían conversión a GGUF, no incluida en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ckpt-k3 (este modelo) | 56,8B (safetensors) | ~3B (según nombre base) | No disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B (según nombre) | ~3B | No disponible | No disponible en la información | No disponible |
| Alternativas de la familia Qwen4 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Repositorio sin model card: no hay documentación sobre entrenamiento, datos, sesgos o evaluación, lo que impide validar su comportamiento en producción.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Discrepancia de parámetros: el recuento real (56,8B) no coincide con el nombre del modelo base (35B), lo que introduce incertidumbre sobre el contenido exacto del checkpoint.
- Riesgo de alucinación: no evaluado; sin benchmarks ni pruebas publicadas no puede descartarse.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles; el repositorio no declara idiomas ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones de acceso del repositorio (gated) pueden imponer restricciones adicionales que deben revisarse antes de su uso en producción.
- Cero descargas y cero likes: no hay evidencia de uso o validación por parte de la comunidad.
- Fecha de creación futura (2026-12-07): conviene verificar la autenticidad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zackfairsldrfrst/ckpt-k3
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
