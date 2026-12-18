# Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix

## Resumen

MiniCPM5-1B-Tenstorrent-Tensix es una exportación cuantizada del modelo MiniCPM5-1B de OpenBMB, adaptada específicamente para su ejecución en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). La publica Xylolabs como proyecto comunitario independiente y no está afiliada a Tenstorrent Inc. El modelo base es un transformer denso de 1.080.632.832 parámetros (679.552.512 sin contar embeddings), con 24 capas, atención con GQA (16 cabezas de consulta y 2 de clave/valor) y una ventana de contexto de 131.072 tokens.

El problema que resuelve esta ficha concreta es la falta de pesos empaquetados en formatos nativos de Tensix: el repositorio ofrece dos variantes tile-packed, `bfp8` (bfloat8_b) y `bfp4` (bfloat4_b), en las que atención y MLP están cuantizados mientras que embeddings, LM head y normalizaciones permanecen en BF16. Los pesos ocupan 1,524 GB (11,28 bits por peso) y 1,185 GB (8,77 bits por peso) respectivamente, lo que permite ejecutar un modelo de 1B en chips de bajo consumo energético.

Es relevante ahora porque el modelo base está orientado a despliegue local y en dispositivo, con modo de razonamiento híbrido y buen comportamiento en uso de herramientas y generación de código, y esta exportación demuestra que puede correr en hardware no-GPU con throughput alto (hasta 17.134 tok/s en prefill y 280,16 tok/s en decodificación sobre un Blackhole p300c).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (LlamaForCausalLM), 24 capas, GQA con 16 cabezas Q y 2 KV |
| Parametros totales | 1.080.632.832 (679.552.512 sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | bfloat8_b (`bfp8`, 11,28 bits por peso) y bfloat4_b (`bfp4`, 8,77 bits por peso); atención y MLP cuantizados, embeddings, LM head y norms en BF16 |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles para Tensix (`bfp8/` y `bfp4/`), desembalables a BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer causal estándar de tipo `LlamaForCausalLM` con 24 capas y atención con GQA (16 cabezas de consulta, 2 de clave/valor), lo que reduce el coste de memoria de la caché KV durante la decodificación. El checkpoint publicado es la versión final BF16 de MiniCPM5-1B, postentrenada con RL y OPD (on-policy distillation), según la model card del modelo base; existe además un checkpoint SFT-only y un checkpoint base preentrenado.

La exportación de Xylolabs no reentrena el modelo: aplica cuantización GPTQ con formatos BFP propietarios de Tensix (tensix-bfp-gptq) y empaqueta los pesos en tiles nativos del acelerador. La model card indica que la cuantización cubre atención y MLP, dejando embeddings, LM head y normalizaciones en BF16 para preservar precisión. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RL/OPD del modelo base.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento híbrido: plantilla de chat con etiquetas think integrada, activable o desactivable mediante el parámetro `enable_thinking`, de modo que el mismo checkpoint sirve como asistente rápido o como razonador deliberado.
- Uso de herramientas (tool calling) y flujos agénticos: la model card del modelo base destaca ventaja en agentic tool use frente a modelos open source de la misma clase de tamaño.
- Generación de código y razonamiento difícil, señalados como los dominios donde más se nota la ventaja del modelo base.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del repositorio.
- Ejecución en aceleradores Tenstorrent Tensix mediante el runner `tensix-runner`, con soporte de kernels trazados (`--kernels`) para decodificación.
- No se mencionan capacidades de visión, audio ni modalidades adicionales en la información disponible.

## Casos de uso

- Asistente local en dispositivo: el modelo cabe en 1,185 GB en `bfp4`, por lo que puede desplegarse en un chip Blackhole p300c con 56,8 W de consumo medido, adecuado para entornos con restricciones de energía como estaciones de trabajo embebidas o equipos de borde.
- Agentes con tool calling en pipelines internos: el modelo base destaca en uso de herramientas y el checkpoint mantiene la plantilla de chat con modo de razonamiento, lo que permite construir agentes multi-paso que alternan llamadas a funciones con razonamiento explícito.
- Generación de código asistida en IDE o CI: con 131.072 tokens de contexto puede recibir ficheros completos y fragmentos de repositorio, y su sesgo hacia generación de código lo hace apto para autocompletado y revisión en pipelines de integración.
- Razonamiento matemático y problemas de varios pasos: activando `enable_thinking` el modelo pasa a modo deliberado, útil para resolución de problemas donde se prioriza exactitud sobre latencia.
- Servicio de chat bilingüe inglés-chino: la ventana de 131.072 tokens permite conversaciones multi-turno largas con historial extenso en ambos idiomas.
- Evaluación e investigación sobre hardware Tenstorrent: el repositorio incluye benchmarks medidos en Blackhole p300c y scripts de desempaquetado a BF16, lo que facilita reproducir experimentos de cuantización BFP y comparar `bfp4` frente a `bfp8` en términos de precisión (KL) y rendimiento.
- Prototipado de aplicaciones de escritorio: la model card del modelo base menciona MiniCPM Desk Pet, un ejemplo de mascota de escritorio impulsada por un LLM local, replicable sobre Tensix con esta exportación.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, commit `fc5416c`, ttnn 0.83.0):

| Carpeta | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4/` | 16.377 | 280,16 | 228,56 | 56,8 | 0,184 |
| `bfp8/` | 17.134 | 253,79 | 210,17 | 60,0 | 0,216 |

Precisión: coincidencia greedy frente a `transformers` de 32/32 para `bfp8` y 31+1/32 para `bfp4`. La métrica de divergencia KL media figura como "pending" en la model card. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta exportación ni para el modelo base.

## Requisitos de hardware

- VRAM/DRAM: no aplica VRAM de GPU; los pesos empaquetados ocupan 1,524 GB (`bfp8`) y 1,185 GB (`bfp4`), más las activaciones y la caché KV en BF16.
- Hardware objetivo: aceleradores Tenstorrent Tensix, con benchmarks publicados en Blackhole p300c dentro de un TT-QuietBox 2 (180 W TDP). La model card menciona también Wormhole como familia de producto, aunque no se aportan mediciones en esa arquitectura.
- GPU consumer: no es el destino de esta exportación; para GPU o Apple Silicon deben usarse los checkpoints originales de OpenBMB (BF16, GGUF o MLX).
- Despliegue: `tensix-runner` (repositorio de Xylolabs) para ejecución directa; `tensix_bfp.packed unpack` para desempaquetar a BF16. No se mencionan soportes de vLLM, llama.cpp, Ollama o TGI para estos pesos empaquetados.
- Latencia y throughput: 16.377–17.134 tok/s en prefill de 512 tokens y 210–280 tok/s en decodificación de 128 tokens según cuantización y longitud de contexto (d0 frente a d4096), con 0,184–0,216 J/tok.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-Tenstorrent-Tensix (`bfp4`/`bfp8`) | 1.080.632.832 | 131.072 | Apache 2.0 | Hugging Face (Xylolabs) | Pesos tile-packed para Tensix; 1,185–1,524 GB |
| MiniCPM5-1B (original, BF16) | 1.080.632.832 | 131.072 | Apache 2.0 | Hugging Face (openbmb) | Checkpoint de referencia; también en GGUF y MLX |
| MiniCPM5-1B-SFT | 1.080.632.832 | 131.072 | Apache 2.0 | Hugging Face (openbmb) | Checkpoint previo a RL/OPD |
| MiniCPM5-1B-Base | 1.080.632.832 | 131.072 | Apache 2.0 | Hugging Face (openbmb) | Solo preentrenamiento |

No se dispone en la información proporcionada de comparativas frente a otros modelos de 1B de terceros (por ejemplo, familias Qwen o Llama de tamaño similar); la model card del modelo base afirma SOTA open source en la clase de 1B, pero sin cifras en esta ficha.

## Limitaciones y advertencias

- La cuantización `bfp4` introduce una divergencia mínima frente a BF16 (31+1/32 en coincidencia greedy), pero la métrica KL media está pendiente de publicación, por lo que la pérdida de calidad exacta no está cuantificada.
- El modelo solo cubre inglés y chino según los metadatos; no hay soporte declarado para otros idiomas.
- Al ser un modelo de 1B parámetros, es esperable una tasa de alucinación mayor que en modelos de mayor tamaño en tareas de conocimiento factual; conviene validar salidas en producción.
- Los pesos están empaquetados para Tensix: no son directamente utilizables en GPU, CPU o Apple Silicon sin desempaquetar a BF16.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc. y no hay respaldo oficial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria extensa de estos pesos.
- El rendimiento publicado corresponde a una única configuración (Blackhole p300c, batch 1, kernels trazados); no hay datos de latencia con batching ni en Wormhole.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Runner de ejecución: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de MiniCPM: https://github.com/OpenBMB/MiniCPM
- Informe técnico de MiniCPM: https://arxiv.org/pdf/2506.07900
- Documentación de OpenBMB: https://openbmb.cn/docs/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- UltraData: https://ultradata.openbmb.cn/
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- Variantes del modelo base: MiniCPM5-1B-SFT, MiniCPM5-1B-Base, MiniCPM5-1B-GGUF y MiniCPM5-1B-MLX en https://huggingface.co/openbmb
