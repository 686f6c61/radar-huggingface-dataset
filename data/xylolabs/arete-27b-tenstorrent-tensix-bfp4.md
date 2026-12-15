# Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4

## Resumen

Arete-27B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo NousResearch/Arete-27B (a su vez un fine-tune supervisado de Qwen/Qwen3.8-27B) realizada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix, en concreto sobre la arquitectura Blackhole. El modelo emplea formatos de bloque de coma flotante (block floating point) bfloat4_b y bfloat8_b, propios del stack tt-metal/ttnn de Tenstorrent, y se distribuye en dos carpetas: una variante BFP4 (17,596 GB empaquetados) y una variante BFP8 (30,963 GB empaquetados).

La relevancia de esta ficha radica en que no se trata de un modelo nuevo sino de un artefacto de despliegue especializado: cuantiza un modelo de 27B de parámetros para NPUs Tensix, con métricas de degradación (KL frente a BF16) y rendimiento medidas sobre hardware Blackhole (TT-QuietBox 2). El repositorio ocupa 106,0 GB e incluye los pesos en safetensors junto con scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`).

La ficha se centra en la variante BFP4, aunque se recogen datos de la BFP8 cuando el autor los proporciona, ya que la model card no publica métricas de rendimiento para la BFP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformador con atención, capas DeltaNet y MLP (derivada de Qwen/Qwen3.8-27B vía NousResearch/Arete-27B) |
| Parámetros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (BFP4) en atención, DeltaNet y MLP; bfloat8_b (BFP8) en LM head; resto en bf16. Variante alternativa BFP8 completa en atención, DeltaNet y MLP |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetados en carpetas `bfp4/` y `bfp8/` para Tenstorrent Tensix (tt-metal/ttnn) |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, un fine-tune supervisado de Qwen/Qwen3.8-27B. La model card menciona explícitamente capas de atención, DeltaNet y MLP, lo que indica una arquitectura híbrida que combina atención clásica con mecanismos DeltaNet (una familia de modelos de estado recurrente lineal). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La contribución de Xylolabs es la cuantización a formatos de bloque de coma flotante propietarios de Tenstorrent (bfloat4_b y bfloat8_b). La variante BFP4 cuantiza atención, DeltaNet y MLP a bfloat4_b, deja el LM head en bfloat8_b y mantiene el resto en bf16; la variante BFP8 cuantiza atención, DeltaNet y MLP a bfloat8_b y mantiene el resto en bf16. El autor reporta la divergencia KL frente a BF16 sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat: 0,02909 para BFP4 y 0,00071 para BFP8. El repositorio incluye scripts de empaquetado y verificación de la rejilla de cuantización.

## Capacidades

- Generación de texto en modo chat y texto plano, con plantilla de chat compatible.
- Razonamiento y generación de código heredados del modelo base Qwen/Qwen3.8-27B, aunque no se documentan evaluaciones específicas en la información disponible.
- Capacidad de visión mencionada en la model card: el modelo base incluye una torre de visión, pero el autor advierte que dicha torre todavía no se ejecuta en el dispositivo Tensix; solo se admiten prompts de texto.
- Ejecución en aceleradores Tenstorrent Blackhole mediante tt-metal/ttnn y el runner `tensix-runner`.
- Decodificación trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia de texto en NPUs Tenstorrent Blackhole: el modelo está empaquetado específicamente para tt-metal/ttnn y se ejecuta con el demo `models/demos/qwen38_27b_qb2/demo/text_demo.py`, por lo que es adecuado para despliegues en hardware Tenstorrent donde no se quiere depender de GPU.
- Evaluación de cuantización de bloque en producción: las métricas KL frente a BF16 permiten decidir entre BFP4 (17,596 GB, KL 0,02909) y BFP8 (30,963 GB, KL 0,00071) según la tolerancia a la degradación y el presupuesto de memoria.
- Servicio de chat multi-turno en inglés y coreano: la evaluación KL cubre ambos idiomas con plantilla de chat, lo que respalda su uso en asistentes conversacionales en esos idiomas.
- Prototipado de modelos de 27B en entornos con restricciones de memoria: la variante BFP4 reduce el peso empaquetado a 17,596 GB, lo que facilita cargar el modelo en nodos con memoria limitada.
- Investigación en arquitecturas híbridas atención/DeltaNet: al conservar la estructura del modelo base, sirve para estudiar el comportamiento de capas DeltaNet cuantizadas a bfloat4_b frente a bfloat8_b.
- Benchmarking de hardware Tensix: el autor publica métricas de prefill (pp512) y decode (tg128) sobre Blackhole p300c, por lo que el modelo puede usarse como carga de referencia para medir rendimiento y consumo (65,0 W en decode para BFP8).
- Integración en pipelines de generación de texto con Transformers: el repositorio declara la librería `transformers` y el pipeline `text-generation`, aunque la ejecución optimizada requiere el stack de Tenstorrent.

## Benchmarks y rendimiento

Métricas de degradación frente a BF16 (KL media sobre 16.240 posiciones de inglés y coreano):

| Variante | Tamaño empaquetado (GB) | KL media frente a BF16 |
|---|---:|---:|
| Xylolabs BFP4 (`bfp4/`) | 17,596 | 0,02909 |
| Xylolabs BFP8 (`bfp8/`) | 30,963 | 0,00071 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decode trazado sin MTP, `tensix-runner` commit `70287df`, TT-NN 0.83.0):

| Variante | Prefill pp512 (tok/s) | Primer token con prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 (`bfp8/`) | 1.162 | 440,4 | 8,6 | 8,6 | 65,0 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni métricas de rendimiento para la variante BFP4.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, en concreto Blackhole (mediciones sobre TT-QuietBox 2 con p300c). No se documenta ejecución en GPU.
- Memoria: los pesos empaquetados ocupan 17,596 GB (BFP4) y 30,963 GB (BFP8); el repositorio completo ocupa 106,0 GB. No se indica la VRAM o memoria de dispositivo necesaria en tiempo de ejecución.
- GPU recomendadas: no aplica; el artefacto está orientado a Tenstorrent. No se proporcionan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no hay datos de ejecución en GPU.
- Despliegue: tt-metal v0.81.1 (el demo se ejecuta desde un checkout de tt-metal), tt-NN 0.83.0, `tensix-runner` y los scripts `pack_tensix.py` y `verify_grid.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: para BFP8 en Blackhole p300c, prefill pp512 de 1.162 tok/s, primer token en 440,4 ms con prompt de 512 tokens, decode tg128 de 8,6 tok/s (también 8,6 tok/s a profundidad 4096) y 65,0 W de consumo en decode. Para BFP4 no hay datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4 | 27B (no verificado) | no disponible | bfloat4_b / bfloat8_b (BFP) | Apache 2.0 | Hugging Face, 117 descargas |
| NousResearch/Arete-27B (modelo base) | 27B | no disponible | BF16 (original) | no disponible en la información | Hugging Face |
| Qwen/Qwen3.8-27B (modelo raíz) | 27B | no disponible | BF16 (original) | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento de tareas para ninguno de los tres modelos en la información proporcionada, por lo que la comparativa se limita a linaje, formato y licencia. No se identifican alternativas cuantizadas para Tensix en la información disponible.

## Limitaciones y advertencias

- La torre de visión del modelo base no se ejecuta en el dispositivo Tensix; solo se admiten prompts de texto.
- La variante BFP4 introduce una divergencia KL de 0,02909 frente a BF16, aproximadamente 41 veces mayor que la de BFP8 (0,00071); debe evaluarse en la tarea concreta antes de usarla en producción.
- El recuento de parámetros de 27B procede del nombre del modelo base y no está verificado.
- No se documentan idiomas soportados oficialmente; la evaluación KL solo cubre inglés y coreano.
- No se documenta soporte de tool calling, function calling ni agentes; no asumir estas capacidades sin verificación.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 se hereda del modelo base; los cambios están listados en `NOTICE`. Verificar las condiciones del modelo raíz Qwen/Qwen3.8-27B antes de uso comercial.
- Las métricas de rendimiento publicadas corresponden a BFP8 en Blackhole p300c con batch 1 y decode trazado sin MTP; no son extrapolables a BFP4 ni a otras configuraciones.
- No se dispone de información sobre sesgos, riesgo de alucinación ni longitud de contexto efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo raíz: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de ejecución: https://github.com/XylolabsInc/tensix-runner
- Benchmarks completos: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
