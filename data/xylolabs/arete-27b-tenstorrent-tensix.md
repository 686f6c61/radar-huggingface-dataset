# Xylolabs/Arete-27B-Tenstorrent-Tensix

## Resumen

Arete-27B-Tenstorrent-Tensix es una cuantización del modelo NousResearch/Arete-27B (a su vez un fine-tune supervisado de Qwen/Qwen3.8-27B) publicada por Xylolabs, orientada específicamente a la ejecución en NPUs Tenstorrent Tensix (Blackhole y Wormhole). El modelo resuelve el problema de desplegar un LLM de 27B parámetros en hardware de aceleración no-GPU mediante formatos de coma flotante por bloques (block floating point) propietarios de Tenstorrent: `bfloat4_b` y `bfloat8_b`.

Se distribuye en dos carpetas independientes según el formato de cuantización: `bfp4/` (17,596 GB empaquetado, con atención, DeltaNet y MLP en bfloat4_b y LM head en bfloat8_b) y `bfp8/` (30,963 GB, con atención, DeltaNet y MLP en bfloat8_b). El resto de capas permanece en bf16. La licencia es Apache 2.0, heredada del modelo base.

Es relevante porque demuestra la viabilidad de ejecutar modelos de 27B en hardware Tenstorrent con pérdidas de calidad medibles y acotadas: la divergencia KL frente a BF16 es de 0,02909 para BFP4 y 0,00071 para BFP8, evaluada sobre 16.240 posiciones de texto en inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet y atención; no se especifica la configuración exacta en la información disponible |
| Parametros totales | 27B (según el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b (block floating point de Tenstorrent), bf16 para capas no cuantizadas |
| Idiomas soportados | No disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`, con scripts `pack_tensix.py` y `verify_grid.py`) |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un fine-tune supervisado de Qwen/Qwen3.8-27B. La model card menciona capas de atención, DeltaNet y MLP como los componentes cuantizados, lo que indica una arquitectura híbrida que combina atención con DeltaNet (una variante de atención lineal/SSM). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal de esta release es la cuantización a formatos block floating point nativos de Tenstorrent Tensix (`bfloat4_b` y `bfloat8_b`) mediante scripts empaquetados (`pack_tensix.py`) y de verificación (`verify_grid.py`). La cuantización afecta a atención, DeltaNet y MLP, dejando el LM head en bfloat8_b (en BFP4) o bf16, y el resto de capas en bf16. La calidad se mide como divergencia KL media frente a BF16 sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como con plantilla de chat.

## Capacidades

- Generación de texto en inglés y coreano (idiomas evaluados; el resto no se especifica).
- Razonamiento y conversación multi-turno mediante plantilla de chat.
- Capacidades de visión: el modelo base incluye torre de visión, pero la model card indica explícitamente que la torre de visión no se ejecuta todavía en el dispositivo Tenstorrent.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.
- Ejecución en NPUs Tenstorrent Tensix mediante tt-metal, TT-NN y tt-forge.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent Blackhole (TT-QuietBox 2): el modelo está empaquetado para ejecutarse con tt-metal y TT-NN, con un demo de texto (`models/demos/qwen38_27b_qb2/demo/text_demo.py`) que permite generar hasta 128 tokens; adecuado para entornos que ya disponen de NPUs Tenstorrent y quieren evitar GPUs.
- Despliegue con restricciones de memoria: la variante BFP4 ocupa 17,596 GB empaquetada frente a 30,963 GB de BFP8, lo que permite encajar el modelo en configuraciones de memoria más ajustadas con una pérdida de calidad KL de 0,02909.
- Evaluación de fidelidad de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la rejilla de cuantización, útil para investigadores que validan técnicas de block floating point.
- Generación de texto en inglés y coreano: la evaluación KL cubre ambos idiomas, por lo que el modelo es adecuado para aplicaciones bilingües en esos idiomas (el resto no está validado).
- Investigación en arquitecturas híbridas atención/DeltaNet: al ser un fine-tune de Qwen3.8-27B con capas DeltaNet cuantizadas, sirve como banco de pruebas para estudiar el impacto de la cuantización en componentes de atención lineal.
- Integración en pipelines de tt-forge: el modelo está etiquetado con tt-forge, lo que facilita su uso en flujos de compilación y despliegue de Tenstorrent.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decode trazado sin MTP, tensix-runner `70287df` sobre TT-NN 0.83.0):

| Metrica | BFP8 (`bfp8/`) |
|---|---|
| Prefill pp512 (tok/s) | 1.162 |
| Primer token, prompt de 512 tokens (ms) | 440,4 |
| Decode tg128 (tok/s) | 8,6 |
| Decode a profundidad 4096 (tok/s) | 8,6 |
| Potencia en decode (W) | 65,0 |

Calidad de cuantización (divergencia KL media frente a BF16, 16.240 posiciones):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 17,596 | 0,02909 |
| BFP8 (`bfp8/`) | 30,963 | 0,00071 |

La salida greedy-32 coincide con transformers. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: BFP4 requiere 17,596 GB empaquetados; BFP8 requiere 30,963 GB empaquetados. El hardware objetivo es NPU Tenstorrent, no GPU.
- GPU recomendadas: no aplica; el modelo está cuantizado para NPUs Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2). No se indica compatibilidad con GPU.
- Consumer GPU: no disponible; el formato block floating point de Tenstorrent no es estándar en GPUs.
- Opciones de despliegue: tt-metal v0.81.1 (demo `models/demos/qwen38_27b_qb2`), TT-NN 0.83.0, tensix-runner; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación.
- Latencia y throughput: prefill 1.162 tok/s (pp512), primer token 440,4 ms con prompt de 512 tokens, decode 8,6 tok/s tanto a 128 como a 4096 tokens de profundidad, con 65 W de potencia en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Arete-27B-Tenstorrent-Tensix (BFP4) | 27B | No disponible | Apache 2.0 | Tenstorrent Tensix | 17,596 GB, KL 0,02909 |
| Arete-27B-Tenstorrent-Tensix (BFP8) | 27B | No disponible | Apache 2.0 | Tenstorrent Tensix | 30,963 GB, KL 0,00071 |
| NousResearch/Arete-27B | 27B | No disponible | No disponible | GPU (bf16) | Modelo base sin cuantizar |
| Qwen/Qwen3.8-27B | 27B | No disponible | No disponible | GPU (bf16) | Modelo original del que deriva Arete |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en el dispositivo Tenstorrent; solo se soportan prompts de texto.
- El rendimiento en decode es de 8,6 tok/s, lo que limita su uso en aplicaciones interactivas de baja latencia.
- La cuantización BFP4 introduce una divergencia KL de 0,02909 frente a BF16, mayor que la de BFP8 (0,00071); para tareas sensibles a la precisión conviene usar BFP8.
- Solo se han evaluado inglés y coreano; el comportamiento en otros idiomas no está validado.
- El modelo está atado al ecosistema Tenstorrent (tt-metal, TT-NN, tt-forge) y no es directamente desplegable en GPU con vLLM, llama.cpp u Ollama.
- Riesgo de alucinación inherente a los LLM de 27B; no se han publicado evaluaciones específicas de sesgo o alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se especifica la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- BENCHMARKS.md: incluido en el repositorio de Hugging Face (ruta relativa `./BENCHMARKS.md`)
