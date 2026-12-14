# sbb-zoo/checkpoints

## Resumen

`sbb-zoo/checkpoints` es un repositorio de pesos entrenados que acompaña al SNN Backdoor Benchmark, un banco de pruebas para el estudio de ataques y defensas de tipo backdoor sobre redes neuronales de impulsos (spiking neural networks, SNN) que operan con datos neuromorficos. Lo mantiene Gorka Abad y el proyecto se distribuye bajo licencia MIT. No es un modelo generativo ni un asistente conversacional: es una coleccion de checkpoints de clasificacion entrenados sobre N-MNIST, DVS128 Gesture y CIFAR10-DVS, junto con los artefactos necesarios (triggers aprendidos, estados de defensa, veredictos de deteccion) para reproducir cada celda del benchmark.

El repositorio cubre tres versiones del benchmark (1.0.0 con 1667 modelos, 1.0.1 con 1754 y 1.0.2 con 1787) y organiza los artefactos por clave derivada de un hash de los factores determinantes, de modo que un mismo modelo conserva su identificador entre versiones. Cada carpeta contiene `model.safetensors` y un `checkpoint.json` con arquitectura, forma de entrada, numero de clases y sha256 de los pesos; no hay ficheros pickle.

Su relevancia es metodologica: proporciona un conjunto reproducible y versionado para comparar ataques backdoor y defensas en el dominio neuromorfico, un area donde la reproducibilidad es escasa. Advertencia critica: la mayoria de los modelos estan envenenados deliberadamente y no deben desplegarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de impulsos (SNN); arquitectura concreta por checkpoint en `checkpoint.json`, no disponible de forma agregada |
| Parametros totales | No disponible (variable por artefacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de clasificacion, no de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos en safetensors sin cuantizacion publicada |
| Idiomas soportados | No aplica (entrada visual/eventos neuromorficos) |
| Licencia | MIT (pesos y codigo); los datasets subyacentes conservan sus propias licencias |
| Formato de pesos | safetensors (`model.safetensors`, `trigger.safetensors`, `defense.safetensors`) + JSON de metadatos |
| Tamano del repositorio | 10,8 GB |
| Datasets de entrenamiento | N-MNIST, DVS128 Gesture, CIFAR10-DVS |
| Versiones del benchmark | 1.0.0 (1667 modelos), 1.0.1 (1754), 1.0.2 (1787) |

## Arquitectura y entrenamiento

Los artefactos son redes neuronales de impulsos entrenadas para clasificacion sobre datos neuromorficos capturados con sensores de eventos (N-MNIST, DVS128 Gesture, CIFAR10-DVS). La arquitectura exacta, la forma de entrada y el numero de clases de cada checkpoint se documentan en su `checkpoint.json` correspondiente, no en un unico esquema comun. El repositorio no publica un recuento agregado de parametros ni detalles de regimen de entrenamiento (tokens, epocas, optimizador) en la informacion disponible.

La innovacion principal no esta en la arquitectura sino en la infraestructura de evaluacion: cada artefacto se identifica por un hash de todo lo que lo determina, de modo que la misma clave nombra el mismo modelo en todas las versiones del benchmark. El repositorio incluye, ademas del modelo limpio, el modelo envenenado y el modelo defendido, junto con el trigger aprendido y el estado que anade cada defensa, lo que permite reproducir exactamente cada resultado fijando un commit mediante `--revision`.

## Capacidades

- Clasificacion de datos neuromorficos de eventos sobre tres datasets: N-MNIST, DVS128 Gesture y CIFAR10-DVS.
- Reproduccion determinista de ataques backdoor: cada checkpoint envenenado responde a un trigger aprendido almacenado en `trigger.safetensors`.
- Evaluacion de defensas: algunos artefactos incluyen el estado anadido por una defensa (`defense.safetensors`) y veredictos de deteccion en JSON.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales: inspeccion de comportamiento bajo envenenamiento, comparacion limpio/atacado/defendido y trazabilidad por hash de artefacto.

## Casos de uso

- Investigacion en seguridad de SNN: reproducir un ataque backdoor concreto sobre un checkpoint publicado y medir su tasa de exito frente al modelo limpio, usando la clave del artefacto para localizar las tres variantes.
- Evaluacion comparativa de defensas: ejecutar una defensa de deteccion sobre los modelos envenenados del zoo y contrastar su veredicto JSON con el publicado en el leaderboard.
- Reproducibilidad de resultados academicos: fijar un commit con `--revision` y relanzar una celda del benchmark mediante `sbb reproduce results/1.0.1/<key>.json` para verificar cifras de un paper.
- Desarrollo de nuevos ataques: partir de los checkpoints limpios como linea base y entrenar triggers propios, comparando contra los triggers aprendidos ya incluidos.
- Docencia en seguridad de aprendizaje automatico: usar el conjunto versionado como material practico donde el alumno inspecciona `checkpoint.json` y `trigger.safetensors` sin necesidad de reentrenar.
- Auditoria de pipelines neuromorficos: comprobar si una defensa concreta generaliza entre versiones del benchmark (1.0.0, 1.0.1, 1.0.2) manteniendo la misma clave de artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los resultados agregados se consultan en el leaderboard del proyecto (https://gorkaabad.github.io/SNN-Backdoor-Benchmark/), que no forma parte de los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende de la arquitectura de cada checkpoint. El repositorio completo ocupa 10,8 GB, pero un unico artefacto es sustancialmente menor.
- GPU recomendadas: no disponible. Al tratarse de SNN de clasificacion sobre datasets tipo MNIST/DVS, es plausible que quepan en GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: el flujo oficial es el CLI `sbb` del repositorio SNN-Backdoor-Benchmark (`sbb zoo pull`, `sbb reproduce`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (benchmarks de backdoor en SNN con checkpoints publicados y versionados).

## Limitaciones y advertencias

- La mayoria de los modelos estan envenenados a proposito; el propio autor indica explicitamente que no deben desplegarse.
- No son modelos de lenguaje: no generan texto, no soportan tool calling ni razonamiento multi-paso.
- Los datos de entrenamiento (N-MNIST, DVS128 Gesture, CIFAR10-DVS) tienen sus propias licencias, distintas de la MIT de los pesos y el codigo.
- El repositorio no publica recuento de parametros, regimen de entrenamiento ni metricas agregadas; hay que consultar cada `checkpoint.json` y el leaderboard externo.
- La reproducibilidad exacta exige fijar un commit con `--revision`; `sbb` 2.0.0 y anteriores leen un layout anterior y requieren el commit `8f072be781104ff49256c727c61b35160a2b38d9`.
- Riesgo de alucinacion y sesgos: no aplica en el sentido habitual de modelos generativos, pero los modelos envenenados presentan comportamiento manipulado por diseno.
- Uso comercial: la licencia MIT lo permite tecnicamente, pero desplegar un checkpoint envenenado como clasificador de produccion constituye un fallo de seguridad grave.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sbb-zoo/checkpoints
- Repositorio del benchmark en GitHub: https://github.com/GorkaAbad/SNN-Backdoor-Benchmark
- Leaderboard: https://gorkaabad.github.io/SNN-Backdoor-Benchmark/
