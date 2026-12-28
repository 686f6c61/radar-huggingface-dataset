# Xylolabs/gemma-4-26B-A4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Repositorio de pesos empaquetados para hardware Tenstorrent Tensix del modelo Google Gemma 4 26B-A4B en su variante QAT (`q4_0-unquantized`), publicado por Xylolabs. No es un modelo nuevo: es una reformateo de los pesos del modelo base en formatos de bloque de coma flotante (`bfloat4_b`, `bfloat8_b`) optimizados para el stack de Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`), con el fin de ejecutarlo sobre chips Blackhole y Wormhole mediante el runtime propietario `tensix-runner`.

La ficha de model card es documentada por el propio autor y la model card describe dos subconjuntos de pesos: una carpeta BFP4-mlp (MLP y expertos enrutados en `bfloat4_b`, atención en `bfloat8_b`) de 18,481 GB empaquetados y una carpeta BFP8 (atención, MLP y expertos en `bfloat8_b`) de 30,168 GB. El repo completo ocupa 44,5 GB. El modelo conserva la capacidad multimodal de imagen-a-texto del modelo base, con los pesos de visión mantenidos en BF16.

Su relevancia radica en que demuestra inferencia de un modelo MoE de 26B (A4B activos) sobre aceleradores de IA no GPU, con mediciones de throughput en una, dos y cuatro chips Blackhole y cuantización QAT diseñada para minimizar la pérdida de calidad frente al modelo original en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (según el nombre del modelo base: 26B parámetros totales, A4B activos); versión empaquetada en block-floating-point (BFP4/BFP8) para Tenstorrent Tensix |
| Parámetros totales | 26B (según nomenclatura del modelo base `gemma-4-26B-A4B-it-qat-q4_0-unquantized`) |
| Parámetros activos | ~4B (variante A4B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (la model card cita una caché de 32K para el cálculo de memoria) |
| Tipos de cuantización | `bfloat4_b` (MLP y expertos enrutados en la carpeta BFP4-mlp), `bfloat8_b` (atención en BFP4-mlp, y atención+MLP+expertos en BFP8); router, escalas, embeddings, normas y visión en BF16; pesos del modelo base QAT `q4_0` |
| Idiomas soportados | No disponible en la información proporcionada (los benchmarks internos cubren 8.048 posiciones de chat en inglés y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base; cambios documentados en NOTICE) |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp4-mlp-packed/` y `bfp8-packed/` (pipeline image-text-to-text; biblioteca transformers, ejecución con tensix-runner) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`: un transformer con mezcla de expertos (MoE) de 26B parámetros totales y 4B activos aproximadamente, sometido a QAT (Quantization-Aware Training) por Google con cuantización `q4_0`. Xylolabs no entrena ni afina el modelo; toma los pesos del base y los reempaqueta a formatos block-floating-point específicos de la microarquitectura Tensix de Tenstorrent: `bfloat4_b` para las capas MLP y los expertos enrutados (carpeta BFP4-mlp), y `bfloat8_b` para la atención (y para MLP/expertos en la carpeta BFP8). Router, escalas, embeddings, normas y torre de visión se conservan en BF16.

El entrenamiento, los datos exactos (tokens, composición del dataset, RLHF/DPO) y las innovaciones del modelo base no están documentados en la información proporcionada. Sí se documentan métricas de la cuantización resultante: la variante BFP4-mlp alcanza un KL medio de 0,06233 y un top-1 del 90,87% frente al modelo en BF16, y la variante BFP8 un KL medio de 0,00567 y un top-1 del 97,39%, evaluadas sobre 8.048 posiciones de chat en inglés y coreano (detalles en BENCHMARKS.md del repo). El rendimiento funcional sobre Blackhole `p300c` reporta PCC ≥ 0,999935 en las capas 0, 15 y 29, y coincidencia de decodificación greedy de 32/32 con Transformers en 1, 2 y 4 chips, con `ttnn 0.83.0`, decodificación de texto con trace y MTP desactivado.

## Capacidades

- Generación de texto instructivo (el sufijo `-it` del base indica fine-tuning de instrucciones).
- Razonamiento y conversación multiturno mediante etiquetas think del base (no documentadas en la información proporcionada más allá del tag `-it`).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`; soporte de `--image` en `tensix-runner`).
- Generación de código, matemáticas y conocimiento general: no detalladas en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: parcialmente evidenciadas por los benchmarks internos en inglés y coreano; el listado oficial de idiomas no está disponible.
- Ejecución nativa en hardware Tenstorrent (Blackhole, Wormhole) vía `ttnn` y `tt-metal`.
- Dos niveles de cuantización seleccionables: BFP4-mlp (menor huella, cabe en un chip) y BFP8 (mayor fidelidad, requiere dos chips para contexto de 32K).

## Casos de uso

- **Inferencia local en aceleradores Tenstorrent**: ejecutar Gemma 4 26B-A4B sobre una TT-QuietBox 2 o un Blackhole `p300c` de 32 GB sin depender de GPU NVIDIA/AMD. La carpeta BFP4-mlp ocupa 25,9 GB con caché de 32K y cabe en un único chip.
- **Servicios de chat privados con datos sensibles**: al desplegarse en hardware propio sin salida a la nube, es adecuado para atención al cliente o asistencia interna en entornos regulados que exigen soberanía del dato.
- **Asistentes con entrada de imagen**: al conservar la torre de visión en BF16 y soportar `--image` en el runtime, permite flujos de descripción de capturas, extracción de texto de documentos o asistencia visual en entornos de borde.
- **Prototipado de pipelines multimodales e instructivos en I+D**: útil para investigadores que validan modelos MoE instructivos en hardware no GPU y comparan su comportamiento frente a GPUs.
- **Banco de pruebas de cuantización QAT**: los dos niveles empaquetados (BFP4-mlp y BFP8) con métricas KL y top-1 publicadas permiten estudiar efectos de cuantización block-floating-point sobre la calidad del modelo.
- **Atención al cliente automatizada en inglés/coreano**: los benchmarks internos cubren ambos idiomas; el modelo puede gestionar conversaciones multiturno con el contexto de 32K documentado en las mediciones de caché.
- **Integración en plataformas de servicios MI300/ethernet fabric**: el soporte TP4 con `FABRIC_1D_RING` permite escalar a cuatro chips, útil para despliegues de mayor concurrencia en racks Tenstorrent.

## Benchmarks y rendimiento

Evaluación de calidad de la cuantización frente al modelo en BF16 (8.048 posiciones de chat en inglés y coreano):

| Variante | Formato | Tamaño empaquetado (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| Xylolabs BFP4-mlp | MLP/expertos `bfloat4_b`, atención `bfloat8_b`, resto BF16 | 18,481 | 0,06233 | 90,87 |
| Xylolabs BFP8 | Atención, MLP y expertos `bfloat8_b`, resto BF16 | 30,168 | 0,00567 | 97,39 |

Rendimiento en Tenstorrent Blackhole `p300c` (180 W, batch 1, decodificación de texto con trace, MTP off, `ttnn 0.83.0`):

| Variante | Chips | pp512 | tg128 d0 | tg128 d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-mlp-packed/` | 1 | 2.323,85 | 80,96 | 73,83 | 88,35 | 63,3 | 0,716 |
| `bfp4-mlp-packed/` | 2 | 2.957,32 | 105,46 | 98,88 | 116,52 | 115,1 | 0,988 |
| `bfp4-mlp-packed/` | 4 | 3.211,33 | 102,83 | 98,01 | 116,97 | 197,3 | 1,687 |
| `bfp8-packed/` | 2 | 2.669,18 | 93,47 | 88,12 | 101,91 | 119,7 | 1,174 |
| `bfp8-packed/` | 4 | 3.009,82 | 96,13 | 91,19 | 108,67 | 206,3 | 1,899 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria del acelerador**: un chip Blackhole tiene 32 GB. Con la caché de un contexto de 32K (7,4 GB), `bfp8-packed/` consume 37,5 GB y necesita al menos dos chips; `bfp4-mlp-packed/` consume 25,9 GB y cabe en un único chip.
- **GPU**: no aplica — los pesos están empaquetados para Tensix (`bfloat4_b`, `bfloat8_b`, formato propietario block-floating-point) y se ejecutan mediante `tensix-runner`, `tt-metal`, `ttnn` y `tt-forge`, no en CUDA/ROCm.
- **Hardware recomendado**: Tenstorrent Blackhole `p300c` en configuraciones de 1, 2 o 4 chips (TT-QuietBox 2); el stack menciona Wormhole como familia Tenstorrent soportada.
- **Consumo y eficiencia**: 63,3 W y 0,716 J/tok en 1 chip con BFP4-mlp; 197,3 W y 1,687 J/tok en 4 chips con BFP4-mlp; 206,3 W y 1,899 J/tok en 4 chips con BFP8.
- **Throughput**: entre 88,35 y 116,97 tokens/s steady según configuración de chips y cuantización (ver tabla de benchmarks). Latencia no disponible explícitamente.
- **Opciones de despliegue**: `tensix-runner` (v0.4.0 o superior), `tt-metal`, `ttnn 0.83.0`, `tt-forge`; núcleos desde `XylolabsInc/tensix-kernels` (rama v0.4.0). La primera ejecución compila los kernels y tarda más. No aplica la ejecución estándar por transformer pipelines en GPU sin descomprimir antes a BF16 con `tensix_bfp.packed unpack` (proyecto `tensix-bfp-gptq`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización/formato | Calidad de cuantización | Licencia | Hardware |
|---|---|---|---|---|---|---|
| **Xylolabs BFP4-mlp (esta ficha)** | 26B (A4B MoE) | 32K documentado en caché | `bfloat4_b`/`bfloat8_b` Tensix | KL 0,06233 · Top-1 90,87% | Apache 2.0 | Tenstorrent Blackhole (1 chip suficiente) |
| **Xylolabs BFP8 (misma familia)** | 26B (A4B MoE) | 32K documentado en caché | `bfloat8_b` Tensix | KL 0,00567 · Top-1 97,39% | Apache 2.0 | Tenstorrent Blackhole (≥2 chips para 32K) |
| `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` (modelo base) | 26B (A4B MoE) | No disponible en la información | QAT `q4_0` sin empaquetar, safetensors | Referencia BF16 | Apache 2.0 | GPU/servidor convencional |
| Otros modelos comparables de 26B MoE | No disponible en la información proporcionada | — | — | — | — | — |

## Limitaciones y advertencias

- Los pesos BFP4/BFP8 son específicos de la microarquitectura Tensix y del runtime `tensix-runner`; no son intercambiables con otros ecosistemas sin descomprimir a BF16 con `tensix_bfp.packed unpack`.
- La cuantización BFP4-mlp pierde notablemente fidelidad (top-1 90,87% frente al 97,39% de BFP8), lo que puede degradar tareas sensibles a la precisión del razonamiento o del código.
- La variante BFP8 requiere dos chips Blackhole con la caché de 32K, no cabe en uno; planificar el presupuesto de memoria y el fabric TP4 con antelación.
- No se documentan sesgos, tasas de alucinación ni el listado oficial de idiomas soportados; el uso en producción en idiomas distintos de inglés y coreano debe validarse empíricamente.
- La licencia Apache 2.0 la hereda del modelo base, pero Xylolabs publica sus propios cambios en NOTICE; revisar los términos aplicables a productos derivados.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repo tiene 44,5 GB, mayor que el uso de inferencia por variante; descargar selectivamente con `--include "bfp4-mlp-packed/*"` o `"bfp8-packed/*"` según la configuración objetivo.
- La primera ejecución compila los kernels de `tensix-kernels` (v0.4.0), lo que añade una latencia inicial significativa; no es un fallo, pero debe contemplarse en entornos CI y despliegues automatizados.
- Los benchmarks publicados se limitan a inglés y coreano (8.048 posiciones) y a Blackhole `p300c` con `ttnn 0.83.0`; otras configuraciones de hardware o versiones de `ttnn` no están validadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Run guide (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-qat-q4_0-unquantized-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Núcleos Tensix: https://github.com/XylolabsInc/tensix-kernels (rama v0.4.0)
- Librería de empaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (referenciado en la model card): BENCHMARKS.md dentro del repo
- Cambios de licencia (referenciado en la model card): NOTICE dentro del repo
