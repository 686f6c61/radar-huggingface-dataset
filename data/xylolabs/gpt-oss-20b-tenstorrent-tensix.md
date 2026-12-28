# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix

## Resumen

`Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` es un empaquetado de pesos cuantizados del modelo `openai/gpt-oss-20b` en formatos propietarios de bloque (`bfloat4_b` y `bfloat8_b`) orientados al silicio Tenstorrent Tensix y ejecutables mediante `tensix-runner`. Mantiene la arquitectura original Mixture-of-Experts de 21B parametros totales y 3.6B activos, y redistribuye pesos de atencion, expertos y cabeza LM en BF16, BFP8 o BFP4 segun la variante.

El interes practico reside en que reduce el grueso de los pesos a 13,2 GB (BFP4) o 22,8 GB (BFP8) en el repositorio, frente a un checkpoint BF16 convencional del orden de 42 GB, y aporta mediciones de rendimiento y consumo sobre Blackhole `p300c` (hasta 186,39 tokens/s en TP2). Es una alternativa para despliegue en hardware Tenstorrent sin GPU, aunque fuera del ecosistema Tensix no es directamente utilizable y requiere descargar el repositorio completo (34,2 GB) por las dependencias de desempaquetado.

Ahora bien, no es un modelo nuevo: hereda del `gpt-oss-20b` de OpenAI su licencia Apache 2.0, su formato de respuesta `harmony`, su razonamiento configurable y sus capacidades de agente. El trabajo aportado es el de cuantizacion y portabilidad a `tt-metal`/`ttnn`, publicado el 11 de noviembre de 2026 con 26 descargas y 0 valoraciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts heredada de `openai/gpt-oss-20b`, con pesos empaquetados en formato bloque BFP (`bfloat4_b`/`bfloat8_b`) para Tensix |
| Parametros totales | 21B parametros (heredados del modelo base) |
| Parametros activos | 3.6B (MoE, segun modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados) + `bfloat8_b` (atencion y cabeza LM) con resto en BF16 en la variante BFP4; `bfloat8_b` en atencion, expertos y cabeza LM con resto en BF16 en BFP8 |
| Idiomas soportados | no disponibles en el repositorio (el informe de KL cubre posiciones de texto en ingles y coreano) |
| Licencia | Apache 2.0 (declarada por el modelo base) |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` y `bfp8-packed/`, desempaquetables a BF16 con `tensix_bfp.packed unpack` |
| Tamano del repositorio | 34,2 GB totales (`bfp4-packed/`: 13,246 GB; `bfp8-packed/`: 22,802 GB) |
| Modelo base | `openai/gpt-oss-20b` (relacion: quantized) |
| Entorno de ejecucion | `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0`, `tt-metal`, `tt-forge` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: empaqueta los pesos de `openai/gpt-oss-20b`, un Mixture-of-Experts de 21B parametros totales y 3.6B activos, tal como describe el README de OpenAI, que cita cuantizacion MXFP4 tras el post-entrenamiento en los pesos del MoE. Las variantes de Xylolabs sustituyen esa cuantizacion por formatos de bloque nativos de Tenstorrent: `bfloat4_b` para los expertos enrutados y `bfloat8_b` para la atencion y la cabeza LM en `bfp4-packed/`, o `bfloat8_b` en esas tres regiones en `bfp8-packed/`, dejando el resto de tensores en BF16.

La fidelidad del empaquetado se mide con KL sobre 8.188 posiciones de texto plano en ingles y coreano: 0,0636 para BFP4 y 0,0488 para BFP8. Ademas, la ejecucion en Blackhole `p300c` reporta paridad voraz 32/32 frente a la referencia. No se documentan en el repositorio datos de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base; la model card remitida al upstream indica unicamente el formato `harmony` de respuesta, la cuantizacion MXFP4 posterior y el razonamiento configurable (low/medium/high). Tampoco se describe decodificacion especulativa activa: las pruebas se realizan con MTP desactivado y decodificacion trazada.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, medium, high) y cadena de pensamiento completa exportada mediante etiquetas think.
- Ejecucion de agentes con function calling nativo, navegacion web y ejecucion de codigo Python segun la documentacion del modelo base.
- Salidas estructuradas (Structured Outputs) compatibles con el formato `harmony`.
- Capacidades multilingues heredadas del modelo base; el repositorio solo cuantifica fidelidad en ingles y coreano, sin lista de idiomas oficial.
- No se declaran capacidades de vision ni audio en esta ficha.
- Compatibilidad de ejecucion con Tenstorrent Blackhole mediante `tensix-runner`, con soporte de tensor parallel (TP2 y TP4) y kernels optimizados.
- Posibilidad de desempaquetar los pesos empaquetados a BF16 para inspeccion o conversion con `tensix_bfp.packed`.

## Casos de uso

- Inferencia local en hardware Tenstorrent: ejecucion de un MoE de 21B en Blackhole `p300c` a 180 W TDP y 123,60 tokens/s (BFP4, 1 chip), apto para despliegue en servidores Tenstorrent sin GPUs NVIDIA o AMD.
- Servicio de agentes con tool calling: el modelo base soporta function calling y ejecucion de Python; con `bfp4-packed/` en TP2 se obtienen 183,63 tokens/s en `tg128`, adecuado para llamadas multiples de herramientas.
- Razonamiento de cadena de pensamiento auditable: la exportacion completa del proceso de razonamiento permite depurar decisiones en entornos internos, con control del nivel de esfuerzo para ajustar latencia.
- Despliegue de bajo consumo energetico: la medicion de 0,569 J/token (BFP4, 1 chip) permite dimensionar instalaciones con restricciones de potencia frente a GPUs de 350-700 W.
- Evaluacion academica de cuantizacion en bloque: los KL medidos (0,0636 frente a 0,0488) sirven como referencia reproducible para estudiar degradacion por cuantizacion en MoE.
- Generacion de texto multilingue con salida estructurada: util en pipelines de extraccion de datos en ingles y coreano, con la perdida de calidad controlada mediante la variante BFP8 (KL 0,0488).
- Prototipado de agentes con `tensix-runner` en entornos CI: la instalacion por descarga selectiva de `bfp4-packed/` (13,2 GB) permite pruebas automatizadas con paridad voraz verificada.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Blackhole `p300c` (TT-QuietBox 2, 180 W TDP por chip, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`, fuente de `tensix-runner` del 2026-12-15; paridad voraz 32/32).

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1.146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1.050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Fidelidad de la cuantizacion (KL sobre 8.188 posiciones de texto plano en ingles y coreano):

| Variante | KL medio | Tamano empaquetado (GB) |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 0,0636 | 13,246 |
| BFP8 (`bfp8-packed/`) | 0,0488 | 22,802 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta sobre silicio Tenstorrent Tensix, no sobre GPU NVIDIA/AMD. El modelo base `gpt-oss-20b` cabe en 16 GB segun OpenAI.
- GPU recomendadas: no disponibles para esta variante; requiere Blackhole `p300c` (TT-QuietBox 2) o hardware Tensix compatible.
- Consumer GPU: no soportado directamente; la cuantizacion es especifica de `bfloat4_b`/`bfloat8_b` de Tensix.
- Despliegue: `tensix-runner` v0.2.0+, descarga via `hf download` de una carpeta (`bfp4-packed/*` o `bfp8-packed/*`) y ejecucion con `tensix-runner run`; soporte de tensor parallel TP2 y TP4.
- Memoria/almacenamiento: 13,246 GB (BFP4) o 22,802 GB (BFP8) empaquetados; repositorio completo de 34,2 GB.
- Potencia y throughput medidos: 78,7 W y 138,46 tok/s en regimen estable (1 chip, BFP4); 117,7 W y 186,39 tok/s en TP2 (BFP4); 187,9 W y 176,43 tok/s en TP4 (BFP4).
- Latencia: `tg128` de 123,60 (1 chip), 183,63 (TP2) y 171,65 (TP4) tok/s en BFP4; `pp512` de 721,02 / 1.146,40 / 670,45 tok/s respectivamente.
- Eficiencia: 0,569 J/tok (BFP4, 1 chip), 0,631 (TP2) y 1,065 (TP4); la variante BFP8 consume entre 0,814 y 1,112 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` | 21B (MoE) | 3.6B | no disponible | Apache 2.0 | Hugging Face, via `tensix-runner` | 186,39 tok/s steady (TP2, BFP4) |
| `openai/gpt-oss-20b` | 21B (MoE) | 3.6B | no disponible | Apache 2.0 | Hugging Face, MXFP4 | no disponible en esta ficha |
| `openai/gpt-oss-120b` | 117B (MoE) | 5.1B | no disponible | Apache 2.0 | Hugging Face, MXFP4, un solo H100/MI300X (80 GB) | no disponible en esta ficha |

No se dispone de comparativas con otras cuantizaciones (GGUF, AWQ, GPTQ) del mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere hardware Tenstorrent Tensix y `tensix-runner` v0.2.0 o superior; no es ejecutable en GPU convencional ni en `llama.cpp`, `vLLM` o `Ollama` sin conversion previa.
- La cuantizacion introduce perdida medible: KL medio de 0,0636 en BFP4 y 0,0488 en BFP8 sobre ingles y coreano; no se han publicado metricas de calidad aguas abajo (benchmarks de razonamiento o codigo).
- Uso obligado del formato `harmony` del modelo base: el README advierte de que el modelo no funciona correctamente fuera de ese formato.
- La cadena de pensamiento completa no debe mostrarse al usuario final segun la documentacion del modelo base.
- El informe de idiomas no esta publicado en el repositorio; la fidelidad multilingue solo se ha verificado en ingles y coreano.
- Los resultados de rendimiento dependen de configuracion concreta (relojes de fabrica, MTP desactivado, `--kernels`, `ttnn 0.83.0`); no son extrapolables a otros entornos.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base, con cambios documentados en `NOTICE` y condiciones en `LICENSE` y `USAGE_POLICY`.
- No se dispone de datos sobre sesgos especificos, tasas de alucinacion ni evaluaciones de seguridad de esta cuantizacion.
- El repositorio completo ocupa 34,2 GB; la descarga selectiva de `bfp4-packed/*` reduce el consumo a 13,246 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- README upstream del modelo base: https://huggingface.co/openai/gpt-oss-20b/blob/6cee5e81ee83917806bbde320786a8fb61efebee/README.md
- Model Zoo (guia de ejecucion): https://modelzoo.xylolabs.com/m/gpt-oss-20b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado (BENCHMARKS.md, en el repositorio)
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Guias de OpenAI: https://cookbook.openai.com/topic/gpt-oss
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Sitio: https://gpt-oss.com
- Repositorio del modelo base: https://github.com/openai/gpt-oss
- Formato `harmony`: https://github.com/openai/harmony
