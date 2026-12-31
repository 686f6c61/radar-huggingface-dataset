# tozuo/Qwen3.8-27B-pi-adapted-MLX-4bit

## Resumen

`tozuo/Qwen3.8-27B-pi-adapted-MLX-4bit` es una cuantizacion afin de 4 bits (grupo de tamano 64) en formato MLX del modelo multimodal `Qwen/Qwen3.8-27B`, tras fusionar un LoRA del repositorio `harness-hub/Qwen3.8-27B-pi-adapted`. Ese LoRA ajusta el modelo base para el agente de programacion `pi` (proyecto `earendil-works/pi`), de modo que el checkpoint resultante esta orientado a tareas de agente sobre codigo.

El autor, `tozuo`, lo publica como sustituto directo de `TensorFold/Qwen3.8-27B-MLX-4bit`: mantiene identico el reparto en shards, los nombres de tensores, la configuracion, el tokenizador y la plantilla de chat, y solo cambian los bytes de las 256 proyecciones afectadas por el LoRA. El pipeline declarado es `image-text-to-text` y la libreria es `mlx`, por lo que el publico objetivo son equipos Apple Silicon.

Es relevante porque permite ejecutar un modelo de nivel 27B con adaptacion para agentes de codigo en memoria unificada de aproximadamente 16 GB para los pesos, sin salir del ecosistema MLX, y porque el proceso de cuantizacion se valido byte a byte contra el checkpoint de referencia. El repo ocupa 16,1 GB y acumula 122 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8 con capas de atencion completa y capas de atencion lineal (16 capas de atencion completa de 64 totales, segun las proyecciones atacadas por el LoRA) mas torre de vision integrada; pipeline `image-text-to-text` |
| Parametros totales | 27B (segun el nombre del modelo base `Qwen/Qwen3.8-27B`; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card no la especifica) |
| Tipos de cuantizacion | MLX affine 4-bit con group size 64 (kernel Metal de MLX 0.32.4) |
| Idiomas soportados | No disponible |
| Licencia | Apache License 2.0 |
| Formato de pesos | safetensors en layout MLX, cuantizados a 4 bits; libreria `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo parte de los pesos BF16 de `Qwen/Qwen3.8-27B` (revision `37561816`) y aplica la fusion de un LoRA de `harness-hub/Qwen3.8-27B-pi-adapted` (revision `e786f849`) con rango 32, alpha 64 y factor de escala 2,0, segun la formula `W' = W + 2.0 * B @ A`. Las proyecciones fusionadas son `gate_proj`, `up_proj` y `down_proj` en las 64 capas, y `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 16 capas de atencion completa (capas 3, 7, ..., 63), lo que suma 256 proyecciones modificadas.

Cada proyeccion fusionada se volvio a cuantizar a MLX affine 4-bit con grupo de 64 y se escribio en los mismos desplazamientos del checkpoint de `TensorFold/Qwen3.8-27B-MLX-4bit` (revision `22d8d538`); el resto de tensores, incluida la torre de vision, los embeddings y las capas de atencion lineal, se copian sin cambios. El autor documenta una comprobacion de regresion: re-cuantizando las 256 proyecciones desde los pesos BF16 sin fusionar, los bytes obtenidos coincidieron exactamente con los de TensorFold (pesos, escalas y sesgos), lo que reproduce el redondeo del kernel Metal de MLX 0.32.4 frente al redondeo de empates a par del cuantizador de CPU. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO); esa informacion no esta disponible en la model card.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno (`conversational`).
- Entrada multimodal de imagen y texto (`image-text-to-text`, pipeline declarado).
- Programacion y tareas de agente: el LoRA fusionado adapta el modelo al agente de codigo `pi`.
- Razonamiento con modo thinking, activado por defecto en la plantilla de chat y desactivable mediante `chat_template_kwargs: {"enable_thinking": false}` en un servidor compatible con OpenAI.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible (no se documenta en la model card).
- Soporte de agentes multi-paso: implicito en la adaptacion al arnes `pi`, sin detalles tecnicos publicados.

## Casos de uso

- Agente de programacion local en macOS: usar el checkpoint como cerebro del arnes `pi` en un Mac con Apple Silicon, donde el formato MLX 4-bit permite cargar los aproximadamente 16 GB de pesos en memoria unificada sin GPU dedicada.
- Asistencia de codigo con imagenes: al ser un modelo `image-text-to-text`, se le pueden pasar capturas de interfaz, diagramas de arquitectura o errores en pantalla junto con una peticion de codigo para generar parches o explicaciones.
- Sustitucion directa en despliegues MLX existentes: al compartir shards, config, tokenizador y plantilla de chat con `TensorFold/Qwen3.8-27B-MLX-4bit`, se puede intercambiar el checkpoint en un pipeline ya montado sin cambiar el codigo de carga.
- Prototipado de agentes de codigo en estaciones de trabajo sin conexion: ejecucion local con `mlx-vlm` (ruta no probada por el autor) para tareas de generacion de scripts, one-liners de shell y refactorizacion acotada.
- Experimentacion en investigacion sobre adaptadores: el repo sirve como referencia reproducible de fusion de LoRA y re-cuantizacion 4-bit con verificacion byte a byte contra un checkpoint de control.
- Evaluacion comparativa de cuantizacion: permite medir el efecto de la cuantizacion MLX 4-bit sobre un modelo adaptado a agentes frente al checkpoint TensorFold sin adaptar, usando el mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 16 GB solo para los pesos (dato del autor), mas la cache KV; el repo ocupa 16,1 GB en disco.
- GPU recomendadas: equipos Apple Silicon con memoria unificada de 24 GB o mas para dejar margen a la cache KV; el autor no proporciona cifras de latencia ni throughput.
- Cabe en GPU consumer: si, en Mac con Apple Silicon de 24 GB o superiores; no se documenta soporte en GPU NVIDIA/AMD, ya que el formato es MLX.
- Opciones de despliegue: motor TensorFold (unico verificado por el autor en cargas de agente) y `mlx-vlm` (ruta compatible por formato pero no probada), con ejemplo `python -m mlx_vlm.generate --model tozuo/Qwen3.8-27B-pi-adapted-MLX-4bit`.
- vLLM, llama.cpp, Ollama y TGI no estan soportados para este formato de pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `tozuo/Qwen3.8-27B-pi-adapted-MLX-4bit` | 27B | No disponible | MLX 4-bit (grupo 64) | Apache 2.0 | LoRA de agente `pi` fusionado y re-cuantizado |
| `TensorFold/Qwen3.8-27B-MLX-4bit` | 27B | No disponible | MLX 4-bit (grupo 64) | Apache 2.0 | Checkpoint de referencia sin adaptacion; identico salvo 256 proyecciones |
| `harness-hub/Qwen3.8-27B-pi-adapted` | 27B | No disponible | Pesos BF16 sin cuantizar | No disponible en la informacion | Adaptacion LoRA para `pi` antes de fusionar y cuantizar |
| `Qwen/Qwen3.8-27B` | 27B | No disponible | Pesos BF16 originales | Apache 2.0 | Modelo base multimodal |

## Limitaciones y advertencias

- La ruta de carga con `mlx-vlm` no fue probada por el autor; solo se verifico con el motor TensorFold en cargas de trabajo de agente.
- El adaptador original recomienda desactivar el modo thinking, pero la plantilla de chat lo activa por defecto; si no se envia `enable_thinking: false` en servidores compatibles con OpenAI, el comportamiento puede diferir del esperado.
- La cuantizacion a 4 bits introduce perdida de precision frente a BF16; no hay evaluaciones publicadas del impacto en calidad.
- Sesgos conocidos, riesgo de alucinacion y cobertura idiomatica: no documentados en la informacion disponible.
- Longitud de contexto: no especificada, lo que impide garantizar cargas de agente con prompts muy largos.
- Solo apto para Apple Silicon; no hay checkpoints GGUF ni safetensors estandar para otros motores en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero la seccion 4(b) obliga a declarar los cambios respecto a los modelos upstream; el autor lo documenta explicitamente.
- El recuento de parametros del repositorio figura como no verificado; el tamano de 27B procede del nombre del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tozuo/Qwen3.8-27B-pi-adapted-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptacion LoRA para `pi`: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Checkpoint MLX 4-bit de referencia: https://huggingface.co/TensorFold/Qwen3.8-27B-MLX-4bit
- Arnés `pi`: https://github.com/earendil-works/pi
- Libreria `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm
