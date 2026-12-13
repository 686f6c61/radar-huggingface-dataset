# picolo1/qwen3-4b-it-trunc-L24

## Resumen

`picolo1/qwen3-4b-it-trunc-L24` es una copia truncada del modelo `Qwen/Qwen3-4B-Instruct-2507` de Alibaba Qwen, cortada tras la capa de decoder 24 de 36. Conserva los embeddings y la RMSNorm final, pero elimina la cabeza LM (language modeling head). No es un modelo de lenguaje funcional: es un backbone de extraccion de caracteristicas disenado para entrenar cabezas de clasificacion lineal sobre el estado oculto de la capa 24.

El modelo existe para un proposito muy concreto: el trainer de clasificacion de la competicion White Circle Halo anade una cabeza lineal `score` sobre el estado oculto final del modelo. Al truncar el modelo, el estado final de esta copia equivale exactamente a `norm(hidden_states[24])` del modelo completo, con una diferencia absoluta maxima de 0.0 en los textos de prueba, verificada tras recargar como `Qwen3ForSequenceClassification`. Esto permite entrenar una cabeza en esta copia truncada y reutilizarla sin cambios sobre el modelo completo en inferencia.

Es la pieza base de la cabeza de monitorizacion de alineamiento `picolo1/qwen3-4b-alignment-monitor`. Su relevancia es metodologica: demuestra una tecnica de probing reproducible sobre estados intermedios de un transformer, con validacion numerica de equivalencia. Para cualquier uso generativo, el modelo no sirve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only truncado (Qwen3), 24 de 36 capas de decoder, sin LM head |
| Parametros totales | 2.811.298.304 (~2,81 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una poda estructural del transformer decoder-only Qwen3-4B-Instruct-2507: se conservan los embeddings de entrada, las 24 primeras capas de decoder (de un total de 36) y la RMSNorm final, y se descarta la cabeza LM. El resultado es un extractor de caracteristicas que devuelve, como estado final, exactamente la representacion del residual stream de la capa 24 del modelo original pasada por la misma normalizacion final. El autor verifico la equivalencia con diferencia absoluta maxima de 0.0 sobre los textos de prueba, recargando el modelo como `Qwen3ForSequenceClassification`.

No hay entrenamiento propio: los pesos son los del modelo base Qwen3-4B-Instruct-2507, que a su vez fue ajustado por instrucciones por Alibaba Qwen (los detalles de dataset, numero de tokens y tecnicas de alineamiento del base no se recogen en la informacion proporcionada). La innovacion tecnica aqui es de ingenieria de probing: permitir que una cabeza lineal entrenada sobre el estado truncado funcione sin modificaciones sobre el modelo completo en produccion, leyendo un estado que el modelo calcula de todos modos durante la generacion. El repositorio incluye `truncation.json` con el modelo fuente y la capa de corte, y el script de construccion `scripts/make_truncated.py`.

## Capacidades

- No genera texto: carece de LM head, por lo que no puede producir tokens.
- Extraccion de caracteristicas: produce el estado oculto normalizado de la capa 24, util como entrada para cabezas de clasificacion.
- Soporte de probing y clasificacion: pensado para anadir una cabeza lineal `score` (por ejemplo, 2.560 dimensiones x numero de etiquetas) entrenable con PEFT desactivado y solo la capa `score` descongelada.
- Compatibilidad con el modelo completo: una cabeza entrenada sobre esta copia se ejecuta sin cambios sobre Qwen3-4B-Instruct-2507 en inferencia.
- Monitorizacion de alineamiento: es el backbone de la cabeza `qwen3-4b-alignment-monitor`.
- Tool calling, agentes, vision, audio, modo thinking: no disponible (no aplica a un backbone truncado).

## Casos de uso

- Entrenamiento de cabezas de clasificacion sobre estados intermedios: se carga como `Qwen3ForSequenceClassification`, se congela todo salvo la capa `score` y se entrena sobre el estado de la capa 24, reduciendo coste de computo frente a entrenar sobre el modelo completo.
- Monitorizacion de alineamiento en produccion: la cabeza entrenada aqui se despliega sobre el modelo completo para puntuar estados internos durante la generacion, sin coste adicional de forward pass.
- Investigacion en interpretabilidad: permite estudiar que informacion es linealmente separable en la capa 24 de Qwen3-4B sin cargar las 36 capas.
- Deteccion de contenido o clasificacion de seguridad: una cabeza lineal sobre el estado de la capa 24 puede entrenarse para etiquetar prompts o respuestas, reutilizando el backbone truncado como extractor barato.
- Prototipado rapido de probes: iterar sobre arquitecturas de cabeza y conjuntos de datos con un modelo de ~2,8 mil millones de parametros en lugar del completo.
- Validacion de equivalencia numerica: servir como referencia para verificar que una implementacion de truncado reproduce exactamente los estados del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la equivalencia numerica con el modelo completo: diferencia absoluta maxima de 0.0 en los textos de prueba tras recargar como `Qwen3ForSequenceClassification`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB en fp16/bf16 (2,81 mil millones de parametros), coherente con el tamano del repositorio de 5,6 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o RTX 4090 sobradas para este tamano.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del Hub; llama.cpp, Ollama o vLLM no estan documentados para esta variante truncada y su utilidad seria limitada al no tener LM head.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | LM head | Licencia | Proposito |
|---|---|---|---|---|---|---|
| picolo1/qwen3-4b-it-trunc-L24 | 2,81 mil M | 24 de 36 | no disponible | No | Apache-2.0 | Backbone de probing |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 mil M | 36 | no disponible | Si | Apache-2.0 | Generacion e instrucciones |
| picolo1/qwen3-4b-alignment-monitor | no disponible | no disponible | no disponible | No | no disponible | Cabeza de monitorizacion sobre este backbone |

La comparativa directa con otros modelos truncados de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje util por si solo: sin LM head no puede generar texto; el propio autor lo indica explicitamente.
- Uso restringido a extraccion de caracteristicas y entrenamiento de cabezas de clasificacion.
- La equivalencia con el modelo completo esta verificada solo sobre los textos de prueba del autor; no hay garantia formal para distribuciones de entrada fuera de ese conjunto.
- Idiomas soportados no documentados; hereda las capacidades linguisticas del base pero no se especifican.
- Riesgo de sesgo y alucinacion: no aplica a la generacion, pero una cabeza entrenada sobre estos estados puede heredar sesgos presentes en las representaciones del modelo base.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.
- En produccion, la cabeza entrenada debe desplegarse sobre el modelo completo Qwen3-4B-Instruct-2507, no sobre esta copia truncada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/picolo1/qwen3-4b-it-trunc-L24
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cabeza de monitorizacion de alineamiento: https://huggingface.co/picolo1/qwen3-4b-alignment-monitor
- Competicion White Circle Halo: https://github.com/whitecircle/halo
