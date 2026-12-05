# Xylolabs/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una cuantizacion del modelo Qwen3-8B de Alibaba Qwen, adaptada especificamente para las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que publica los pesos en formato block floating point (BFP4 y BFP8) junto con las herramientas de empaquetado necesarias para cargarlos en hardware Tensix mediante las librerias tt-metal y ttnn. El objetivo no es otro que permitir ejecutar un modelo de 8.190 millones de parametros en aceleradores Tensix con un coste de memoria sensiblemente inferior al de los pesos en bf16.

El modelo base Qwen3-8B es un transformer denso con modo de razonamiento explicito (etiquetas think), entrenado por el equipo Qwen y publicado bajo licencia Apache 2.0. Esta version conserva la arquitectura y el tokenizador originales; lo unico que cambia es el esquema de cuantizacion de los pesos. El repositorio incluye dos variantes: `bfp4/`, con las capas MLP en bfloat4_b y las de atencion en bfloat8_b (7,152 GB empaquetados), y `bfp8/`, con atencion y MLP en bfloat8_b (9,870 GB).

La relevancia de esta ficha radica en que demuestra una via practica para desplegar LLMs de 8B en aceleradores no-GPU con perdida de calidad medible y acotada: la divergencia KL media frente a bf16 es de 0,0342 para BFP4 y de 0,00100 para BFP8, calculada sobre 16.240 posiciones de texto en ingles y coreano. Es, por tanto, una opcion a considerar por quienes trabajan con hardware Tenstorrent y necesitan un modelo de generacion de texto con contexto largo y capacidades de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | bfloat4_b (MLP) + bfloat8_b (atencion) en `bfp4/`; bfloat8_b (atencion y MLP) en `bfp8/`; resto en bf16 |
| Idiomas soportados | no disponibles de forma explicita; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con ficheros `quant4.json`, `model.safetensors.index.json` y scripts `pack_tensix.py` / `verify_grid.py`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activaciones SwiGLU en el MLP y embeddings de tokens compartidos con la cabeza de salida. El modelo base fue entrenado por el equipo Qwen con un corpus multilingue de gran escala y posteriormente alineado; incorpora un modo de razonamiento que se activa mediante etiquetas think en la plantilla de chat. Los detalles exactos de tokens de entrenamiento, composicion del dataset y etapas de RLHF/DPO corresponden al informe tecnico de Qwen3 (arXiv:2505.09388) y no se reproducen en esta model card.

La innovacion de esta publicacion es el esquema de cuantizacion. Xylolabs aplica block floating point, un formato en el que bloques de valores comparten un exponente comun y cada elemento conserva una mantisa corta, lo que encaja con la unidad de computo Tensix. La variante `bfp4/` combina bfloat4_b en las proyecciones del MLP con bfloat8_b en la atencion, manteniendo el resto en bf16; la variante `bfp8/` usa bfloat8_b en atencion y MLP. El repositorio incluye scripts para empaquetar las matrices en tensores ttnn y verificar el round-trip en dispositivo, ademas de un fichero `quant4.json` que declara el formato por capa. No se documenta un proceso de entrenamiento adicional ni de destilacion: es una cuantizacion post-entrenamiento del checkpoint original.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano y otros idiomas del modelo base (no se detalla la lista completa).
- Razonamiento multi-paso con modo de pensamiento explicito mediante etiquetas think en la plantilla de chat.
- Generacion de codigo y resolucion de problemas matematicos, heredadas de Qwen3-8B.
- Soporte de tool calling y function calling a traves de la plantilla de chat de Qwen3.
- Capacidad de operar como agente con razonamiento encadenado y uso de herramientas.
- Ejecucion en NPU Tensix mediante ttnn, con pesos empaquetados en bfloat4_b y bfloat8_b.
- Inferencia tambien en GPU/CPU a traves de transformers cargando la carpeta `bfp4/` o `bfp8/` con `dtype="bfloat16"`.
- No incluye vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4/` con `pack_tensix.py` y ejecutar la inferencia en una NPU Tensix, aprovechando el formato block floating point nativo del hardware para reducir el uso de DRAM.
- Servicio de generacion de texto en produccion con presupuesto de memoria ajustado: la variante BFP4 ocupa 7,15 GB empaquetados frente a 16,38 GB en bf16, lo que permite alojar el modelo en nodos con memoria limitada.
- Asistente conversacional multi-turno: la plantilla de chat de Qwen3 y el modo de razonamiento permiten gestionar dialogos con contexto largo, aunque la longitud exacta de ventana debe consultarse en el modelo base.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y la capacidad de razonamiento permiten integrar el modelo en tareas de revision, autocompletado y generacion de tests.
- Analisis de documentos en ingles y coreano: la evaluacion KL del autor cubre ambos idiomas, lo que respalda su uso en tareas de resumen y extraccion sobre corpus en esas lenguas.
- Prototipado de agentes con razonamiento explicito: el modo think permite trazar el razonamiento intermedio antes de la respuesta final, util para depuracion y evaluacion de agentes.
- Investigacion en cuantizacion: la disponibilidad de dos variantes (BFP4 y BFP8) con metricas KL publicadas facilita estudios comparativos sobre el impacto de la precision en la calidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento es la divergencia KL media frente a bf16, calculada sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| `bfp4/` (MLP bfloat4_b, atencion bfloat8_b) | 7,152 | 0,0342 |
| `bfp8/` (atencion y MLP bfloat8_b) | 9,870 | 0,00100 |
| BF16 (Qwen3-8B original) | 16,38 | 0 |
| Q4_K_M (llama.cpp) | 5,028 | 0,04236 |

Como referencia, la variante BFP4 de Xylolabs presenta una KL menor que la cuantizacion Q4_K_M de llama.cpp (0,0342 frente a 0,04236) con un tamano ligeramente superior (7,15 GB frente a 5,03 GB). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,15 GB para `bfp4/` y 9,87 GB para `bfp8/` en pesos empaquetados; en GPU con transformers se carga en bf16, por lo que se requiere espacio para los pesos descomprimidos (del orden de 16 GB).
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 4090 (24 GB) o A100/H100 son suficientes para la variante bf16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM para la carga en bf16; las variantes empaquetadas estan pensadas para NPU Tensix.
- Opciones de despliegue: transformers (GPU/CPU), ttnn/tt-metal (Tensix), y scripts `pack_tensix.py` y `verify_grid.py` del repositorio. No se menciona soporte de vLLM, llama.cpp u Ollama para estas variantes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Tensix-BFP4 | 8.190 M | no disponible | BFP4/BFP8, 7,15-9,87 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8.190 M | no disponible | bf16, 16,38 GB | Apache 2.0 | Hugging Face |
| Qwen3-8B Q4_K_M (llama.cpp) | 8.190 M | no disponible | GGUF, 5,03 GB | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa se limita al ecosistema Qwen3-8B porque la model card no ofrece datos frente a otros modelos de la misma categoria. La ventaja de la variante BFP4 es su menor divergencia KL frente a bf16 en comparacion con Q4_K_M, a costa de un mayor tamano empaquetado y de estar atada al hardware Tensix para su formato nativo.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: KL media de 0,0342 en BFP4 y 0,00100 en BFP8; en tareas sensibles a la precision puede degradarse el rendimiento respecto a bf16.
- La evaluacion KL solo cubre ingles y coreano; no hay garantias sobre el comportamiento en otros idiomas.
- El formato block floating point esta disenado para Tensix; fuera de ese hardware debe cargarse en bf16 con transformers, perdiendo la ventaja de memoria.
- No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que la calidad funcional debe validarse por el usuario.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` con los cambios respecto al modelo base.
- El repositorio ha cambiado de estructura (fusion de BFP4 y BFP8 el 2026-11-27), lo que puede romper rutas de descarga antiguas.
- No se documentan sesgos especificos de esta variante; los del modelo base Qwen3-8B siguen aplicando.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tensix-BFP4
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Codigo de cuantizacion (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
