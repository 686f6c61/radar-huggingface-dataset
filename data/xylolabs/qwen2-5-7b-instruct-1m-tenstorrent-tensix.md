# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix es una distribucion cuantizada del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, adaptada especificamente para su ejecucion sobre aceleradores NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que publica los pesos en dos formatos de block floating point (BFP4 y BFP8) listos para cargarse en hardware Tenstorrent mediante las pilas tt-metal, TTNN y tt-forge. El modelo base es un transformer denso de 7.000 millones de parametros con ventana de contexto de hasta 1 millon de tokens, entrenado originalmente para instrucciones y conversacion.

El problema que resuelve esta ficha es la brecha entre el ecosistema de pesos orientado a GPU (safetensors en bf16, GGUF, etc.) y las NPU Tensix, que trabajan de forma nativa con formatos de bloque como bfloat4_b y bfloat8_b. Xylolabs proporciona los pesos ya cuantizados, scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`), ademas de metricas de divergencia (KL) frente a bf16 para que el desarrollador pueda elegir entre precision y huella de memoria.

Es relevante ahora porque permite ejecutar un modelo de 7B con contexto de 1M en hardware alternativo a NVIDIA, con un peso empaquetado de 6,26 GB en BFP4 y 9,11 GB en BFP8, y con una divergencia KL media de 0,03451 y 0,00154 respectivamente frente a bf16. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct-1M) |
| Parametros totales | 7 000 millones (7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1 000 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion y MLP), bf16 (resto); ademas Q4_K_M de llama.cpp como referencia |
| Idiomas soportados | en (segun model card; el modelo base soporta mas idiomas, pero la ficha declara solo ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (`quant4.json`, `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only denso de 7B parametros desarrollado por el equipo Qwen de Alibaba, con atencion causal estandar y una ventana de contexto extendida hasta 1 millon de tokens mediante las tecnicas descritas en el informe tecnico Qwen2.5-1M (arXiv:2501.15383). El modelo original se entreno sobre un corpus multilingue y posteriormente se afino con instrucciones y preferencias humanas (RLHF/DPO) para conversacion y seguimiento de instrucciones.

La contribucion de Xylolabs no altera la arquitectura: reempaqueta los pesos en formatos de block floating point que las NPU Tensix procesan de forma nativa. En BFP4, las capas MLP usan bfloat4_b y la atencion bfloat8_b, mientras el resto de tensores permanece en bf16. En BFP8, tanto atencion como MLP usan bfloat8_b. El repositorio incluye utilidades para empaquetar matrices individuales con TTNN (`ttnn.as_tensor` con `ttnn.TILE_LAYOUT`) y para verificar el round-trip de los valores empaquetados. La cuantizacion se valido midiendo la divergencia KL frente a bf16 sobre 16 184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, heredadas del modelo base.
- Razonamiento y seguimiento de instrucciones (modelo Instruct).
- Procesamiento de contexto muy largo: hasta 1 millon de tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Generacion de codigo y matematicas (capacidades del modelo base Qwen2.5-7B-Instruct).
- Soporte de tool calling y function calling (heredado del modelo base).
- Uso como base para agentes y razonamiento multi-paso (capacidades del modelo base).
- Capacidades multilingues del modelo base, aunque la model card de esta distribucion declara solo ingles.
- Ejecucion sobre NPU Tenstorrent Tensix en formatos BFP4 y BFP8.
- No incluye vision ni audio (el modelo base es solo texto).

## Casos de uso

- Analisis de documentos largos en ingles: con 1M tokens de contexto, el modelo puede ingerir informes completos, contratos o bases de codigo y responder preguntas sobre ellos sin trocear el texto.
- Despliegue en infraestructura Tenstorrent: equipos con NPU Tensix pueden ejecutar el modelo en BFP4 (6,26 GB empaquetados) para reducir huella de memoria frente a bf16 (15,23 GB).
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo gracias a la ventana de 1M tokens, con licencia Apache 2.0 que permite uso comercial.
- Generacion de codigo asistida: integracion en pipelines internos donde el hardware disponible es Tenstorrent y se necesita un modelo Instruct con tool calling.
- Investigacion sobre cuantizacion BFP: el repositorio ofrece metricas KL y scripts de verificacion para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad.
- Prototipado en entornos con restricciones de memoria: la variante BFP4 permite cargar el modelo en dispositivos con DRAM limitada frente a bf16.
- Evaluacion de stacks TTNN/tt-forge: sirve como caso de prueba realista para validar el empaquetado y la ejecucion de un 7B en Tensix.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni benchmarks de tarea. Si ofrece metricas de divergencia (KL media) frente a bf16 sobre 16 184 posiciones de texto en ingles y coreano:

| Formato | Tamano empaquetado (GB) | KL media vs bf16 |
|---|---|---|
| bfp4 | 6,262 | 0,03451 |
| bfp8 | 9,114 | 0,00154 |
| bf16 (base) | 15,23 | 0 |
| Q4_K_M (llama.cpp) | 4,683 | 0,03061 |

No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (no GPU NVIDIA), mediante tt-metal, TTNN y tt-forge.
- VRAM/DRAM estimada: 6,26 GB empaquetados en BFP4 y 9,11 GB en BFP8; el modelo bf16 ocupa 15,23 GB.
- GPU recomendadas: no aplica para el formato Tensix; para ejecutar el modelo base en GPU se requiere al menos 16 GB de VRAM en bf16 (A100, H100, RTX 4090 con cuantizacion).
- Cabe en consumer GPU: la version Tensix esta pensada para NPU Tenstorrent; el modelo base Q4_K_M (4,68 GB) cabe en GPUs consumer con 8 GB o mas.
- Opciones de despliegue: TTNN/tt-metal en hardware Tenstorrent; para el modelo base, transformers, vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix | 7B | 1M | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | bf16, safetensors | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (sin 1M) | 7B | 32K (tipico) | bf16, GGUF | Apache 2.0 | Hugging Face |
| Q4_K_M del modelo base (llama.cpp) | 7B | 1M | GGUF, 4,68 GB | Apache 2.0 | Hugging Face |

La comparativa de rendimiento de tarea no esta disponible; solo se dispone de la divergencia KL frente a bf16 para las variantes cuantizadas.

## Limitaciones y advertencias

- La model card declara solo ingles como idioma soportado, aunque el modelo base es multilingue; el rendimiento fuera del ingles no esta garantizado por esta distribucion.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03451 frente a bf16, mayor que la de Q4_K_M (0,03061); puede degradar tareas sensibles a precision.
- La cuantizacion BFP8 mantiene una divergencia muy baja (0,00154), pero ocupa 9,11 GB empaquetados.
- El modelo esta atado al hardware Tenstorrent Tensix; no es directamente ejecutable en GPU sin recurrir al modelo base.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct; no se han publicado evaluaciones especificas de esta variante cuantizada.
- Sesgos del modelo base no documentados en esta ficha; se recomienda consultar la model card de Qwen.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (`NOTICE`) y la atribucion a Xylolabs y Qwen.
- Las metricas KL se calcularon sobre 16 184 posiciones de ingles y coreano; no cubren todos los dominios ni idiomas.
- No hay benchmarks de tarea publicados para esta variante, por lo que la calidad en produccion debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe tecnico Qwen2.5-1M: https://arxiv.org/abs/2501.15383
