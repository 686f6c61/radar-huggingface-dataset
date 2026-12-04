# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix

## Resumen

Muse-Glimmer-30B-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal Muse-Glimmer-30B (desarrollado por el equipo Muse Glimmer y publicado originalmente en `meta-models/Muse-Glimmer-30B`) adaptada específicamente para su ejecución en NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La cuantización la firma Xylolabs mediante su herramienta `tensix-bfp-gptq`, que aplica formatos de coma flotante por bloques (block floating point) nativos del hardware Tensix: `bfloat4_b` y `bfloat8_b`.

El modelo base es un transformer multimodal de 30.000 millones de parámetros orientado a tareas agénticas en dispositivo (on-device), con capacidad de entrada imagen-texto y salida de texto, según declara su autor en el paper asociado (arXiv:2610.24628). Esta versión no modifica la arquitectura ni el entrenamiento: solo cambia el formato numérico de los pesos para que las operaciones matriciales se ejecuten de forma nativa en los núcleos Tensix, reduciendo el tamaño del repositorio de 55,71 GB (BF16) a 19,54 GB en BFP4 o 32,12 GB en BFP8.

La relevancia actual reside en que permite desplegar un modelo de 30B multimodal en hardware de inferencia no-GPU con pérdida de calidad medible y acotada (KL medio de 0,03407 frente a BF16 en BFP4, y 0,00089 en BFP8), lo que abre la puerta a servidores de bajo consumo y aceleradores especializados como alternativa a las GPU de NVIDIA o AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); clase `MuseGlimmerForConditionalGeneration` en transformers 5.x |
| Parametros totales | 30 000 millones (30B, segun nombre y paper) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`), BFP8 (`bfloat8_b`), BF16 (referencia), Q4_K_M (referencia llama.cpp) |
| Idiomas soportados | no disponibles (los tests KL usan ingles y coreano) |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` del modelo base) |
| Formato de pesos | safetensors con metadatos `quant4.json` / `quant8.json` por carpeta; pensado para `ttnn` (Tensix) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B es un transformer multimodal de 30B parámetros que acepta entradas de imagen y texto y genera texto. Esta versión cuantizada no altera la topología: mantiene las capas de atención y MLP en formato de coma flotante por bloques, mientras que el resto de tensores (embeddings, normalizaciones, cabezas) permanece en BF16. La cuantización se aplica capa a capa con la herramienta `tensix-bfp-gptq`, que asigna a cada matriz de atención y MLP el formato `bfloat4_b` o `bfloat8_b` según la carpeta elegida.

Los datos de entrenamiento del modelo base no se detallan en la información proporcionada (número de tokens, composición del corpus, uso de RLHF/DPO: no disponible). La model card solo documenta el proceso de cuantización: el error se mide como divergencia KL media sobre 15 880 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL medio de 1,5 veces la referencia Q4_K_M de llama.cpp. El paper citado (arXiv:2610.24628) es la fuente para detalles de entrenamiento y arquitectura del modelo original.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) y por texto puro.
- Razonamiento y tareas agénticas en dispositivo, según la descripción del paper ("An On-Device Agentic Model").
- Procesamiento multimodal: acepta imágenes junto a instrucciones textuales.
- Plantilla de chat integrada (`apply_chat_template`) y modo conversacional multi-turno.
- Carga nativa en transformers 5.22.1 o superior mediante `AutoModelForImageTextToText` o `MuseGlimmerForConditionalGeneration`, sin código remoto.
- Ejecución en NPUs Tensix (Wormhole, Blackhole) mediante `ttnn` y `tt-metal` v0.81.1 o superior.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles más allá de la mención a inglés y coreano en la evaluación KL.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en servidores Tensix: desplegar el modelo en aceleradores Wormhole o Blackhole para tareas de descripción de imágenes y respuesta a preguntas visuales, aprovechando el formato BFP4 para reducir el espacio en DRAM a ~19,5 GB por instancia.
- Asistentes conversacionales en dispositivo: usar la plantilla de chat y el pipeline `image-text-to-text` para construir asistentes multi-turno que combinen contexto visual y textual, con la ventaja de ejecutarse en hardware de bajo consumo.
- Evaluación de cuantización en producción: comparar la salida BFP4/BFP8 frente a BF16 con la métrica KL documentada para decidir el formato según tolerancia a degradación en cada caso de uso.
- Investigación en aceleradores no-GPU: emplear el modelo como banco de pruebas para estudiar el impacto de `bfloat4_b` y `bfloat8_b` en tareas multimodales dentro del ecosistema `tt-metal` / `tt-forge`.
- Prototipado de agentes visuales: integrar el modelo en demos de `tt-metal` (`models/demos/muse_glimmer_30b/demo/text_demo.py`) para validar pipelines agénticos sobre Tensix antes de pasar a producción.
- Distribución de modelos cuantizados: servir el repositorio como artefacto reproducible (carpetas `bfp4/` y `bfp8/` con `quant*.json` e índices de safetensors) para equipos que necesiten desplegar el mismo modelo en clústeres Tensix.
- Sustitución de GPU en entornos con restricciones energéticas: usar BFP8 (32,1 GB) cuando la fidelidad sea prioritaria y BFP4 cuando el objetivo sea maximizar el número de instancias por nodo.

## Benchmarks y rendimiento

La model card no reporta benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo documenta la fidelidad de la cuantización frente a BF16 mediante divergencia KL media:

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 | Notas |
|---|---|---|---|
| BFP4 (`bfloat4_b`) | 19,537 | 0,03407 | Atención y MLP en bfloat4_b; resto en bf16 |
| BFP8 (`bfloat8_b`) | 32,119 | 0,00089 | Atención y MLP en bfloat8_b; resto en bf16 |
| BF16 (base) | 55,71 | 0 | Referencia |
| Q4_K_M (llama.cpp) | 16,935 | 0,0283 | Referencia externa para el límite KL |

La evaluación KL cubre 15 880 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL medio de 1,5 veces la referencia Q4_K_M.

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM / DRAM estimada: 19,5 GB para BFP4 y 32,1 GB para BFP8 (tamaños empaquetados); el modelo se carga en DRAM de la NPU Tensix, no en VRAM de GPU.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole con `tt-metal` v0.81.1 o superior y `ttnn`.
- Compatibilidad con GPU consumer: no está pensada para GPU; la carga vía transformers funciona en CPU/GPU para inspección, pero el rendimiento óptimo requiere Tensix.
- Despliegue: `tt-metal` (demos en `models/demos/muse_glimmer_30b/`), `tt-forge`, `ttnn`; `transformers` 5.22.1+ para carga de referencia; `llama.cpp` solo como referencia de cuantización Q4_K_M, no como backend soportado.
- Configuración de malla: se usa `MESH_DEVICE` y configuraciones como `dp1-tp4-b1-greedy` (data parallel 1, tensor parallel 4, batch 1, decodificación greedy) en los demos oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tenstorrent-Tensix (BFP4) | 30B | no disponible | safetensors + ttnn (Tensix) | Apache 2.0 | Hugging Face (158 descargas) |
| Muse-Glimmer-30B (BF16, base) | 30B | no disponible | safetensors (BF16) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B Q4_K_M (llama.cpp) | 30B | no disponible | GGUF (referencia) | Apache 2.0 | Derivado del base |
| Alternativas multimodales de 30B en GPU | no disponible | no disponible | safetensors / GGUF | varía | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible (KL medio 0,03407 frente a BF16); en tareas sensibles a la fidelidad numérica conviene usar BFP8 (KL 0,00089) o BF16.
- El modelo está diseñado para NPUs Tensix; fuera de ese hardware, la carga vía transformers funciona pero no se beneficia del formato `bfloat4_b`/`bfloat8_b` de forma nativa.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo general de los LLM de 30B.
- Idiomas: solo se documenta evaluación en inglés y coreano; el resto de idiomas no está validado.
- Licencia Apache 2.0 con `USAGE_POLICY.md` adicional del modelo base; revisar ambas antes de uso comercial.
- Requiere `transformers` 5.22.1 o superior y `tt-metal` v0.81.1 o superior; versiones anteriores pueden no cargar el modelo.
- El repositorio pesa 109,9 GB en total (incluye ambas carpetas BFP4 y BFP8); descargar solo la carpeta necesaria con `--include`.
- No se documentan límites de contexto, tool calling ni modo thinking; no asumir su disponibilidad sin verificar contra el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Paper: https://arxiv.org/abs/2610.24628
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
