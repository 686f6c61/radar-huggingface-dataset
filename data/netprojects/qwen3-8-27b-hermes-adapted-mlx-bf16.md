# netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16

## Resumen

Qwen3.8-27B-hermes-adapted-MLX-bf16 es una conversion a formato MLX (bf16) del modelo Qwen3.8-27B de Qwen con el adaptador LoRA de harness-hub fusionado, publicado por el usuario netprojects. El adaptador original fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL, LoRA de rango 32 y alpha 64, checkpoint en el paso 160 de 1000 previstos) para actuar como cerebro de Hermes Agent en tareas de ingenieria de software y terminal. Esta build conserva los pesos en bf16 e incluye el encoder de vision y la capa MTP (multi-token prediction) de Qwen, con un tamano de repositorio de 55,6 GB.

El modelo resuelve el problema de ejecutar un agente de codigo de 27B de parametros en Apple Silicon con fidelidad practicamente identica al modelo original. Segun los datos del autor, el adaptador mejora SWE-bench Pro (hard 51) del 29,4 % al 43,1 % y Terminal-Bench 2.1 del 44,7 % al 58,8 % frente al modelo base, con menos del 40 % de los turnos y aproximadamente la mitad de tokens generados. Con el modo de razonamiento desactivado iguala al modelo base con esfuerzo maximo (xhigh) usando entre 3,5 y 4,4 veces menos tokens.

Su relevancia actual radica en que demuestra un flujo completo de adaptacion por RL de un modelo de 27B para tareas agenticas, con cuantizaciones MLX y GGUF derivadas, y en que ofrece una via practica de despliegue local en macOS para agentes de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capa MTP y encoder de vision; adaptador LoRA fusionado |
| Parametros totales | 27B (segun la denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (Hermes Agent requiere al menos 64.000 tokens de contexto) |
| Tipos de cuantizacion | bf16 (esta build); builds hermanas en 8-bit, 6-bit, 4-bit, 3-bit, 2.5-bit MLX, GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) y adaptador LoRA MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (bf16), 55,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revision 3756181), un transformer multimodal con encoder de vision y una capa MTP (multi-token prediction) para decodificacion especulativa. Sobre el se fusiona el adaptador de harness-hub/Qwen3.8-27B-hermes-adapted (revision 09fb741), un LoRA de rango 32 y alpha 64 entrenado con aprendizaje por refuerzo mediante AsyncGRPO en la libreria TRL, en un checkpoint intermedio (paso 160 de 1000 planificados). La conversion a MLX se realizo con mlx-vlm, conservando el encoder de vision y la capa MTP.

El adaptador se entreno especificamente para tareas de ingenieria de software y uso de terminal dentro de Hermes Agent, con el modo de razonamiento desactivado. Los datos concretos del dataset de entrenamiento, el numero de tokens vistos y la composicion de las recompensas no estan disponibles en la informacion proporcionada. El autor indica que el adaptador reduce el numero de turnos y de tokens generados respecto al modelo base en las tareas resueltas por ambos.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text, encoder de vision incluido).
- Agentes de codigo y uso de terminal: entrenado para Hermes Agent en tareas de software engineering.
- Razonamiento multi-paso y ejecucion de tareas agenticas con tool calling, segun el uso previsto con Hermes Agent.
- Modo de razonamiento configurable: el adaptador se entreno y evaluo con el razonamiento desactivado (etiquetas think desactivadas mediante `enable_thinking: false`).
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Agente de programacion local en macOS: servir el modelo con `mlx_lm.server` y conectarlo a Hermes Agent para resolver bugs y ejecutar comandos de terminal en el propio Mac, aprovechando que el adaptador se entreno con ese harness y reduce el numero de turnos necesarios.
- Depuracion de tests automatizada: lanzar tareas como "averigua por que fallan los tests de tests/test_parser.py y corrige el bug" con `hermes chat -q`, ya que el modelo fue ajustado con recompensas de SWE-bench Pro y Terminal-Bench.
- Automatizacion de tareas de shell en pipelines de desarrollo: el modelo puede encadenar comandos, interpretar su salida y corregir errores en varios pasos, con contexto de al menos 64.000 tokens requerido por el harness.
- Asistente de revision de codigo con entrada visual: al incluir encoder de vision, puede analizar capturas de pantalla de errores, diagramas o interfaces junto con el codigo fuente.
- Prototipado de agentes de investigacion en Apple Silicon: investigadores que necesiten evaluar modelos de 27B en local pueden usar la build bf16 como referencia y comparar contra las builds cuantizadas del mismo autor (6-bit recomendada con un 98,5 % de coincidencia en el siguiente token y KL de 0,0015 frente a bf16).
- Servidor OpenAI-compatible interno: `mlx_lm.server` expone una API compatible con OpenAI, lo que permite integrar el modelo en herramientas existentes (LM Studio, clientes propios) sin infraestructura de GPU.
- Evaluacion de fidelidad de cuantizacion: la tabla del autor con KL y GSM8K (45/50 en bf16) sirve para estudios comparativos de perdida de calidad entre bf16, 8-bit, 6-bit, 4-bit, 3-bit y 2.5-bit.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (Hermes Agent, razonamiento desactivado):

| Benchmark | Modelo base | Adaptador hermes | Mejora |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 29,4 % | 43,1 % | +13,7 puntos |
| Terminal-Bench 2.1 | 44,7 % | 58,8 % | +14,1 puntos |

El adaptador usa menos del 40 % de los turnos del modelo base en las tareas que ambos resuelven y aproximadamente la mitad de tokens generados. Con razonamiento desactivado iguala al modelo base con esfuerzo xhigh usando entre 3,5 y 4,4 veces menos tokens.

Fidelidad de las builds MLX del mismo autor frente a bf16:

| Build | Tamano | Coincidencia siguiente token | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico con prompt de 8K tokens |
|---|---|---|---|---|---|
| 6-bit (recomendada) | 23,1 GB | 98,5 % | 0,0015 | 46/50 | 23,4 GB |
| 8-bit | 30,0 GB | 99,2 % | 0,0004 | 45/50 | 29,7 GB |
| 4-bit | 16,3 GB | 96,1 % | 0,0192 | 43/50 | 17,1 GB |
| 3-bit | 13,8 GB | 91,7 % | 0,0824 | 45/50 | 14,6 GB |
| 2.5-bit | 11,8 GB | 85,4 % | 0,2461 | 44/50 | 13,8 GB |
| bf16 (esta build) | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks generales para esta build.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 53,4 GB de pico con un prompt de 8K tokens en bf16; el autor recomienda un Mac de 96 GB o mas para esta build.
- GPU recomendadas: Apple Silicon con memoria unificada de 128 GB como referencia para bf16. No aplica a GPU NVIDIA en este formato (MLX es exclusivo de Apple Silicon); para NVIDIA existen builds GGUF del mismo autor.
- Cabe en GPU de consumo: si, en Mac de 24 GB con las builds 3-bit (13,1 GB) o 2.5-bit (11,5 GB LayerFit), y en Mac de 32 GB con la 4-bit (16,5 GB). En 16 GB solo como "stretch" con la 2.5-bit (11,5 GB) y liberando memoria.
- Opciones de despliegue: mlx-lm (`mlx_lm.server`, servidor OpenAI-compatible), mlx-vlm, LM Studio (MLX), y mediante las builds GGUF en llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de memoria: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el limite de memoria de GPU en configuraciones ajustadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted-MLX-bf16 (esta build) | 27B | no disponible | SWE-bench Pro 43,1 %, Terminal-Bench 2.1 58,8 % | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | SWE-bench Pro 29,4 %, Terminal-Bench 2.1 44,7 % | no disponible | Hugging Face |
| harness-hub/Qwen3.8-27B-hermes-adapted (adaptador original) | 27B + LoRA | no disponible | mismos resultados que esta build | no disponible | Hugging Face |
| Builds cuantizadas del mismo autor (6-bit, 8-bit, 4-bit, 3-bit, 2.5-bit, GGUF) | 27B | no disponible | fidelidad del 85,4 % al 99,2 % frente a bf16 | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros modelos de 27B de terceros.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con el razonamiento desactivado; activar las etiquetas think puede degradar el comportamiento esperado con Hermes Agent.
- Hermes Agent exige al menos 64.000 tokens de contexto; la longitud de contexto maxima del modelo no se documenta en la informacion disponible.
- El checkpoint del LoRA corresponde al paso 160 de 1000 planificados, por lo que es un adaptador intermedio.
- El recuento de parametros de 27B no esta verificado por la plataforma y no debe usarse para inferir el tamano en disco ni la memoria necesaria (la fuente fiable es el tamano del repositorio, 55,6 GB).
- Las builds de baja precision (3-bit y 2.5-bit) pierden entre un 8 % y un 15 % de coincidencia en el siguiente token frente a bf16, con un KL de hasta 0,2461; no son adecuadas para tareas sensibles a la fidelidad.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original, cuya licencia no consta en la informacion proporcionada.
- MLX solo funciona en Apple Silicon; para otros entornos hay que recurrir a las builds GGUF.
- El modelo esta disenado para uso agentico con acceso a terminal y ejecucion de comandos, lo que implica riesgos operativos en produccion si no se aisla el entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Hermes Agent (repositorio): https://github.com/NousResearch/hermes-agent
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Catalogo del autor: https://huggingface.co/netprojects
