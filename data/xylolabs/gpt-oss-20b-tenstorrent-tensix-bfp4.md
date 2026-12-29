# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4` es una cuantización empaquetada del modelo `openai/gpt-oss-20b` preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole, por ejemplo TT-QuietBox 2). No es un modelo nuevo: es un artefacto de pesos en formatos block floating point (`bfloat4_b` y `bfloat8_b`) pensado para el stack `tt-metal`/`ttnn` y para el runtime `tensix-runner`, con el objetivo de reducir huella de memoria y aumentar el rendimiento en hardware Tenstorrent.

El modelo base es un transformer MoE de OpenAI con 21 000 millones de parámetros totales y aproximadamente 3 600 millones activos, entrenado con el formato de respuesta harmony y con modos de razonamiento configurables. La variante BFP4 empaqueta los expertos enrutados en `bfloat4_b` y deja atención y cabeza LM en `bfloat8_b`, con el resto en BF16, ocupando 13,246 GB en disco frente a los 22,802 GB de la variante BFP8.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de razonamiento y agentes de 21B en placas Tenstorrent con 180 W TDP por chip, con paridad greedy 32/32 respecto al modelo de referencia y una degradación medida de KL de 0,0636 sobre 8 188 posiciones de texto en inglés y coreano. Es un proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`); pesos empaquetados en block floating point Tensix (`bfloat4_b`/`bfloat8_b`) |
| Parametros totales | 21B (modelo base) |
| Parametros activos | 3,6B (modelo base, MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (las métricas de rendimiento llegan a d4096) |
| Tipos de cuantizacion | BFP4: expertos enrutados `bfloat4_b`, atención y LM head `bfloat8_b`, resto BF16. BFP8: atención, expertos enrutados y LM head `bfloat8_b`, resto BF16 |
| Idiomas soportados | No disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`), con despaquetado a BF16 mediante `tensix_bfp.packed unpack` |
| Tamano del repo | 34,2 GB |
| Tamano empaquetado | 13,246 GB (BFP4) / 22,802 GB (BFP8) |
| Pipeline | text-generation |
| Libreria | transformers (artefacto publicado con esa etiqueta; la ejecución real usa `tensix-runner`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del `openai/gpt-oss-20b`: un transformer con mezcla de expertos (MoE) de 21B parámetros totales y 3,6B activos por token, entrenado con el formato harmony de OpenAI, que el modelo exige para funcionar correctamente. El modelo base incluye razonamiento configurable (low, medium, high), cadena de pensamiento completa accesible y capacidad de ajuste fino. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni del detalle de las fases de RLHF o DPO del modelo base.

La contribución de esta variante es exclusivamente de cuantización y empaquetado. Xylolabs aplica un esquema de block floating point específico de Tensix: los expertos enrutados se almacenan en `bfloat4_b`, mientras que las capas de atención y la cabeza LM se mantienen en `bfloat8_b` y el resto en BF16. El paquete se acompaña de kernels compilados (`tensix-kernels`, rama v0.4.0) y de un runtime (`tensix-runner` v0.4.0 o superior) que soporta decodificación trazada y ejecución con tensor parallelism (TP2 y TP4). La decodificación especulativa mediante MTP está desactivada en las mediciones publicadas.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (low, medium, high).
- Cadena de pensamiento completa accesible para depuración; no pensada para mostrarse al usuario final.
- Capacidades de agentes: function calling nativo, navegación web y ejecución de código Python según el modelo base.
- Salidas estructuradas (Structured Outputs) en el modelo base.
- Ajuste fino de parámetros sobre el modelo base.
- Ejecución en hardware Tenstorrent Tensix mediante `tensix-runner`, con soporte de tensor parallelism en 2 y 4 chips.
- Capacidades multilingües: no disponibles como lista explícita; la evaluación de cuantización cubre inglés y coreano.
- Capacidades de visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en placas Tenstorrent Blackhole: el paquete BFP4 permite cargar el modelo en 13,246 GB y ejecutarlo en un único chip `p300c` a 180 W TDP, con 123,60 tokens/s en tg128 y 721,02 tokens/s en pp512. Es el escenario principal del artefacto.
- Despliegue en TT-QuietBox 2 con TP2: con dos chips se alcanzan 183,63 tokens/s en tg128 y 1 146,40 tokens/s en pp512 para BFP4, útil cuando se necesita mayor throughput manteniendo el consumo en 117,7 W.
- Evaluación de cuantización en pipelines de investigación: el paquete incluye métricas de KL (0,0636 para BFP4, 0,0488 para BFP8) sobre 8 188 posiciones, lo que permite comparar degradación frente a BF16 antes de adoptar el formato en producción.
- Asistentes de código con tool calling: al conservar las capacidades de function calling y salidas estructuradas del modelo base, puede integrarse en flujos de agente que invocan herramientas y ejecutan Python.
- Prototipado de razonamiento con presupuesto de latencia: el modo de razonamiento configurable permite ajustar el esfuerzo entre low y high según el límite de latencia del caso de uso.
- Reproducción de resultados con kernels personalizados: el flujo `tensix-runner run ... --trace --kernels tensix-kernels` permite trazar la ejecución y validar paridad greedy (32/32 en las pruebas publicadas) frente al modelo de referencia.
- Fine-tuning sobre el modelo base y posterior reempaquetado: el modelo base es ajustable y la licencia Apache 2.0 permite derivados comerciales, aunque el reempaquetado a BFP requiere las herramientas de `tensix-bfp-gptq`.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP por chip, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`, `tensix-runner` del 2026-12-15):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1 146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1 050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Calidad de cuantización (KL media sobre 8 188 posiciones de texto plano en inglés y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | Mean KL |
|---|---|---:|---:|
| `bfp4-packed/` | Expertos enrutados `bfloat4_b`; atención y LM head `bfloat8_b`; resto BF16 | 13,246 | 0,0636 |
| `bfp8-packed/` | Atención, expertos enrutados y LM head `bfloat8_b`; resto BF16 | 22,802 | 0,0488 |

Paridad greedy: 32/32 respecto al modelo de referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM equivalente en Tenstorrent: el paquete BFP4 ocupa 13,246 GB y el BFP8 22,802 GB, por lo que BFP4 cabe en un único chip Blackhole `p300c` (180 W TDP).
- GPU recomendadas: el artefacto está orientado a Tenstorrent Blackhole (TT-QuietBox 2). Para GPU NVIDIA/AMD habría que usar el modelo base `openai/gpt-oss-20b` en su formato original, no estos pesos empaquetados.
- Compatibilidad con GPU de consumo: no aplica a estos pesos; el formato `bfloat4_b`/`bfloat8_b` es específico de Tensix.
- Opciones de despliegue: `tensix-runner` v0.4.0 o superior con `tensix-kernels` v0.4.0; despaquetado a BF16 con `tensix_bfp.packed unpack` de `tensix-bfp-gptq`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: según la tabla anterior, entre 91,05 y 183,63 tokens/s en tg128 según formato y número de chips; entre 670,45 y 1 146,40 tokens/s en pp512. Consumo entre 70,5 W y 197,8 W y entre 0,569 y 1,112 J/token.
- Nota de arranque: la primera ejecución compila los kernels y tarda más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4` | 21B totales / 3,6B activos | No disponible | BFP4/BFP8 empaquetado, Tenstorrent Tensix | Apache 2.0 | Hugging Face (25 descargas, 0 likes) |
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` (BFP8) | 21B totales / 3,6B activos | No disponible | BFP8 empaquetado, Tenstorrent Tensix | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-20b` | 21B totales / 3,6B activos | No disponible | Pesos originales (MXFP4 según la model card del base) | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-120b` | 117B totales / 5,1B activos | No disponible | Pesos originales, cabe en una GPU de 80 GB | Apache 2.0 | Hugging Face |

La comparación relevante es interna a la familia: BFP4 reduce el tamaño un 41,9 % respecto a BFP8 (13,246 GB frente a 22,802 GB) a cambio de un KL de 0,0636 frente a 0,0488, y ofrece mayor throughput en tg128 en configuraciones de 1 y 2 chips. No se dispone de datos comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El artefacto solo es ejecutable en hardware Tenstorrent Tensix con `tensix-runner` v0.4.0 o superior; no es un checkpoint portable a GPU convencional sin despaquetado previo.
- La cuantización BFP4 introduce degradación medible: KL media de 0,0636 frente a 0,0488 de BFP8, evaluada solo sobre 8 188 posiciones en inglés y coreano. La cobertura lingüística de la evaluación es limitada.
- El modelo base exige el formato harmony; usarlo con otro formato de prompt produce resultados incorrectos según la model card de OpenAI.
- La cadena de pensamiento completa no debe mostrarse al usuario final.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; son inherentes al modelo base y deben evaluarse por caso de uso.
- Licencia Apache 2.0 heredada del modelo base, con `LICENSE`, `USAGE_POLICY` y cambios en `NOTICE`; se recomienda revisar la política de uso del modelo base antes de un despliegue comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Las mediciones de rendimiento se tomaron con MTP desactivado y batch 1; el throughput con MTP o con lotes mayores no está documentado.
- El número de descargas (25) y de likes (0) indica adopción muy baja; no hay evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (120b): https://huggingface.co/openai/gpt-oss-120b
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Herramientas de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del modelo base (arXiv:2508.10925): https://arxiv.org/abs/2508.10925
- Blog de OpenAI sobre gpt-oss: https://openai.com/index/introducing-gpt-oss/
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Sitio de gpt-oss: https://gpt-oss.com
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
