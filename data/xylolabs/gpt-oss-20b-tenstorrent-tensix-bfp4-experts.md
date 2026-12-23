# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts

## Resumen

`Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts` es un reempaquetado cuantizado del modelo abierto `openai/gpt-oss-20b` de OpenAI, preparado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitectura Tensix, en particular Blackhole y TT-QuietBox 2) mediante la pila `tt-metal`/`ttnn` y el runner propio `tensix-runner`. No es un modelo nuevo: es una conversión de los pesos a formatos bloque de coma flotante (`bfloat4_b` y `bfloat8_b`) que las unidades Tensix ejecutan de forma nativa, con el objetivo de reducir la huella de memoria y aumentar el rendimiento por vatio en hardware no-GPU.

El modelo base es un transformer con mezcla de expertos (MoE) de 21.000 millones de parámetros totales y 3.600 millones activos, entrenado por OpenAI con cuantización MXFP4 post-entrenamiento y con el formato de respuesta `harmony`. El repositorio ofrece dos variantes empaquetadas: `bfp4-packed/` (expertos enrutados en `bfloat4_b`, atención y cabeza LM en `bfloat8_b`, resto en BF16, 13,246 GB) y `bfp8-packed/` (atención, expertos y cabeza LM en `bfloat8_b`, resto en BF16, 22,802 GB).

Su relevancia es acotada pero concreta: permite desplegar un modelo de razonamiento y agentes de 21B en hardware Tenstorrent con una degradación de calidad medida (KL medio de 0,0636 en BFP4 y 0,0488 en BFP8 sobre 8.188 posiciones de texto en inglés y coreano), algo relevante para equipos que evalúan alternativas a GPU en inferencia local y de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), modelo base `openai/gpt-oss-20b` |
| Parametros totales | 21.000 millones (según model card del modelo base) |
| Parametros activos | 3.600 millones (MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados), `bfloat8_b` (atención, expertos y cabeza LM según variante), BF16 para el resto; MXFP4 en el modelo base |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en carpetas `bfp4-packed/` y `bfp8-packed/`; se desempaqueta a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base `gpt-oss-20b` es un transformer con mezcla de expertos de 21B parámetros totales y 3,6B activos, entrenado por OpenAI y publicado con cuantización MXFP4 aplicada a los pesos MoE durante el post-entrenamiento. OpenAI indica que ambos modelos de la familia fueron entrenados sobre el formato de respuesta `harmony` y que deben usarse exclusivamente con dicho formato para funcionar correctamente. La model card del modelo base menciona ajuste fino de parámetros, esfuerzo de razonamiento configurable (bajo, medio, alto) y acceso completo a la cadena de pensamiento, sin detallar el volumen de tokens de entrenamiento ni la composición del dataset en la información disponible.

La contribución de Xylolabs es la conversión de pesos a bloque de coma flotante para Tensix: los expertos enrutados se almacenan en `bfloat4_b` en la variante BFP4 y la atención, los expertos y la cabeza LM en `bfloat8_b` en la variante BFP8, manteniendo el resto en BF16. Las métricas de fidelidad publicadas son un KL medio de 0,0636 (BFP4) y 0,0488 (BFP8) sobre 8.188 posiciones de texto plano en inglés y coreano. El repositorio incluye además pesos empaquetados y herramientas de desempaquetado en `tensix-bfp-gptq`, y la ejecución se realiza con `tensix-runner` (v0.2.0 o posterior) sobre `ttnn 0.83.0`.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (bajo, medio, alto) heredado del modelo base.
- Cadena de pensamiento completa accesible, útil para depuración; no pensada para mostrarse al usuario final.
- Llamada a funciones (function calling) y salidas estructuradas (Structured Outputs) nativas del modelo base.
- Capacidades agénticas: navegación web y ejecución de código Python según la documentación de OpenAI para la familia gpt-oss.
- Ajuste fino de parámetros (fine-tuning) permitido por la licencia Apache 2.0.
- Multilingüismo: no se documenta el conjunto de idiomas soportados; la evaluación de cuantización cubre inglés y coreano.
- Ejecución específica en hardware Tenstorrent Tensix (Blackhole, TT-QuietBox 2) con decodificación trazada y soporte de tensor paralelo (TP2, TP4).

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: despliegue del modelo en TT-QuietBox 2 (Blackhole p300c) con `tensix-runner`, obteniendo 123,60 tokens/s de decodificación en un chip con la variante BFP4 y 138,46 tokens/s en régimen estable, con 0,569 J/token. Adecuado para entornos donde se prioriza eficiencia energética frente a GPU.
- Asistentes de razonamiento con coste controlado: el esfuerzo de razonamiento configurable permite usar nivel bajo para consultas simples y alto para tareas complejas, ajustando latencia y consumo en el mismo despliegue.
- Agentes con llamada a herramientas: el soporte nativo de function calling y salidas estructuradas permite integrar el modelo en flujos de automatización que invocan APIs o ejecutan código Python.
- Evaluación de cuantización en producción: los datos de KL medio (0,0636 en BFP4, 0,0488 en BFP8) permiten decidir entre la variante de 13,246 GB y la de 22,802 GB según la tolerancia a la degradación de calidad.
- Escalado con tensor paralelo: el repositorio publica rendimiento con TP2 y TP4; TP2 en BFP4 alcanza 183,63 tokens/s de decodificación y 1.146,40 tokens/s de prefill (pp512), útil para servir cargas concurrentes en clústeres pequeños.
- Investigación sobre formatos de bloque de coma flotante: el repositorio y su paper asociado (`arxiv:2508.10925`) sirven como referencia reproducible para estudiar el impacto de BFP4/BFP8 en modelos MoE.
- Prototipado de aplicaciones de texto con licencia permisiva: Apache 2.0 permite uso comercial sin restricciones copyleft, adecuado para productos internos o experimentación.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP por chip, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`, `tensix-runner` del 2026-12-15; paridad greedy 32/32):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1.146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1.050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Fidelidad de cuantización: KL medio de 0,0636 para `bfp4-packed/` y 0,0488 para `bfp8-packed/`, medido sobre 8.188 posiciones de texto plano en inglés y coreano.

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este reempaquetado.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, en concreto Blackhole `p300c` (180 W TDP por chip) y TT-QuietBox 2; se mencionan también Wormhole como marca de Tenstorrent, sin datos de rendimiento.
- Tamaño de pesos empaquetados: 13,246 GB para `bfp4-packed/` y 22,802 GB para `bfp8-packed/`; el repositorio completo ocupa 34,2 GB.
- No está pensado para GPU NVIDIA/AMD ni para ejecución con llama.cpp, Ollama, vLLM o TGI; requiere `tensix-runner` v0.2.0 o posterior y la pila `tt-metal`/`ttnn` (0.83.0 en las pruebas publicadas).
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4).
- Throughput y latencia: ver tabla de benchmarks; el mejor equilibrio por vatio publicado es `bfp4-packed/` en 1 chip (0,569 J/token, 138,46 tokens/s en régimen estable).
- VRAM en GPU: no disponible, al no ser un formato destinado a GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts` | 21B totales / 3,6B activos | no disponible | 123,60 tg128 en 1 chip Blackhole; KL 0,0636 | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| `openai/gpt-oss-20b` | 21B totales / 3,6B activos | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face, Transformers |
| `openai/gpt-oss-120b` | 117B totales / 5,1B activos | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face, cabe en una GPU de 80 GB |
| `Xylolabs/...bfp8-packed/` | 21B totales / 3,6B activos | no disponible | 91,05 tg128 en 1 chip; KL 0,0488 | Apache 2.0 | misma carpeta del repo |

## Limitaciones y advertencias

- El modelo solo funciona correctamente con el formato de respuesta `harmony` del modelo base; usarlo con otras plantillas de chat puede producir salidas incorrectas.
- La cadena de pensamiento completa es accesible, pero OpenAI advierte de que no está pensada para mostrarse al usuario final.
- La cuantización introduce degradación medible: KL medio de 0,0636 en BFP4 y 0,0488 en BFP8 frente al modelo base; la variante BFP4 es más rápida y ligera pero menos fiel.
- La evaluación de fidelidad se limita a 8.188 posiciones de texto en inglés y coreano; no hay datos para otros idiomas ni para tareas de código o matemáticas.
- No hay resultados publicados de benchmarks estándar para este reempaquetado en la información disponible.
- Dependencia fuerte de hardware y software: requiere Tenstorrent Tensix, `ttnn 0.83.0` y `tensix-runner` v0.2.0 o posterior; no es portable a GPU sin desempaquetar a BF16.
- Los pesos están empaquetados en formato propietario de bloque de coma flotante; para su uso fuera de Tensix hay que desempaquetar con `tensix_bfp.packed unpack`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base, con las políticas de uso (`USAGE_POLICY`) y avisos (`NOTICE`) del repositorio original de OpenAI.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; deben asumirse los del modelo base `gpt-oss-20b`.
- El recuento de descargas (44) y de likes (0) indica un proyecto con adopción muy limitada; no hay evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (120B): https://huggingface.co/openai/gpt-oss-120b
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper asociado: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Página del modelo: https://gpt-oss.com
