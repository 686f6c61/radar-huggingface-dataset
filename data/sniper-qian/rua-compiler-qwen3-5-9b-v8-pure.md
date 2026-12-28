# sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-Pure

## Resumen

RUA-Compiler-Qwen3.5-9B-V8-Pure es un checkpoint de Qwen/Qwen3.5-9B ajustado mediante supervisión (SFT) por el usuario sniper-qian para emitir llamadas a herramientas de robot ("robot tool calls"). El ajuste actualizó los pesos del modelo de lenguaje y mantuvo congelado el codificador de visión del modelo base, de modo que el resultado conserva la naturaleza visión-lenguaje del original mientras especializa la salida hacia decisiones de acción robótica. El conjunto de entrenamiento contiene 3.876 decisiones procedentes de 450 trayectorias internas, con una validación de 174 decisiones y 22.377 tokens supervisados.

El modelo tiene 9.409.813.744 parámetros según los metadatos del Hub, un tamaño de repositorio de 18,8 GB y se distribuye con licencia Apache 2.0 en formato transformers/safetensors. Es relevante porque ejemplifica el patrón actual de especialización de modelos de propósito general de ~9B en dominios de robótica mediante datasets pequeños y auditados, publicando además el historial completo de métricas por paso para evaluar el sobreajuste.

Cabe señalar que el checkpoint final (paso 610, décima época) presenta una pérdida de validación de 0,943986, frente a un mínimo de 0,446265 en el paso 122 (segunda época), lo que indica un sobreajuste considerable respecto al conjunto de validación interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (derivada de Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3.5-9B |
| Dataset de entrenamiento | FlyCole/RoboTwin-Fast-RUA-SFT-45-V8-Pure |
| Pipeline declarado | robotics |
| Tamaño del repositorio | 18,8 GB |
| Descargas / likes | 18 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un modelo multimodal (visión-lenguaje) de la familia Qwen3.5 con 9.409.813.744 parámetros. El ajuste supervisado actualizó el modelo de lenguaje y dejó congelado el codificador de visión; se conservan la configuración original, el tokenizer, la plantilla de chat y el procesador del modelo base. El entrenamiento utilizó el wrapper `ActionModel` del repositorio RUA-Compiler-Training.

El proceso completó 610 pasos de optimizador repartidos en diez épocas sobre 3.876 decisiones extraídas de 450 trayectorias internas. La validación consta de 174 decisiones (22.377 tokens supervisados), incluyendo una demostración completa y 29 prefijos auditados de tareas vistas. El historial de pérdida de tokens en validación muestra un mínimo de 0,446265 en el paso 122 y un ascenso sostenido hasta 0,943986 en el paso 610; el checkpoint final se reanudó desde el paso 610 tras un error de CUDA, y los estados de optimizador y reanudación no se incluyen en el repositorio. El autor advierte que la pérdida offline mide la predicción sobre demostraciones retenidas y que el éxito en bucle cerrado del robot requiere una evaluación separada. Los registros de tiempos de los 610 pasos están en `metrics/timing.jsonl`.

## Capacidades

- Generación de llamadas a herramientas de robot ("robot tool calls") como tarea principal tras el ajuste supervisado.
- Procesamiento visión-lenguaje: conserva el codificador de visión del modelo base, aunque congelado durante el ajuste.
- Razonamiento y generación de texto heredados de Qwen3.5-9B (capacidades específicas del modelo base no detalladas en la información disponible).
- Soporte de plantilla de chat y procesador multimodal del modelo base.
- No se documentan en la información disponible capacidades explícitas de tool calling genérico, agentes multi-paso, modo thinking, audio ni multilingüismo.

## Casos de uso

- Planificación de acciones robóticas en manipulación de laboratorio: el modelo traduce observaciones e instrucciones en llamadas a herramientas de acción, entrenado sobre 3.876 decisiones reales de 450 trayectorias.
- Compilación de instrucciones en lenguaje natural a comandos de robot: el ajuste SFT especializa la salida hacia el formato de acción del wrapper `ActionModel`, reduciendo la necesidad de post-procesado.
- Evaluación de experimentos de SFT en robótica: el repositorio publica métricas por paso (CSV y JSONL con pérdida de entrenamiento, validación, learning rate y norma de gradiente), útil para estudiar dinámicas de sobreajuste en datasets pequeños.
- Investigación en visión-lenguaje aplicada a robótica: al mantener el codificador de visión congelado, sirve como referencia para comparar el efecto de ajustar solo el LM frente a ajustar ambos componentes.
- Prototipado de pipelines de acción con datos auditados: los 29 prefijos auditados y la demostración completa de validación permiten reproducir la evaluación offline en entornos controlados.
- Base para fine-tuning posterior en tareas robóticas específicas: con licencia Apache 2.0 y pesos en safetensors compatibles con transformers, se puede continuar el ajuste con nuevos datos de trayectorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la pérdida de tokens en validación a lo largo del entrenamiento:

| Paso | Época | Pérdida de tokens (validación) |
| ---: | ---: | ---: |
| 61 | 1 | 0,475160 |
| 122 | 2 | 0,446265 |
| 183 | 3 | 0,450588 |
| 244 | 4 | 0,511632 |
| 305 | 5 | 0,606658 |
| 366 | 6 | 0,750486 |
| 427 | 7 | 0,829108 |
| 488 | 8 | 0,896452 |
| 549 | 9 | 0,938099 |
| 610 | 10 | 0,943986 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (9,41B parámetros), en fp16 requeriría aproximadamente 18,8 GB de pesos, coherente con el tamaño del repositorio; en cuantización de 8 bits rondaría 9-10 GB y en 4 bits 5-6 GB, aunque el autor no publica cuantizaciones ni requisitos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se documentan pruebas en RTX 4090 u otras).
- Opciones de despliegue: librería transformers (declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el repositorio incluye `metrics/timing.jsonl` con duraciones de los 610 pasos de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RUA-Compiler-Qwen3.5-9B-V8-Pure | 9.409.813.744 | No disponible | Apache 2.0 | SFT para llamadas a herramientas de robot sobre Qwen3.5-9B |
| Qwen/Qwen3.5-9B (modelo base) | No disponible en la información | No disponible | No disponible en la información | Modelo visión-lenguaje generalista del que deriva |
| Otras alternativas de robótica VLA | No disponible | No disponible | No disponible | No se han identificado comparables en la información proporcionada |

## Limitaciones y advertencias

- Sobreajuste: la pérdida de validación pasa de 0,446265 (paso 122) a 0,943986 (paso 610); el checkpoint publicado es el final, no el de mejor validación.
- Evaluación offline únicamente: la pérdida de tokens no mide éxito en bucle cerrado del robot, que requiere evaluación separada según el propio autor.
- Conjunto de validación pequeño (174 decisiones, 22.377 tokens supervisados) y parcialmente compuesto por prefijos de tareas vistas, lo que limita la generalización estimada.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en llamadas a herramientas: no cuantificado; el formato de salida está especializado pero no se documentan tasas de error.
- Idiomas soportados y longitud de contexto no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; los pesos han sido modificados respecto al modelo base.
- No se incluyen estados de optimizador ni de reanudación; el checkpoint final se reanudó tras un error de CUDA.
- Repositorio con muy baja adopción (18 descargas, 0 likes) y sin resultados de benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-Pure
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: FlyCole/RoboTwin-Fast-RUA-SFT-45-V8-Pure (referenciado en la model card; sin URL directa en la información disponible)
- Repositorio de entrenamiento: https://github.com/FlyCole/RUA-Compiler-Training
- Métricas: `metrics/metrics.zip`, `metrics/metrics.csv`, `metrics/swanlab.jsonl` y `metrics/timing.jsonl` en el repositorio del modelo
- Licencia: `LICENSE` (Apache 2.0) en el repositorio del modelo
