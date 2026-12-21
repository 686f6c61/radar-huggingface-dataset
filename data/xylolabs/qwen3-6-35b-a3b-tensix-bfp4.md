# Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 es una exportación cuantizada en formato `bfloat4_b` (block floating point de 4 bits) del modelo Qwen/Qwen3.6-35B-A3B, empaquetada en tiles nativos para las NPU Tensix de Tenstorrent. El objetivo no es ofrecer una versión generalista, sino un artefacto listo para ejecutarse en aceleradores Tenstorrent (Blackhole p300c, Wormhole) mediante el runtime `tensix-runner` y la pila `tt-metal`/`ttnn`, reduciendo el peso del modelo a 23,586 GB.

El modelo base es un Qwen3.6 de 35B parámetros totales con arquitectura MoE (35B-A3B, es decir, ~3B parámetros activos por token) y capacidad multimodal image-text-to-text. La cuantización aplica `bfloat4_b` a atención, DeltaNet, expertos enrutados y expertos compartidos, manteniendo el resto en `bf16`. La pérdida de calidad medida es un KL medio de 0,05013 sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano).

Es relevante porque demuestra que modelos MoE grandes con capacidad multimodal pueden ejecutarse en hardware alternativo a GPU con cuantización de bloque de 4 bits y decodificación trazada, con throughput medido de hasta 116,97 tok/s en configuración de 4 chips TP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet (según model card; detalles completos del base no disponibles) |
| Parametros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | ~3B (según nombre del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) en atención, DeltaNet y expertos; resto en `bf16` |
| Idiomas soportados | no disponible (evaluación KL sobre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`) |
| Tamano del repo | 23,6 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, Wormhole) |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento (GPTQ, según el repositorio `tensix-bfp-gptq`) del modelo base Qwen/Qwen3.6-35B-A3B. El modelo base emplea una arquitectura MoE con 35B parámetros totales y ~3B activos por token, e incluye capas DeltaNet junto con atención estándar. La cuantización convierte a `bfloat4_b` las matrices de atención, DeltaNet, expertos enrutados y expertos compartidos, dejando el resto en `bf16`, y empaqueta los pesos en tiles compatibles con el formato nativo de Tensix.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. La validación de calidad publicada se limita a un KL medio de 0,05013 frente al modelo en `bf16` sobre 8.188 posiciones de texto en inglés y coreano. El runtime `tensix-runner` soporta ejecución trazada (`--trace`) con kernels especializados y `FABRIC_1D_RING` para el modo TP4.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Qwen3.6-35B-A3B).
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Capacidad MoE con ~3B parámetros activos por token, lo que reduce el coste computacional por token frente a un denso de 35B.
- Ejecución en NPU Tenstorrent mediante `tensix-runner`, con decodificación trazada y kernels optimizados.
- Soporte de tensor parallelism TP2 y TP4 en Blackhole p300c.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada (se asumen las del modelo base, pero no se documentan en esta ficha).

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: el modelo procesa entradas de imagen y texto en NPU Blackhole p300c con `tensix-runner`, adecuado para entornos que buscan alternativas a GPU con bajo consumo (54,8 W en 1 chip, 183,9 W en 4 chips).
- Despliegue en clústeres de bajo consumo energético: con 0,606 J/token en 1 chip y 90,53 tok/s en régimen estable, encaja en cargas de generación de texto continuas donde la eficiencia energética es prioritaria.
- Servicio de chat con contexto de imagen: el pipeline image-text-to-text permite atender consultas sobre imágenes en aplicaciones de asistencia visual, usando el modo `--image` del runtime.
- Evaluación de cuantización de 4 bits en producción: el modelo sirve como referencia para medir el impacto de `bfloat4_b` (KL 0,05013) frente a `bf16` en tareas reales antes de adoptar cuantización agresiva.
- Prototipado de inferencia MoE en NPU: con ~3B parámetros activos y soporte TP2/TP4, es adecuado para experimentar con paralelismo tensorial en Blackhole sin necesidad de GPUs de gran VRAM.
- Investigación en hardware alternativo: útil para reproducir benchmarks de `tensix-runner` (pp512, tg128, energía por token) y comparar arquitecturas de aceleradores.

## Benchmarks y rendimiento

Benchmarks medidos en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Estable (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Calidad de cuantización: KL medio de 0,05013 sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2, Wikipedia en coreano).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica directamente; el modelo está diseñado para NPU Tenstorrent Tensix, no para GPU.
- Hardware objetivo: Tenstorrent Blackhole p300c (1, 2 o 4 chips en TP2/TP4); también se menciona Wormhole como plataforma Tensix.
- Tamaño en disco: 23,586 GB para `bfp4-packed/`.
- Runtime: `tensix-runner` versión `2b70968` o posterior; para modo imagen, `75a66da` o posterior; kernels `tensix-kernels` `2dae43e` para TP4 con `FABRIC_1D_RING`.
- Despliegue: `tensix-runner run <carpeta>/bfp4-packed --chips N --trace --kernels "<prompt>"`.
- Conversión a `bf16` para Transformers: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- GPU consumer: no aplica; no hay soporte documentado para CUDA ni para llama.cpp/Ollama/vLLM.
- Throughput estimado: 80,31–116,97 tok/s en decodificación según número de chips; 1.958–2.906 tok/s en prefill pp512.
- Consumo: 54,8 W (1 chip), 103,1 W (2 chips), 183,9 W (4 chips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 | 35B totales, ~3B activos | no disponible | `bfloat4_b` + `bf16` | Tenstorrent Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | no disponible | `bf16` | GPU/NPU genérica | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.6-35B-A3B (GPTQ/AWQ/GGUF) | 35B totales, ~3B activos | no disponible | 4–8 bits | GPU/NPU genérica | Apache 2.0 | no disponible en la información |

La comparativa se limita al modelo base y a cuantizaciones genéricas; no se han proporcionado datos de benchmarks de terceros para comparar rendimiento.

## Limitaciones y advertencias

- El artefacto está empaquetado en tiles Tensix y requiere `tensix-runner` `2b70968` o posterior; no es directamente cargable en Transformers sin desempaquetar a `bf16`.
- La cuantización `bfloat4_b` introduce pérdida de calidad: KL medio de 0,05013 frente a `bf16`, medido solo sobre texto en inglés y coreano.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de contexto o idioma específicas de esta exportación.
- El rendimiento depende del número de chips y del modo trazado; los valores de throughput y energía son específicos de Blackhole p300c con `ttnn 0.83.0`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; los cambios se listan en `NOTICE`.
- No hay soporte documentado para GPU, llama.cpp, Ollama, vLLM ni TGI.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
