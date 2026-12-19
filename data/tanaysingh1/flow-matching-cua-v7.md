# tanaysingh1/flow-matching-cua-v7

## Resumen

Flow-Matching CUA v7 (`v7_mem_8d`) es un agente de uso de ordenador (Computer Use Agent) de 403,8 millones de parametros desarrollado por el usuario `tanaysingh1`, construido como un ajuste fino del modelo base `Hcompany/Holo-3.1-0.8B`. Opera un raton y teclado reales a partir exclusivamente de capturas RGB de pantalla, sin arbol de accesibilidad ni DOM, y genera acciones continuas mediante un experto de flow-matching en lugar de tokens discretos.

La arquitectura es jerarquica: un bucle lento basado en `Qwen3.5-4B` en cuantizacion 4 bits (MLX) planifica y solo se despierta ante eventos `DONE`, `UNABLE`, `TYPE_REQ` o `UI_CHANGED`, mientras un bucle rapido (`PolicyV7`, 404M) ejecuta el control motor a 10-15 fps en Apple Silicon via MLX o en CUDA via PyTorch. Incorpora memoria visual a corto plazo inspirada en MEM (Multi-Scale Embodied Memory, `arXiv:2603.03596`) sobre las ultimas `K=4` imagenes.

Su relevancia radica en que demuestra control continuo de raton en tiempo real de forma 100% local y gratuita en un solo MacBook, con licencia Apache-2.0, y con deteccion explicita de objetivos ausentes (`unable`) para evitar clics alucinados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Trunk vision-lenguaje (12 primeras capas de Holo-3.1-0.8B) + ViT espacio-temporal separable `K=4` + puente de atencion espacial + experto DiT de flow-matching (12 capas) |
| Parametros totales | 403,8M (trunk 349,7M + puente 0,53M + experto 53,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada visual fija de 768x480, 360 tokens visuales; memoria temporal de `K=4` frames) |
| Tipos de cuantizacion | bfloat16 (checkpoint `policy_bf16.pt`); el planificador usa Qwen3.5-4B en 4 bits via MLX |
| Idiomas soportados | no disponible (el modelo base no declara idiomas; las instrucciones se procesan via el planificador Qwen3.5-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`policy_bf16.pt`, 770 MB) y modulos de inferencia MLX (`fmcua/mlx_v7.py`) |

## Arquitectura y entrenamiento

El modelo divide el uso del ordenador en dos bucles. El bucle lento usa `mlx-community/Qwen3.5-4B-4bit` como planificador y emite un notepad de dos etapas mas las siguientes 1-3 operaciones motoras; solo se activa ante `DONE`, `UNABLE`, `TYPE_REQ` o `UI_CHANGED`. El bucle rapido es `PolicyV7`, que combina un trunk vision-lenguaje de 349,7M parametros (12 primeras capas de `Hcompany/Holo-3.1-0.8B` con entrada 768x480 letterboxed y 360 tokens visuales) con un ViT espacio-temporal separable de `K=4` frames. Los bloques ViT `{3, 7, 11}` incluyen atencion temporal causal 1D-RoPE con puertas escalares aprendibles (`temp_gates`), y los parches de frames pasados se descartan antes del merger visual para mantener 360 tokens visuales.

Un puente de atencion espacial de 0,53M parametros hace que cada parche visual atienda a cada token de instruccion (mas un slot de respaldo), produciendo centroides espaciales por token y geometria relativa de cursor en 13 dimensiones, lo que permite tareas multifocales como arrastrar y soltar o redimensionar. El experto de acciones es un DiT de 12 capas y 53,6M parametros que predice bloques de 8 acciones continuas de 8 dimensiones mediante 4 pasos de integracion Euler, condicionado en los ultimos `K=4` estados de cursor `[button, x, y]`. Las 8 dimensiones son: `dx`, `dy`, `button`, `scroll_x`, `scroll_y`, `done`, `unable` y `type_req`. En MLX se implementa con un anillo KV causal de 2 carriles con paridad bit a bit frente a PyTorch (`mean_diff = 0.0005`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Control continuo de raton y teclado a partir de capturas RGB puras, sin arbol de accesibilidad ni DOM.
- Generacion de acciones motoras continuas en 8 dimensiones (velocidad de cursor, boton, scroll horizontal y vertical, y senales de estado).
- Deteccion explicita de objetivo ausente (`unable`) para evitar clics alucinados y despertar al planificador.
- Deteccion de foco de entrada de texto (`type_req`) para solicitar escritura al planificador.
- Espera activa durante estados de carga (`done` se activa cuando el cambio visual se completa).
- Memoria visual a corto plazo de `K=4` frames para detectar transiciones sutiles (subrayados de foco, estados de carga, redirecciones, correccion de casi-fallos).
- Tareas multifocales: arrastrar y soltar, sliders, redimensionado de cajas, menus hover.
- Planificacion jerarquica en dos bucles con notepad de dos etapas y encadenamiento de 1-3 operaciones motoras.
- Ejecucion 100% local y offline (planificador Qwen3.5-4B en 4 bits + motor 404M en bf16).

## Casos de uso

- Automatizacion de formularios web: el modelo rellena campos, marca checkboxes y radios y pulsa enviar esperando estados de carga; en la evaluacion `v7_forms_heldout` obtiene 85,0% de accion y `DONE`, con 100,0% en `form_short_answer` y 95,0% en `checkbox`.
- Rellenado de formularios Google en produccion: en la prueba en vivo zero-shot sobre Google Form completo 4/4 pasos en una ronda en 9,6 s a 9,7 fps en M5 Pro con MLX bf16.
- Gestion de notas en macOS: en la prueba en vivo sobre Apple Notes inspecciono 7 notas y elimino las 3 que mencionaban "budget" (incluidas 2 menciones ocultas en el cuerpo) manteniendo las otras 4, a 11,3 fps de motor.
- Agentes de escritorio con control fino: arrastrar y soltar (93,3%), redimensionar (90,0%) y sliders (90,0%) en `v7_heldout`, utiles para edicion visual y ajuste de controles.
- Automatizacion de scroll en interfaces largas: `scroll_y` 96,7% y `scroll_x` 93,3% en `v7_heldout`, adecuado para recorrer listas y paneles extensos.
- Deteccion de elementos no presentes: 98,1% de precision en `v7_unable_heldout` (`tfp = 0,0%`, `ufp = 0,5%`), util para agentes que deben abortar o pedir aclaracion en lugar de clicar a ciegas.
- Ejecucion local en portatil Apple Silicon: el motor corre a 10-15 fps en MLX y el planificador Qwen3.5-4B en 4 bits, permitiendo agentes de escritorio sin conexion ni coste de API.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Stage-1 Motor Skills (`v7_heldout`, 7 habilidades con `K=4` MEM) | Accion / `DONE` | 87,1% / 85,7% (`scroll_y` 96,7%, `scroll_x` 93,3%, `drag_drop` 93,3%, `resize` 90,0%, `slider` 90,0%, `click_list` 76,7%, `hover_menu` 70,0%) |
| Synthetic Forms (`v7_forms_heldout`) | Accion / `DONE` | 85,0% / 85,0% (`form_short_answer` con foco sutil y `TYPE_REQ`: 100,0%; `checkbox`: 95,0%; `radio`: 80,0%; `submit` con espera de carga: 65,0%) |
| Missing-Target Detection (`v7_unable_heldout`) | Precision | 98,1% (`tfp = 0,0%`, `ufp = 0,5%`) |
| Zero-Shot Grounding (`waveui_eval` / `cheldout`) | Precision | 59,0% (`fb_gxy = 62,0%`) / 84,0% (`fb_gxy = 91,0%`) |
| Live Google Form (zero-shot, M5 Pro MLX `bf16`) | End-to-End | 4/4 pasos en 1 ronda (9,6 s a 9,7 fps); `UNABLE` zero-shot 8/8 (100%) |
| Live macOS Apple Notes (zero-shot, M5 Pro MLX `bf16`) | End-to-End | Motor a 11,3 fps; 7 notas inspeccionadas, 3 eliminadas por mencionar "budget" (2 menciones ocultas), 4 conservadas |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint `policy_bf16.pt` ocupa 770 MB en bfloat16 (403,8M parametros); el planificador Qwen3.5-4B en 4 bits anade su propio consumo, no cuantificado en la informacion disponible.
- GPU recomendadas: probado en Apple Silicon (M5 Pro 32 GB via MLX) y soportado en CUDA via PyTorch; no se listan GPU NVIDIA concretas en la informacion disponible.
- Cabe en GPU consumer: si, en Apple Silicon de gama alta (probado en M5 Pro 32 GB); no hay datos de consumo en RTX 4090 u otras.
- Opciones de despliegue: MLX (`fmcua/mlx_v7.py`, anillo KV causal de 2 carriles con paridad frente a PyTorch) y PyTorch/CUDA; el planificador usa `mlx-community/Qwen3.5-4B-4bit`.
- Latencia y throughput estimados: 10-15 fps en Apple Silicon via MLX (9,7 fps en la prueba de Google Form, 11,3 fps en Apple Notes); no se reportan cifras en CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flow-Matching CUA v7 | 403,8M | no disponible (entrada 768x480, 360 tokens visuales, `K=4` frames) | 87,1% accion en `v7_heldout`; 98,1% en deteccion de objetivo ausente | Apache-2.0 | Hugging Face (`tanaysingh1/flow-matching-cua-v7`) |
| Hcompany/Holo-3.1-0.8B (modelo base) | 0,8B | no disponible | no disponible | no disponible | Hugging Face (`Hcompany/Holo-3.1-0.8B`) |
| Qwen3.5-4B (planificador usado) | 4B | no disponible | no disponible | no disponible | `mlx-community/Qwen3.5-4B-4bit` |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo base es `Hcompany/Holo-3.1-0.8B`; cualquier sesgo o limitacion de ese modelo puede heredarse, aunque no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion mitigado parcialmente por la senal `unable` (98,1% de precision), pero persiste en tareas de grounding zero-shot: `waveui_eval` 59,0% y `cheldout` 84,0%.
- Rendimiento mas bajo en `hover_menu` (70,0%), `click_list` (76,7%) y `submit` con espera de carga (65,0%).
- La longitud de contexto no esta documentada; la entrada visual es fija (768x480, 360 tokens visuales) y la memoria temporal se limita a `K=4` frames.
- No se declaran idiomas soportados; el comportamiento multilingue depende del planificador Qwen3.5-4B y no esta verificado.
- El repositorio tiene 0 descargas y 1 like; es un proyecto reciente (creado el 2026-12-19) sin validacion comunitaria amplia.
- La evaluacion en vivo se realizo unicamente en macOS con Apple Notes y Google Form; no hay datos de produccion en Windows, Linux ni CUDA.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el planificador tienen sus propias licencias que deben verificarse por separado.
- El checkpoint se distribuye como `policy_bf16.pt` (770 MB) y requiere los modulos `fmcua/` incluidos en el repositorio; no hay pesos en safetensors ni GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/tanaysingh1/flow-matching-cua-v7
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Video de demo: https://www.youtube.com/watch?v=zmd2zEh4XAE
- Paper MEM (Multi-Scale Embodied Memory): arXiv:2603.03596
- Planificador: `mlx-community/Qwen3.5-4B-4bit` (referenciado en la model card, sin URL directa en la informacion disponible)
