# vanch007/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-oQ6e

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Heretic-oQ6e es una cuantizacion MLX de 6 bits en precision mixta (`oQ6e`) del modelo `synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic`, una variante "abliterated" (sin censura) del `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` original. La cuantizacion la ha publicado el usuario vanch007 usando la herramienta oMLX (`quantize_oq_streaming`) sobre un Apple M3 Max de 128 GiB, con un plan de bits que combina 6 bits por defecto (grupo de 64, afin) con 118 tensores protegidos promovidos a 8 bits.

El modelo base es un transformer hibrido con arquitectura `nemotron_h` que combina capas de atencion con capas Mamba-2 y un diseno mixture-of-experts (MoE) de 30B parametros totales y 3B activos, segun el propio identificador del modelo. La variante Heretic aplica una ablacion en el espacio de pesos (Euclidean weight-space ablation) sobre el checkpoint BF16 original de 63,17 GB, eliminando las direcciones de rechazo para producir un modelo sin censura.

Su relevancia practica radica en que reduce el checkpoint a unos 24 GB de RAM activa (5 shards safetensors, 25,64 GB reportados por oMLX), haciendolo ejecutable en un Mac con Apple Silicon de gama alta. El punto fuerte medido es el crecimiento minimo de KV-cache: solo 6 capas de atencion con 2 cabezas KV y 384 KB por bloque de 64 tokens, lo que se traduce en +1,49 GB de cache para 262.191 tokens de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `nemotron_h` (atencion + Mamba-2) con mixture-of-experts (MoE) |
| Parametros totales | 30B (segun identificador del modelo) |
| Parametros activos | 3B (segun identificador del modelo) |
| Longitud de contexto | No disponible de forma explicita; se han verificado prompts de hasta 262.191 tokens con +1,49 GB de KV-cache |
| Tipos de cuantizacion | oQ6e: 6 bits por defecto (group_size=64, affine) con 118 tensores protegidos a 8 bits (group_size=64, affine) |
| Idiomas soportados | No disponible (dataset de calibracion `oqe_code_multilingual`) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (5 shards), libreria MLX |

## Arquitectura y entrenamiento

El modelo base `nemotron_h` es una arquitectura hibrida que mezcla capas de atencion clasica con capas Mamba-2 (state space model) y emplea un diseno mixture-of-experts con 30B parametros totales y 3B activos. Segun la model card, el modelo cuenta con 6 capas de atencion con 2 cabezas KV y 384 KB de KV-cache por bloque de 64 tokens, lo que explica su eficiencia en contextos largos. No incluye una cabeza MTP (multi-token prediction) integrada y no esta soportado por Splash; debe ejecutarse con el motor nativo de oMLX o con `mlx-lm`.

El checkpoint fuente es `synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic` en BF16 (63,17 GB), que a su vez deriva de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` mediante una ablacion protegida en el espacio de pesos (Euclidean weight-space ablation) para eliminar el comportamiento de rechazo ("abliterated" / "uncensored"). La cuantizacion oQ6e se genero con `omlx.oq.quantize_oq_streaming` (`oq_level=6`, `group_size=64`, `enhanced=True`, `dtype="bfloat16"`, `preserve_mtp=False`) usando el dataset de calibracion integrado `oqe_code_multilingual` (1.024 muestras adaptativas, `seq_length=512`, `entry_count=139`). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo "thinking" activable (`enable_thinking=True/False`).
- Razonamiento matematico basico y resolucion de problemas aritmeticos cuando el modo thinking esta activo (en la prueba `37 * 43 + 19`, con `enable_thinking=True` obtuvo el resultado correcto 1610; con `enable_thinking=False` fallo).
- Generacion de codigo, incluida la resolucion de funciones tipo `fibonacci(n)` con resultado correcto.
- Capacidad de agente y bucles de tipo SWE/terminal: el modelo esta fuertemente post-entrenado para flujos agenticos con etiquetas think y tool calling.
- Soporte de tool calling / function calling: la model card advierte de que en prompts de un solo turno sin esquema de herramientas puede alucinar etiquetas `<tool_call>`.
- Capacidades multilingues: no disponibles de forma explicita; el dataset de calibracion sugiere cobertura multilingue de codigo.
- Contexto largo: verificado con prompts de 132.314, 205.800 y 262.191 tokens con crecimiento de KV-cache de +0,75 GB, +1,17 GB y +1,49 GB respectivamente.
- Modo sin censura ("uncensored" / "abliterated"): se ha eliminado el comportamiento de rechazo mediante ablacion de pesos.

## Casos de uso

- Asistente de codigo local en Apple Silicon: el modelo cabe en unos 26 GB de RAM pico y genera a ~90 tok/s en un M3 Max de 128 GB, por lo que es adecuado para autocompletado y generacion de codigo en un Mac de sobremesa sin GPU dedicada.
- Handoff de repositorios de gran tamano: gracias a su KV-cache de solo +1,49 GB para 262K tokens, puede cargar repositorios completos y mantener conversaciones de varios turnos sobre codigo extenso.
- Agentes de SWE y terminal automatizados: el post-entrenamiento agentico del modelo base lo hace adecuado para bucles multi-paso con tool calling, siempre que se proporcione un esquema de herramientas explicito y se limite el presupuesto de thinking.
- Razonamiento matematico con cadena de pensamiento: activando `enable_thinking=True` resuelve correctamente operaciones aritmeticas y problemas de varios pasos, util para tutoria o validacion automatica.
- Cuantizacion y despliegue en entornos MLX: sirve como referencia para desarrolladores que quieran reproducir el pipeline `oQ6e` con `group_size=64` y 118 tensores protegidos a 8 bits sobre modelos MoE hibridos.
- Evaluacion de modelos abliterated: util para investigadores que comparan el impacto de la ablacion de pesos sobre el rendimiento en tareas de codigo y razonamiento.
- Prototipado de chat conversacional local: con `mlx_lm.chat --model vanch007/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-oQ6e --max-tokens 4096` se puede desplegar un chat en un Mac sin infraestructura cloud.

## Benchmarks y rendimiento

Los datos disponibles provienen de pruebas de hardware real sobre un Apple M3 Max de 128 GB, no de benchmarks academicos estandar.

| Prueba | Modo | Resultado | Prompt tok/s | Gen tok/s | RAM pico |
|---|---|---|---:|---:|---|
| `37 * 43 + 19` | `enable_thinking=False` | 1790 (incorrecto, sin CoT) | — | — | — |
| `37 * 43 + 19` | `enable_thinking=True` | 1610 (correcto) | 192,8 | 89,6 | 26,40 GB |
| `fibonacci(n)` | `enable_thinking=False` | Correcto | 324,7 | 90,3 | 26,38 GB |

| Prueba de estres | Cascade-3 Heretic oQ6e (temp=1.0, top_p=0.95, thinking=on) | Swift-Qwen4-35B-oQ6e-mtp |
|---|---|---|
| JS `venetian-canal` un turno | 0/3 (72,8–81,9 tok/s; alucina `<tool_call><function=bash>` sin herramientas) | Correcto (115,33 tok/s, 6.712 tok) |
| Handoff repo 128K (132.314 tok) | 0/20 (TTFT 244,0 s, 53,4 tok/s, agota 8.192 tokens en etiquetas think) | 9/20 (TTFT 234,7 s, 80,5 tok/s) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM activa en Apple Silicon: 24 GB / 24,43 GB segun la model card, con pico de 26,40 GB durante inferencia en las pruebas realizadas.
- GPU recomendada: Apple M3 Max de 128 GiB (entorno de verificacion); no se han publicado pruebas en GPUs NVIDIA.
- Tamano del repo: 26,2 GB (5 shards safetensors, 25,64 GB reportados por oMLX).
- Encaje en GPU de consumo: no disponible para GPUs NVIDIA consumer; en Apple Silicon cabe en equipos con al menos 32 GB de memoria unificada.
- Opciones de despliegue: motor nativo de oMLX y `mlx-lm` (>=0.32.2) con `mlx` 0.32.4; no soportado por Splash y sin cabeza MTP integrada.
- Throughput medido: 89,6–90,3 tok/s de generacion en M3 Max 128 GB; TTFT de 244,0 s para un prompt de 132.314 tokens.
- Cache KV: 384 KB por bloque de 64 tokens; +0,75 GB a 132.314 tokens, +1,17 GB a 205.800 tokens y +1,49 GB a 262.191 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en pruebas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic-oQ6e | 30B totales / 3B activos | Verificado hasta 262K tokens | 0/3 en JS un turno; 0/20 en handoff 128K; ~90 tok/s en M3 Max | OpenMDW 1.1 | Hugging Face (MLX) |
| Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp | 35B totales / 3B activos | No disponible | Correcto en JS un turno (115,33 tok/s); 9/20 en handoff 128K | No disponible | Hugging Face (MLX) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | No disponible | No disponible | OpenMDW 1.1 | Hugging Face (BF16) |
| synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic | 30B totales / 3B activos | No disponible | No disponible | OpenMDW 1.1 | Hugging Face (BF16) |

## Limitaciones y advertencias

- En modo `thinking=off` (`temp=0.6, top_k=20`), las salidas largas de codigo estructurado pueden caer en bucles de repeticion literal.
- En prompts de un solo turno con `enable_thinking=True` y sin esquema de herramientas, el modelo puede alucinar etiquetas `<tool_call>` o trazas de thinking descontroladas si `thinking_budget` no esta limitado.
- En las pruebas de estres, el modelo fallo 0/3 en una tarea JS de un turno y 0/20 en un handoff de 132K tokens, agotando los 8.192 tokens dentro de etiquetas think.
- La variante Heretic es una version "abliterated" sin censura: puede generar contenido que el modelo original rechazaria; requiere revision y politicas de uso en produccion.
- `NemotronHForCausalLM` no incluye cabeza MTP y no esta soportado por Splash; hay que usar oMLX nativo o `mlx-lm`.
- La licencia OpenMDW 1.1 es "other": conviene revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- El modelo esta orientado a Apple Silicon (MLX); no se han publicado resultados en GPUs NVIDIA ni en otros backends.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- El recuento de parametros proviene del identificador del modelo y no ha sido verificado; no debe inferirse VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-oQ6e
- Modelo base Heretic: https://huggingface.co/synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Modelo base original: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Autor en X: https://x.com/vanchYe
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
