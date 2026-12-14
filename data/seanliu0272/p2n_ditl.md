# SeanLiu0272/p2n_DiTL

## Resumen

p2n_DiTL es un repositorio de checkpoints y artefactos de entrenamiento para dos ejecuciones de flow matching basadas en SMQ-DiT sobre una tarea de robotica real de ensamblaje tuerca/arandela (`nut_washer_v3_N77`, con 77 demostraciones). Lo publica el usuario SeanLiu0272 en Hugging Face y no es un modelo de lenguaje: es un conjunto de pesos y registros de entrenamiento para una politica de difusion aplicada a manipulacion robotica.

El repositorio contiene dos variantes: una linea base DiTL (500 epocas) y una variante p2nDiTL con condicionamiento por acciones pasadas (600 epocas). Ambas incluyen checkpoints periodicos, configuracion resuelta, metadatos de Hydra, logs de consola y de entrenamiento, y artefactos de W&B. El codigo fuente y el dataset no se incluyen, y las rutas guardadas apuntan al entorno original de entrenamiento.

Su relevancia es acotada: se trata de un volcado de experimentos reproducibles para investigacion en politicas de difusion roboticas, no de un modelo listo para produccion ni para uso general. El tamano del repositorio (24,4 GB) refleja el peso de multiples checkpoints de un modelo de vision-accion, no de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con flow matching; variante SMQ-DiT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de politica robotica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | checkpoints (`.ckpt`) de entrenamiento; no se indica safetensors ni GGUF |
| Tarea | robotica, diffusion policy, manipulacion (nut/washer v3) |
| Demostraciones de entrenamiento | 77 (`nut_washer_v3_N77`) |
| Epocas | 500 (DiTL) y 600 (p2nDiTL) |
| Tamano del repositorio | 24,4 GB |
| Fecha de creacion | 2026-09-25 |
| Ultima actualizacion | 2026-10-01 |

## Arquitectura y entrenamiento

El modelo sigue la familia de Diffusion Transformer (DiT) aplicada a politicas de robotica, concretamente una variante denominada SMQ-DiT entrenada con flow matching. La variante p2nDiTL anade condicionamiento por acciones pasadas (past-action conditioning), es decir, la politica condiciona la accion generada en el historial de acciones previas ademas de la observacion actual.

El entrenamiento se realizo sobre la tarea real `nut_washer_v3_N77` con 77 demostraciones. Se ejecutaron dos corridas: la linea base DiTL con un presupuesto de 500 epocas y la variante p2nDiTL con 600 epocas. Los checkpoints se guardaron en intervalos regulares (cada 50 epocas aproximadamente) mas un `latest.ckpt`. No se dispone de informacion sobre el numero de tokens, composicion del dataset, ni sobre si se empleo RLHF o DPO, ya que no aplica a este tipo de modelo. Tampoco se detalla la innovacion tecnica concreta de SMQ-DiT ni la configuracion de atencion o decodificacion.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica en la tarea de ensamblaje tuerca/arandela.
- Politica de difusion condicionada por observaciones (vision-accion) mediante flow matching.
- Condicionamiento por acciones pasadas en la variante p2nDiTL.
- Reproduccion de experimentos: incluye configuracion, logs y artefactos de W&B.
- No es un modelo de lenguaje: no genera texto, codigo ni matematicas.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion en politicas de difusion roboticas: usar los checkpoints como linea base DiTL frente a p2nDiTL para evaluar el efecto del condicionamiento por acciones pasadas en una tarea de ensamblaje con 77 demostraciones.
- Reproduccion de experimentos: el repositorio incluye configuracion resuelta, metadatos de Hydra, logs y artefactos de W&B, lo que permite reconstruir el entrenamiento en un entorno equivalente actualizando las rutas originales.
- Comparativa de checkpoints intermedios: los checkpoints en epocas 1, 51, 101, ... hasta 500/600 permiten estudiar la evolucion del rendimiento de la politica a lo largo del entrenamiento.
- Transferencia a tareas de manipulacion similares: la arquitectura DiT con flow matching puede reentrenarse sobre otras tareas de ensamblaje con pocas demostraciones.
- Analisis de estabilidad del entrenamiento: los logs de consola y de entrenamiento permiten diagnosticar convergencia y sobreajuste en regimen de pocos datos (77 demostraciones).
- Base para ablaciones de condicionamiento: comparar directamente DiTL y p2nDiTL bajo el mismo dataset y presupuesto de epocas para aislar el efecto del historial de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamano real de los checkpoints, no documentado).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible; el repositorio pesa 24,4 GB por la acumulacion de multiples checkpoints, no por el tamano de un unico modelo.
- Opciones de despliegue: no se documentan (no se menciona vLLM, llama.cpp, Ollama ni TGI; al ser una politica de robotica, el despliegue tipico seria via el framework de entrenamiento original).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| p2n_DiTL | DiT / diffusion policy robotica | no disponible | no aplica | no disponible | Hugging Face (SeanLiu0272) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de proposito general: solo aplica a la tarea robotica `nut_washer_v3_N77`.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El codigo fuente y el dataset no estan incluidos, lo que limita la reproducibilidad directa.
- Las rutas en la configuracion guardada apuntan al entorno original y requieren actualizacion.
- El repositorio contiene multiples checkpoints (24,4 GB), no un unico modelo desplegable.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de distribucion; en robotica el riesgo principal es la generalizacion limitada con solo 77 demostraciones.
- No se documentan requisitos de hardware ni formato de exportacion para inferencia en produccion.
- Los checkpoints son de entrenamiento (`.ckpt`), no necesariamente compatibles con frameworks de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/SeanLiu0272/p2n_DiTL
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
