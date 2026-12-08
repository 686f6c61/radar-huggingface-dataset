# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8

## Resumen

Gemma 4 26B-A4B es un modelo multimodal de tipo image-text-to-text desarrollado por Google (Gemma Team) y publicado en 2026. Xylolabs distribuye en este repositorio una versión cuantizada del modelo base, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La cuantización emplea formatos de coma flotante por bloques (block floating point, BFP), concretamente `bfloat8_b` y `bfloat4_b`, nativos del stack `tt-metal`/`ttnn` de Tenstorrent.

El modelo cuenta con 26.544.133.710 parámetros totales, lo que lo sitúa en la categoría de 26B. La nomenclatura "A4B" del nombre base sugiere una arquitectura con aproximadamente 4B parámetros activos por token, aunque la información proporcionada no detalla la estructura de mezcla de expertos. El repositorio ocupa 102,1 GB e incluye dos carpetas de cuantización: BFP8 (27,513 GB empaquetados, KL medio de 0,00268 frente a BF16) y BFP4 (15,271 GB, KL medio de 0,04541).

La relevancia de esta ficha radica en que es una de las primeras distribuciones públicas de un modelo Gemma 4 en formato optimizado para hardware de inferencia no-GPU, lo que permite desplegar un modelo de 26B en aceleradores Tensix con huellas de memoria reducidas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de la arquitectura interna no disponibles |
| Parametros totales | 26.544.133.710 |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4), bf16 para capas no cuantizadas |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` e indice `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de su naturaleza multimodal image-text-to-text y su pertenencia a la familia Gemma 4. El informe técnico citado (arXiv:2607.02770, "Gemma 4 Technical Report") es la fuente primaria para detalles de arquitectura, composición del dataset y fases de entrenamiento (pretraining, RLHF/DPO), pero su contenido no se incluye en los datos proporcionados. La nomenclatura "A4B" apunta a un diseño con parámetros activos reducidos, posiblemente mediante mezcla de expertos, pero no se confirma en la documentación.

La contribución técnica de este repositorio es la cuantización post-entrenamiento con formato de coma flotante por bloques (BFP) para el hardware Tensix. El proceso, implementado en `tensix-bfp-gptq`, convierte las matrices de atención, MLP y expertos enrutados a `bfloat8_b` o `bfloat4_b`, manteniendo el resto en bf16. La validación se realiza mediante divergencia KL sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL medio de 1,5 veces la referencia Q4_K_M. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar la ida y vuelta de los valores cuantizados en el dispositivo.

## Capacidades

- Generación de texto autoregresiva (el repositorio es el modelo pretrained, sin plantilla de chat).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de descripción de imágenes y pregunta-respuesta visual.
- Continuación de texto y generación libre.
- Capacidades multilingües: la evaluación KL incluye inglés y coreano, lo que indica soporte al menos para esos idiomas.
- Ejecución nativa en NPU Tensix (Wormhole, Blackhole) mediante `ttnn` y `tt-metal`.
- Soporte de cuantización BFP4 y BFP8 con verificación de precisión documentada.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras modalidades adicionales.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo está empaquetado para ejecutarse en NPU Wormhole y Blackhole mediante `ttnn`, lo que permite inferencia de un modelo de 26B en hardware no-GPU con huella de memoria de 15-27 GB según formato.
- Investigación en cuantización BFP: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir y validar la cuantización, útil para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en la calidad del modelo.
- Evaluación de precisión post-cuantización: la métrica KL sobre WikiText-2 y Wikipedia coreana sirve como referencia para comparar formatos de cuantización en despliegues reales.
- Generación de texto en inglés y coreano: el modelo pretrained puede usarse para continuación de texto y generación libre en esos idiomas, con contexto limitado por la ventana no documentada.
- Tareas image-text-to-text: al ser un modelo multimodal, puede emplearse para descripción de imágenes y respuesta a preguntas sobre contenido visual, aunque la información no detalla el formato de entrada de imagen.
- Prototipado en entornos con restricciones de memoria: el formato BFP4 (15,271 GB) permite probar el modelo en configuraciones de memoria reducidas, a costa de mayor divergencia KL (0,04541 frente a 0,00268 en BFP8).
- Base para fine-tuning o adaptación posterior: al ser un modelo pretrained con licencia Apache 2.0, puede servir como punto de partida para ajuste en tareas específicas, siempre que el hardware de destino sea compatible.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento disponible es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| BFP8 (`bfp8/`) | 27,513 | 0,00268 |
| BFP4 (`bfp4/`) | 15,271 | 0,04541 |

La evaluación KL cubre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL medio de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP8 requiere 27,513 GB empaquetados; BFP4 requiere 15,271 GB empaquetados; el repo completo ocupa 102,1 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole, Blackhole), no GPU convencional.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, etc.) ni con A100/H100 en la información disponible; el formato está pensado para `ttnn`.
- Opciones de despliegue: `ttnn`/`tt-metal` (stack de Tenstorrent), con configuración de formato por capa (`attention`, `shared_mlp`, `experts`).
- El ejemplo de la model card usa `transformers` con `dtype="bfloat16"` y `device_map="auto"`, pero está orientado a verificación, no a inferencia optimizada en Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8 | 26,54B | no disponible | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) | Hugging Face (251 descargas) |
| google/gemma-4-26B-A4B (base) | 26,54B | no disponible | Apache 2.0 | GPU/TPU | Hugging Face |
| Versión BFP4 del mismo repo (`bfp4/`) | 26,54B | no disponible | Apache 2.0 | NPU Tensix | Incluida en el mismo repo |

No se dispone de información sobre otros modelos comparables de la misma categoría (26B multimodal) en los datos proporcionados, por lo que la comparativa se limita al modelo base y a la variante BFP4 del mismo repositorio.

## Limitaciones y advertencias

- El repositorio contiene el modelo pretrained, sin plantilla de chat ni ajuste por instrucciones; no es adecuado para uso conversacional directo sin adaptación.
- La cuantización BFP4 introduce una divergencia KL notablemente mayor (0,04541) que BFP8 (0,00268); para producción se recomienda evaluar el impacto en la tarea concreta.
- La ventana de contexto no está documentada, lo que impide planificar despliegues con requisitos de contexto largo.
- Los idiomas soportados no están listados formalmente; solo se confirma evaluación en inglés y coreano.
- El hardware objetivo es NPU Tensix de Tenstorrent; no se garantiza funcionamiento en GPU convencional ni se documentan requisitos de VRAM para GPU.
- No se documentan capacidades de tool calling, agentes o modo thinking; no deben asumirse.
- Riesgo de alucinación inherente a modelos de lenguaje pretrained, agravado por la cuantización.
- Sesgos conocidos: no documentados en la información disponible; se heredan del modelo base Gemma 4.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y los avisos de `NOTICE`.
- El repositorio tiene solo 1 like y 251 descargas, lo que indica baja validación comunitaria; conviene verificar la calidad de los pesos antes de usos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Benchmarks del repo: BENCHMARKS.md (referenciado en la model card, sin URL absoluta en la información)
- Licencia: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix/blob/main/LICENSE
