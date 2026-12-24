# Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix

## Resumen

MiniCPM5-1B-Tenstorrent-Tensix es una exportación cuantizada en formato *tile-packed* del modelo openbmb/MiniCPM5-1B, publicada por Xylolabs para ejecutarse en aceleradores NPU Tenstorrent de arquitectura Tensix (por ejemplo, Blackhole p300c). El modelo base es un transformer denso de 1.080.632.832 parámetros (679.552.512 sin embeddings) que MiniCPM presenta como SOTA open source en la clase de 1B, pensado para despliegue local y en dispositivos con recursos limitados.

La contribución de esta variante es doble: por un lado, ofrece pesos ya adaptados al formato numérico nativo de Tensix (`bfloat8_b` y `bfloat4_b`, bloques BFP) con atención y MLP cuantizados y embeddings, LM head y normalizaciones mantenidos en BF16; por otro, publica mediciones de rendimiento sobre un chip Blackhole p300c que sitúan el decode en 210-280 tokens/s y el prefill en más de 16.000 tokens/s con un consumo de 56-60 W.

Es relevante ahora porque el ecosistema Tenstorrent necesita artefactos listos para usar en vez de checkpoints genéricos de Hugging Face, y esta publicación demuestra el flujo completo con `tensix-runner` (descarga, ejecución y desempaquetado a BF16 con `tensix_bfp.packed`). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`LlamaForCausalLM` en el modelo base) |
| Parametros totales | 1.080.632.832 (679.552.512 sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4), tile-packed para Tensix; atención y MLP cuantizados, embeddings, LM head y norms en BF16 |
| Idiomas soportados | Ingles (`en`), chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tile-packed BFP) |
| Tamano del repositorio | 1.9 GB (bfp8: 1,524 GB empaquetado, 11,28 bits por peso; bfp4: 1,185 GB empaquetado, 8,77 bits por peso) |
| Modelo base | openbmb/MiniCPM5-1B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-1B es un transformer causal denso con la arquitectura estándar `LlamaForCausalLM`, de 1.080.632.832 parámetros totales y 679.552.512 parámetros no-embedding. La model card de OpenBMB indica que la versión final se post-entrenó con RL y OPD (on-policy distillation), y que existen checkpoints intermedios en BF16: el base (solo preentrenamiento) y el SFT (antes de RL/OPD). No se dispone del número de tokens de entrenamiento ni de la composición del dataset en la información proporcionada; la model card enlaza a UltraData como corpus propio de OpenBMB y al MiniCPM Tech Report para detalles.

La variante de Xylolabs no reentrena el modelo: transforma los pesos al formato numérico de bloque de Tenstorrent (BFP) mediante las herramientas de `tensix-bfp-gptq`, empaquetando las matrices en *tiles* compatibles con los núcleos Tensix. La cuantización afecta a las proyecciones de atención y MLP, mientras que embeddings, LM head y normalizaciones se conservan en BF16 para limitar la degradación. La model card reporta una coincidencia de decodificación greedy frente a `transformers` de 32/32 para `bfp8` y de 31+1/32 para `bfp4`. El modelo base incorpora además un modo híbrido de razonamiento activable por plantilla de chat (`enable_thinking`) con etiquetas think.

## Capacidades

- Generación de texto en inglés y chino con el checkpoint base de 1B.
- Razonamiento híbrido: el modelo base incluye una plantilla de chat con etiquetas think que se activa o desactiva mediante el parámetro `enable_thinking`, de modo que el mismo checkpoint actúa como asistente rápido o como razonador más deliberativo.
- Uso de herramientas (tool calling) y razonamiento agéntico: la fuente cita la ventaja del modelo base en uso agéntico de herramientas, generación de código y razonamiento difícil dentro de su clase de tamaño.
- Generación de código y tareas matemáticas, según el radar comparativo citado por OpenBMB (sin cifras concretas disponibles aquí).
- Inferencia cuantizada específica para NPU: los dos directorios (`bfp8/` y `bfp4/`) son ejecutables directamente con `tensix-runner` y desempaquetables a BF16.
- Bajo consumo: 56,8-60,0 W medidos en un Blackhole p300c con el modelo trazado.

## Casos de uso

- Asistente local offline en inglés o chino: el modelo cabe en un único chip Tenstorrent Blackhole p300c con 1,2-1,5 GB de pesos empaquetados y consume menos de 60 W, lo que permite desplegar un chat de generación de texto sin GPU ni nube.
- Prototipado de aplicaciones sobre NPU Tenstorrent: `tensix-runner` expone una CLI mínima (`tensix-runner run <carpeta> "<prompt>"`), útil para evaluar el flujo de compilación, kernels trazados y latencias antes de pasar a modelos mayores.
- Razonamiento en dos modos con un mismo checkpoint: activando `enable_thinking` se usa como razonador para preguntas complejas; desactivándolo se comporta como asistente rápido, lo que simplifica el despliegue en un entorno con un solo modelo instalado.
- Generación de código asistida en entornos sin conectividad: el modelo base destaca en generación de código dentro de su clase de 1B, por lo que sirve para autocompletado o explicación de fragmentos en máquinas aisladas con un Blackhole o Wormhole.
- Investigación en cuantización BFP: los directorios `bfp8/` y `bfp4/` junto con `accuracy-by-size.csv` y `BENCHMARKS.md` permiten comparar calidad y velocidad entre 11,28 y 8,77 bits por peso, y reproducir las métricas de KL (aún pendientes) o las tasas de coincidencia greedy.
- Evaluación de pipelines agénticos sencillos: el modelo base soporta uso de herramientas y razonamiento multi-paso, adecuado para pruebas de agentes de bajo coste antes de escalar a modelos mayores.
- Componente de un "desktop pet" o aplicación de escritorio: OpenBMB publica un proyecto de mascota de escritorio basado en MiniCPM5-1B; la versión Tensix permite mover ese caso de uso a hardware de bajo consumo.

## Benchmarks y rendimiento

La model card de la variante Tensix publica rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados con `--kernels`, `tensix-runner` del 2026-12-15, `ttnn 0.83.0`):

| Carpeta | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4/` | 16.377 | 280,16 | 228,56 | 56,8 | 0,184 |
| `bfp8/` | 17.134 | 253,79 | 210,17 | 60,0 | 0,216 |

Calidad de cuantización: coincidencia de decodificación greedy frente a `transformers` de 32/32 para `bfp8` y 31+1/32 para `bfp4`. Las métricas de divergencia KL por carpeta figuran como "pending" en la model card. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible; la model card del modelo base solo muestra un radar comparativo sin cifras.

## Requisitos de hardware

- VRAM/espacio de pesos: 1,524 GB empaquetados para `bfp8` (11,28 bits/peso) y 1,185 GB para `bfp4` (8,77 bits/peso); el repositorio completo ocupa 1,9 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, validado en un Blackhole p300c (TT-QuietBox 2). No se indica compatibilidad con Wormhole en la información disponible, aunque la model card menciona Wormhole como marca de Tenstorrent.
- GPU consumer: no aplica según la información disponible; los pesos están en formato tile-packed BFP de Tensix, no en safetensors estándar. Para GPU o CPU habría que recurrir a los checkpoints oficiales del modelo base (BF16, GGUF o MLX).
- Despliegue: `tensix-runner` (CLI y modelo de ejecución de Xylolabs) con `ttnn 0.83.0`; descarga con `hf download`; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Throughput: 16.377-17.134 tokens/s de prefill (pp512) y 210-280 tokens/s de generación (tg128), con descenso a 210-228 tokens/s a distancia 4096. Energía: 0,184 J/tok en `bfp4` y 0,216 J/tok en `bfp8`.
- Consumo medido: 56,8 W (`bfp4`) y 60,0 W (`bfp8`) sobre un chip de 180 W TDP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-Tenstorrent-Tensix (este) | 1,08 B (denso) | no disponible | safetensors tile-packed BFP8/BFP4 | Apache 2.0 | HF (0 descargas, 0 likes en la informacion disponible) |
| openbmb/MiniCPM5-1B | 1,08 B (denso) | no disponible | BF16 safetensors | Apache 2.0 | ModelScope y Hugging Face |
| openbmb/MiniCPM5-1B-GGUF | 1,08 B (denso) | no disponible | GGUF (llama.cpp/Ollama/LM Studio) | Apache 2.0 | ModelScope y Hugging Face |
| openbmb/MiniCPM5-1B-MLX | 1,08 B (denso) | no disponible | MLX 4 bits (Apple Silicon) | Apache 2.0 | ModelScope y Hugging Face |

Otras alternativas del mismo rango de 1B (Llama, Qwen, SmolLM u otras) no aparecen en la información proporcionada, por lo que no se comparan resultados numéricos. La diferencia clave de esta variante frente a los checkpoints oficiales es el back-end: solo se ejecuta en NPU Tensix mediante `tensix-runner`, mientras que las versiones GGUF y MLX cubren CPU/GPU y Apple Silicon.

## Limitaciones y advertencias

- Restricción de hardware: los pesos están empaquetados en formato BFP de Tensix; no son cargables directamente en `transformers`, vLLM, llama.cpp u Ollama sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano ni de otras lenguas.
- Longitud de contexto no documentada en la información disponible; las mediciones de tg128 d4096 indican al menos 4.096 tokens en pruebas, pero no se confirma el máximo.
- Calidad de cuantización: las métricas de KL por carpeta están marcadas como "pending"; `bfp4` ya muestra una discrepancia greedy de 1 token de 32 frente a `transformers`, que puede acumularse en secuencias largas o tareas sensibles.
- Riesgo de alucinación propio de un modelo de 1B; los aciertos en código, herramientas y razonamiento son relativos a la clase de 1B y no comparables con modelos de mayor tamaño.
- Escasez de validación externa: el repositorio tiene 0 descargas y 0 likes, está creado el 2026-12-10 y no procede de OpenBMB ni de Tenstorrent; la model card declara que es un proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo NOTICE adjunto por atribuciones.
- Las métricas de rendimiento se han medido en un caso muy acotado (batch 1, decodificación simple, kernels trazados, una única versión de `tensix-runner` y `ttnn 0.83.0`); no representan cargas concurrentes ni batching.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-1b-tenstorrent-tensix/
- Runner de Xylolabs: https://github.com/XylolabsInc/tensix-runner
- Herramientas BFP/GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Modelo base en ModelScope: https://www.modelscope.cn/models/OpenBMB/MiniCPM5-1B
- Versión SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Versión Base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Versión GGUF: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- Versión MLX: https://huggingface.co/openbmb/MiniCPM5-1B-MLX
- Informe técnico de MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Wiki de MiniCPM (chino): https://openbmb.cn/docs/
- Repositorio MiniCPM en GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- Demo en línea: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- README en chino del modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/blob/main/README-cn.md
