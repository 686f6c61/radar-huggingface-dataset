# rezabyt/inkling-mor-artifacts

## Resumen

`rezabyt/inkling-mor-artifacts` es un repositorio de artefactos de experimentacion publicado por el usuario `rezabyt`, no un modelo base independiente. Contiene copias de seguridad de los ficheros generados durante experimentos de "adaptive per-token looping" (MoR, Mixture-of-Recursions) sobre el modelo de investigacion `thinkingmachines/TML-d24-varloop-research`, distribuido bajo licencia Apache-2.0. El paquete incluye los add-ons entrenados de relleno y salida, los registros de respuestas del propio modelo empleados para entrenarlos, los routers del bloque `mor_kl`, los logs de evaluacion y un checkpoint de pesos de bucle tras 250 pasos de entrenamiento completo al estilo MoR.

Su relevancia es acotada pero tecnica: sirve como material reproducible para investigadores que quieran reproducir o extender tecnicas de computo adaptativo por token (bucles variables de profundidad), donde cada token consume un numero distinto de capas o pasos de recurrencia en funcion de su dificultad. No es un artefacto listo para produccion ni para inferencia directa: los pesos de bucle requieren cargarse con la variable de entorno `INKLING_LOOP_WEIGHTS` sobre el modelo base original.

El tamano del repositorio (45,8 GB) refleja el volumen de checkpoints por paso, respuestas almacenadas y registros de evaluacion, no el de un modelo desplegable. La model card advierte explicitamente de que los ficheros de GPQA no se incluyen por restricciones de sus terminos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer de investigacion (`TML-d24-varloop-research`) con add-ons de bucle adaptativo por token (MoR) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en el repositorio; el modelo base referenciado es Apache-2.0 |
| Formato de pesos | `.pt` (add-ons y respuestas) y `.safetensors` (pesos de bucle, `loop_250.safetensors`) |

Contenido del repositorio segun la model card:

| Ruta | Contenido |
|---|---|
| `results/mor_train/addons1/` | Add-ons entrenados (`fill_*.pt`, `exit_*.pt`) guardados en cada paso |
| `results/mor_train/answers_*.pt`, `prompts_0_80000.pt` | Respuestas del propio modelo usadas para entrenar los add-ons |
| `results/mor_kl/` | Routers |
| `results/mor_train/run2/loop_250.safetensors` | Pesos de bucle tras 250 pasos de entrenamiento MoR a modelo completo |
| Resto de `results/` | Registros de evaluacion y logs |

## Arquitectura y entrenamiento

El artefacto no describe una arquitectura propia, sino la capa de adaptacion sobre `thinkingmachines/TML-d24-varloop-research`. El esquema de entrenamiento documentado es de tipo "adaptive per-token looping": se entrenan add-ons de relleno (`fill`) y de salida (`exit`) para decidir y ejecutar cuantos pasos de recurrencia necesita cada token, y un conjunto de routers que asignan el computo. Los add-ons se entrenan a partir de las propias respuestas del modelo almacenadas en `answers_*.pt` y `prompts_0_80000.pt`, lo que sugiere un esquema de destilacion o autoentrenamiento supervisado sobre trazas generadas por el propio modelo.

Adicionalmente se incluye un checkpoint de pesos de bucle (`loop_250.safetensors`) obtenido tras 250 pasos de entrenamiento MoR sobre el modelo completo, cargable mediante la variable de entorno `INKLING_LOOP_WEIGHTS`. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Entrenamiento y evaluacion de mecanismos de computo adaptativo por token (early exit y bucles variables de profundidad).
- Gestion de add-ons de relleno (`fill`) y salida (`exit`) por paso de entrenamiento.
- Enrutado de computo mediante routers (`results/mor_kl/`).
- Registro de respuestas generadas por el propio modelo para construir datasets de entrenamiento.
- Almacenamiento de checkpoints intermedios de pesos de bucle en formato `safetensors`.
- Evaluacion y logging de experimentos (carpetas `results/`).
- No se documentan capacidades de generacion, razonamiento, codigo, vision, tool calling, agentes ni multilingueismo para este repositorio.
- El artefacto no incluye datos de GPQA por restricciones de sus terminos.

## Casos de uso

- Reproduccion de experimentos de computo adaptativo: cargar `loop_250.safetensors` con `INKLING_LOOP_WEIGHTS` sobre el modelo base para replicar el entrenamiento MoR de 250 pasos y comparar curvas de convergencia.
- Investigacion en early exit: reutilizar los add-ons `fill_*.pt` y `exit_*.pt` para estudiar cuantos tokens terminan su computo antes de la capa final y trazar la distribucion de profundidad por token.
- Destilacion sobre trazas propias: emplear `answers_*.pt` y `prompts_0_80000.pt` como corpus para entrenar variantes de add-ons sin regenerar respuestas.
- Analisis de enrutado: inspeccionar los routers de `results/mor_kl/` para caracterizar que patrones de token reciben mayor numero de bucles y ajustar hiperparametros de enrutado.
- Auditoria de evaluacion: usar los logs y registros de evaluacion para verificar consistencia de metricas entre ejecuciones y detectar regresiones al cambiar el numero de pasos de bucle.
- Punto de partida para nuevos portafolios MoR: tomar el esquema de nombres y estructura de carpetas como plantilla para organizar experimentos propios de bucles adaptativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 45,8 GB en almacenamiento, pero ese tamano corresponde a checkpoints multiples, respuestas y logs, no a un unico conjunto de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la carga de pesos de bucle se realiza mediante la variable de entorno `INKLING_LOOP_WEIGHTS` sobre el modelo base `TML-d24-varloop-research`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Caracteristica | `rezabyt/inkling-mor-artifacts` | `thinkingmachines/TML-d24-varloop-research` | Mixture-of-Recursions (MoR) generico |
|---|---|---|---|
| Naturaleza | Repositorio de artefactos y checkpoints | Modelo base de investigacion | Linea de investigacion |
| Parametros | No disponible | No disponible en esta informacion | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | No disponible (base Apache-2.0) | Apache-2.0 | No disponible |
| Disponibilidad | Publico en Hugging Face | Publico en Hugging Face | No disponible |

No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo desplegable: es un conjunto de ficheros `.pt` y `.safetensors` de apoyo a investigacion, sin pipeline ni inferencia directa declarada.
- Los pesos de bucle `loop_250.safetensors` requieren la variable de entorno `INKLING_LOOP_WEIGHTS` y el modelo base referenciado; sin ellos no son utiles.
- La licencia del repositorio no esta declarada; la del modelo base es Apache-2.0, por lo que conviene verificar terminos antes de cualquier uso derivado.
- Los datos de GPQA estan excluidos deliberadamente por restricciones de sus terminos; no deben reconstruirse ni redistribuirse a partir de este paquete.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni estabilidad de los routers.
- Los add-ons y routers provienen de entrenamiento auto-supervisado sobre respuestas del propio modelo, lo que puede heredar y amplificar sesgos del modelo base.
- El checkpoint de bucle corresponde a solo 250 pasos de entrenamiento; no hay garantia de convergencia.
- Repositorio con 0 descargas y creado en 2026-12-29: sin validacion comunitaria ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/rezabyt/inkling-mor-artifacts
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
