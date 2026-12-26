# Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4

## Resumen

Arete-27B-Tenstorrent-Tensix-BFP4 es una cuantización en bloques (block floating point) de NousResearch/Arete-27B, un ajuste fino supervisado de Qwen/Qwen3.8-27B, empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). La publicación corre a cargo de Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, que distribuye los pesos como "tiles" Tensix empaquetados con una precisión por carpeta.

El modelo resuelve un problema de despliegue: ejecutar un LLM de 27B en aceleradores Tensix con formatos `bfloat4_b` y `bfloat8_b` soportados nativamente por TT-NN, en lugar de BFP16. El repo incluye dos variantes: `bfp4-packed` (18,572 GB empaquetados, KL media 0,02909 frente a BF16) y `bfp8-packed` (31,927 GB, KL media 0,00071), medidas sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat.

Es relevante porque demuestra inferencia de un modelo de 27B con decodificación a 21-53 tok/s en Blackhole p300c y con generación codiciosa de 32 tokens idéntica a transformers (32/32, PCC por capa >= 0,999975), lo que valida la fidelidad numérica del pipeline de cuantización BFP para GPGPTQ sobre Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B; la model card menciona atención, DeltaNet y MLP como bloques cuantizados) |
| Parametros totales | no disponible (el nombre del modelo indica 27B, pero el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (atención, DeltaNet y MLP) en `bfp4-packed`; `bfloat8_b` (atención, DeltaNet y MLP) en `bfp8-packed`; LM head en `bfloat8_b` en ambas; resto en `bf16`; block floating point (BFP) |
| Idiomas soportados | no disponible (las evaluaciones KL cubren WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 (modelo base Apache 2.0; modificaciones anotadas en NOTICE) |
| Formato de pesos | safetensors empaquetados como tiles Tensix, con subcarpetas `bfp4-packed/` y `bfp8-packed/` |

## Arquitectura y entrenamiento

No se dispone de detalles de entrenamiento del modelo original en la información proporcionada. Se sabe que NousResearch/Arete-27B es un ajuste fino supervisado de Qwen/Qwen3.8-27B, y que la model card identifica atención, DeltaNet y MLP como los bloques sometidos a cuantización, lo que indica una arquitectura híbrida con capas DeltaNet (atención lineal con estado recurrente) junto a atención estándar.

La innovación técnica de esta publicación está en el pipeline de cuantización: Xylolabs aplica block floating point con GPTQ a los pesos y los empaqueta en el layout de tiles que espera el runtime de Tenstorrent (TT-NN / tt-metal vía `tensix-runner` y `tensix-kernels`). Se reportan métricas de fidelidad frente a BF16 (KL media de 0,02909 para BFP4 y 0,00071 para BFP8) y se documenta que la decodificación codiciosa de 32 tokens coincide con transformers en todos los casos, lo que sugiere una preservación numérica del comportamiento del modelo base. No se mencionan datos de RLHF/DPO ni composición del dataset.

## Capacidades

- Generación de texto en modo completado y con plantilla de chat (la evaluación KL incluye ambos formatos).
- Inferencia cuantizada en NPU Tensix en formato block floating point nativo (`bfloat4_b`, `bfloat8_b`).
- Ejecución multi-chip con reparto de tensor paralelo documentado para 1, 2 y 4 chips Blackhole.
- Desempaquetado a BF16 mediante `tensix-bfp-gptq` para verificación o ejecución alternativa.
- Uso a través de `tensix-runner` con kernels externos (`tensix-kernels`).
- Razonamiento, código, matemáticas, tool calling, capacidades de agente y datos de contexto específicos: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue on-premise en hardware Tenstorrent: ejecutar un LLM de 27B en un TT-QuietBox 2 con 1, 2 o 4 chips Blackhole sin GPU NVIDIA, aprovechando el formato BFP nativo de Tensix.
- Servicio de chat con plantilla de chat: la evaluación KL confirma coherencia numérica en modo conversacional con plantilla, por lo que puede usarse como backend de chat en aplicaciones internas.
- Inferencia con restricción energética: en BFP4 con un chip Blackhole el consumo medido es de 84,9 W a 21,91 tok/s sostenidos, útil en entornos donde la eficiencia energética manda.
- Escalado horizontal de throughput: pasar de 1 a 2 o 4 chips eleva la decodificación de 21,09 a 31,90 y 49,41 tok/s (d128), y el prefill de 1.019 a 1.601 y 2.176 tok/s.
- Verificación de exactitud en pipelines de cuantización: el desempacado a BF16 permite comparar con el modelo base en entornos x86 o GPU antes de productionizar en Tensix.
- Investigación en block floating point: el par BFP4/BFP8 con KL medido sirve para estudiar el compromiso entre tamaño (18,57 GB frente a 31,93 GB empaquetados) y degradación numérica.
- Generación batch de baja latencia en contextos largos: la métrica d4096 muestra apenas 0,5 tok/s de caída respecto a d128 en 4 chips (48,67 frente a 49,41 tok/s), lo que la hace adecuada para resúmenes con contexto largo.
- Integración mediante agentes de codificación: la model card incluye un "slowstart" orientado a agentes que ejecutan `tensix-runner` sobre el repo descargado con `hf download`.

## Benchmarks y rendimiento

Rendimiento de inferencia en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W de placa, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| bfp4-packed | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| bfp4-packed | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| bfp8-packed | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| bfp8-packed | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

Fidelidad frente a BF16:

| Carpeta | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| bfp4-packed | 18,572 | 0,02909 |
| bfp8-packed | 31,927 | 0,00071 |

La KL se calcula sobre 16.240 posiciones entre WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole, con TT-NN 0.83.0 como runtime de referencia.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c (límite de placa 180 W).
- VRAM: no aplicable en su forma habitual; el modelo se ejecuta en memoria de la NPU. El repo ocupa 47,0 GB y las carpetas empaquetadas pesan 18,572 GB (BFP4) y 31,927 GB (BFP8).
- No cabe en GPU de consumo mediante los artefactos publicados (formato Tensix empaquetado); para consumidor habría que recurrir al modelo base y desempacar a BF16 con `tensix-bfp-gptq`, aunque los requisitos de esa ruta no están documentados.
- Opciones de despliegue: `tensix-runner` (GitHub XylolabsInc/tensix-runner) con `tensix-kernels`; descarga con `hf download`; desempacado con `python -m tensix_bfp.packed unpack`.
- Latencia y throughput: ver tabla de benchmarks. El rendimiento de BFP4 en 4 chips (52,75 tok/s sostenidos) es aproximadamente 2,5 veces el de 1 chip (21,91 tok/s), con reducción de la eficiencia energética (3,877 frente a 4,971 J/tok).
- vLLM, llama.cpp, Ollama y TGI: no soportados según la información disponible, al estar empaquetados como tiles Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4 | 27B (no verificado) | no disponible | Tiles Tensix BFP4/BFP8 | 21-53 tok/s decode en Blackhole | Apache 2.0 | HF, 26 descargas |
| NousResearch/Arete-27B | 27B | no disponible | Safetensors BF16 | no disponible | Apache 2.0 | HF |
| Qwen/Qwen3.8-27B | 27B | no disponible | Safetensors BF16 | no disponible | Apache 2.0 | HF |

El valor diferencial de la versión de Xylolabs frente a las alternativas no es el rendimiento del modelo en benchmarks genéricos, que no se reportan, sino el funcionamiento sobre hardware Tensix con una fidelidad KL documentada. Las cifras de throughput no son comparables con las de GPU porque se han medido en Blackhole p300c a 180 W.

## Limitaciones y advertencias

- Solo ejecutable en hardware Tenstorrent Tensix; no es un checkpoint utilizable directamente en GPU, CPU o runtimes estándar de transformers pese a llevar la etiqueta `transformers`.
- El repositorio ocupa 47,0 GB y las carpetas son selectivas: hay que descargar `bfp4-packed/*` o `bfp8-packed/*` explícitamente.
- La cuantización BFP4 introduce degradación numérica perceptible (KL media 0,02909 sobre 16.240 posiciones); BFP8 reduce esa cifra a 0,00071 a cambio de casi duplicar el tamaño.
- Los datos de idiomas no están publicados; las pruebas de KL solo cubren inglés (WikiText-2) y coreano, por lo que el comportamiento en castellano no está verificado.
- La longitud de contexto no se declara en la model card; debe consultarse la del modelo base antes de diseñar aplicaciones con contexto largo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero las modificaciones deben reflejarse en NOTICE como indica el autor.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Los kernels y el runtime (`tensix-runner`, `tensix-kernels`) se referencian como repositorios externos con fechas de código de diciembre de 2026; versiones distintas pueden alterar los resultados.
- El modelo es una cuantización de NousResearch/Arete-27B, ajuste supervisado de Qwen/Qwen3.8-27B: hereda las limitaciones y sesgos de la cadena base, que no se detallan aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/arete-27b-tenstorrent-tensix/
- Variante con nombre distinto en el repo: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4 (la model card cita https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix en el quickstart)
