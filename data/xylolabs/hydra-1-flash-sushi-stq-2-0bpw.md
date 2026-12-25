# Xylolabs/hydra-1-flash-Sushi-STQ-2.0bpw

## Resumen

hydra-1-flash-Sushi-STQ-2.0bpw es un empaquetado cuantizado del modelo perceptual-ai/hydra-1-flash, un MoE de 321B parámetros con 8 de 288 expertos activos por token, publicado por Xylolabs para Macs con Apple Silicon de 128 GB. La cuantización Sushi STQ reduce los pesos a 2,0 bits por peso (por debajo de 4,5 bits por peso), produciendo un pack de 85,22 GB (79,36 GiB en safetensors) que incluye el drafter MTP de la capa 45 y la torre de visión.

El modelo base, Hydra 1 Flash, se obtuvo por post-entrenamiento con RL puro masivo sobre GLM-5.3-Flash, con el objetivo de realizar investigación web monomultagente. Por tanto, this ficha se centra en la variante cuantizada, pero describe también las capacidades del modelo base por ser la referencia funcional.

La relevancia immediata de este empaquetado es que permite ejecutar un modelo de 321B parámetros en un ordenador de 128 GB de memoria unificada mediante `sushi serve`, algo impensable en un portátil convencional. La licencia es MIT tanto para el cuantizado como para el modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base GLM-5.3-Flash) con drafter MTP en capa 45 |
| Parametros totales | 321B (modelo base); pack safetensors de 85,22 GB |
| Parametros activos | 8 de 288 expertos activos por token (aprox. 8/288) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | STQ 2,0 bpw con formato trellis; variantes GGUF, NVFP4, MLX 3/4/6/8 bits, Strata y Basalt |
| Idiomas soportados | No disponible (evaluaciones en anglès y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato trellis), librería Rust `sushi`, macOS 26.2+ |

## Arquitectura y entrenamiento

El modelo base es un MoE de 321B parámetros totales y 288 expertos por capa, de los que se activan 8 por token, derivado de zai-org/GLM-5.3-Flash. El post-entrenamiento es RL puro (LoRA de rango 32, CISPO con top-k score centering, mixed-effort training y modelado de latencia de camino crítico y coste de herramientas), sin supervisión en los mensajes inter-agente. Se entrenó sobre unos 212B tokens en 12.000 sandboxes y 1.000 NVIDIA GB300 durante aproximadamente 5 días.

El empaquetado Sushi STQ aplica una cuantización trellis a 2,0 bits por peso. Incluye además la torre de visión y el drafter MTP de la capa 45 para decodificación especulativa. La inferencia se realiza mediante el servidor `sushi` en Rust, que expone una API compatible con OpenAI Chat Completions.

## Capacidades

- Generación de texto, conversación multi-turno y razonamiento de investigación.
- Investigación web monomultagente: los pares comparten pesos de política, ejecutan búsquedas web y código en un sandbox JavaScript y coordinan de forma asíncrona mediante un tablón de mensajes compartido.
- Capacidad de visión (pipeline `image-text-to-text`, torre de visión incluida).
- Ejecución de código en sandbox JavaScript y tool calling mediante el harness `perplexityai/hydra`.
- Esfuerzo de razonamiento configurable (`low`, `high`, `max`).
- Escalado zero-shot de equipo de agentes K=1 a K=4, K=8 y K=16.
- Decodificación especulativa MTP (drafter de capa 45).
- API compatible con OpenAI Chat Completions.

## Casos de uso

- Investigación web multi-agente en producción: desplegar puntos de Hydra sobre el harness `perplexityai/hydra` para tareas legales o financieras con recuperación web y herramientas, aprovechando el escalado K=4 (65,5% → 80,6% de recompensa media) y la reducción de latencia de 97 a 69,3 minutos.
- Ejecución local en Mac de 128 GB: servir el pack `sushi` en un Mac Studio con 128 GB de memoria unificada para desarrollar y probar flujos de agentes sin depender de la nube.
- Evaluación de cuantizaciones: usar este pack como referencia de 2,0 bpw frente a GGUF, NVFP4 o MLX para medir pérdida de calidad (KL de 0,390913 en WikiText-2 y top-1 de 78,55%).
- Tareas de visión y texto: el pack incluye torre de visión, por lo que puede atender consultas image-text-to-text en entornos con restricciones de memoria.
- Investigación legal asistida: el modelo base es el #1 open-weight en Legal Research Bench v2 (55,77% a $0,09), escenario aplicable a demos y validaciones internas con datos propios.
- Agentes financieros: el modelo base obtiene 63,52% a $0,06 en Finance Agent v2.1, caso de uso para asistentes de análisis financiero con herramientas.
- Prototipado de harness y prompts: entorno local de bajo coste para iterar el sandbox JavaScript y el tablón de mensajes antes de escalar a clústeres GPU.

## Benchmarks y rendimiento

Datos del pack cuantizado (medidos en NVIDIA H200 frente al checkpoint FP8/BF16 original, ventanas de 512 tokens, 12 prompts greedy):

| Métrica | Valor |
|---|---:|
| Tamaño | 85,22 GB |
| WikiText-2 KL | 0,390913 |
| WikiText-2 top-1 | 78,55% |
| Chat KL | 0,531559 |
| Chat top-1 | 76,90% |
| Held-out KL (inglés/coreano) | 0,209445 |
| Held-out top-1 | 83,40% |
| Respuestas correctas | 12/12 |

Datos del modelo base (Hydra 1 Flash) frente a GLM-5.3-Flash:

| Benchmark | Hydra | GLM-5.3-Flash |
|---|---:|---:|
| WANDR recompensa media K=1 (esfuerzo alto) | > base +35 p.p. | referencia |
| WANDR K=4 esfuerzo alto | 80,6% | no disponible |
| Legal Research Bench v2 (Vals AI) | 55,77% a $0,09 | 47,60% a $0,23 |
| Finance Agent v2.1 (Vals AI) | 63,52% a $0,06 | 60,59% a $0,07 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada: 85,24 GB de pack completo, pensado para Macs Apple Silicon de 128 GB.
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada (macOS 26.2 o superior) para `sushi`; los benchmarks de referencia se midieron en NVIDIA H200.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) en esta cuantización de 2,0 bpw; se requiere el formato GGUF o MLX reducido para equipos con menos memoria, aunque no se detalla aquí el tamaño de esas variantes.
- Despliegue: `sushi serve` (v1.11+, librería Rust), o las variantes GGUF, NVFP4 y MLX publicadas por Xylolabs. El harness oficial `perplexityai/hydra` es el cliente recomendado para agentes.
- Latencia/throughput: no disponible para el pack cuantizado; en el modelo base, el escalado K=1 a K=4 reduce la latencia modelada de 97 a 69,3 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|
| hydra-1-flash-Sushi-STQ-2.0bpw | 321B MoE (base) | no disponible | MIT | safetensors trellis, pack de 85,22 GB |
| perplexity-ai/hydra-1-flash (FP8-GPTQ original) | 321B MoE | no disponible | MIT | FP8-GPTQ, Hugging Face |
| zai-org/GLM-5.3-Flash | 321B MoE, 288 expertos, 8 activos | no disponible | no disponible | Hugging Face |
| Hydra-1-Flash en GGUF / NVFP4 / MLX | 321B MoE | no disponible | MIT | GGUF, NVFP4, MLX 3–8 bits |

En rendimiento, Hydra supera a GLM-5.3-Flash en WANDR (más de 35 p.p. a esfuerzo equiparado) y en Legal Research Bench v2 (55,77% frente a 47,60%) y Finance Agent v2.1 (63,52% frente a 60,59%).

## Limitaciones y advertencias

- La cuantización a 2,0 bpw degrada la calidad frente al FP8/BF16 original; el KL de WikiText-2 de 0,390913 es no despreciable y el modelo está “intended for memory-limited setups”, según el autor.
- El pack está específicamente orientado a Macs Apple Silicon de 128 GB con macOS 26.2+ y servidor `sushi`; no está pensado para GPU NVIDIA de consumo sin reempaquetar.
- La información disponible no detalla sesgos, idiomas oficialmente soportados ni longitud de contexto del modelo base.
- Riesgo de alucinación no cuantificado en la información proporcionada; en tareas de investigación web conviene verificar las fuentes.
- Las evaluaciones de Vals AI se realizaron en diciembre de 2026 y pueden cambiar con actualizaciones de los benchmarks.
- La licencia MIT no incluye atribución explícita en la documentación del pack: el autor indica incluir NOTICE con atribución, por lo que hay que respetar ese requisito en redistribuciones.
- Configuraciones de esfuerzo (`low`/`high`/`max`) y de equipo (K) afectan significativamente al coste y a la latencia; no son gratuitas.

## Enlaces

- [Hugging Face: Xylolabs/hydra-1-flash-Sushi-STQ-2.0bpw](https://huggingface.co/Xylolabs/hydra-1-flash-Sushi-STQ-2.0bpw)
- [Modelo base: perplexity-ai/hydra-1-flash](https://huggingface.co/perplexity-ai/hydra-1-flash)
- [Modelo origen: zai-org/GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash)
- [Variante GGUF](https://huggingface.co/Xylolabs/hydra-1-flash-GGUF)
- [Variante NVFP4](https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4)
- [Variantes MLX 8/6/4/3 bits](https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit)
- [Variante Strata](https://huggingface.co/Xylolabs/hydra-1-flash-Strata-tt-model)
- [Variante Basalt](https://huggingface.co/Xylolabs/hydra-1-flash-Basalt)
- [Servidor sushi](https://github.com/beamivalice/sushi)
- [Harness y CLI de Hydra](https://github.com/perplexityai/hydra)
- [Informe técnico de Hydra](https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf)
- [Vals AI Legal Research Bench v2](https://www.vals.ai/benchmarks/legal_research)
- [Vals AI Finance Agent v2.1](https://www.vals.ai/benchmarks/fabv2-1)
- [Repositorio Xylolabs tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md y accuracy-by-size.csv (referenciados en la model card)](https://github.com/XylolabsInc/tensix-bfp-gptq)
