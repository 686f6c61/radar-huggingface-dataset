# Xylolabs/Muse-Glimmer-30B-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tensix-BFP4 es una cuantización en bloque de punto flotante (block floating point, BFP4) del modelo multimodal meta-models/Muse-Glimmer-30B, publicada por Xylolabs y empaquetada específicamente para NPUs Tenstorrent Tensix (Wormhole y Blackhole). El modelo base tiene un pipeline image-text-to-text, por lo que acepta entradas de imagen y texto y genera texto; esta variante cuantizada conserva esa modalidad con pesos en formato `bfloat4_b` para las capas de atención y MLP, manteniendo el resto en `bf16`.

El interés de esta ficha radica en que no es un checkpoint para GPU convencional, sino un artefacto con pesos empaquetados en tiles (`bfp4-packed/`) pensado para ejecutarse con el stack `tt-metal`/`ttnn`/`tt-forge` de Tenstorrent a través de `tensix-runner`. La cuantización reduce el tamaño empaquetado a 23,409 GB frente a 35,991 GB de la variante BFP8, con una divergencia media de KL de 0,03407 respecto a BF16, lo que permite ejecutar un modelo de 30B en un TT-QuietBox 2 de cuatro chips Blackhole.

La relevancia actual es doble: por un lado, ofrece una alternativa de inferencia sobre aceleradores no GPU; por otro, documenta métricas de calidad de cuantización (KL sobre inglés y coreano) y de rendimiento (pp512 y tg128) que permiten evaluar el compromiso precisión/eficiencia antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | no disponible (el identificador indica 30B, pero el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (mencionado para el cálculo de caché: 1,7 GB para un contexto de 32K) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atención y MLP, resto `bf16`); BFP8 (`bfloat8_b` en atención y MLP, resto `bf16`) |
| Idiomas soportados | no disponible de forma oficial; las pruebas de cuantización cubren inglés y coreano |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` del modelo base) |
| Formato de pesos | safetensors empaquetados en tiles (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a rejilla BF16 safetensors para Transformers |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base meta-models/Muse-Glimmer-30B en la documentación proporcionada: no se detalla si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF/DPO. Lo único verificable es que se trata de un modelo multimodal con pipeline `image-text-to-text` y que esta publicación es una cuantización del mismo (`base_model_relation: quantized`), no un entrenamiento nuevo.

La innovación técnica de esta variante es el formato de cuantización en bloque de punto flotante para Tensix: las capas de atención y MLP se almacenan como `bfloat4_b` (o `bfloat8_b` en la variante BFP8), mientras que el resto de pesos permanece en `bf16`. Los pesos se organizan en carpetas empaquetadas por tiles, con un formato por carpeta, y se ejecutan mediante kernels compilados de `tensix-kernels` sobre `tensix-runner`. La calidad de la cuantización se mide con divergencia KL frente a BF16 sobre 15.880 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat: 0,03407 para BFP4 y 0,00089 para BFP8.

## Capacidades

- Generación de texto condicionada por imagen y texto (pipeline image-text-to-text).
- Razonamiento y generación de lenguaje natural en inglés y coreano, según el conjunto de evaluación de cuantización.
- Cuantización selectiva por capas: atención y MLP en BFP4/BFP8, resto en BF16.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tensix-kernels`.
- Desempaquetado a rejilla BF16 safetensors para su uso con Transformers (>= 5.22.1) vía `AutoModelForImageTextToText`.
- Soporte de decodificación trazada (traced decode) en el runner; la decodificación especulativa MTP aparece desactivada en las mediciones publicadas.
- Soporte de tool calling, function calling, agentes y modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal sobre hardware Tenstorrent: desplegar un modelo de 30B image-text-to-text en un TT-QuietBox 2 de cuatro chips Blackhole, donde `bfp4-packed/` ocupa 25,2 GB con caché de 32K y cabe en el presupuesto de memoria de cuatro chips de 32 GB.
- Evaluación de precisión de cuantización en pipelines de investigación: comparar BFP4 y BFP8 frente a BF16 usando la divergencia KL publicada (0,03407 y 0,00089) para decidir el formato según la tolerancia del caso de uso.
- Servicio de chat de baja latencia por token en entornos con restricción energética: con 55 tok/s sostenidos y 4,985 J/tok medidos en cuatro chips Blackhole a 274,2 W, encaja en despliegues donde el coste energético por token es un criterio de selección.
- Procesamiento por lotes de prompts largos: el prefill medido de 2.159,54 tok/s en pp512 permite digerir entradas extensas antes de la generación, útil en tareas de resumen o análisis de documentos con imagen.
- Integración en aplicaciones de descripción y análisis de imágenes: al mantener el pipeline image-text-to-text del modelo base, puede recibir una imagen y un prompt textual y devolver una respuesta en lenguaje natural.
- Prototipado con Transformers en GPU: desempaquetar `bfp4-packed/` a una rejilla BF16 safetensors y cargarla con `AutoModelForImageTextToText` para validar el comportamiento antes de portar la carga a Tensix.
- Benchmarking de kernels propios: usar el modelo como carga de trabajo de referencia para medir pp512, tg128 y consumo con `tensix-runner --trace` y comparar versiones de `tensix-kernels`.

## Benchmarks y rendimiento

Calidad de cuantización frente a BF16 (KL media sobre 15.880 posiciones de inglés y coreano, texto plano y plantilla de chat):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 23,409 | 0,03407 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 35,991 | 0,00089 |

Rendimiento medido en cuatro chips Blackhole `p300c` (límite de 180 W TDP, `FABRIC_1D_RING`), batch 1, decodificación trazada sin MTP:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 4 | 2.159,54 | 51,01 | 49,92 | 55,00 | 274,2 | 4,985 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: `bfp4-packed/` ocupa 23,409 GB empaquetado y 25,2 GB con caché de contexto de 32K; `bfp8-packed/` ocupa 35,991 GB y 37,7 GB con la misma caché.
- Chips Tenstorrent: un Blackhole tiene 32 GB, por lo que `bfp8-packed/` requiere al menos dos chips y `bfp4-packed/` se ejecutó en cuatro chips (TT-QuietBox 2).
- GPU convencionales: no aplica de forma nativa; el artefacto está empaquetado para Tensix. Para uso en GPU hay que desempaquetar a rejilla BF16 safetensors, lo que implica requisitos de memoria propios de un modelo de 30B en BF16 (no detallados en la información disponible).
- Despliegue: `tensix-runner` (v0.4.0 o superior) con `tensix-kernels` y el stack `tt-metal`/`ttnn`/`tt-forge`; en Transformers >= 5.22.1 mediante `AutoModelForImageTextToText` tras desempaquetar.
- Latencia y throughput: 2.159,54 tok/s en pp512, 51,01 tok/s en tg128 con distancia 0, 49,92 tok/s con distancia 4096 y 55,00 tok/s sostenidos, con 4,985 J/tok y 274,2 W en el conjunto de cuatro chips.
- La primera ejecución compila los kernels y tarda más que las siguientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tensix-BFP4 (este) | no disponible (ID indica 30B, sin verificar) | 32K | BFP4 empaquetado en tiles | Apache 2.0 | Hugging Face, 18 descargas |
| Muse-Glimmer-30B-Tensix-BFP8 | no disponible (ID indica 30B, sin verificar) | 32K | BFP8 empaquetado en tiles | Apache 2.0 | misma publicación, carpeta `bfp8-packed/` |
| meta-models/Muse-Glimmer-30B (base) | no disponible (ID indica 30B, sin verificar) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoría; la única comparación cuantitativa publicada es la divergencia KL de BFP4 y BFP8 frente a BF16 del propio modelo base.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del identificador del repositorio.
- La cuantización BFP4 introduce una divergencia media de KL de 0,03407 frente a BF16, unas 38 veces mayor que la de BFP8 (0,00089); para tareas sensibles a la precisión conviene evaluar BFP8.
- La evaluación de calidad de cuantización solo cubre inglés y coreano; no hay datos para otros idiomas, incluido el español.
- El artefacto está empaquetado para Tensix y no es directamente cargable en GPUs sin desempaquetar a BF16, lo que anula la ventaja de tamaño.
- El tamaño del repositorio es de 50,1 GB, muy superior al de una sola carpeta empaquetada, por lo que la descarga selectiva (`--include`) es necesaria en la práctica.
- No se han publicado detalles de arquitectura, datos de entrenamiento ni fases de alineación del modelo base, lo que limita la evaluación de sesgos y de riesgo de alucinación.
- Las mediciones de rendimiento corresponden a un entorno concreto (cuatro Blackhole `p300c`, 180 W TDP, batch 1, MTP desactivado) y no son extrapolables a otras configuraciones.
- La licencia Apache 2.0 va acompañada de un `USAGE_POLICY.md` del modelo base cuyas restricciones concretas no se detallan en la información disponible; deben revisarse antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El modelo se publica con muy poca tracción (18 descargas, 0 likes), por lo que el soporte y la validación comunitaria son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` en la model card del repositorio
- Licencia y política de uso: `LICENSE` y `USAGE_POLICY.md` en la model card del repositorio
