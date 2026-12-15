# Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4

## Resumen

AREX-2-Tenstorrent-Tensix-BFP4 es una versión cuantizada en formatos de bloque de punto flotante (block floating point) del modelo BAAI/AREX-2, un fine-tune orientado a agentes desarrollado por la Beijing Academy of Artificial Intelligence (BAAI) sobre Qwen/Qwen3.8-27B. La cuantización, realizada por Xylolabs, adapta los pesos para su ejecución en las NPU Tensix de Tenstorrent (arquitectura Blackhole), usando los formatos nativos bfloat4_b y bfloat8_b que el hardware soporta de forma nativa.

El paquete se distribuye en dos carpetas: `bfp4/` (atención, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b; resto en bf16; 17,596 GB empaquetados) y `bfp8/` (atención, DeltaNet y MLP en bfloat8_b; resto en bf16; 30,963 GB). La relevancia actual radica en que permite ejecutar un modelo de la familia Qwen 3.8 (27B) sobre aceleradores Tenstorrent con memoria limitada, manteniendo una divergencia KL media frente a BF16 de 0,03640 (BFP4) y 0,00082 (BFP8) sobre 16.240 posiciones de texto en inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (según model card: atención, DeltaNet y MLP cuantizados) |
| Parametros totales | no disponible (el recuento del repo no está verificado; el modelo base es Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base es Qwen3.8-27B; no se especifica en la información proporcionada) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención, DeltaNet y MLP; LM head en bfloat8_b para BFP4; resto en bf16 |
| Idiomas soportados | no disponibles en la metadata; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tags: safetensors, tenstorrent, tensix, tt-metal, ttnn, tt-forge) |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 es un fine-tune de Qwen/Qwen3.8-27B orientado a agentes, desarrollado por BAAI. La model card de esta versión cuantizada indica que la cuantización afecta a las capas de atención, DeltaNet y MLP, lo que confirma la presencia de bloques DeltaNet en la arquitectura del modelo base (típica de las generaciones recientes de Qwen con atención lineal/híbrida). El resto de pesos permanece en bf16.

La cuantización emplea formatos de bloque de punto flotante nativos de Tenstorrent (bfloat4_b y bfloat8_b), diseñados para las unidades Tensix de la NPU Blackhole. No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. La evaluación de la cuantización se realizó midiendo la divergencia KL media frente a BF16 sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat: 0,03640 para BFP4 y 0,00082 para BFP8.

## Capacidades

- Generación de texto y razonamiento (pipeline image-text-to-text en el modelo base).
- Capacidad multimodal de entrada (imagen-texto), aunque la torre de visión no se ejecuta aún en el dispositivo Tenstorrent según la model card.
- Fine-tune orientado a agentes (agent fine-tune de Qwen3.8-27B).
- Capacidades multilingües: la evaluación KL cubre inglés y coreano; no se detalla la lista completa de idiomas.
- Ejecución en NPU Tenstorrent Blackhole mediante tt-metal, tt-nn y tt-forge.
- Decodificación trazada (traced decode) con MTP desactivado en los benchmarks publicados.
- No se documenta explícitamente soporte de tool calling ni function calling en la información proporcionada.

## Casos de uso

- Inferencia de agentes sobre NPU Tenstorrent: el modelo está cuantizado específicamente para Tensix/Blackhole, por lo que su uso principal es desplegar un agente de 27B en hardware Tenstorrent con memoria limitada, aprovechando el formato BFP4 (17,6 GB empaquetados) o BFP8 (31 GB) según la precisión requerida.
- Servicio de chat de texto en TT-QuietBox 2: con prefill de 512 tokens a 1.165 tok/s y decodificación de 8,7 tok/s en batch 1, es adecuado para cargas interactivas de baja concurrencia donde se prioriza la eficiencia energética (67 W en decodificación).
- Evaluación de precisión de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar los pesos en DRAM del dispositivo, útil para pipelines de validación de cuantización en producción.
- Investigación en formatos de bloque de punto flotante: el modelo sirve como referencia reproducible para estudiar el impacto de BFP4/BFP8 frente a BF16 en modelos de 27B, con métricas KL publicadas sobre inglés y coreano.
- Despliegue de agentes multilingües (inglés/coreano): el fine-tune de agentes sobre Qwen3.8-27B puede emplearse en asistentes que operen en esos idiomas, con la cautela de que la torre de visión no está soportada en dispositivo.
- Integración en pipelines tt-forge/tt-metal: el modelo se ejecuta mediante el demo `models/demos/qwen38_27b_qb2/demo/text_demo.py` de tt-metal v0.81.1, lo que facilita su inclusión en flujos de inferencia ya basados en el stack de Tenstorrent.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, Blackhole p300c, batch 1, decodificación trazada sin MTP, tensix-runner `70287df` sobre TT-NN 0.83.0):

| Metrica | BFP8 (`bfp8/`) |
|---|---|
| Prefill pp512 (tok/s) | 1.165 |
| Primer token con prompt de 512 tokens (ms) | 439,5 |
| Decode tg128 (tok/s) | 8,7 |
| Decode a profundidad 4096 (tok/s) | 8,6 |
| Potencia en decode (W) | 67,0 |

Calidad de cuantización (KL media frente a BF16 sobre 16.240 posiciones de inglés y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| BFP4 (`bfp4/`) | Atención, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b; resto bf16 | 17,596 | 0,03640 |
| BFP8 (`bfp8/`) | Atención, DeltaNet y MLP en bfloat8_b; resto bf16 | 30,963 | 0,00082 |

La decodificación greedy de 32 tokens coincide con transformers. No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (p300c), probado en TT-QuietBox 2.
- Tamaño de pesos empaquetados: 17,596 GB (BFP4) y 30,963 GB (BFP8); el repo completo ocupa 106,0 GB.
- No está diseñado para GPU convencionales: los formatos bfloat4_b/bfloat8_b son específicos de Tensix y requieren tt-metal/tt-nn.
- Software: tt-metal v0.81.1 (demo `models/demos/qwen38_27b_qb2`), TT-NN 0.83.0 para los benchmarks, tensix-runner.
- Scripts de empaquetado y verificación: `pack_tensix.py` (admite `--device` para round-trip por DRAM del dispositivo) y `verify_grid.py`.
- Latencia y throughput: primer token en 439,5 ms con prompt de 512 tokens; decodificación de 8,7 tok/s a batch 1; 67 W en decodificación.
- La torre de visión no se ejecuta en el dispositivo; solo se soportan prompts de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| AREX-2-Tenstorrent-Tensix-BFP4 (este) | Base Qwen3.8-27B (recuento no verificado) | no disponible | Apache 2.0 | Tenstorrent Blackhole | BFP4: 17,6 GB, KL 0,03640 |
| AREX-2-Tenstorrent-Tensix-BFP8 | Base Qwen3.8-27B | no disponible | Apache 2.0 | Tenstorrent Blackhole | BFP8: 31,0 GB, KL 0,00082 |
| BAAI/AREX-2 (base) | Qwen3.8-27B | no disponible | Apache 2.0 (según este repo) | GPU/CPU estándar | Pesos sin cuantizar para Tensix |
| Qwen/Qwen3.8-27B (modelo original) | 27B | no disponible | no disponible en esta información | GPU/CPU estándar | Modelo base del fine-tune |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a alternativas.

## Limitaciones y advertencias

- La torre de visión no funciona en el dispositivo Tenstorrent; solo se admiten prompts de texto pese al pipeline image-text-to-text.
- Los formatos bfloat4_b/bfloat8_b son específicos de Tensix; no son ejecutables en GPU convencionales sin conversión.
- BFP4 introduce una divergencia KL de 0,03640 frente a BF16, mayor que BFP8 (0,00082); puede degradar tareas sensibles a precisión.
- No se documentan sesgos, riesgos de alucinación ni límites de contexto específicos en la información proporcionada.
- La lista completa de idiomas soportados no está disponible; la evaluación solo cubre inglés y coreano.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse `LICENSE` y `NOTICE` del repositorio para los cambios introducidos por la cuantización.
- El recuento de parámetros del repo no está verificado; no deben inferirse tamaños de pesos o VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- BENCHMARKS.md: ./BENCHMARKS.md (dentro del repositorio del modelo)
