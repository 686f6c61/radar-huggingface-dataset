# Xylolabs/Arete-27B-Tensix-BFP4

## Resumen

Arete-27B-Tensix-BFP4 es una cuantización del modelo NousResearch/Arete-27B (a su vez un ajuste supervisado de Qwen/Qwen3.8-27B) realizada por Xylolabs para aceleradores Tenstorrent Tensix. El modelo emplea formatos de coma flotante en bloque (block floating point) propietarios de Tenstorrent: `bfloat4_b` para las capas de atención, DeltaNet y MLP, y `bfloat8_b` para la cabeza LM, manteniendo el resto en bf16. El resultado es un checkpoint empaquetado de 17,596 GB con una divergencia media de 0,02909 KL respecto al modelo en BF16.

La relevancia de esta ficha radica en que no es un modelo de propósito general para GPU convencionales, sino un artefacto optimizado para el hardware Blackhole de Tenstorrent (TT-QuietBox 2). El repositorio incluye también una variante BFP8 (30,963 GB, KL de 0,00071) y scripts de empaquetado y verificación. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (derivada de Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (segun denominacion del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (atención, DeltaNet, MLP), bfloat8_b (LM head), bf16 (resto); variante BFP8 completa |
| Idiomas soportados | no disponible (los benchmarks KL cubren inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (carpetas `bfp4/` y `bfp8/`) |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, un ajuste supervisado (SFT) de Qwen/Qwen3.8-27B. La model card menciona capas de atención, DeltaNet y MLP como los bloques cuantizados, lo que indica una arquitectura híbrida con mecanismos de atención lineal tipo DeltaNet combinados con atención estándar. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica principal de esta release es la cuantización en coma flotante en bloque (BFP) para el formato Tensix de Tenstorrent: `bfloat4_b` reduce las matrices de atención, DeltaNet y MLP a 4 bits por bloque con exponente compartido, mientras que la cabeza LM se mantiene en `bfloat8_b`. El proceso incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y validar los pesos. La divergencia KL media respecto a BF16 se midió sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano (idiomas verificados en los benchmarks KL).
- Razonamiento y conversación multi-turno mediante plantilla de chat (el modelo base es un SFT de Qwen3.8-27B).
- Capacidad multimodal declarada en el modelo base (la model card menciona una "vision tower"), pero **no operativa en el dispositivo Tensix**: solo se admiten prompts de texto.
- Decodificación con MTP (multi-token prediction) disponible en el modelo base, aunque desactivada en las mediciones publicadas ("MTP off").
- No se documenta soporte de tool calling, function calling ni modo agente en esta release.

## Casos de uso

- Inferencia en aceleradores Tenstorrent Blackhole (TT-QuietBox 2): el caso principal. El checkpoint BFP8 alcanza 1.162 tok/s en prefill pp512 y 8,6 tok/s en decode tg128 con 65 W de consumo, lo que lo hace adecuado para despliegues de bajo consumo energético en hardware Tensix.
- Servicio de chat de texto en inglés y coreano: el modelo mantiene una divergencia KL baja (0,00071 en BFP8) respecto a BF16, por lo que puede usarse para conversación multi-turno con plantilla de chat en esos idiomas.
- Evaluación de cuantización BFP: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la rejilla de cuantización, útil para investigadores que estudien formatos de coma flotante en bloque.
- Prototipado en `tt-metal`: el demo `models/demos/qwen38_27b_qb2/demo/text_demo.py` permite ejecutar generación de 128 tokens con prompts de texto sobre un checkout de tt-metal v0.81.1.
- Comparación de precisión BFP4 frente a BFP8: la diferencia de KL (0,02909 vs 0,00071) permite elegir el equilibrio entre huella de memoria (17,6 GB vs 31 GB) y fidelidad al modelo BF16.
- Investigación en eficiencia energética: el dato de 65 W en decode a 8,6 tok/s sirve como referencia para estudios de consumo en inferencia de LLM en NPU.

## Benchmarks y rendimiento

| Metrica | BFP4 (`bfp4/`) | BFP8 (`bfp8/`) |
|---|---|---|
| Tamano empaquetado (GB) | 17,596 | 30,963 |
| KL medio a BF16 | 0,02909 | 0,00071 |
| Prefill pp512 (tok/s) | no disponible | 1.162 |
| Primer token, prompt de 512 tokens (ms) | no disponible | 440,4 |
| Decode tg128 (tok/s) | no disponible | 8,6 |
| Decode a profundidad 4096 (tok/s) | no disponible | 8,6 |
| Consumo en decode (W) | no disponible | 65,0 |

Condiciones de medición: Blackhole p300c, batch 1, decode trazado simple (MTP desactivado), tensix-runner `70287df` sobre TT-NN 0.83.0; greedy-32 coincide con transformers. La KL se midió sobre 16.240 posiciones de inglés y coreano.

## Requisitos de hardware

- VRAM/espacio de pesos: 17,596 GB empaquetados en BFP4; 30,963 GB en BFP8. El repositorio completo ocupa 106,0 GB.
- Hardware objetivo: Tenstorrent Blackhole (TT-QuietBox 2, p300c). No se documenta ejecución en GPU convencionales.
- GPU consumer: no disponible; el formato BFP de Tensix no es compatible con CUDA.
- Despliegue: `tensix-runner` (commit `70287df`) sobre TT-NN 0.83.0 y demo en tt-metal v0.81.1 (`models/demos/qwen38_27b_qb2/demo/text_demo.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 1.162 tok/s (pp512), primer token en 440,4 ms con prompt de 512 tokens, decode 8,6 tok/s estable hasta profundidad 4096, consumo de 65 W en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tensix-BFP4 | 27B (no verificado) | no disponible | Apache 2.0 | Tenstorrent Blackhole | Hugging Face (117 descargas) |
| Arete-27B-Tensix-BFP8 | 27B (no verificado) | no disponible | Apache 2.0 | Tenstorrent Blackhole | Misma release |
| NousResearch/Arete-27B | 27B (no verificado) | no disponible | no disponible | GPU convencional | Hugging Face |
| Qwen/Qwen3.8-27B | 27B (no verificado) | no disponible | no disponible | GPU convencional | Hugging Face |

## Limitaciones y advertencias

- Solo funciona en hardware Tenstorrent Tensix; no es ejecutable en GPU CUDA ni en CPU con las herramientas habituales.
- La torre de visión del modelo base no está operativa en el dispositivo: solo se admiten prompts de texto.
- La variante BFP4 introduce una divergencia KL de 0,02909 respecto a BF16, notablemente mayor que la de BFP8 (0,00071); para tareas sensibles a la precisión conviene usar BFP8.
- El modelo base es un ajuste supervisado sin datos publicados de RLHF/DPO; el riesgo de alucinación no está cuantificado en la información disponible.
- No se documentan sesgos conocidos, límites de contexto ni idiomas soportados más allá del inglés y el coreano usados en los benchmarks.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se listan en `NOTICE` y conviene revisarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner: https://github.com/XylolabsInc/tensix-runner
- Benchmarks: ./BENCHMARKS.md (en el repositorio del modelo)
