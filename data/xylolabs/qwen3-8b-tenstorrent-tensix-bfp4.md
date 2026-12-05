# Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-8B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen3-8B de Alibaba Qwen, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. El trabajo lo publica Xylolabs, que ha desarrollado un pipeline propio de cuantizacion en bloque de punto flotante (block floating point, BFP) integrado con el stack `tt-metal`/`ttnn` de Tenstorrent. El resultado es un conjunto de pesos que se pueden cargar tanto en `transformers` como empaquetar directamente en memoria de dispositivo Tensix.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parametros con ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN), soporte multilingue y modos de razonamiento "thinking" y "non-thinking". Esta version conserva la arquitectura y el tokenizador del original: solo cambia la precision de los pesos.

La relevancia practica esta en que ofrece dos carpetas de pesos cuantizados: `bfp4/` (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16), de 7,152 GB empaquetados, y `bfp8/` (atencion y MLP en bfloat8_b), de 9,870 GB. La carpeta `bfp4/` alcanza una divergencia KL media de 0,0342 frente a BF16, ligeramente mejor que la Q4_K_M de llama.cpp (0,04236), lo que la convierte en una alternativa atractiva para desplegar Qwen3-8B en hardware Tenstorrent con perdida de calidad controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados en block floating point para NPU Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN (heredado de Qwen3-8B) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); tambien carpeta bfp8 completa en bfloat8_b |
| Idiomas soportados | no disponible (la model card no los enumera; el modelo base Qwen3-8B es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos JSON `quant4.json` / `quant8.json` e indice `model.safetensors.index.json`) |
| Tamano empaquetado | 7,152 GB (bfp4), 9,870 GB (bfp8) |
| Divergencia KL media a BF16 | 0,0342 (bfp4), 0,00100 (bfp8) |
| Hardware objetivo | Tenstorrent Tensix (tt-metal / ttnn / tt-forge) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer decoder-only denso con atencion por grupos (GQA), RoPE y normalizacion RMSNorm, entrenado por el equipo Qwen y descrito en el Qwen3 Technical Report (arXiv:2505.09388). No hay reentrenamiento ni ajuste fino en esta publicacion: el autor solo aplica cuantizacion post-entrenamiento sobre los pesos originales.

La innovacion tecnica esta en el esquema de cuantizacion. Xylolabs usa block floating point, un formato en el que bloques de valores comparten un exponente comun y cada elemento guarda solo su mantisa. `bfloat4_b` reserva 4 bits de mantisa por elemento y `bfloat8_b` reserva 8 bits, ambos con exponente compartido por bloque. El pipeline (`tensix-bfp-gptq` v0.1.0) decide el formato capa por capa: la carpeta `bfp4/` asigna bfloat4_b a las proyecciones del MLP y bfloat8_b a la atencion, mientras que `bfp8/` aplica bfloat8_b a atencion y MLP. El resto de tensores (embeddings, normas, cabezas) permanece en bf16. Los pesos se empaquetan con `pack_tensix.py` y se verifican con `verify_grid.py`, que permite round-trip contra el dispositivo Tensix. La evaluacion de calidad se hace midiendo la divergencia KL frente a BF16 sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados de Qwen3-8B.
- Modos "thinking" y "non-thinking" (etiquetas think) para alternar razonamiento explicito y respuestas directas.
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte multilingue amplio, incluyendo ingles, chino, coreano y otros idiomas del modelo base.
- Tool calling / function calling, con la plantilla de chat de Qwen3.
- Capacidad para flujos de agente y razonamiento multi-paso.
- Ejecucion nativa en NPU Tensix mediante `ttnn` (empaquetado de matrices en bfloat4_b/bfloat8_b) y en GPU/CPU via `transformers` cargando los safetensors en bf16.
- Sin capacidades de vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Cargar la carpeta `bfp4/` en una NPU Tensix con `ttnn` para servir Qwen3-8B con 7,15 GB de pesos y una divergencia KL de 0,0342 frente a BF16, util en entornos donde se quiere evitar GPU de NVIDIA.
- Inferencia en `transformers` con cuantizacion de origen: aunque los pesos estan pensados para Tensix, el ejemplo de la model card los carga en `transformers` con `dtype="bfloat16"` y `device_map="auto"`, lo que permite usar la version bfp4 como checkpoint compacto en GPU convencional.
- Servicio de chat multi-turno: la plantilla de chat de Qwen3 y la ventana de 32.768 tokens permiten gestionar conversaciones largas con historial extenso y documentos adjuntos.
- Asistente de codigo en pipelines de CI/CD: el soporte de tool calling y el modo thinking permiten integrarlo en tareas de revision, generacion de tests o explicacion de errores.
- Razonamiento matematico y analisis de datos: el modo thinking explicito facilita cadenas de razonamiento verificables en tareas de algebra, estadistica o interpretacion de resultados.
- Prototipado en entornos con restricciones de memoria: la carpeta `bfp4/` ocupa 7,15 GB, frente a los 16,38 GB de BF16, lo que reduce el footprint en dispositivos con DRAM limitada.
- Investigacion en cuantizacion: el repositorio incluye utilidades (`pack_tensix.py`, `verify_grid.py`) y metadatos por capa que permiten reproducir y auditar el esquema BFP.
- Traduccion y procesamiento multilingue: el modelo base cubre varios idiomas y la evaluacion KL incluye coreano, lo que respalda su uso en tareas de traduccion ingles-coreano y similares.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo aporta metricas de fidelidad de cuantizacion:

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| bfp4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 7,152 | 0,0342 |
| bfp8 | Atencion y MLP bfloat8_b; resto bf16 | 9,870 | 0,00100 |
| BF16 (Qwen3-8B) | - | 16,38 | 0 |
| Q4_K_M (llama.cpp) | - | 5,028 | 0,04236 |

La medicion cubre 16.240 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 7,15 GB para `bfp4/` y 9,87 GB para `bfp8/` en el dispositivo Tensix; en `transformers` los pesos se cargan en bf16 y ocupan aproximadamente 16,4 GB.
- Hardware objetivo: NPU Tenstorrent Tensix con el stack `tt-metal`/`ttnn` y `tt-forge`. No se especifica el modelo concreto de tarjeta (Wormhole, Grayskull, Blackhole); consultar la documentacion de Tenstorrent.
- GPU convencionales: no es el objetivo del checkpoint, pero al cargarse en `transformers` en bf16 requiere al menos 16 GB de VRAM, por lo que cabe en A100 40/80 GB, H100 y RTX 4090 (24 GB) con holgura ajustada.
- Consumer GPU: si se reempaqueta a GGUF/otro formato, el tamano de 7-10 GB permitiria ejecutarlo en GPUs de 12-16 GB, pero esta conversion no forma parte de la publicacion.
- Opciones de despliegue: `transformers` (ejemplo incluido), `ttnn`/`tt-metal` para Tensix, `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Tenstorrent-Tensix-BFP4 (este) | 8,19 B | 32.768 (131.072 con YaRN) | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 171 descargas |
| Qwen/Qwen3-8B (base) | 8,19 B | 32.768 (131.072 con YaRN) | BF16 | Apache 2.0 | Hugging Face |
| Qwen3-8B en Q4_K_M (llama.cpp) | 8,19 B | 32.768 | GGUF Q4_K_M, 5,03 GB, KL 0,04236 | Apache 2.0 | Hugging Face / llama.cpp |
| Qwen3-8B en BFP8 (misma familia) | 8,19 B | 32.768 | BFP8, 9,87 GB, KL 0,00100 | Apache 2.0 | Hugging Face |

La ventaja de esta variante frente a Q4_K_M es una menor divergencia KL (0,0342 frente a 0,04236) a costa de un mayor tamano (7,15 GB frente a 5,03 GB). Frente al BF16 original, reduce el footprint a menos de la mitad con una perdida de fidelidad medible pero acotada. Su diferenciador real es el soporte nativo para NPU Tensix, que no ofrecen las otras variantes.

## Limitaciones y advertencias

- Modelo especializado en hardware: los pesos estan empaquetados para Tensix; usarlos en GPU requiere cargarlos en bf16 via `transformers`, perdiendo la ventaja de compresion.
- Perdida de calidad por cuantizacion: la variante `bfp4/` presenta KL 0,0342 frente a BF16, mayor que la de `bfp8/` (0,00100); en tareas sensibles a precision conviene usar `bfp8/` o BF16.
- Riesgo de alucinacion: inherente al modelo base Qwen3-8B; la cuantizacion puede amplificarlo ligeramente en dominios especializados.
- Sesgos: no documentados en la model card; hereda los del modelo base y de su dataset de entrenamiento.
- Idiomas: la model card no enumera idiomas soportados; la evaluacion KL solo cubre ingles y coreano, por lo que el comportamiento en otros idiomas no esta verificado para esta variante.
- Licencia: Apache 2.0, permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios y la atribucion a Qwen y Xylolabs.
- Madurez: el repositorio tiene 171 descargas y 0 likes, creado en noviembre de 2026 y actualizado en diciembre de 2026; es una publicacion reciente con poca validacion externa.
- Dependencia de version: los scripts `pack_tensix.py` y `verify_grid.py` provienen de `tensix-bfp-gptq` v0.1.0; cambios en `tt-metal`/`ttnn` pueden romper la compatibilidad.
- Sin benchmarks de tareas: no hay datos de MMLU, HumanEval ni GSM8K para esta variante, por lo que el rendimiento real en tareas no esta cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de codigo `tensix-bfp-gptq` v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Qwen3 Technical Report (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia Apache 2.0 del repositorio: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/blob/main/LICENSE
