# netprojects/Qwen3.8-27B-pi-MLX-4bit

## Resumen

Qwen3.8-27B-pi-MLX-4bit es una cuantizacion en 4 bits (afina, grupo 64) del modelo Qwen3.8-27B adaptado por harness-hub mediante un LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para actuar como cerebro del agente de programacion pi en tareas de ingenieria de software y terminal. El modelo resultante se convierte a formato MLX con mlx-vlm, incluyendo el codificador de vision original y la capa MTP de Qwen, y esta pensado para ejecutarse en Apple Silicon (Mac de 32 GB o mas).

El autor de la cuantizacion es netprojects, que publica una familia completa de builds (2.5, 3, 4, 6 y 8 bits, bf16 y adaptador LoRA aislado) para ajustar memoria y fidelidad. Esta build de 4 bits ocupa 16,3 GB en disco y conserva el 95,6 % de probabilidad de mismo siguiente token que bf16, con una divergencia KL de 0,0201 frente al modelo de referencia. La model card la marca explicitamente como reemplazada por una build LayerFit de 4 bits con un 38 % menos de error KL, aunque sigue disponible para configuraciones existentes.

Es relevante porque combina un objetivo concreto de agente de software (el adaptador mejora Terminal-Bench 2.1 del 39,5 % al 55,8 % y SWE-bench Pro hard del 29,4 % al 62,7 % con un 55-64 % menos de llamadas a herramientas) con un empaquetado listo para ejecutar localmente en Mac mediante mlx-lm, LM Studio o el propio agente pi, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5/Qwen3.8, con capa MTP (multi-token prediction) y adaptador LoRA mergeado |
| Parametros totales | 27B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (pesos lineales); se publican tambien builds de 2.5, 3, 6 y 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 16,3 GB |
| Libreria / runtime | mlx (mlx-lm, mlx-vlm), compatible con LM Studio |
| Modelo base | harness-hub/Qwen3.8-27B-pi-adapted (rev. e786f84) sobre Qwen/Qwen3.8-27B (rev. 3756181) |
| Pipeline | image-text-to-text (visión + texto) |
| Descargas / likes (a 2026-12-31) | 317 / 2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal con codificador de vision y una capa MTP de prediccion multi-token, al que se ha fusionado un adaptador LoRA entrenado por harness-hub. Ese LoRA se ha optimizado con aprendizaje por refuerzo usando AsyncGRPO en TRL, con el objetivo de maximizar el exito en tareas de ingenieria de software y de terminal al operar dentro del agente pi. Tras el merge, netprojects convierte los pesos a MLX mediante mlx-vlm conservando el codificador de vision y la capa MTP, y cuantiza las capas lineales a 4 bits con cuantizacion afin y tamano de grupo 64.

La model card no documenta el numero de tokens de entrenamiento ni la composicion del dataset del adaptador; remite a la ficha original de harness-hub para el metodo y los datos completos. El unico detalle de inferencia que si se indica es que el adaptador se entreno y evaluo con el modo de razonamiento desactivado (etiquetas think desactivadas mediante `enable_thinking=False`) y con la API de Chat Completions, no con la API de Responses, aspecto relevante al configurar el cliente.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con el codificador de vision incluido en la conversion MLX.
- Programacion y tareas de agente de software: el adaptador esta especializado en edicion de codigo en repositorios, lectura de errores y ejecucion de comandos.
- Uso como backend de un agente de terminal (pi) con llamadas a herramientas multi-paso; la model card reporta una reduccion del 55-64 % en llamadas a herramientas por tarea frente al modelo base.
- Compatibilidad con la API OpenAI Chat Completions mediante el servidor de mlx-lm, con soporte de plantilla de chat y del parametro `enable_thinking`.
- Modo de razonamiento (etiquetas think) disponible en el base, pero desactivado recomendado para este adaptador.
- Multilingue: no hay listado de idiomas en la informacion disponible.

## Casos de uso

- Agente de codigo en terminal: ejecutar el agente pi contra el servidor local de mlx-lm permite que el modelo diagnostique y corrija fallos en un repositorio; es el escenario para el que se entreno el adaptador.
- Reparacion automatizada de tests fallidos: dado un fallo en `tests/test_parser.py`, el modelo inspecciona ficheros, localiza la causa y aplica el parche, reduciendo llamadas a herramientas respecto al base.
- Migracion y refactorizacion de codigo en un Mac de desarrollo: con 16,3 GB de pesos y una ventana amplia de memoria libre (32 GB de RAM unificada), se puede mantener la sesion abierta junto al editor.
- Asistente de operaciones en terminal: la mejora en Terminal-Bench 2.1 (39,5 % a 55,8 %) lo hace adecuado para tareas de diagnostico de sistema y ejecucion de comandos en entornos de desarrollo.
- Integracion local en LM Studio: la build es compatible con LM Studio en modo MLX, lo que permite usarla como backend de un asistente de programacion sin salida a la nube.
- Analisis de capturas y diagramas tecnicos junto a codigo: al conservar el codificador de vision, se le pueden pasar imagenes de errores de compilacion o diagramas UML junto con una pregunta de implementacion.
- Banco de pruebas de agentes: al existir builds de 2,5 a 8 bits y un adaptador LoRA aislado de 638 MB, sirve para experimentar con cuantizacion y medir el impacto en tareas de agente sobre una misma base.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (harness-hub), medidos con el agente pi y modo de razonamiento desactivado:

| Benchmark | Base Qwen3.8-27B | Con adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 puntos |

Fidelidad de la cuantizacion frente a bf16, segun la model card de netprojects:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 |
|---|---|---|---|
| MLX 6-bit (recomendada) | 23,1 GB | 99,0 % | 0,0015 |
| MLX 8-bit | 30,0 GB | 99,1 % | 0,0004 |
| MLX 4-bit (esta build) | 16,3 GB | 95,6 % | 0,0201 |
| MLX 3-bit | 13,8 GB | 91,4 % | 0,0884 |
| MLX 2,5-bit | 11,8 GB | 85,5 % | 0,2363 |
| MLX bf16 | 55,6 GB | referencia | referencia |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon con MLX: los pesos ocupan 16,3 GB en disco, por lo que se recomienda un Mac con al menos 32 GB de memoria unificada; el autor indica 24 GB como minimo recomendable para las builds LayerFit de 3 bits (13,1 GB) y 16 GB solo como caso extremo para 2,5 bits (11,5 GB).
- En Macs de 16 GB se sugiere cerrar aplicaciones, limitar el prompt a unos pocos miles de tokens y ampliar la memoria wired de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.
- No se indica soporte de GPU NVIDIA/AMD: el formato es MLX, especifico de Apple Silicon. Para CUDA existen builds GGUF (Q4_K_M de 16,8 GB para 32 GB de RAM) pensadas para llama.cpp, Ollama y LM Studio.
- Opciones de despliegue: mlx-lm (`mlx_lm.server` con API compatible OpenAI), mlx-vlm, LM Studio y el agente pi; en GGUF, llama.cpp/Ollama.
- Latencia y throughput no disponibles en la informacion proporcionada; los script de ejemplo de Python sugieren `max_tokens=512` para respuestas de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-pi-MLX-4bit (esta build) | 27B | 16,3 GB | 4-bit affine, grupo 64 | Apache 2.0 | KL 0,0201; 95,6 % mismo siguiente token |
| netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit | 27B | similar | 4-bit LayerFit | Apache 2.0 | Reemplazo sugerido: 38 % menos KL que 4-bit plano |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit | 27B | 23,1 GB | 6-bit | Apache 2.0 | Recomendada: 99,0 % mismo siguiente token |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter | LoRA | 638 MB | adaptador sobre Qwen3.8-27B | Apache 2.0 | Solo LoRA para mlx-lm |
| GGUF Q4_K_M (misma familia) | 27B | 16,8 GB | 4-bit k-quants | Apache 2.0 | Para llama.cpp/Ollama/LM Studio |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros autores.

## Limitaciones y advertencias

- Build marcada como reemplazada por el propio autor: la variante LayerFit de 4 bits tiene aproximadamente un 38 % menos de error KL; esta version sigue publicada solo por compatibilidad con configuraciones existentes.
- Perdida de fidelidad de cuantizacion: 4,4 % de discrepancias en el siguiente token y KL 0,0201 frente a bf16; puede degradar tareas sensibles a tokens exactos (cadenas, nombres de fichero, comandos).
- El adaptador se entreno y evaluo con el razonamiento desactivado; usarlo con etiquetas think activadas puede alejarse del regimen de entrenamiento.
- Debe configurarse la API de tipo Chat Completions (`openai-completions`) en el cliente; la API de Responses no fue la utilizada en el entrenamiento.
- Contexto maximo, idiomas y sesgos no estan documentados en la model card; no hay datos publicados de MMLU, HumanEval ni GSM8K para esta build.
- Riesgo de alucinacion inherente a modelos de 27B generando comandos de terminal: en un agente con capacidad de ejecucion de shell conviene aplicar control de permisos y revision de diffs.
- Licencia Apache 2.0, sin restricciones de uso comercial conocidas en la informacion disponible.
- Distribucion limitada a MLX: requiere macOS en Apple Silicon para esta build concreta; para CUDA/CPU se debe recurrir a las builds GGUF.
- El numero de descargas (317) y likes (2) indica un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-MLX-4bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build recomendada LayerFit 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build 2,5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA aislado: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Agente pi: https://github.com/earendil-works/pi
- Perfil del autor con seleccion de builds por Mac: https://huggingface.co/netprojects
