# RightNowAI/RightNow-Mini

## Resumen

RightNow Mini es un paquete de inferencia y metodología de uso construido sobre el modelo abierto Inkling 2 Mini de Thinking Machines Lab, publicado por RightNowAI bajo licencia Apache-2.0. No introduce pesos nuevos: reutiliza exactamente los mismos ficheros de Inkling 2 Mini (20,19 GB) y aporta dos piezas alrededor del modelo. La primera es un motor de servicio basado en vLLM con decodificación especulativa, que emplea un modelo borrador auxiliar (Inkling 2 Mini DFlash2, de incoai) para proponer tokens que el modelo principal valida. La segunda es el llamado "deep mode", una estrategia de muestreo repetido para tareas de código.

La relevancia del proyecto es práctica: sobre una única GPU, el motor alcanza 729,6 tokens por segundo en un solo stream frente a los 257,7 de vLLM sin drafting, un factor de 2,83. En codificación, el modo profundo con 32 intentos resuelve 92 de 100 tareas de SWE-bench Verified, frente a 75 con un único intento. Todo el código, los scripts y los resultados en bruto se publican en el repositorio.

El modelo subyacente es un transformer con arquitectura MoE (mezcla de expertos), orientado a generación de texto y agentes de código, con soporte exclusivo del inglés. El repositorio tiene un tamaño declarado de 0,0 GB porque los pesos no se alojan en él, sino que se descargan del repositorio original de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos originales ocupan 20,19 GB) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos originales de Inkling 2 Mini, descargados del repositorio base) |

## Arquitectura y entrenamiento

RightNow Mini no entrena ni modifica los pesos. El modelo base, Inkling 2 Mini de Thinking Machines Lab, es un transformer con mezcla de expertos orientado a generación de texto y tareas de código. Sobre esa base, RightNowAI construye un motor de servicio que combina vLLM con decodificación especulativa: un modelo borrador pequeño propone varios tokens por adelantado y el modelo principal acepta o rechaza cada uno. El script `engine/build_drafter.py` prepara el borrador en tres pasos: le asigna los embeddings normalizados de Inkling 2 Mini, define la lista de capas que el borrador lee y desactiva el límite de logits del borrador. No hay entrenamiento involucrado en ninguno de esos pasos.

La segunda pieza, el modo profundo, es una metodología de inferencia y no una técnica de entrenamiento. El agente ejecuta la misma tarea varias veces con temperatura 0,8 y conserva el parche en el que coinciden la mayoría de las ejecuciones, sin necesidad de suite de tests ni de un segundo modelo. El autor probó además una copia afinada y dos copias más pequeñas del modelo; ninguna superó al original, por lo que se mantienen los pesos originales (resultados en `results/train.md` y `results/size.md`).

## Capacidades

- Generación de texto en inglés con el modelo Inkling 2 Mini como base.
- Codificación y resolución de tareas de software mediante agentes: el benchmark usa mini-swe-agent 2.4.6 con una única herramienta, una shell bash.
- Razonamiento multi-paso a través de "deep mode": múltiples intentos por tarea con selección por consenso mayoritario del parche.
- Servicio compatible con la API de OpenAI, lo que permite integrarlo en clientes y frameworks existentes.
- Decodificación especulativa con modelo borrador para acelerar la generación (2,83 veces en un stream).
- No se documentan capacidades de visión, audio, tool calling nativo ni modos de pensamiento extendido más allá del muestreo repetido.

## Casos de uso

- Reparación automática de bugs en repositorios: ejecutar el agente sobre un issue concreto y aplicar el parche consensuado del modo profundo, que eleva la tasa de éxito de 75 a 92 sobre 100 tareas de SWE-bench Verified.
- Servicio de generación de código de baja latencia: desplegar el motor con decodificación especulativa para obtener 729,6 tokens por segundo en un stream, adecuado para autocompletado interactivo en IDE.
- Procesamiento por lotes de tareas de código: con 64 streams simultáneos el motor entrega 10.323 tokens por segundo en total, útil para pipelines de evaluación o generación masiva de parches.
- Agentes autónomos de CI/CD: integrar el servidor compatible con OpenAI en un runner que reciba fallos de test y proponga parches, usando el modo profundo cuando el coste de un fallo sea alto.
- Migración y refactorización asistida: lanzar varias ejecuciones sobre una misma tarea de refactor y quedarse con la propuesta mayoritaria para reducir variabilidad.
- Investigación en decodificación especulativa: el repositorio incluye scripts y resultados en bruto (`results/speed.md`) para reproducir y comparar configuraciones de vLLM, SGLang y el motor propio.
- Evaluación de modelos de código: el subconjunto de 100 tareas (`eval/subset.json`) y el arnés con mini-swe-agent permiten replicar la medición de SWE-bench Verified.

## Benchmarks y rendimiento

Rendimiento de inferencia medido con 64 prompts de código, 512 tokens nuevos por prompt y decodificación greedy, sobre una GPU:

| Motor | Un stream (tok/s) | 64 streams (tok/s total) |
|---|---|---|
| vLLM sin drafting | 257,7 | 6.579 |
| SGLang sin drafting | 224,9 | 4.983 |
| SGLang con draft head del modelo | 422,5 | 5.888 |
| vLLM con draft head del modelo | 548,0 | 8.437 |
| Motor RightNow Mini | 729,6 | 10.323 |

Codificación sobre 100 tareas de SWE-bench Verified (agente mini-swe-agent 2.4.6, tests del benchmark como criterio):

| Configuración | Intentos por tarea | Tareas resueltas |
|---|---|---|
| Un intento | 1 | 75 (mediana de 32 ejecuciones, rango 70-83) |
| Deep mode | 2 | 81 |
| Deep mode | 4 | 86 |
| Deep mode | 8 | 90 |
| Deep mode | 16 | 90 |
| Deep mode | 32 | 92 |
| Opus 5.5 (referencia) | 1 | 94 |

## Requisitos de hardware

- Pesos originales de 20,19 GB, lo que exige al menos esa capacidad en VRAM o memoria unificada para inferencia sin cuantizar.
- El autor reporta mediciones "en una única GPU" sin especificar el modelo exacto; no se indica la GPU empleada en los benchmarks.
- Con 20,19 GB de pesos, no cabe en GPUs de consumo de 16 GB o menos sin cuantización; sería viable en GPUs de 24 GB o más solo si la cuantización reduce el tamaño por debajo de ese umbral, dato no disponible.
- Despliegue mediante vLLM (base del motor propio), con comparativas frente a SGLang. El modo profundo requiere ejecutar el agente mini-swe-agent 2.4.6 varias veces por tarea.
- Latencia del primer token: 47,8 ms con drafting frente a 42,0 ms sin él (5,8 ms adicionales).
- Throughput: 729,6 tok/s en un stream y 10.323 tok/s agregados con 64 streams.

## Comparativa con modelos similares

| Modelo | Pesos | Motor | Tok/s (1 stream) | SWE-bench Verified | Licencia |
|---|---|---|---|---|---|
| RightNow Mini | Inkling 2 Mini (20,19 GB) | vLLM + drafting + deep mode | 729,6 | 92/100 con 32 intentos | Apache-2.0 |
| Inkling 2 Mini (stock) | 20,19 GB | vLLM sin drafting | 257,7 | 75/100 con 1 intento | Apache-2.0 |
| Inkling 2 Mini + draft head | 20,19 GB | vLLM con draft head | 548,0 | no disponible | Apache-2.0 |
| Opus 5.5 (referencia del autor) | no disponible | no disponible | no disponible | 94/100 con 1 intento | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La decodificación especulativa altera el texto exacto: en 200 prompts de prueba solo 6 coincidieron token a token con el motor sin drafting. Si se necesita el texto exacto, hay que arrancar con `DRAFT=0`.
- El modo profundo multiplica el coste de inferencia: hasta 32 ejecuciones por tarea para ganar 17 puntos sobre el intento único.
- El modo profundo depende del consenso mayoritario entre ejecuciones; no usa verificación por tests, por lo que puede converger en un parche incorrecto de forma consistente.
- La mejora de velocidad proviene del motor, no del modelo; el rendimiento en calidad con un solo intento es idéntico al de Inkling 2 Mini.
- Los benchmarks se midieron el 2026-12-01 sobre un subconjunto aleatorio de 100 tareas de SWE-bench Verified, no sobre el conjunto completo.
- No se documentan sesgos, comportamiento en dominios sensibles ni riesgos de alucinación específicos.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Inkling 2 Mini y del borrador DFlash2 antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RightNowAI/RightNow-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo borrador: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Resultados de velocidad: `results/speed.md` (en el repositorio)
- Resultados de afinado y tamaño: `results/train.md`, `results/size.md` (en el repositorio)
- Subconjunto de evaluación: `eval/subset.json` (en el repositorio)
