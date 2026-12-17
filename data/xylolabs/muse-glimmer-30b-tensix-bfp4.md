# Xylolabs/Muse-Glimmer-30B-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tensix-BFP4 es una cuantización de bloques en coma flotante (block floating point, BFP4) del modelo multimodal `meta-models/Muse-Glimmer-30B`, publicada por Xylolabs para ejecutarse sobre aceleradores NPU Tenstorrent Tensix (Wormhole y Blackhole). El repositorio distribuye pesos empaquetados en formato tile-packed `bfloat4_b` para las capas de atención y MLP, manteniendo el resto en bf16, con un tamaño empaquetado de 23,409 GB frente a los 50,1 GB del repositorio completo.

El modelo base es un modelo de 30.000 millones de parámetros con pipeline `image-text-to-text`, es decir, acepta entradas de imagen y texto y genera texto. La cuantización BFP4 reporta una divergencia KL media de 0,03407 frente a BF16 sobre 15.880 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), lo que permite ejecutar un modelo de 30B en hardware Tensix con un presupuesto de memoria notablemente reducido.

Su relevancia radica en que ofrece una ruta de despliegue de un modelo multimodal grande sobre silicio no-GPU (NPUs Tenstorrent) mediante el stack `tt-metal`/`ttnn`/`tt-forge`, con integración nativa en `transformers` 5.x a través de `AutoModelForImageTextToText` y sin código remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no especificados en la información proporcionada) |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atención y MLP, resto bf16) y BFP8 (`bfloat8_b` en atención y MLP, resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles (tile-packed), carpetas `bfp4-packed/` y `bfp8-packed/`; conversión a rejilla BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `meta-models/Muse-Glimmer-30B` (tipo de transformer, mecanismo de atención, número de capas, dimensión oculta ni datos de entrenamiento). Lo que sí se documenta es el proceso de cuantización aplicado por Xylolabs: las capas de atención y MLP se convierten a formato de bloque en coma flotante `bfloat4_b` o `bfloat8_b`, mientras que el resto de los pesos permanece en bf16. Los pesos se almacenan empaquetados en tiles para su consumo directo por el stack `ttnn` de Tenstorrent, y existe una utilidad (`tensix_bfp.packed unpack`) para desempaquetarlos a una rejilla BF16 compatible con Transformers.

La evaluación de la cuantización se realizó midiendo la divergencia KL media frente al modelo en BF16 sobre 15.880 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat. Los resultados reportados son 0,03407 para BFP4 y 0,00089 para BFP8. No se indica si el modelo base recibió RLHF, DPO u otro tipo de ajuste, ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto condicionada por imagen y texto (pipeline `image-text-to-text`).
- Procesamiento multimodal: entrada de imágenes junto con prompts textuales.
- Integración nativa en `transformers` 5.x mediante `AutoModelForImageTextToText` o `MuseGlimmerForConditionalGeneration` (no `AutoModelForCausalLM`), sin código remoto.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) a través de `tt-metal`, `ttnn` y `tt-forge`.
- Soporte de plantilla de chat (la evaluación KL incluye posiciones dentro del chat template).
- Soporte multilingüe: la evaluación cubre inglés y coreano; el conjunto completo de idiomas soportados no está disponible.
- Soporte de tool calling, agentes, modo de razonamiento o visión avanzada: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal sobre NPUs Tenstorrent: despliegue de un modelo de 30B en aceleradores Wormhole o Blackhole usando los pesos `bfp4-packed/`, reduciendo el espacio de pesos a 23,409 GB y evitando depender de GPUs.
- Servicio de descripción y análisis de imágenes: el pipeline `image-text-to-text` permite generar descripciones, resúmenes o respuestas a preguntas sobre imágenes en aplicaciones de catálogo, accesibilidad o moderación de contenido.
- Evaluación de cuantización en producción: comparar BFP4 (KL 0,03407) frente a BFP8 (KL 0,00089) para decidir el equilibrio entre huella de memoria y fidelidad respecto a BF16 en un despliegue concreto.
- Investigación en formatos de bloque en coma flotante: el repositorio sirve como referencia reproducible para estudiar el impacto de `bfloat4_b` y `bfloat8_b` en capas de atención y MLP de un modelo de 30B.
- Integración en pipelines de Transformers: desempaquetar los pesos a rejilla BF16 con `tensix_bfp.packed unpack` y cargarlos con `AutoModelForImageTextToText` en flujos existentes de Hugging Face.
- Demo y validación en CI de `tt-metal`: el repositorio incluye instrucciones para ejecutar `models/demos/muse_glimmer_30b/demo/text_demo.py` con configuraciones como `dp1-tp4-b1-greedy`, útil para pruebas de regresión del stack Tensix.
- Despliegue con presupuesto de memoria restringido: la variante BFP4 empaquetada (23,409 GB) frente a la BFP8 (35,991 GB) permite ajustar el modelo a la capacidad de memoria disponible en cada configuración de NPU.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 23,409 | 35,991 |
| KL media frente a BF16 | 0,03407 | 0,00089 |

La evaluación KL se realizó sobre 15.880 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y dentro de la plantilla de chat. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole). No está pensado para GPUs convencionales en su formato empaquetado.
- Memoria: los pesos BFP4 empaquetados ocupan 23,409 GB y los BFP8 35,991 GB; el repositorio completo mide 50,1 GB. La VRAM equivalente no está disponible porque el destino es memoria de NPU Tensix.
- GPU consumer: no aplica en formato tile-packed; para ejecutar en GPU sería necesario desempaquetar a BF16 con `tensix_bfp.packed unpack`, lo que implicaría el tamaño completo de un modelo de 30B en BF16.
- Stack de despliegue: `tt-metal` v0.81.1 o superior (ver `INSTALLING.md`), `ttnn`, `tt-forge`, y `transformers` 5.22.1 o superior para prompts solo de texto.
- Variables de entorno relevantes: `MESH_DEVICE`, `HF_MODEL`, `TT_CACHE_PATH`, `WEIGHTS_DIR`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-30B-Tensix-BFP4 | 30B | no disponible | BFP4 / BFP8 (Tensix) | Apache 2.0 | Hugging Face, 100 descargas |
| meta-models/Muse-Glimmer-30B (base) | 30B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Muse-Glimmer-30B-Tensix-BFP8 | 30B | no disponible | BFP8 (Tensix) | Apache 2.0 | misma familia de repositorios |

No se dispone de datos de rendimiento de benchmarks para establecer comparaciones cuantitativas con otros modelos de la misma categoría; la única comparación documentada es la divergencia KL frente a BF16 dentro de la propia familia de cuantizaciones.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,03407 frente a BF16, notablemente superior a la de BFP8 (0,00089); en tareas sensibles a la fidelidad puede ser preferible BFP8.
- Los pesos están empaquetados en tiles para Tensix; no son cargables directamente por Transformers sin desempaquetar a BF16, lo que multiplica el espacio en disco y memoria.
- Requiere `transformers` 5.22.1 o superior para prompts solo de texto y cargar mediante `AutoModelForImageTextToText` o `MuseGlimmerForConditionalGeneration`, no `AutoModelForCausalLM`.
- Requiere `tt-metal` v0.81.1 o superior y definir `MESH_DEVICE` antes de ejecutar la demo.
- La evaluación de la cuantización solo cubre inglés y coreano; no hay datos sobre el resto de idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación, longitud de contexto efectiva ni comportamiento en producción del modelo base.
- La licencia Apache 2.0 incluye un `USAGE_POLICY.md` adicional que debe revisarse antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parámetros de 30B proviene del nombre del modelo y no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: `./BENCHMARKS.md` (referenciado en la model card)
- Documentación de instalación de `tt-metal`: `INSTALLING.md` del repositorio `tt-metal` (referenciado en la model card)
