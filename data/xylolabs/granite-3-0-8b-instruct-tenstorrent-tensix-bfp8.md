# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen
`granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8` es una cuantización en formato block floating point (`bfloat8_b` y `bfloat4_b`) del modelo `ibm-granite/granite-3.0-8b-instruct` de IBM, preparada por Xylolabs para NPUs de Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: los pesos base son los de Granite 3.0 Instruct de 8.000 millones de parámetros y las modificaciones afectan únicamente a la representación numérica de atención y MLP.

El objetivo es ejecutar un LLM de 8B en aceleradores de Tenstorrent con pérdida mínima de calidad: el paquete `bfp8-packed/` ocupa 9,277 GB empaquetado y presenta un KL medio de 0,00120 sobre posiciones de texto en inglés y coreano; `bfp4-packed/` baja a 5,292 GB con KL 0,06716. Es relevante para equipos que despliegan inferencia sobre TT-QuietBox 2 con `tensix-runner` y necesitan una alternativa más ligera que BF16 sin salir del ecosistema `ttnn`/`tt-metal`.

La licencia heredada es Apache 2.0 y el repositorio pesa 13,8 GB en total (incluye ambos formatos). La model card advierte de que es un proyecto comunitario independiente, sin afiliación con Tenstorrent.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Granite 3.0 8B Instruct); pesos cuantizados a block floating point (`bfloat8_b` / `bfloat4_b`) en atención y MLP, resto en BF16 |
| Parámetros totales | No disponible (el recuento de parámetros del Hub no está verificado; la model card no lo declara) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed) con block floating point; resto en BF16 |
| Idiomas soportados | No disponible (los checks de KL usan inglés y coreano, no indican cobertura oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/`; desempaquetado a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento
La arquitectura subyacente es el transformer causal de `ibm-granite/granite-3.0-8b-instruct`, sin cambios estructurales. La intervención de Xylolabs es una cuantización post-entrenamiento tipo GPTQ a block floating point: las matrices de atención y de las capas MLP se guardan en `bfloat8_b` o `bfloat4_b`, mientras el resto de tensores permanecen en BF16. Cada bloque comparte un exponente, lo que reduce el almacenamiento manteniendo un rango dinámico controlado, en línea con las operaciones que espera el hardware Tensix.

No se ha realizado entrenamiento adicional: el proceso de cuantización se evalúa por divergencia KL frente al modelo original en 16.248 posiciones de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat. El resultado es KL 0,00120 para el formato de 8 bits y 0,06716 para el de 4 bits. En Blackhole `p300c`, con TP4 y `FABRIC_1D_RING`, el modelo reproduce FP32 en 32 de 32 pasos greedy con PCC mínimo de capa de 0,999976; con 1 y 2 chips coincide con ejecución eager en los mismos 32 pasos.

## Capacidades
- Generación de texto e instrucciones en el formato de chat de Granite 3.0 Instruct.
- Razonamiento y código heredados del modelo base de IBM (las capacidades exactas no se re-evalúan en esta cuantización).
- Cuantización block floating point optimizada para NPU Tensix (Wormhole y Blackhole) mediante `tt-metal`, `ttnn` y `tt-forge`.
- Ejecución multi-chip con tensor parallelism: TP2 y TP4 soportados con `tensix-runner` (TP4 con `FABRIC_1D_RING`).
- Inferencia en dos niveles de precisión (8 y 4 bits) seleccionables según memoria y tolerancia a la degradación.
- Formato compatible con `transformers` en el Hub (pipeline `text-generation`), aunque la ejecución de referencia se hace con `tensix-runner`.
- No hay vision, audio ni tool calling documentados en la información disponible; las etiquetas del Hub no mencionan agentes ni function calling.

## Casos de uso
- Inferencia de bajo consumo en TT-QuietBox 2: el formato `bfp8-packed` mide 28,62 tok/s con un chip y 33,51 tok/s con cuatro, consumiendo entre 68 y 182,5 W; sirve para servir un chat interno con presupuesto eléctrico reducido.
- Despliegue en Blackhole `p300c` con 4 chips: el throughput sostenido de 33,23 tok/s con energía de 5,492 J/tok permite estimar coste por token en entornos de laboratorio o prototipos.
- Sustitución de BF16 en entornos de investigación con NPU Tenstorrent: la coincidencia 32/32 en greedy con FP32 (PCC mínimo 0,999976) permite reproducir trazas de evaluación sin cambios en el pipeline.
- Celda de desarrollo local con un único chip: el modo 1-chip ofrece 28,62 tok/s y 2,372 J/tok, suficiente para prototipar prompts de chat con la plantilla de Granite.
- Alternativa de cuantización a 4 bits para pruebas de memoria: `bfp4-packed` reduce a 5,292 GB empaquetado con KL 0,06716, útil para validar cómo degrada el modelo antes de elegir el formato final.
- Evaluación de precisión de formato numérico: el par de carpetas y sus cifras KL permiten a un equipo medir el trade-off de `bfloat8_b` frente a `bfloat4_b` antes de fijar un despliegue.
- Análisis de coste energético: las tablas de potencia y J/tok permiten comparar 1, 2 y 4 chips y elegir la configuración Óptima para cada carga.
- Inferencia multi-idioma de prueba: aunque la cobertura no está declarada, las métricas se validan con inglés y coreano, lo que da una referencia inicial para prototipos bilingües.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes). Sí se publican métricas de fidelidad de cuantización e inferencia en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de serie, batch 1, decodificación trazada plana, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` del 2026-12-19):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.314,45 | 28,62 | 26,77 | 28,65 | 68,0 | 2,372 |
| `bfp8-packed/` | 2 | 5.310,00 | 30,80 | 28,70 | 30,53 | 100,6 | 3,296 |
| `bfp8-packed/` | 4 | 5.206,97 | 33,51 | 31,05 | 33,23 | 182,5 | 5,492 |

| Carpeta | Formato | Tamaño empaquetado (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP en `bfloat4_b`; resto BF16 | 5,292 | 0,06716 |
| `bfp8-packed/` | Atención y MLP en `bfloat8_b`; resto BF16 | 9,277 | 0,00120 |

El KL se calcula sobre 16.248 posiciones de inglés y coreano (test de WikiText-2, Wikipedia en coreano), en texto plano y con plantilla de chat. No hay datos de rendimiento publicados para `bfp4-packed` ni métricas de calidad del modelo base en esta ficha.

## Requisitos de hardware
- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole (chip Blackhole `p300c`, 180 W TDP). No está pensado para GPU NVIDIA/AMD.
- Memoria: los paquetes empaquetados ocupan 9,277 GB (`bfp8-packed`) y 5,292 GB (`bfp4-packed`); el tamaño total del repositorio es 13,8 GB. Al desempaquetar a BF16 la huella aumenta y se pierde el ahorro, por lo que no debe asumirse que quepa en memoria de chips consumer.
- Configuración medida: un chip rinde 28,62 tok/s en decodificación; dos chips, 30,80 tok/s; cuatro chips, 33,51 tok/s (batch 1, tg128 d=0). La ganancia escala a costa de energía: 2,372, 3,296 y 5,492 J/tok.
- Despliegue: `tensix-runner` v0.2.0 o superior, con `ttnn 0.83.0` y `tt-metal`/`tt-forge`; TP4 usa `FABRIC_1D_RING`. El desempaquetado a BF16 se hace con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Latencia y throughput: disponibles solo para Blackhole `p300c` en las configuraciones indicadas arriba; no hay cifras para Wormhole, para `bfp4-packed` ni para otros lotes.
- No cabe en GPU consumer: no se documenta ruta de ejecución en CUDA ni ROCm.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8` | No disponible (base 8B) | No disponible | 28,62–33,51 tok/s en Blackhole; KL 0,00120 (8b) / 0,06716 (4b) | Apache 2.0 | Hugging Face, ejecución con `tensix-runner` |
| `ibm-granite/granite-3.0-8b-instruct` (base) | 8B (según nombre del modelo) | No disponible | No disponible | Apache 2.0 | Hugging Face, `transformers` |
| `bfp4-packed/` (misma familia) | No disponible | No disponible | No disponible | Apache 2.0 | Incluido en el mismo repositorio |
| Otras cuantizaciones (GGUF/AWQ/GPTQ) del base | No disponible | No disponible | No disponible | Apache 2.0 | No disponible en la información proporcionada |

## Limitaciones y advertencias
- La cuantización introduce degradación medible: el KL medio pasa de 0,00120 (`bfloat8_b`) a 0,06716 (`bfloat4_b`), unas 56 veces mayor; para tareas sensibles conviene `bfp8-packed`.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) ni evaluación de seguridad en esta model card; no debe asumirse el rendimiento del modelo base.
- Cobertura lingüística no declarada: las métricas KL solo cubren inglés y coreano.
- Longitud de contexto no disponible en la información proporcionada; no debe inferirse del nombre del modelo base.
- Solo está validado en NPU Tenstorrent Tensix (Wormhole y Blackhole); no se documenta compatibilidad práctica con GPU ni con `llama.cpp`/`vLLM`.
- El formato empaquetado requiere herramientas específicas (`tensix-runner` v0.2.0+, `tensix_bfp`); no es cargable directamente en un stack estándar sin desempaquetar a BF16.
- La model card advierte de que es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a la empresa.
- El recuento de parámetros del Hub no está verificado; no se deben inferir VRAM cifras a partir de él.
- Riesgo de alucinación y sesgos inherentes al modelo base: no disponible en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio del modelo
