# netprojects/Qwen3.8-27B-pi-MLX-adapter

## Resumen

Qwen3.8-27B-pi-MLX-adapter es un adaptador LoRA en formato mlx-lm publicado por NetProjects (Internet Projects Ltd) para el modelo Qwen3.8-27B de Alibaba Cloud. No es un modelo completo, sino un adaptador de 638 MB que se aplica sobre cualquier build MLX del modelo base para convertirlo en el motor del agente de programacion pi (earendil-works/pi), especializado en tareas de ingenieria de software y operacion de terminal.

El adaptador proviene del LoRA original de harness-hub/Qwen3.8-27B-pi-adapted (revision e786f84), entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para mejorar el comportamiento agéntico del modelo. La conversion a formato mlx-lm mantiene los pesos en float32 originales, transpuestos al layout de mlx-lm, con rango 32 y escala 2.0 (alpha 64) aplicada sobre las proyecciones q, k, v y o de las 16 capas de atencion completa y sobre gate, up y down de las 64 capas del transformer.

Su relevancia actual radica en que permite ejecutar en Apple Silicon un agente de codigo con mejoras sustanciales de rendimiento (Terminal-Bench 2.1 de 39,5% a 55,8% y SWE-bench Pro de 29,4% a 62,7% segun los datos publicados por harness-hub) sin necesidad de reentrenar ni de descargar un modelo completo adicional, manteniendo un unico modelo base y activando o desactivando el adaptador segun convenga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.8-27B (16 capas de atencion completa, 64 capas totales) |
| Parametros totales | No disponible (adaptador de 638 MB; el modelo base Qwen3.8-27B tiene 27B) |
| Parametros activos | No disponible (no es MoE segun la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en float32; los builds merged del mismo autor ofrecen 2.5, 3, 4, 6 y 8 bits, ademas de bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato de adaptador mlx-lm (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer de 27.000 millones de parametros con 64 capas, de las cuales 16 son de atencion completa y el resto emplean un esquema de atencion mas eficiente (hibrido o lineal, segun la arquitectura Qwen3.8, no detallada en la informacion disponible). El LoRA tiene rango 32 y escala 2.0 (alpha 64) y modifica 256 modulos: q, k, v y o en las 16 capas de atencion completa, y gate, up y down en las 64 capas.

El entrenamiento original de harness-hub utilizo aprendizaje por refuerzo con AsyncGRPO implementado en TRL, orientado a tareas de ingenieria de software y terminal bajo el agente pi con el modo thinking desactivado. No se detalla en la informacion proporcionada el volumen de datos, la composicion del dataset ni si hubo fases adicionales de SFT o DPO. La conversion a mlx-lm preserva los pesos float32 originales y ha sido verificada: cada uno de los 256 modulos produce una actualizacion igual a 2.0 · B @ A respecto al fichero original, y en pruebas con el modelo base en 4 bits el adaptador genero tool calls bien formados y supero 3 de 3 tareas cortas de programacion.

## Capacidades

- Generacion de codigo y resolucion de tareas de ingenieria de software, con mejora especifica en SWE-bench Pro y Terminal-Bench segun los resultados publicados por el autor del LoRA.
- Operacion de terminal y ejecucion de comandos en entornos agénticos, con reduccion del 55-64% en el numero de tool calls por tarea.
- Tool calling y function calling, verificado con tool calls bien formados en el build de 4 bits.
- Razonamiento agéntico multi-paso orientado al agente pi (earendil-works/pi).
- Capacidad multimodal image-text-to-text heredada del pipeline declarado, aunque no se detalla su alcance.
- Modo thinking desactivable mediante la plantilla de chat (`enable_thinking: false`), que es la configuracion recomendada para el agente pi.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion en local sobre Apple Silicon: cargar el adaptador sobre mlx-community/Qwen3.8-27B-4bit con mlx-lm y usarlo como backend del agente pi para tareas de edicion de codigo y ejecucion de comandos, aprovechando la mejora en SWE-bench Pro sin depender de la nube.
- Automatizacion de tareas de terminal: el adaptador reduce el numero de tool calls por tarea entre un 55% y un 64%, lo que abarata y acelera flujos de administracion de sistemas, scripts de mantenimiento y depuracion de pipelines.
- Servidor local de inferencia para herramientas de desarrollo: `mlx_lm.server` con el adaptador y la configuracion de pi (`api: openai-completions`, thinking off) permite exponer un endpoint compatible con OpenAI para integrarlo en editores o CLIs.
- Evaluacion comparativa de adaptadores: al mantener un unico modelo base y activar o desactivar el adaptador, es util para medir el impacto del RL en tareas de codigo sobre el mismo checkpoint.
- Prototipado de agentes de codigo en portatiles: con el build de 4 bits (16,3 GB) o el de 6 bits (23,1 GB) cabe en equipos con memoria unificada de 32 GB o mas, permitiendo desarrollar y probar agentes sin GPU dedicada.
- Investigacion en RL para agentes: sirve como referencia reproducible de como un LoRA entrenado con AsyncGRPO mejora el rendimiento agéntico sin modificar los pesos base, util para estudiar tecnicas de adaptacion eficiente.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el LoRA original, bajo el agente pi con thinking desactivado, frente al modelo base:

| Benchmark | Modelo base | Con adaptador pi |
|---|---|---|
| Terminal-Bench 2.1 | 39,5% | 55,8% |
| SWE-bench Pro (hard 51) | 29,4% | 62,7% |

Ademas, el autor informa de una reduccion del 55-64% en tool calls por tarea. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas no agénticas para este adaptador.

Calidad de los builds cuantizados merged del mismo autor, medida como coincidencia del siguiente token con bf16 y divergencia KL:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 |
|---|---|---|---|
| 6 bits (recomendado) | 23,1 GB | 99,0% | 0,0015 |
| 8 bits | 30,0 GB | 99,1% | 0,0004 |
| 4 bits | 16,3 GB | 95,6% | 0,0201 |
| 3 bits | 13,8 GB | 91,4% | 0,0884 |
| 2.5 bits | 11,8 GB | 85,5% | 0,2363 |
| bf16 | 55,6 GB | referencia | referencia |

## Requisitos de hardware

- VRAM o memoria unificada: depende del build del modelo base. Con el base en 4 bits (aproximadamente 16 GB) mas el adaptador de 638 MB se necesita un equipo con al menos 24-32 GB de memoria unificada; con el build merged de 6 bits, 23,1 GB; con bf16, 55,6 GB.
- GPU recomendadas: Apple Silicon exclusivamente, dado que mlx-lm solo funciona en macOS con chips M-series. Verificado en un MacBook Pro M5 Max de 128 GB con mlx 0.32.4 y mlx-lm 0.32.2.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (M1 Pro/Max, M2, M3, M4 y M5 en configuraciones de 32 GB o mas para los builds de 4-6 bits). No es compatible con GPU NVIDIA ni AMD en este formato.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y servidor `mlx_lm.server`), con la libreria mlx-lm >= 0.32.2. No aplica vLLM, llama.cpp, Ollama ni TGI, que no cargan adaptadores en formato mlx-lm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-MLX-adapter (este) | Adaptador sobre 27B | No disponible | Agente de codigo y terminal en MLX | Apache-2.0 | Hugging Face, formato mlx-lm |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-pi-adapted | Adaptador sobre 27B | No disponible | Mismo LoRA en formato original | Apache-2.0 | Hugging Face |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit | 27B merged | No disponible | Version merged lista para ejecutar | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes (por ejemplo, agentes de codigo de la misma categoria) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar por separado un build MLX de Qwen3.8-27B (por ejemplo, mlx-community/Qwen3.8-27B-4bit) y cargarlo con mlx-lm.
- Solo funciona en Apple Silicon con mlx-lm >= 0.32.2; no es utilizable en GPU NVIDIA, AMD ni en entornos Linux con CUDA.
- El adaptador esta optimizado para el agente pi con thinking desactivado; su rendimiento fuera de ese harness o con thinking activado no esta documentado.
- Los benchmarks publicados (Terminal-Bench 2.1, SWE-bench Pro) provienen del autor del LoRA y se midieron bajo el agente pi; no se han replicado de forma independiente en la informacion disponible.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; se heredan los del modelo base Qwen3.8-27B.
- Idiomas soportados no especificados; el entrenamiento se orienta a tareas de codigo y terminal, predominantemente en ingles.
- Licencia Apache-2.0 permite uso comercial, pero el aviso NOTICE exige mantener la atribucion a harness-hub y al equipo Qwen de Alibaba Cloud.
- El pipeline declarado es image-text-to-text, pero no se detalla el alcance multimodal del adaptador ni si el LoRA afecta a las capacidades de vision.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni informes de uso en produccion.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-MLX-adapter
- LoRA original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Agente pi: https://github.com/earendil-works/pi
- Build merged de 6 bits (recomendado): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build merged de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build merged de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build merged de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build merged de 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build merged bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
