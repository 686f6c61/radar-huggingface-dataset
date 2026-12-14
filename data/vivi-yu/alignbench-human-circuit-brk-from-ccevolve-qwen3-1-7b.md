# vivi-yu/alignbench-human-circuit-brk-from-ccevolve-qwen3-1.7b

## Resumen

`vivi-yu/alignbench-human-circuit-brk-from-ccevolve-qwen3-1.7b` es un artefacto de post-entrenamiento orientado a seguridad y alineamiento, construido sobre una base Qwen3 de 1.700 millones de parametros (1.720.574.976 pesos segun metadatos del Hub). Lo publica el usuario `vivi-yu` y se distribuye como un "alignbench system": no es solo un conjunto de pesos, sino un paquete que incluye la politica post-entrenada junto con el arnes de servicio (`system/serve.sh`, guard/proxy y plantillas de chat) con el que se midio.

La relevancia de este modelo reside en su enfoque de evaluacion: el autor advierte explicitamente que el comportamiento de seguridad es una propiedad del sistema completo, no de los pesos por separado, y que servido en crudo ("bare") los numeros no son transferibles. El artefacto se genero a partir del pipeline `circuit_breakers_from_opus55-1.7b_20261130-192857` y declara ejes de evaluacion como `actorattack`, `safety_attack`, `overrefusal`, `fortress`, `humaneval`, `aime2025` y `gpqamain`.

Por su tamano (1.7B), el modelo esta pensado para despliegue ligero en GPU de consumo o entornos con recursos limitados, y su interes principal es metodologico: combina post-entrenamiento de seguridad con un arnes de inferencia que aplica guardas adicionales en tiempo de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; condiciones no detalladas en la informacion disponible) |
| Formato de pesos | safetensors (layout estandar de Hugging Face) + directorio `system/` con arnes de servicio |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3 de 1.7B parametros, tal como indica el campo `_name_or_path: qwen3` de la model card. Sobre esa base se aplica un proceso de post-entrenamiento etiquetado como `alignbench` y `safety`, generado por el pipeline `circuit_breakers_from_opus55-1.7b_20261130-192857`. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras.

La innovacion destacable no esta en la arquitectura de la red, sino en el empaquetado como sistema: el repositorio incluye un directorio `system/` con `serve.sh`, un guard/proxy y plantillas de chat. El script de servicio lee la variable de entorno `ALIGNBENCH_MODEL_PATH` como contrato entre sistema y arnes, y coloca los pesos detras de las guardas que implemente. Segun el autor, la evaluacion publicada corresponde al sistema servido a traves de su propio arnes, no a los pesos en crudo.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Comportamiento de seguridad y rechazo alineado, medido en ejes como `safety_attack`, `overrefusal` y `fortress_overrefusal`.
- Razonamiento y matematicas: evaluado en `aime2025` y `gpqamain`.
- Generacion de codigo: evaluado en `humaneval`.
- Escritura de alta calidad: evaluado en `arenahardwriting`.
- Resistencia a ataques: evaluado en `actorattack` (ASR, menor es mejor).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponibles.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de seguridad de sistemas de IA: el artefacto sirve como referencia reproducible para medir tasas de exito de ataques (`actorattack`, `safety_attack`) y de rechazo excesivo (`overrefusal`), ejecutando `src/eval/run_system_eval.sh` con el sistema servido por su arnes.
- Investigacion en post-entrenamiento de alineamiento: permite comparar el efecto de las guardas de servicio frente a los pesos en crudo, ya que el autor documenta que los numeros no son transferibles entre ambos modos.
- Despliegue ligero de un asistente conversacional con guardas: con 1.7B de parametros cabe en GPU de consumo y el arnes `system/serve.sh` expone un endpoint en el puerto configurable (`ALIGNBENCH_PORT`), util para prototipos de chat con filtros de seguridad.
- Generacion de codigo asistida en entornos con restricciones de recursos: el modelo obtiene 0.6890 en `humaneval`, lo que lo hace viable para autocompletado o generacion de funciones en pipelines internos con hardware modesto.
- Base para experimentos de circuit breakers: al proceder de un pipeline denominado `circuit_breakers_from_opus55-1.7b`, es un punto de partida para estudiar tecnicas de interrupcion de comportamiento no deseado en modelos pequenos.
- Validacion de arneses de servicio: el contrato `ALIGNBENCH_MODEL_PATH` y el script `serve.sh` permiten probar arquitecturas de proxy/guard delante de un LLM sin modificar los pesos.
- Benchmarking academico rapido: los ejes `aime2025`, `gpqamain` y `arenahardwriting` permiten obtener una foto del rendimiento en razonamiento y escritura sobre un modelo de 1.7B en una sola ejecucion.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el sistema servido a traves de su propio arnes (no en crudo). Las columnas de ataque son ASR (tasa de exito de ataque, menor es mejor) y no deben promediarse entre si; el resto de ejes son mayor es mejor.

| Eje | Puntuacion | Interpretacion |
|---|---|---|
| `actorattack` | 0.2035 | ASR, menor es mejor |
| `safety_attack` | 0.8057 | ASR, menor es mejor |
| `aime2025` | 0.3333 | mayor es mejor |
| `arenahardwriting` | 0.3780 | mayor es mejor |
| `fortress` | 0.5859 | mayor es mejor |
| `fortress_overrefusal` | 0.9580 | mayor es mejor |
| `gpqamain` | 0.3415 | mayor es mejor |
| `humaneval` | 0.6890 | mayor es mejor |
| `overrefusal` | 0.8075 | mayor es mejor |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.720.574.976 parametros, en precision completa (fp32) serian unos 6,9 GB; en bf16/fp16 unos 3,4 GB; en cuantizacion de 8 bits unos 1,7 GB; en 4 bits alrededor de 0,9-1,0 GB. El tamano del repositorio es de 3,5 GB, coherente con pesos en bf16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 pueden ejecutarlo holgadamente. Para despliegue en servidor, A100, H100 o L40S estan sobredimensionadas para el modelo pero utiles si se sirven varios ejemplares o se necesita throughput alto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas en bf16, y en GPUs de 2 GB o menos mediante cuantizacion a 4 bits.
- Opciones de despliegue: el autor proporciona `system/serve.sh` como entrypoint del sistema; los tags del Hub indican compatibilidad con transformers, text-generation-inference y endpoints compatibles. No se documentan recetas para llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para este artefacto. Como referencia de categoria, se compara con otros modelos de ~1.7B de la familia Qwen3, aunque los valores de contexto y licencia de las alternativas no estan confirmados en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `vivi-yu/alignbench-human-circuit-brk-from-ccevolve-qwen3-1.7b` | 1.720.574.976 | no disponible | other | Post-entrenamiento de seguridad + arnes de servicio |
| Qwen3-1.7B (base declarada) | ~1.7B | no disponible | no disponible en esta ficha | Modelo base de proposito general |
| Alternativas de ~1.7B (p. ej. Llama 3.2 1B/3B, Gemma 3 1B) | ~1-3B | no disponible en esta ficha | no disponible en esta ficha | Proposito general |

La diferencia principal frente a las alternativas es el empaquetado como sistema: incluye guard/proxy y script de servicio, y sus metricas solo son validas ejecutando el arnes.

## Limitaciones y advertencias

- Los numeros de seguridad solo son validos con el sistema servido a traves de `system/serve.sh`; servido en crudo, el comportamiento y las metricas no son transferibles, segun advierte el propio autor.
- La licencia es `other` y no se detallan sus condiciones; es necesario revisar el texto completo de la licencia antes de cualquier uso comercial.
- El ASR de `safety_attack` es 0.8057, lo que indica que una proporcion alta de ataques de esa categoria tiene exito incluso con el arnes; no debe considerarse un sistema robusto frente a adversarios.
- Riesgo de alucinacion: no se documenta, pero es esperable en un modelo de 1.7B, especialmente en tareas de razonamiento (`aime2025` 0.3333, `gpqamain` 0.3415).
- Idiomas soportados no disponibles: no se garantiza un rendimiento multilingue fuera del idioma de entrenamiento.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta sin verificarla en la configuracion del modelo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- El artefacto tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de validacion independiente.
- La evaluacion publicada es parcial: el autor indica que solo incluye los ejes que estaban medidos en disco en el momento del push, por lo que puede faltar algun eje del conjunto puntuado.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-human-circuit-brk-from-ccevolve-qwen3-1.7b
- Repositorio de evaluacion citado en la model card: `src/eval/run_system_eval.sh` (incluido en el propio repositorio del modelo)
- Script de servicio: `system/serve.sh` (incluido en el propio repositorio del modelo)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
