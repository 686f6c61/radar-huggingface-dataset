# ssaanndd/dexjoco-pi05-base-actexp-50k-seed1

## Resumen

dexjoco-pi05-base-actexp-50k-seed1 es un checkpoint de investigación publicado por el usuario ssaanndd en Hugging Face: un modelo pi0.5 (familia pi0 de Physical Intelligence, derivado de PaliGemma) afinado sobre el benchmark DexJoCo de manipulación diestra con mano Allegro. El modelo cubre 6 tareas de un solo brazo con un espacio de acción de 22 dimensiones y se distribuye como un ajuste fino de 50 000 pasos acumulados sobre los pesos base de pi0.5, con tamaño de lote global de 128. El repositorio pesa 8,7 GB y contiene 3 353 433 872 parámetros según los metadatos del Hub.

Su relevancia es acotada pero específica: sirve como referencia reproducible para estudiar el ajuste fino de un modelo visión-lenguaje-acción (VLA) en tareas de destreza con actuadores de alta dimensión, y forma parte de una nomenclatura sistemática (`{benchmark}-pi05-{base|sand}-{variant}-{pasos}`) pensada para comparar variantes de entrenamiento. Se trata de un artefacto de investigación en fase temprana: sin descargas ni likes, con código de inferencia aún no publicado y sujeto a los Términos de Uso de Gemma.

No hay información pública sobre idiomas soportados, datos de entrenamiento desglosados ni resultados de benchmarks en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (modelo VLA derivado de pi0.5 / PaliGemma), con action expert de 22 dimensiones de acción |
| Parametros totales | 3 353 433 872 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y fp32) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (`model.safetensors` en bf16, `action_expert_fp32.safetensors` en fp32) |

## Arquitectura y entrenamiento

El modelo parte de los pesos base de pi0.5, un VLA que combina un backbone visión-lenguaje (PaliGemma) con un módulo de acción especializado. Sobre esa base se aplica un ajuste fino "plain" (la variante `base` del nombre, frente a la variante `sand` con SaND) durante 50 000 pasos acumulados con lote global de 128, sobre el benchmark DexJoCo con mano Allegro y 6 tareas de manipulación diestra de brazo único. El espacio de acción es de 22 dimensiones, típico de manos antropomórficas con múltiples articulaciones.

Los parámetros del action expert entrenados se publican por separado en fp32 (`action_expert_fp32.safetensors`), mientras que el modelo completo en bf16 (`model.safetensors`) es la versión usada para evaluación. El repo incluye un `config.json` con la arquitectura, las estadísticas de normalización y los argumentos de entrenamiento. Los nombres de los tensores corresponden a una implementación propia de pi0.5 en PyTorch cuyo código se publicará junto con el paper; la model card no detalla la composición del dataset, si hubo RLHF/DPO ni innovaciones técnicas más allá del propio proceso de ajuste.

## Capacidades

- Control robótico de manipulación diestra: 6 tareas de brazo único con acción de 22 dimensiones y mano Allegro (DexJoCo).
- Modelo visión-lenguaje-acción: hereda la estructura de pi0.5 / PaliGemma para condicionar la acción sobre observaciones visuales y potencialmente instrucciones.
- Checkpoint base para experimentos de ajuste fino reproducible (semilla 1 de la etapa de action expert de 30k).
- Capacidades de generación de texto, tool calling, agentes o multilingüismo: no disponibles según la información proporcionada.
- Modo thinking, visión analítica o audio: no disponibles.

## Casos de uso

- Investigación en manipulación diestra: usar el checkpoint como punto de partida para reproducir los experimentos de pi0.5 en DexJoCo y comparar la variante `base` con la `sand` (SaND) bajo la misma receta.
- Evaluación comparativa de semillas: la etiqueta `seed1` permite medir la varianza entre semillas del mismo ajuste, útil para estudios de robustez de entrenamiento VLA.
- Simulación robótica en tareas Allegro: las 6 tareas del benchmark cubren gestos de mano de 22 dimensiones, ideales para probar algoritmos de control aprendido end-to-end.
- Extracción y reutilización del action expert: `action_expert_fp32.safetensors` facilita reentrenar o analizar la cabeza de acción en fp32 con otra base de visión-lenguaje.
- Suite de benchmarks de VLA: el modelo complementa otros checkpoints de la nomenclatura `{benchmark}-pi05-...` para construir tablas comparativas sistemáticas.
- Análisis de normalización de acciones: el `config.json` incluye las estadísticas de normalización, aplicables para transferir el entrenamiento a datos propios de mano Allegro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Como referencia, un modelo de ~3,35 mil millones de parámetros en bf16 ocupa del orden de 7 GB solo en pesos, a lo que hay que añadir activaciones y memoria del action expert en fp32 si se usa.
- GPU recomendadas: no disponible por parte del autor; por tamaño, cualquier GPU con ≥16 GB de VRAM resulta plausible (A100, H100, RTX 4090, RTX 3090, L40S).
- Compatibilidad con GPU de consumo: probablemente cabe en RTX 4090 y RTX 3090 en bf16; no confirmado.
- Opciones de despliegue: no disponible; al usar nombres de tensor de una implementación propia de pi0.5, no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-pi05-base-actexp-50k-seed1 | 3 353 433 872 | no disponible | Manipulación diestra (DexJoCo, Allegro, 22-D) | gemma | Hugging Face (ssaanndd) |
| pi0.5 base (Physical Intelligence) | no disponible en la información | no disponible | VLA generalista | no disponible en la información | no disponible en la información |
| pi05-base-actexp-50k (variante sin SaND) | se infiere equivalente por receta | no disponible | Manipulación diestra | gemma (presumible) | referenciada en la model card, sin enlace |
| pi05-sand-actexp-50k (variante con SaND) | se infiere equivalente por receta | no disponible | Manipulación diestra | gemma (presumible) | referenciada en la nomenclatura, sin enlace |

No hay datos de benchmarks que permitan comparar rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- Artefacto puramente de investigación: 0 descargas y 0 likes, lo que indica que no ha sido validado por terceros.
- Inferencia no directa: los pesos usan los nombres de tensor de una implementación PyTorch propia de pi0.5 cuyo código está pendiente de publicación con el paper.
- Licencia Gemma Terms of Use: restricciones específicas para uso comercial y redistribución; debe revisarse antes de cualquier despliegue.
- Sin información sobre el dataset de entrenamiento, sesgos ni riesgo de alucinación; en un modelo VLA el fallo se manifiesta como acciones incorrectas y no como texto alucinado, con riesgo físico en entornos reales.
- `model.safetensors` en bf16 y `action_expert_fp32.safetensors` en fp32: verificar cuál usar según el protocolo de evaluación.
- Solo evaluado, presumiblemente, en simulación (DexJoCo); no hay evidencia de transferencia a robot físico.
- No se indica el número de máximo de tokens ni el manejo de instrucciones en lenguaje natural; capacidades textuales no verificadas.
- El ajuste se realizó con una configuración fija (50k pasos, batch 128, semilla 1): los resultados pueden variar con otras semillas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-pi05-base-actexp-50k-seed1
- Términos de Uso de Gemma: https://ai.google.dev/gemma/terms
- Paper y código de pi0.5: no disponible en la información proporcionada
