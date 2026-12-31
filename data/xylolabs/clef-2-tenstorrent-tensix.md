# Xylolabs/clef-2-Tenstorrent-Tensix

## Resumen
Clef-2 para Tenstorrent Tensix es un empaquetado cuantizado del modelo multimodal `Cloudflare/clef-2` (etiquetado en la model card como `qwen4`), preparado por Xylolabs para hardware Tenstorrent. Se distribuye en dos variantes de pesos comprimidos, `bfp4-packed` y `bfp8-packed`, con el objetivo de mover la inferencia a aceleradores Tensix en lugar de GPUs propietarias, manteniendo la mayor parte del modelo en formatos de baja precisión mientras se preservan en BF16 los componentes sensibles (embeddings, routers, normas, torre visual y la cabeza conjunta). El repositorio ocupa 145.4 GB y la variante recomendada por el autor es la BFP4 (64.577 GB).

El pipeline declarado es `image-text-to-text`, por lo que el modelo original es multimodal de entrada imagen y texto y salida de texto. La versión publicada aquí no es un modelo entrenado desde cero: es una cuantización post-entrenamiento con `base_model_relation: quantized` sobre la revisión `0fe0dd3481` del modelo base. La relevancia actual radica en que demuestra un flujo de ejecución completo en cuatro chips Blackhole p300c con un throughput de generación de ~68 tokens por segundo a batch 1, además de una suite de decisión tipada sobre la cabeza de salida del modelo.

La licencia indicada es Apache 2.0, lo que facilita la reutilización comercial, si bien la eliminación de dependencias de software y la ejecución en hardware Tenstorrent añaden requisitos propios fuera del ámbito de la licencia (repositorios `tensix-runner` y `tensix-kernels`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de entrada imagen-texto basada en `Cloudflare/clef-2` (etiquetada como `qwen4` en la model card); estructura interna detallada no disponible |
| Parametros totales | no disponible (en el repositorio, la variante BFP8 ocupa 81.086 GB y la BFP4 64.577 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (límite práctico de prompt + respuesta indicado por el autor para `tensix-runner`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | BFP4 y BFP8 empaquetados para tiles Tensix; componentes sensibles (`joint_head.safetensors`, `model.visual.*`, normas, routers y `embed_tokens`) en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (paquetes `bfp4-packed/` y `bfp8-packed/`), cargables mediante `tensix-runner`; también lleva metadatos de librería `transformers` |

## Arquitectura y entrenamiento
El modelo base `Cloudflare/clef-2` es un modelo multimodal de texto e imagen, etiquetado en la model card del empaquetado como `qwen4`. Este repositorio no aporta pesos entrenados nuevos: contiene una cuantización post-entrenamiento del modelo base en la revisión `0fe0dd3481`, obtenida con un pipeline de GPTQ para formatos BFP (según el nombre del repositorio de referencia `tensix-bfp-gptq`). La cuantización aplica BFP4 o BFP8 a las áreas de tiles Tensix y conserva en BF16 los módulos de mayor sensibilidad numérica: `joint_head.safetensors` (cabeza de decisión tipada), la torre visual `model.visual.*`, las normas, los routers y `embed_tokens`. Ese reparto híbrido de precisiones es la innovación principal del empaquetado.

No hay información sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF, DPO) del modelo base. El autor aporta una validación de precisión comparando las variantes cuantizadas con la ejecución BF16 en una NVIDIA H200 sobre WikiText-2, chat, texto reservado y una suite de decisión tipada `JointSchemaHead` de 49 preguntas. Detalles adicionales de arquitectura (capas, atención, multimodal fusion) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto en modo conversacional y de continuación de prompt.
- Procesamiento conjunto de imagen y texto (`image-text-to-text`).
- Decisión tipada a nivel de salida mediante la cabeza `JointSchemaHead`, evaluada con una suite de 49 preguntas (100% de acuerdo en ambas variantes BFP4 y BFP8).
- Ejecución en aceleradores Tenstorrent Tensix (Blackhole p300c) con paralelismo de tensores a 4 chips (TP4, `FABRIC_1D_RING`).
- Modo de traza (`--trace`) para depurar la ejecución de kernels.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, visión de vídeo, audio ni modo de pensamiento.

## Casos de uso
- **Inferencia multimodal en aceleradores Tenstorrent**: el modelo está empaquetado específicamente para ejecutarse en Tensix con `tensix-runner` y `tensix-kernels`; adecuado para despliegues que quieran desacoplar costes de GPU propietarias.
- **Prototipos rápidos de chat/imagen en entornos de laboratorio**: el autor ofrece una guía "Slowstart for humans" con tres comandos que descarga `bfp4-packed`, compila kernels y ejecuta la inferencia de prompt como "The capital of France is".
- **Evaluación de cuantización BFP4/BFP8 en hardware Tenstorrent**: el repositorio aporta tablas de divergencia KL y top-1 frente a BF16 que permiten validar cuánta degradación se admite según la variante y el tamaño del paquete.
- **Decisión tipada con esquema**: la suite `JointSchemaHead` de 49 preguntas sugiere uso en pipelines de decisión estructurada donde la salida debe ajustarse a un esquema; sirve como base para clasificadores típados con la cabeza del modelo.
- **Investigación sobre compromisos de precisión en multimodal**: la comparación explícita entre `bfp4-packed` y `bfp8-packed` (616,8 MB de offset de peso y KL de 0.139 vs 0.0497 en WikiText-2) facilita estudios de trade-off energía/memoria/calidad.
- **Despliegue energéticamente acotado**: el autor reporta 189.4 W de consumo y 2.416 J/token a batch 1 con cuatro Blackhole p300c a 180 W TDP, lo que permite presupuestar cargas de trabajo de baja latencia en entornos con restricción térmica o eléctrica.

## Benchmarks y rendimiento
Precisión frente a ejecución BF16 en NVIDIA H200 (evaluada por el autor):

| Carpeta | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Acuerdo en decisiones | Decision KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 81.086 GB | 0.049692 | 91.52% | 0.066466 | 0.042026 | 92.68% | 49/49 (100.0%) | 0.000289 |
| `bfp4-packed/` | 64.577 GB | 0.139474 | 86.28% | 0.160347 | 0.133590 | 87.20% | 49/49 (100.0%) | 0.001802 |

Rendimiento en hardware Tenstorrent (4 × Blackhole p300c, 180 W TDP, TP4, batch 1, decodificación plana sin MTP, traza de kernels, `ttnn 0.83.0`, solo ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d1536 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 4 (TP4) | 1.357 | 67.54 | 68.55 | 189.4 | 2.416 |

Notas del propio autor: `tensix-runner` no carga `bfp8-packed` porque requiere 6.7 GB por banco de DRAM en cuatro chips y solo hay 4.27 GB disponibles; además, la KL reportada está medida con 4 bits en la tabla n-grama, mientras que `tensix-runner` usa 2 bits. La coincidencia traza/eager fue 32/32.

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- **Hardware objetivo**: Tenstorrent Tensix; la configuración de referencia son cuatro Blackhole p300c en TP4 con `FABRIC_1D_RING`.
- **VRAM/DRAM**: el paquete BFP4 ocupa 64.577 GB y el BFP8 81.086 GB; el BFP8 requiere 6.7 GB por banco de DRAM en cuatro chips y `tensix-runner` solo dispone de 4.27 GB, por lo que no puede ejecutarse con esa herramienta.
- **Consumo**: 189.4 W de media medida en la ejecución BFP4 reportada.
- **Opciones de despliegue**: `tensix-runner` v0.4.0 o posterior más `tensix-kernels` (rama v0.4.0). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: preguntar 512 tokens a 1.357 tok/s; generación de 128 tokens a 67.54 tok/s (d0) y 68.55 tok/s (d1536) a batch 1 con traza.
- **Dependencia de compilación de kernels**: la primera ejecución compila kernels y es más lenta; conviene precalentar antes de medir latencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Consumo/precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/clef-2-Tenstorrent-Tensix` | no disponible (paquete BFP4 64.577 GB; BFP8 81.086 GB) | 2.048 tokens (runner) | 4 × Blackhole p300c, 189.4 W, ~68 tok/s tg, KL 0.139 (BFP4) | Apache 2.0 | HF + repos de Xylolabs |
| `Cloudflare/clef-2` (modelo base BF16) | no disponible | no disponible | BF16 en GPU; referencia de calidad | Apache 2.0 (según la model card del paquete) | HF |
| Modelo comparable en hardware Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de cifras publicadas del modelo base en BF16 (solo la calidad de referencia frente a la cual se comparan las variantes cuantizadas), por lo que la comparativa con alternativas queda limitada.

## Limitaciones y advertencias
- La ejecución práctica se limita a **2.048 tokens** entre prompt y respuesta según la propia model card; no cubre conversaciones largas ni documentos extensos.
- La variante **BFP4 introduce degradación notable**: KL de 0.139 en WikiText-2 y top-1 de 86.28% frente al BF16 de referencia, además de un aumento de KL en chat (0.160).
- `tensix-runner` **no puede cargar `bfp8-packed`** en la configuración de cuatro chips descrita; solo está soportado el paquete BFP4.
- La evaluación de precisión se hizo con 4-bit en la tabla n-grama, pero la herramienta de despliegue usa 2-bit: la divergencia en producción puede ser mayor que la reportada.
- No hay información de idiomas soportados, datos de entrenamiento, sesgos, alineación (RLHF/DPO) ni riesgos de alucinación específicos del modelo base.
- Requiere **dependencia de software y hardware específicos** (Tenstorrent Blackhole, `tensix-runner`, `tensix-kernels`) que condicionan el uso en producción fuera de ese stack.
- El repositorio es un proyecto comunitario independiente y no está afiliado a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a dicha compañía.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/NOTICE
