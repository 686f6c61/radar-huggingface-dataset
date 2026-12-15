# Xylolabs/AREX-2-Tenstorrent-Tensix

## Resumen

AREX-2-Tenstorrent-Tensix es una cuantización de los pesos de BAAI/AREX-2 (un fine-tune orientado a agentes del modelo Qwen/Qwen3.8-27B desarrollado por el Beijing Academy of Artificial Intelligence) preparada por Xylolabs para ejecutarse en NPUs Tensix de Tenstorrent mediante el stack tt-metal/ttnn. El modelo base es un modelo multimodal de tipo image-text-to-text de 27.000 millones de parámetros, y esta versión redistribuye sus pesos en dos formatos de bloque flotante (BFP4 y BFP8) optimizados para el hardware Tensix.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en hardware de inferencia no-GPU (Blackhole p300c, TT-QuietBox 2) con un consumo medido de 67 W en decodificación y una velocidad de 8,7 tok/s, lo que lo convierte en una alternativa de bajo consumo para despliegues en edge o en entornos con restricciones energéticas. El repositorio ocupa 106 GB en total, aunque los formatos empaquetados individuales son mucho más pequeños (17,6 GB para BFP4 y 31,0 GB para BFP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención, DeltaNet y MLP (según la model card); arquitectura exacta del base no disponible |
| Parametros totales | 27B (heredados de Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona profundidad de decodificación de 4096 tokens en benchmarks) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención, DeltaNet y MLP; LM head en bfloat8_b) y BFP8 (bfloat8_b en atención, DeltaNet y MLP; resto en bf16) |
| Idiomas soportados | no disponible (los benchmarks KL usan inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (carpetas `bfp4/` y `bfp8/`) |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 es un fine-tune orientado a agentes de Qwen/Qwen3.8-27B, con 27.000 millones de parámetros. La model card de esta cuantización menciona explícitamente capas de atención, DeltaNet y MLP, lo que sugiere una arquitectura híbrida que combina atención estándar con mecanismos DeltaNet (una variante de atención lineal/recurrente). No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La contribución técnica de esta versión es la cuantización en formatos de bloque flotante (block-floating-point) específicos para Tensix: bfloat4_b y bfloat8_b. La model card reporta métricas de divergencia KL frente a BF16: 0,03640 para BFP4 y 0,00082 para BFP8, evaluadas sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat. El paquete incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en el dispositivo.

## Capacidades

- Generación de texto y razonamiento (heredados del modelo base Qwen3.8-27B).
- Procesamiento multimodal image-text-to-text según el pipeline declarado, aunque la model card advierte que la torre de visión todavía no se ejecuta en el dispositivo Tensix; solo se han validado prompts de texto.
- Fine-tune orientado a agentes según la descripción del modelo base BAAI/AREX-2.
- Soporte multilingüe parcial: los benchmarks KL cubren inglés y coreano; no se detallan los idiomas oficialmente soportados.
- Ejecución en NPUs Tenstorrent Tensix (Blackhole p300c / TT-QuietBox 2) mediante tt-metal v0.81.1 y tt-NN 0.83.0.
- Decodificación trazada (traced decode) con MTP desactivado en las mediciones reportadas.

## Casos de uso

- Inferencia de bajo consumo en edge: el modelo se ejecuta en Blackhole p300c con 67 W de consumo en decodificación, lo que lo hace adecuado para despliegues donde la potencia disponible es limitada y no se dispone de GPU.
- Procesamiento de texto en servidores con NPUs Tenstorrent: integrable en entornos que ya utilizan TT-QuietBox 2 o aceleradores Blackhole, aprovechando el stack tt-metal/ttnn sin necesidad de GPUs NVIDIA o AMD.
- Evaluación de cuantización en hardware no-GPU: los formatos BFP4 y BFP8 con métricas KL publicadas permiten comparar el impacto de la cuantización en un modelo de 27B sobre hardware Tensix.
- Agentes conversacionales multi-turno: al heredar el fine-tune orientado a agentes de BAAI/AREX-2, puede emplearse en flujos de agentes siempre que se validen las capacidades específicas del modelo base.
- Experimentación con arquitecturas híbridas atención/DeltaNet: útil para investigadores que quieran estudiar el comportamiento de mecanismos DeltaNet en producción sobre hardware Tensix.
- Despliegue en entornos con requisitos de soberanía de hardware: al ejecutarse sobre NPUs Tenstorrent y con licencia Apache 2.0, encaja en escenarios que evitan dependencias de GPUs propietarias.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificación trazada simple (MTP desactivado), tensix-runner `70287df` sobre TT-NN 0.83.0:

| Metrica | BFP8 (`bfp8/`) |
|---|---|
| Prefill pp512 (tok/s) | 1.165 |
| Primer token con prompt de 512 tokens (ms) | 439,5 |
| Decode tg128 (tok/s) | 8,7 |
| Decode a profundidad 4096 (tok/s) | 8,6 |
| Potencia en decodificación (W) | 67,0 |

Calidad de cuantización (KL medio frente a BF16 sobre 16.240 posiciones de inglés y coreano):

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 17,596 | 0,03640 |
| Xylolabs BFP8 (`bfp8/`) | 30,963 | 0,00082 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica que greedy-32 coincide con transformers.

## Requisitos de hardware

- VRAM/DRAM: el formato BFP4 empaquetado ocupa 17,6 GB y el BFP8 31,0 GB; el repositorio completo ocupa 106 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, específicamente Blackhole p300c y TT-QuietBox 2 según los benchmarks publicados.
- No se indica compatibilidad con GPUs consumer (RTX 4090, etc.) ni con GPUs de datacenter (A100, H100); el formato está empaquetado para Tensix y no es un GGUF o safetensors estándar de inferencia en GPU.
- Opciones de despliegue: tt-metal v0.81.1 con el demo `models/demos/qwen38_27b_qb2/demo/text_demo.py`, usando `pack_tensix.py` y `verify_grid.py` del propio repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 de 1.165 tok/s, primer token en 439,5 ms con prompt de 512 tokens, decode de 8,7 tok/s a 128 tokens y 8,6 tok/s a profundidad 4096, con 67 W de consumo en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-Tenstorrent-Tensix (BFP8) | 27B | no disponible | Apache 2.0 | Tenstorrent Tensix (Blackhole) | Hugging Face, 133 descargas |
| BAAI/AREX-2 (base) | 27B | no disponible | Apache 2.0 (heredada) | GPU/CPU estándar | Hugging Face |
| Qwen/Qwen3.8-27B (base del base) | 27B | no disponible | no disponible | GPU/CPU estándar | Hugging Face |

La comparativa se limita a los tres modelos de la cadena de derivación; no se dispone de datos de benchmarks estándar para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en el dispositivo Tensix; solo se han validado prompts de texto, pese a que el pipeline declarado es image-text-to-text.
- El formato de pesos está empaquetado específicamente para Tensix; no es directamente utilizable en GPUs ni en runtimes estándar como vLLM o llama.cpp.
- La cuantización BFP4 introduce una divergencia KL media de 0,03640 frente a BF16, considerablemente mayor que la de BFP8 (0,00082); para tareas sensibles a la precisión conviene usar BFP8.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas oficialmente soportados más allá de los usados en los benchmarks KL (inglés y coreano).
- Los benchmarks de rendimiento se han medido en condiciones concretas (batch 1, MTP desactivado, TT-NN 0.83.0, tensix-runner `70287df`); el throughput puede variar con otras configuraciones.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se documentan en `NOTICE` y conviene revisarlos antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo base del base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (dentro del repositorio de Hugging Face)
