# zk0bot/study001-centralized-cexp

## Resumen

`zk0bot/study001-centralized-cexp` es un checkpoint de investigacion publicado por el usuario zk0bot, derivado del modelo base `lerobot/smolvla_base` de la libreria LeRobot. No se trata de un modelo destinado a produccion ni del modelo final del proyecto zk0, sino de un artefacto de estudio (backup de checkpoint) que forma parte del estudio BENCH-003, brazo centralizado "C-exp", segun la enmienda D-10. El autor lo etiqueta explicitamente como "checkpoint backup" y remite al modelo publicado en `ivelin/zk0-smolvla-fl`.

El modelo es un fine-tune especializado en el subconjunto certificado del experto de accion (155 tensores del action-expert) durante 15.000 pasos sobre la union agrupada de 5 tareas. Su proposito es servir como referencia centralizada frente al entrenamiento federado (FL), de modo que la diferencia entre ambos brazos permita medir lo que el autor denomina "federation tax" (Phi = C-exp - FL).

Con 450.046.176 parametros y un peso de 906.712.552 bytes en safetensors, se enmarca en la familia SmolVLA de vision-language-action (VLA) para robotica, con licencia Apache 2.0. Su relevancia es acotada: interesa a quien reproduzca el estudio o quiera auditar el checkpoint, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), fine-tune del action-expert sobre `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 906.712.552 bytes, sha256 `8f6807ed65d997f2820ff68205431c60cf40d5b35f56da1127b8179f65d48379`) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un VLA de la familia SmolVLA orientado a control robotico que combina un codificador visual-lenguaje con un experto de accion. En este checkpoint solo se ha ajustado el subconjunto certificado de 155 tensores del action-expert, manteniendo el resto congelado; el autor lo describe como "expert-only fine-tune". El entrenamiento se realizo durante 15.000 pasos sobre la union agrupada de 5 tareas (pooled 5-task union), en el marco del estudio BENCH-003, brazo centralizado C-exp, bajo la enmienda D-10.

No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si hubo RLHF/DPO. El checkpoint se genero en una DGX Spark y se respaldo el 22 de noviembre de 2026 en Hugging Face siguiendo la regla del autor de que los checkpoints significativos residan en repos remotos para evitar puntos unicos de fallo. La comparacion contra el brazo federado (`ivelin/zk0-smolvla-fl`) es el proposito declarado del artefacto.

## Capacidades

- Control robotico por imitacion: politica VLA entrenada para mapear observaciones visuales e instrucciones a acciones, heredada de SmolVLA.
- Fine-tune especializado en 5 tareas agrupadas del estudio BENCH-003.
- Ajuste restringido al experto de accion (155 tensores), sin modificar el resto de la red.
- Capacidades de vision-lenguaje-accion propias del modelo base SmolVLA.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- Soporte multilingue: no disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Reproduccion del estudio BENCH-003: usar el checkpoint como brazo centralizado de referencia para calcular el "federation tax" frente al modelo federado.
- Auditoria de checkpoints: verificar el hash sha256 y la integridad del peso para validar la cadena de custodia del experimento.
- Investigacion en aprendizaje federado para robotica: comparar el rendimiento de un fine-tune centralizado con el de un entrenamiento distribuido sobre las mismas 5 tareas.
- Analisis de fine-tuning selectivo: estudiar el efecto de ajustar solo 155 tensores del action-expert frente a un ajuste completo.
- Punto de partida para experimentos de VLA en robotica de bajo coste: al derivar de SmolVLA, permite explorar politicas de control con recursos modestos.
- Docencia y formacion: servir como ejemplo documentado de artefacto de investigacion con trazabilidad de origen, hash y licencia.
- No se recomienda su uso en produccion ni como sustituto del modelo publicado `ivelin/zk0-smolvla-fl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,8 GB solo para pesos, mas memoria para activaciones y buffers de vision.
- VRAM estimada en fp16/bf16: aproximadamente 0,9 GB para pesos.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs consumer modernas (RTX 3060 12 GB, RTX 4070, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problema de memoria.
- Cabe en GPU consumer: si, por el reducido tamano de pesos.
- Opciones de despliegue: libreria LeRobot (formato nativo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un VLA no es un modelo de texto generativo convencional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `zk0bot/study001-centralized-cexp` | 450.046.176 | no disponible | Apache 2.0 | Hugging Face (59 descargas) | Checkpoint de estudio, brazo centralizado |
| `ivelin/zk0-smolvla-fl` | no disponible | no disponible | no disponible | Hugging Face (referenciado por el autor) | Modelo publicado del proyecto zk0, brazo federado |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible | Hugging Face (modelo base de LeRobot) | Base sobre la que se hace el fine-tune |

## Limitaciones y advertencias

- El autor declara explicitamente que este repositorio es un backup de checkpoint de estudio y no el modelo zk0 publicado.
- No debe usarse en produccion: su proposito es la comparacion experimental dentro del estudio BENCH-003.
- Capacidades limitadas a las 5 tareas del estudio; no generaliza fuera de ese dominio sin validacion.
- No se documentan sesgos, pero al derivar de un VLA entrenado con datos de robotica puede heredar sesgos de las demostraciones originales.
- Riesgo de alucinacion en la componente de lenguaje del modelo base no evaluado en la informacion disponible.
- Sin datos de contexto, idiomas ni cuantizaciones documentados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `lerobot/smolvla_base` antes de cualquier uso derivado.
- El checkpoint se creo en una fecha futura respecto a la informacion habitual de referencia (noviembre de 2026), lo que sugiere un entorno de investigacion no estandar; validar su procedencia antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/study001-centralized-cexp
- Modelo publicado del proyecto zk0 (referenciado por el autor): https://huggingface.co/ivelin/zk0-smolvla-fl
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Libreria LeRobot: https://github.com/huggingface/lerobot
