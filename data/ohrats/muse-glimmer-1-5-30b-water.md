# OhRats/Muse-Glimmer-1.5-30B-Water

## Resumen

OhRats/Muse-Glimmer-1.5-30B-Water es un conjunto de packs de cuantización de 30.000 millones de parámetros publicados por OhRats sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. El repo está orientado a la tarea `image-text-to-text` y proporciona siete niveles de compresión (`3.0b`, `3.6b`, `3.9b`, `4.0b`, `4.5b`, `5.0b` y `6.0b`), desde 9,9 GiB hasta 24,6 GiB de pesos.

La relevancia de estos packs reside en que reducen el peso en disco de un modelo de 30B hasta unas 2,5 veces sin degradar de forma significativa la distribución de predicción: el pack `6.0b` mantiene un 97,1 % de coincidencia Top-1 con el modelo original y una divergencia KL de 0,007 sobre 2.046 tokens de WikiText-2. El pack `4.0b` (13,1 GiB) logra además un KL de 0,032, mejor que el pack `3.9b` (14,5 GiB, KL 0,036) con menos espacio.

El conjunto se distribuye bajo licencia Apache 2.0, con el runtime propietario Water (biblioteca `water`, `lib_name_name: water` en la model card) como único soporte de ejecución, apto para GPUs NVIDIA y para Apple silicon en el pack de menor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal `image-text-to-text`; arquitectura interna del base no detallada) |
| Parametros totales | 30B (modelo base `meta-models/Muse-Glimmer-1.5-30B`); packs cuantizados entre 3.0b y 6.0b (denominacion de bits efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (ejemplo de ejecución en Mac con `--context 32768`; no se documenta el maximo en GPU) |
| Tipos de cuantizacion | 7 packs Water: `3.0b`, `3.6b`, `3.9b`, `4.0b`, `4.5b`, `5.0b`, `6.0b` (bits efectivos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Water (formato propietario; libreria `water`, tamano total del repo 127,7 GB) |

Detalle de los packs publicados en la model card:

| Quant | Tamano | Top-1 | KL |
|---|---:|---:|---:|
| `3.0b` | 9,9 GiB | 89,1 % | 0,079 |
| `3.6b` | 11,6 GiB | 91,6 % | 0,050 |
| `3.9b` | 14,5 GiB | 92,8 % | 0,036 |
| `4.0b` | 13,1 GiB | 93,3 % | 0,032 |
| `4.5b` | 14,6 GiB | 94,1 % | 0,024 |
| `5.0b` | 21,6 GiB | 94,5 % | 0,016 |
| `6.0b` | 24,6 GiB | 97,1 % | 0,007 |

## Arquitectura y entrenamiento

El modelo es un cuantizado de `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal de tipo `image-text-to-text` de 30.000 millones de parámetros. La model card no detalla la arquitectura interna del modelo base (transformer denso, MoE, híbrido, etc.), ni el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Toda esa información debe considerarse no disponible.

En cuanto a la técnica de cuantización, la model card indica que los packs `3.0b`, `3.6b`, `4.0b` y `4.5b` emplean realimentación de error (error feedback) a partir de las activaciones del propio modelo y empaquetan los embeddings de tokens a 4 bits. Las métricas de fidelidad se midieron sobre 2.046 tokens de WikiText-2, comparando la predicción del siguiente token del pack frente al modelo original (Top-1) y la divergencia KL entre ambas distribuciones (cuanto menor, mejor). El pack `4.0b` ocupa menos espacio que `3.9b` (13,1 GiB frente a 14,5 GiB) con menor KL (0,032 frente a 0,036), lo que sugiere una asignación de bits optimizada en ese nivel.

## Capacidades

- Generación de texto multimodal de imagen a texto (`image-text-to-text`), según el pipeline declarado en Hugging Face.
- Inferencia autoregresiva con predicción del siguiente token fiel al modelo original (Top-1 hasta 97,1 % en el pack `6.0b`).
- Ejecución con decodificación especulativa DFlash-2 (soportada por el runtime Water, hasta 100 tok/s en RTX 3090 con el pack `3.9b`).
- Ventana de contexto configurable; el ejemplo de la model card usa hasta 32.768 tokens en Mac.
- Capacidades de razonamiento, código o matemáticas del modelo base: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, audio o visión adicional: no disponible (solo consta el pipeline `image-text-to-text`).

## Casos de uso

- Inferencia de un modelo de 30B en una RTX 3090 (24 GB): el pack `3.0b` (9,9 GiB de pesos) o `3.6b` (11,6 GiB) permiten ejecutar el modelo completo en memoria de GPU de consumo con el runtime Water, con 48 tok/s para `3.9b` y hasta 100 tok/s con DFlash-2.
- Despliegue en portátil con Apple silicon de 16 GB de memoria: la model card indica explícitamente que el pack `3.0b` funciona en Macs con 16 GB, con ejemplo de contexto de 32.768 tokens.
- Evaluación comparativa de calidad de cuantización: los packs permiten medir el compromiso espacio/fidelidad (de 9,9 GiB y 89,1 % Top-1 hasta 24,6 GiB y 97,1 % Top-1) en una misma aplicación antes de fijar una configuración de producción.
- Servicio de altas prestaciones en GPU profesional: el pack `5.0b` (21,6 GiB) o `6.0b` (24,6 GiB) ofrecen KL de 0,016 y 0,007, adecuados cuando la fidelidad al modelo 30B original es prioritaria frente al rendimiento (28 tok/s y 14 tok/s respectivamente en RTX 3090).
- Pipelines de visión-lenguaje en entornos con VRAM limitada: al ser un modelo `image-text-to-text`, los packs permiten integrar descripción de imágenes o razonamiento sobre imágenes en servidores con una única GPU de 24 GB.
- Prototipado en local de aplicaciones de 30B con contexto largo: la configuración de 32.768 tokens en Mac y la opción de decodificación especulativa en GPU cubren pruebas de flujos con prompts extensos sin depender de infraestructura cloud.

## Benchmarks y rendimiento

No hay tablas de benchmarks clásicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos resultados publicados son las métricas de fidelidad de la cuantización frente al modelo original sobre WikiText-2 (2.046 tokens):

| Pack | Tamano | Top-1 (vs. base) | KL |
|---|---:|---:|---:|
| `3.0b` | 9,9 GiB | 89,1 % | 0,079 |
| `3.6b` | 11,6 GiB | 91,6 % | 0,050 |
| `3.9b` | 14,5 GiB | 92,8 % | 0,036 |
| `4.0b` | 13,1 GiB | 93,3 % | 0,032 |
| `4.5b` | 14,6 GiB | 94,1 % | 0,024 |
| `5.0b` | 21,6 GiB | 94,5 % | 0,016 |
| `6.0b` | 24,6 GiB | 97,1 % | 0,007 |

Además, rendimiento medido en RTX 3090:

| Pack | Velocidad |
|---|---:|
| `3.9b` | 48 tok/s (100 tok/s con DFlash-2) |
| `5.0b` | 28 tok/s |
| `6.0b` | 14 tok/s |

## Requisitos de hardware

- VRAM estimada: los pesos van de 9,9 GiB (`3.0b`) a 24,6 GiB (`6.0b`); hay que sumar la memoria de activaciones, que no está documentada. La model card confirma ejecución de `3.0b` en Macs con Apple silicon y 16 GB de memoria, con contexto de 32.768 tokens.
- GPU de consumo: una RTX 3090 (24 GB) ejecuta todos los packs listados en la tabla de velocidad; los packs `3.0b` (9,9 GiB), `3.6b` (11,6 GiB) y `4.0b` (13,1 GiB) dejan margen suficiente para contexto largo en tarjetas de 16-24 GB.
- GPU profesionales: no se publican datos específicos para A100, H100 u otras; no disponible.
- Opciones de despliegue: el único runtime listado es Water (`water start muse-glimmer-1.5-30b:4.0b`), instalado mediante `curl -fsSL https://water.ohrats.party/install.sh | sh`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 48 tok/s (`3.9b`), 100 tok/s (`3.9b` con DFlash-2), 28 tok/s (`5.0b`) y 14 tok/s (`6.0b`) en RTX 3090. Para `3.0b`, `3.6b` y `4.0b` no se publican tasas.
- Nota operativa: si se instaló Water antes del 26 de diciembre de 2026, hay que ejecutar `water update` antes de usar estos packs.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables de la misma categoría (30B multimodales cuantizados y en el mismo formato de ejecución). Comparativa disponible únicamente entre los packs de este repositorio:

| Modelo / pack | Parametros | Contexto | Fidelidad Top-1 / KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Water `3.0b` | 30B (pesos 9,9 GiB) | 32.768 en Mac (ejemplo) | 89,1 % / 0,079 | Apache 2.0 | Hugging Face + Water |
| Muse-Glimmer-1.5-30B-Water `4.0b` | 30B (pesos 13,1 GiB) | no disponible | 93,3 % / 0,032 | Apache 2.0 | Hugging Face + Water |
| Muse-Glimmer-1.5-30B-Water `6.0b` | 30B (pesos 24,6 GiB) | no disponible | 97,1 % / 0,007 | Apache 2.0 | Hugging Face + Water |
| Alternativas externas (otros 30B multimodales) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas de calidad se basan en 2.046 tokens de WikiText-2, una muestra pequeña; no hay evaluación en tareas multimodal, código, matemáticas ni razonamiento.
- El pack `3.0b` desciende al 89,1 % de coincidencia Top-1 y KL 0,079, lo que implica una pérdida apreciable de fidelidad respecto al modelo base.
- No se documentan sesgos, riesgos de alucinación ni idiomas soportados del modelo base.
- La cuantización con realimentación de error y empaquetado de embeddings a 4 bits puede afectar más a las tareas de visión o de cola larga que a la perplejidad en texto; no hay datos al respecto.
- El formato de pesos es propietario (`water`) y el único runtime documentado es Water; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- La licencia Apache 2.0 del repositorio cubre la publicación de OhRats; conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, no incluida en la información.
- El repositorio se actualizó el 27 de diciembre de 2026 y tiene 0 descargas y 0 likes; no hay evidencia de uso generalizado ni de estabilidad del runtime.
- Se requiere ejecutar `water update` si la instalación es anterior al 26 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/OhRats/Muse-Glimmer-1.5-30B-Water
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (sin URL directa en la información proporcionada)
- Repositorio del runtime Water: https://github.com/OhRats-Technologies/water
- Instalador de Water: https://water.ohrats.party/install.sh
- Papers, blogs y demos adicionales: no disponibles.
