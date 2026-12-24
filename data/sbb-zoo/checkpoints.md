# sbb-zoo/checkpoints

## Resumen

`sbb-zoo/checkpoints` es un repositorio de pesos entrenados del SNN Backdoor Benchmark, un marco de evaluacion de ataques de puerta trasera (backdoor) y defensas sobre redes neuronales de impulsos (SNN, spiking neural networks) con datos neuromorficos. Lo desarrolla sbb-zoo (asociado al proyecto SNN-Backdoor-Benchmark de Gorka Abad, GitHub `GorkaAbad/SNN-Backdoor-Benchmark`) y se distribuye en Hugging Face como un zoo de checkpoints clasificados por clave hash.

El repositorio no contiene un unico modelo generativo, sino miles de artefactos: 1667 modelos de la version 1.0.0 del benchmark, 1754 de la 1.0.1, 1787 de la 1.0.2 y 2174 de la 1.1.0. Cada carpeta `artifacts/<key>/` incluye `model.safetensors`, un `checkpoint.json` con arquitectura, forma de entrada, numero de clases y sha256 de los pesos, y ocasionalmente `trigger.safetensors` (disparador aprendido) o `defense.safetensors` (estado anadido por una defensa). El tamano total del repositorio es de 11.7 GB.

Su relevancia es metodologica: permite reproducir exactamente las celdas de una tabla comparativa de ataques y defensas backdoor en SNN, fijando un commit concreto. Aviso critico del autor: **la mayoria de estos modelos estan backdoored a proposito y no deben desplegarse en produccion**. La licencia de los pesos y del codigo es MIT; los datasets de entrenamiento (N-MNIST, DVS128 Gesture, CIFAR10-DVS) conservan sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de impulsos (SNN) para procesamiento de eventos (varia por artefacto; el detalle esta en `checkpoint.json`) |
| Parametros totales | No disponible (depende del artefacto; forma de entrada y clases en `checkpoint.json`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de clasificacion sobre datos neuromorficos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo linguistico) |
| Licencia | MIT (pesos y codigo); los datasets mantienen sus propias licencias |
| Formato de pesos | safetensors (`model.safetensors`, `trigger.safetensors`, `defense.safetensors`) y JSON para metadatos (`checkpoint.json`) y veredictos de deteccion |

## Arquitectura y entrenamiento

Cada checkpoint corresponde a una red neuronal de impulsos entrenada sobre datos neuromorficos de eventos: N-MNIST, DVS128 Gesture y CIFAR10-DVS. La arquitectura concreta, la forma de entrada y el numero de clases se registran por artefacto en `checkpoint.json`, junto al sha256 de los pesos; el repositorio no fija una arquitectura unica porque incluye todas las combinaciones de modelo limpio, modelo con ataque y modelo defendido que produce el benchmark.

El entrenamiento incluye habitualmente un modelo limpio (`clean_model`), un modelo posterior al ataque backdoor (`model`) y un modelo con defensa aplicada (`defended_model`), identificados en los resultados del repositorio del benchmark mediante sus claves hash. Las defensas de deteccion almacenan su veredicto como JSON y las de mitigacion pueden anadir estado en `defense.safetensors`; los ataques basados en disparadores aprendidos lo guardan en `trigger.safetensors`. No hay ficheros pickle. Cada tarjeta de ataque y defensa del repositorio del benchmark cita el paper correspondiente; no se detallan en la informacion disponible los hiperparametros de entrenamiento, el numero de epocas ni los procedimientos de optimizacion.

## Capacidades

- Clasificacion de datos neuromorficos de eventos en los tres dominios del benchmark: N-MNIST, DVS128 Gesture y CIFAR10-DVS.
- Reproduccion exacta de ataques backdoor mediante disparadores almacenados (`trigger.safetensors`).
- Aplicacion y evaluacion de defensas, incluyendo deteccion (veredicto en JSON) y mitigacion (estado en `defense.safetensors`).
- Verificacion de integridad de pesos mediante sha256 en `checkpoint.json`.
- Soporte de benchmarking sistematico con identificadores hash estables entre versiones del benchmark.
- No es un modelo de generacion de texto, codigo, vision general, tool calling ni agentes; no dispone de modo de razonamiento ni capacidades multilingues.

## Casos de uso

- Investigacion academica en seguridad de SNN: cargar pares de modelo limpio y modelo atacado para medir la caida de precision bajo el disparador y comparar contra la linea base.
- Evaluacion de defensas de deteccion: reproducir una celda concreta con `sbb reproduce results/1.0.1/<key>.json` y comparar los veredictos JSON frente a los artefactos etiquetados como atacados.
- Evaluacion de defensas de mitigacion: aplicar el estado de `defense.safetensors` y medir la recuperacion de precision y la tasa de exito del ataque residual.
- Estudios de reproducibilidad: fijar un commit con `--revision` y reejecutar resultados sobre exactamente los mismos pesos, gracias a los identificadores hash estables.
- Comparativas entre versiones del benchmark (1.0.0, 1.0.1, 1.0.2, 1.1.0): analizar como cambian las tasas de exito de ataque al incorporar nuevos ataques, defensas o modelos.
- Analisis de disparadores aprendidos: inspeccionar `trigger.safetensors` para caracterizar la forma del patron de eventos que activa el backdoor en SNN.
- Docencia y formacion en seguridad de IA: demostrar de forma practica que un modelo con precision aparentemente normal puede contener un backdoor activable por un patron especifico.

## Benchmarks y rendimiento

El repositorio remite al leaderboard del SNN Backdoor Benchmark (`https://gorkaabad.github.io/SNN-Backdoor-Benchmark/`) como fuente de resultados, pero la informacion proporcionada no incluye cifras concretas de precision, tasas de exito de ataque ni tasas de deteccion.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 11.7 GB; el espacio en disco necesario para `sbb zoo pull` depende de la version descargada (entre 1667 y 2174 artefactos).
- VRAM por artefacto: no disponible en la informacion; corresponde a clasificadores de imagen de eventos de tamano moderado y cabe habitualmente en GPU consumer, pero no se documentan tamanos concretos por checkpoint.
- GPU recomendadas: no disponibles.
- Cabe en GPU consumer: no disponible como dato verificado; la naturaleza de los modelos (clasificadores SNN) sugiere que si, pero el autor no publica requisitos.
- Opciones de despliegue: el flujo oficial es el CLI del repositorio `SNN-Backdoor-Benchmark` (`uv sync`, `sbb zoo pull <version> --revision <commit>`, `sbb reproduce`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, ni seria aplicable a estos modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de terceros; se trata de un conjunto de checkpoints de investigacion ligado a un benchmark especifico, sin repositorios alternativos equivalentes citados.

## Limitaciones y advertencias

- **Riesgo de seguridad critico**: la mayoria de los modelos estan deliberadamente backdoored. El autor indica explicitamente que no se desplieguen. Deben usarse unicamente en entornos de investigacion controlados.
- La precision aparente en datos limpios puede no revelar la presencia del backdoor; la evaluacion debe medirse tambien bajo el disparador.
- Los modelos clasifican unicamente las tres tareas del benchmark (N-MNIST, DVS128 Gesture, CIFAR10-DVS); no son modelos generalistas.
- No hay informacion sobre sesgos, alucinacion o comportamiento fuera de dominio; estas categorias, propias de LLM, no se aplican directamente al formato de estos clasificadores.
- Licencia MIT sobre codigo y pesos, pero los datasets subyacentes conservan sus propias licencias, que condicionan la redistribucion y el uso derivado.
- La compatibilidad del layout depende de la version del CLI: `sbb 2.0.0` y anteriores leen la estructura antigua (una carpeta por version y revision `8f072be781104ff49256c727c61b35160a2b38d9`); versiones nuevas uses `artifacts/<key>/`.
- Las claves hash son estables entre versiones, pero los resultados solo son reproducibles fijando el commit exacto con `--revision`.
- No se documentan requisitos de hardware ni metricas de rendimiento, lo que impide estimar costes de inferencia a priori.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sbb-zoo/checkpoints
- Repositorio del benchmark: https://github.com/GorkaAbad/SNN-Backdoor-Benchmark
- Leaderboard de resultados: https://gorkaabad.github.io/SNN-Backdoor-Benchmark/
