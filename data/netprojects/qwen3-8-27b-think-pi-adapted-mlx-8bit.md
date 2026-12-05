# netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit

## Resumen

Qwen3.8-27B-think-pi-adapted-MLX-8bit es una conversión a formato MLX, cuantizada a 8 bits, del adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted` fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. La publica el usuario `netprojects` y está pensada específicamente para ejecutarse en Apple Silicon mediante la librería MLX (mlx-lm y mlx-vlm), con el codificador de visión y la capa MTP de Qwen incluidas. El pipeline declarado es image-text-to-text, por lo que el modelo es multimodal (texto e imagen).

El interés principal del modelo no está en el modelo base, sino en el ajuste fino: `harness-hub` entrenó el LoRA con aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente de programación `pi` con el modo de razonamiento activado, a esfuerzo de razonamiento xhigh y con un límite de salida de 32.768 tokens. El resultado es un modelo orientado a tareas de agente de código que, según el autor, alcanza puntuaciones equivalentes a las del adaptador hermano (`pi-adapted`) pero con aproximadamente un 42% menos de tokens de salida en SWE-bench Pro y un 35% menos en Terminal-Bench 2.1, es decir, razona de forma más concisa.

Esta build concreta de 8 bits (capas lineales cuantizadas en affine con grupo de 64) ocupa 30,0 GB y es la opción recomendada por el autor para Macs de 64 GB o más, al ser la más fiel al modelo en bf16 (99,1% de coincidencia en el siguiente token y KL de 0,0004 frente a bf16). Los parámetros totales reales según safetensors son 27.781.427.952.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8) con capa MTP, adaptada a MLX; base con adaptador LoRA fusionado |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el límite de salida usado en entrenamiento es de 32.768 tokens) |
| Tipos de cuantizacion | 8 bits affine, grupo 64 (existen builds 4-bit, 6-bit, bf16 y adaptador LoRA del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |
| Tamano del repo | 30,0 GB |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | harness-hub/Qwen3.8-27B-think-pi-adapted (relación: quantized) |
| Modelo raíz | Qwen/Qwen3.8-27B (revision 3756181) |
| Revision del adaptador | c85fad6 |
| Fecha de creacion | 2026-11-24 |
| Descargas | 114 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.8-27B, un transformer multimodal que incluye codificador de visión y una capa MTP (multi-token prediction). Sobre ese modelo, `harness-hub` entrenó un adaptador LoRA mediante aprendizaje por refuerzo con AsyncGRPO en la librería TRL, dentro del agente de programación `pi` y con el modo de razonamiento activado a esfuerzo xhigh. Se liberó el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150. El adaptador resultante se fusionó con el modelo base y después se convirtió a MLX con mlx-vlm, cuantizando las capas lineales a 8 bits (affine, grupo 64).

La innovación destacable no es arquitectónica sino de comportamiento: el ajuste por refuerzo dentro de un agente real de código persigue que el modelo llegue a las mismas soluciones con cadenas de razonamiento más cortas. El autor reporta que, con el razonamiento activado y un intento por tarea, el modelo iguala en puntuación a los otros dos (las diferencias no son significativas) pero consume menos tokens de salida. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de DPO o RLHF más allá del RL con AsyncGRPO.

## Capacidades

- Generación de texto y razonamiento explícito con etiquetas think (el autor recomienda mantener el modo de razonamiento activado, ya que así se entrenó y evaluó).
- Programación y tareas de agente de código: depuración, corrección de tests y edición de repositorios dentro del agente `pi`.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con soporte vía mlx-vlm.
- Uso como agente multi-paso: el adaptador se entrenó dentro de un arnés de agente real, con llamadas a herramientas y ejecución de comandos.
- Compatibilidad con la API Chat Completions de OpenAI a través de `mlx_lm.server`, lo que permite integrarlo en herramientas que hablan ese protocolo.
- Capacidades multilingües: no disponible.
- Capacidad de predicción multi-token (capa MTP incluida en la conversión).

## Casos de uso

- Corrección automática de tests en un repositorio: el modelo, servido con `mlx_lm.server` y conectado a `pi`, puede recibir una instrucción como localizar por qué fallan los tests de un fichero y aplicar el arreglo, gracias a su entrenamiento específico en tareas de agente de código.
- Asistente de programación local en un Mac: al ejecutarse en Apple Silicon con MLX, permite tener un agente de código sin enviar el código a servicios en la nube, útil para entornos con requisitos de confidencialidad.
- Revisión y refactorización de parches: con un límite de salida de 32.768 tokens, puede razonar sobre diffs extensos y proponer cambios coherentes en varias iteraciones.
- Automatización de tareas de terminal: el adaptador fue evaluado en Terminal-Bench 2.1, por lo que encaja en flujos donde el modelo debe encadenar comandos y verificar resultados.
- Análisis de capturas o diagramas junto a código: al ser multimodal, puede recibir una imagen (por ejemplo, una captura de error o un diagrama) y combinarla con instrucciones textuales mediante mlx-vlm.
- Integración en pipelines de CI/CD como agente de reparación: desplegado en un servidor local compatible con OpenAI Chat Completions, puede invocarse desde scripts que detecten fallos y soliciten una corrección.
- Experimentación e investigación en RL para agentes: al publicarse también el adaptador LoRA y las builds 4/6/bf16, sirve como base para estudiar el efecto del ajuste por refuerzo en la longitud del razonamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo `pi`, con razonamiento activado y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi (este adaptador) |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5% | 74,5% | 76,5% |
| Terminal-Bench 2.1 (87 tareas) | 60,9% | 59,8% | 57,5% |

El autor indica que las diferencias de puntuación no son significativas y que la ventaja real está en la eficiencia: aproximadamente un 42% menos de tokens de salida (media) en SWE-bench Pro y un 35% menos (mediana) en Terminal-Bench 2.1 frente a `pi-adapted` con razonamiento activado.

Fidelidad de la cuantización de esta build (8 bits) frente a bf16:

| Metrica | Valor |
|---|---|
| Mismo siguiente token que bf16 | 99,1% |
| KL frente a bf16 | 0,0004 |
| GSM8K (50 preguntas) | 44/50 |
| Memoria pico con prompt de 8K tokens | 29,7 GB |
| Memoria de Mac sugerida | 48 GB+ |

Comparación con las otras builds del mismo autor:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50) | Memoria pico, prompt 8K | Mac sugerido |
|---|---|---|---|---|---|---|
| MLX-4bit | 16,3 GB | 96,0% | 0,0187 | 46/50 | 17,1 GB | 32 GB+ |
| MLX-6bit (recomendada) | 23,1 GB | 98,8% | 0,0014 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit (esta build) | 30,0 GB | 99,1% | 0,0004 | 44/50 | 29,7 GB | 48 GB+ |
| MLX-bf16 | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |
| MLX-adapter | 638 MB | LoRA solo, para mlx-lm | — | — | — | — |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 29,7 GB de pico con un prompt de 8K tokens; el autor recomienda un Mac con 48 GB o más para esta build.
- Hardware objetivo: Apple Silicon con MLX (mlx-lm y mlx-vlm). No está pensado para GPU NVIDIA en este formato.
- Cabe en Macs de 64 GB y superiores según la guía del autor; para 48 GB el autor recomienda la build de 6 bits (23,1 GB) y para 32 GB la de 4 bits (16,5 GB).
- Opciones de despliegue: `mlx_lm.server` (servidor compatible con OpenAI Chat Completions), LM Studio con MLX, y uso directo desde Python con mlx-lm (texto) o mlx-vlm (imagen y texto). El autor también publica builds GGUF para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B-think-pi-adapted-MLX-8bit) | 27,78 mil millones | no disponible | SWE-bench Pro 76,5%; Terminal-Bench 2.1 57,5% | apache-2.0 | MLX 8-bit, 30,0 GB |
| Qwen3.8-27B (base, thinking) | no disponible | no disponible | SWE-bench Pro 74,5%; Terminal-Bench 2.1 60,9% | no disponible | no disponible |
| harness-hub/Qwen3.8-27B-pi-adapted (thinking) | no disponible | no disponible | SWE-bench Pro 74,5%; Terminal-Bench 2.1 59,8% | no disponible | adaptador y builds del mismo autor |
| harness-hub/Qwen3.8-27B-think-pi-adapted (adaptador original) | no disponible | no disponible | mismas puntuaciones que este build | no disponible | LoRA en Hugging Face |

## Limitaciones y advertencias

- El autor recomienda usar el modelo con el razonamiento activado; desactivarlo puede degradar el comportamiento para el que fue entrenado.
- El adaptador se entrenó y evaluó a través de la API Chat Completions, no la Responses API; usar la API equivocada puede romper la compatibilidad.
- El límite de salida usado en entrenamiento es de 32.768 tokens; configurar un `maxTokens` menor puede truncar cadenas de razonamiento largas.
- En Terminal-Bench 2.1 la puntuación es inferior a la del modelo base (57,5% frente a 60,9%), aunque el autor la considera dentro del margen de no significación.
- El modelo está empaquetado para MLX y Apple Silicon; no es directamente utilizable en GPU NVIDIA sin recurrir a las builds GGUF del mismo autor.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo de código y agentes, conviene validar los parches y comandos generados antes de aplicarlos en producción.
- Idiomas soportados: no disponible; no se garantiza un comportamiento multilingüe óptimo.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.8-27B, que no se detalla en la información disponible.
- El número de descargas (114) y la ausencia de likes sugieren un modelo poco validado por la comunidad; conviene tratarlo como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Adaptador hermano (sin thinking): https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Build MLX bf16: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
