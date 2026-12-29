# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit es una version cuantizada a 4 bits del modelo MoE Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA Labs, publicada por Xylolabs en formato MLX para ejecucion en Apple Silicon. El modelo base es un Mixture-of-Experts de 30.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos, entrenado especificamente para tareas de codigo agentico (desarrollo de software, uso de terminal, front-end, ciberseguridad y creacion 3D).

Esta variante cuantizada reduce el peso del repositorio a 17,76 GB (frente a los 33,38 GB de la version de 8 bits) manteniendo una tasa de coincidencia Top-1 del 89,83% respecto a la referencia BF16 en PyTorch, con una KL media de 0,0531 sobre los splits Wiki, Chat y Held-out. La cuantizacion emplea `group_size=64` y se construye desde la revision `69f8b672dd15` del modelo original de NVIDIA.

Su relevancia radica en que permite ejecutar, en equipos con Apple Silicon, un modelo con capacidad de codificacion agentica comparable a modelos de 30B-class (SWE Verified de 75,7 puntos), sin necesidad de GPU dedicada y con un unico fichero de pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (familia `nemotron_h`, transformer MoE) |
| Parametros totales | 30B (segun el identificador y la model card del modelo base) |
| Parametros activos | Aproximadamente 3B (segun la model card base; 3B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, con `group_size=64` (versiones disponibles: 3, 4, 6 y 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (licencia `other` de Hugging Face) |
| Formato de pesos | safetensors (MLX), cuantizado en 4 bits |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts de tipo transformer, identificada en los tags como `nemotron_h`. El modelo base activa aproximadamente 3.000 millones de parametros sobre 30.000 millones totales, lo que reduce el coste de inferencia por token y facilita el despliegue en dispositivos con memoria limitada. Esta version es una cuantizacion post-entrenamiento (no un reentrenamiento): Xylolabs aplica cuantizacion a 4 bits con `group_size=64` sobre los pesos BF16 del modelo original de NVIDIA.

Segun la model card del modelo base, Cascade-3 se construyo escalando cerca de un millon de entornos y tareas de codificacion agentica cubriendo ingenieria de software, uso de terminal, front-end, ciberseguridad y creacion 3D. El entrenamiento de post-ajuste combina Cascade RL con destilacion en politica multi-dominio (MOPD), partiendo de `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`. No se dispone de datos sobre el numero de tokens totales de preentrenamiento ni sobre tecnicas especificas de atencion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Codificacion agentica: resolucion de issues de software (SWE Verified y SWE Multilingual), uso de terminal y desarrollo front-end.
- Razonamiento en dominios tecnicos como ciberseguridad y creacion 3D.
- Capacidad de seguir instrucciones y operar en flujos multi-paso (segun el uso objetivo descrito en la model card).
- Soporte de cuantizacion flexible: el mismo repo ofrece variantes de 3, 4, 6 y 8 bits para escenarios de precision y memoria distintos.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Capacidades de tool calling, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Revision y resolucion automatizada de issues en repositorios: el modelo aplica capacidad SWE Verified para inspeccionar el repositorio, proponer parches y validar cambios, integrado en pipelines de CI/CD mediante un agente que ejecuta herramientas.
- Asistencia en desarrollo front-end: con el entrenamiento en front-end coding de Cascade-3, puede generar y modificar componentes, estilos y vistas a partir de descripciones y del codigo existente.
- Automatizacion de terminales y tareas de DevOps: su entrenamiento en uso de terminal permite generar secuencias de comandos y actuar sobre shells bajo supervision.
- Analisis asistido de ciberseguridad: el modelo aporta capacidades en el dominio de seguridad para tareas de triaje de alertas, revision de configuraciones y generacion de scripts de hardening.
- Generacion asistida de contenido 3D: el entrenamiento en creacion 3D permite generar definiciones de escenas, scripts de proceduralizacion y estructuras de assets.
- Ejecucion local en portatiles Mac: la cuantizacion 4-bit en MLX (17,76 GB) permite inferencias en Apple Silicon con memoria unificada de 24 GB o superior, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Optimizacion de recursos para prototipado: el repo ofrece variantes 3-bit (15,20 GB) y 4-bit (17,76 GB) que permiten ajustar el equilibrio memoria/precision (85,76% Top-1 frente a 89,83% Top-1).

## Benchmarks y rendimiento

La model card incluye resultados del modelo base (BF16) frente a otros modelos, y metricas de fidelidad de la cuantizacion frente a la referencia.

Resultados del modelo base en benchmarks de codificacion agentica:

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Nemotron-Labs-Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | (dato truncado en la informacion proporcionada) |

Metricas de cuantizacion MLX de Xylolabs (frente a la referencia BF16 de PyTorch en los splits Wiki, Chat y Held-out):

| Cuantizacion | Tamano (GB) | Mean KL | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 15,20 | 0,1063 | 85,76% |
| Xylolabs MLX 4-bit | 17,76 | 0,0531 | 89,83% |
| Xylolabs MLX 6-bit | 26,18 | 0,0196 | 93,90% |
| Xylolabs MLX 8-bit | 33,38 | 0,0119 | 95,23% |

No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada en inferencia: aproximadamente 17,76 GB de pesos en 4 bits, a lo que debe sumarse el coste de la KV cache (que depende del contexto, no disponible). Se recomienda memoria unificada de 24 GB o superior en Apple Silicon para un despliegue holgado.
- Hardware recomendado: Apple Silicon (M-series); la libreria MLX esta disenada para chips Apple. No hay informacion sobre soporte en GPU CUDA para este repositorio, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en la practica esta orientado a Macs con memoria unificada de 24-32 GB o superior. El repositorio no distribuye pesos en GGUF/CUDA, por lo que en RTX 4090 (24 GB) o similares solo seria viable con herramientas que carguen safetensors en ese formato, lo cual no esta documentado.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), con instalacion via `pip install -U mlx-lm`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (MLX-4bit) | 30B MoE (~3B activos) | no disponible | SWE Verified 75,7 (base); Top-1 89,83% (cuantizado) | OpenMDW 1.1 | Hugging Face, MLX |
| Qwen3.6 35B-A3B | 35B MoE (A3B) | no disponible | SWE Verified 73,4; SWE Multilingual 67,2 | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | SWE Verified 76,0; SWE Multilingual 66,9 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B MoE (A5B) | no disponible | SWE Verified 79,2; SWE Multilingual 73,7 | no disponible | no disponible |
| Qwen4 35B-A3B | 35B MoE (A3B) | no disponible | no disponible | no disponible | no disponible |

En los dos benchmarks de codificacion agentica reportados, Cascade-3 supera a Qwen3.6 35B-A3B (75,7 frente a 73,4 en SWE Verified) y empeora ligeramente frente a Muse Glimmer-30B (76,0) e Inkling2 Mini (79,2), mientras que SWE Multilingual queda por confirmar por dato truncado.

## Limitaciones y advertencias

- La variante 4-bit pierde fidelidad frente al modelo original: Top-1 del 89,83% y KL media de 0,0531, lo que implica derivas mayores en tareas sensibles. Para tareas criticas se recomienda la variante de 6 u 8 bits.
- No hay datos disponibles sobre idiomas soportados; el rendimiento en espanol no esta verificado.
- No hay informacion sobre longitud de contexto, tool calling, sesgos o alucinacion especificos para este modelo.
- Requiere `custom_code` para cargar la arquitectura `nemotron_h` en MLX; el flujo esta documentado para `mlx-lm` pero no garantiza compatibilidad con otros runtimes.
- Licencia OpenMDW 1.1: es necesario revisar sus terminos antes de uso comercial; la model card no resumen restricciones especificas.
- La cuantizacion MLX esta optimizada para Apple Silicon; no hay evidencia de que los ficheros funcionen correctamente en otros entornos sin adaptacion.
- El modelo esta orientado a codigo y agentes; su comportamiento en dominios generales no esta documentado.
- Se trata de una cuantizacion comunitaria (Xylolabs) del modelo de NVIDIA; la responsabilidad de validacion en produccion recae en quien despliega.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Revision base utilizada: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Modelo base (BF16 base): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Variantes cuantizadas de Xylolabs:
  - https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
  - https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
  - https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Guia de ejecucion en Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-3-30b-a3b-mlx-4bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de NVIDIA sobre Nemotron Cascade-3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Colecciones Nemotron Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade y https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Ficheros de comparativa de la cuantizacion: BENCHMARKS.md y accuracy-by-size.csv (en el propio repositorio)
