# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo multimodal Muse Glimmer 30B, desarrollado por el equipo Muse Glimmer y adaptado por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base es un sistema image-text-to-text pensado para despliegue en dispositivo ("on-device agentic model", según el paper asociado), y esta variante aplica cuantización en bloque de coma flotante (block floating point, BFP) sobre las capas de atención y MLP, manteniendo el resto de pesos en bf16.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de 30B con capacidades multimodales y orientación agéntica; por otro, muestra una ruta de despliegue alternativa al ecosistema GPU, empaquetando los pesos en formatos `bfloat4_b` y `bfloat8_b` nativos de TT-Metal/TTNN para NPUs de Tenstorrent. El repositorio incluye dos carpetas de cuantización: BFP4 (19,537 GB empaquetados, KL media de 0,03407 frente a BF16) y BFP8 (32,119 GB, KL media de 0,00089).

La información disponible no detalla la arquitectura interna (número de capas, atención, MoE, etc.), el volumen de tokens de entrenamiento ni los idiomas declarados; esos datos figuran como "no disponible". Lo que sí está documentado es el pipeline de inferencia (transformers 5.x, `AutoModelForImageTextToText`), el procedimiento de empaquetado en Tensix y las métricas de degradación por cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atención y MLP, resto bf16; BFP8 (`bfloat8_b`) en atención y MLP, resto bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | apache-2.0 (con USAGE_POLICY.md del modelo base) |
| Formato de pesos | safetensors (con índice `model.safetensors.index.json` y metadatos `quant4.json`) |

## Arquitectura y entrenamiento

El modelo base Muse Glimmer 30B se presenta en el paper citado (arXiv:2610.24628) como un modelo agéntico on-device. La model card de esta variante no reproduce la arquitectura interna (tipo de atención, número de capas, posible uso de MoE, estrategia de alineación como RLHF o DPO), por lo que esos detalles deben consultarse en la documentación del modelo original y quedan como "no disponible" en esta ficha.

La innovación técnica documentada aquí es el esquema de cuantización: se aplica block floating point en formato `bfloat4_b` o `bfloat8_b` a las matrices de atención y MLP, dejando el resto de tensores en bf16. El repositorio incluye scripts (`pack_tensix.py`, `verify_grid.py`) que empaquetan las matrices en el layout TILE de TTNN y verifican la ida y vuelta de valores, además de un flujo de demo sobre TT-Metal v0.81.1 con configuraciones de paralelismo `dp1-tp4-b1-greedy`. La evaluación de degradación usa KL divergence sobre 15.880 posiciones de texto inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto y conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Procesamiento image-text-to-text: el pipeline declarado es `image-text-to-text` y la clase de carga es `AutoModelForImageTextToText`.
- Orientación agéntica según el paper del modelo base ("An On-Device Agentic Model"); el detalle de tool calling y razonamiento multi-paso no está especificado en esta model card.
- Capacidades multilingües: la evaluación de cuantización incluye inglés y coreano, pero no se declara una lista oficial de idiomas.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-Metal/TTNN.
- Compatibilidad con transformers 5.x sin código remoto (integrado desde 5.22.1 para prompts de solo texto).

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está empaquetado específicamente para Wormhole y Blackhole, lo que permite servir inferencia multimodal en entornos con NPUs Tensix en lugar de GPU, con las carpetas BFP4 o BFP8 según el presupuesto de memoria y tolerancia a la degradación.
- Asistentes multimodales en el borde: al ser un modelo "on-device" de 30B con entrada de imagen y texto, encaja en escenarios de asistencia local donde se requiere privacidad de datos y no hay dependencia de la nube.
- Evaluación de pipelines de cuantización BFP: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la fidelidad numérica, útil para equipos que investigan formatos de bloque en aceleradores.
- Prototipado de agentes con contexto conversacional: la plantilla de chat y la carga vía `AutoModelForImageTextToText` permiten montar rápidamente un bucle de conversación con imágenes y texto.
- Investigación en eficiencia de inferencia: la comparación BFP4 frente a BFP8 con KL media de 0,03407 y 0,00089 respectivamente ofrece un punto de referencia para estudiar el compromiso entre tamaño (19,5 GB frente a 32,1 GB) y calidad.
- Servicio de demostración sobre TT-Metal: la demo `text_demo.py` con `dp1-tp4-b1-greedy` sirve como base para validar despliegues con paralelismo de tensor en clústeres Tensix.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 19,537 | 32,119 |
| KL media frente a BF16 | 0,03407 | 0,00089 |
| Posiciones evaluadas | 15.880 (inglés y coreano, plano y chat) | 15.880 (inglés y coreano, plano y chat) |
| Limite de referencia | 1,5x KL de Q4_K_M | 1,5x KL de Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas cuantitativas son las de fidelidad de cuantización recogidas en la tabla anterior y el resto de comparativas remitidas a `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- El formato está diseñado para NPUs Tenstorrent Tensix (Wormhole y Blackhole), no para GPU convencional; los requisitos de VRAM estándar no aplican.
- Memoria en dispositivo: la carpeta BFP4 ocupa 19,537 GB empaquetados y la BFP8 32,119 GB; el espacio de DRAM necesario en la NPU debe cubrir los pesos más las activaciones y el estado de inferencia.
- El repositorio completo pesa 109,9 GB, por lo que conviene descargar solo la carpeta de la cuantización elegida (`--include "bfp4/*"`).
- Despliegue: TT-Metal v0.81.1 (compilado según su INSTALLING.md), TTNN para el empaquetado de matrices y transformers 5.22.1 o superior para la carga en modo texto.
- Configuración de demo documentada: `MESH_DEVICE` configurado por entorno y test `dp1-tp4-b1-greedy` (paralelismo de tensor en 4 dispositivos).
- Latencia y throughput: no disponibles en la información proporcionada.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la ruta soportada es transformers más TT-Metal/TTNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 (este) | 30B (no verificado) | no disponible | safetensors BFP4/BFP8 para Tensix | apache-2.0 | Hugging Face, 117 descargas |
| Muse-Glimmer-30B (base) | 30B (no verificado) | no disponible | safetensors bf16 | apache-2.0 | Hugging Face |
| Versión BFP8 del mismo modelo | 30B (no verificado) | no disponible | safetensors BFP8 para Tensix | apache-2.0 | Incluida en el mismo repositorio |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento frente a alternativas de la misma categoría; la comparación disponible se limita a la fidelidad de cuantización (KL media) entre las variantes BFP4 y BFP8 de este mismo modelo.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible: KL media de 0,03407 frente a BF16, unas 38 veces superior a la de BFP8 (0,00089); conviene validar la calidad en la tarea concreta antes de producción.
- El recuento de parámetros (30B) no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de memoria.
- No se declaran idiomas oficialmente soportados; la evaluación de cuantización solo cubre inglés y coreano, por lo que el comportamiento en castellano no está documentado.
- No hay datos publicados de benchmarks de tareas (razonamiento, código, matemáticas), sesgos conocidos ni tasas de alucinación.
- La licencia es apache-2.0, pero el modelo base incluye un `USAGE_POLICY.md` adicional que debe revisarse antes de uso comercial.
- El despliegue está atado a hardware Tenstorrent Tensix y a TT-Metal v0.81.1; no se documenta soporte para GPU, vLLM, llama.cpp u otros runners.
- La carga requiere transformers 5.x y la clase `AutoModelForImageTextToText` (o `MuseGlimmerForConditionalGeneration`), no `AutoModelForCausalLM`; usar versiones anteriores o la clase equivocada provoca fallos.
- El repositorio es grande (109,9 GB); descargar la carpeta completa cuando solo se necesita una cuantización consume espacio innecesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Paper (arXiv:2610.24628): https://arxiv.org/abs/2610.24628
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
