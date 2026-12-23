# Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

`Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts` es una cuantizacion post-entrenamiento del modelo `openai/gpt-oss-20b` empaquetada especificamente para aceleradores Tenstorrent Tensix (Blackhole y Wormhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y usa formatos de coma flotante por bloques propietarios del hardware: `bfloat4_b` y `bfloat8_b`. El objetivo es ejecutar un modelo MoE de 21B parametros en silicio Tenstorrent con un consumo y una huella de memoria muy reducidos.

El modelo base es un transformer de mezcla de expertos (MoE) de 21B parametros totales y 3,6B activos, entrenado por OpenAI con cuantizacion MXFP4 en los pesos de los expertos y publicado bajo licencia Apache 2.0. Esta variante redistribuye la precision: los expertos enrutados se guardan en `bfloat4_b` (4 bits por bloque) y la atencion y la cabeza LM en `bfloat8_b` (8 bits), dejando el resto en BF16.

Su relevancia es practica: demuestra que un modelo de razonamiento de la familia gpt-oss puede servirse en un TT-QuietBox 2 con una perdida de fidelidad medida de KL 0,0636 (variante bfp4) y 0,0488 (variante bfp8) sobre 8.188 posiciones de texto en ingles y coreano, con paridad codiciosa 32/32 respecto al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base `openai/gpt-oss-20b` |
| Parametros totales | 21B (segun model card del modelo base) |
| Parametros activos | 3,6B |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, expertos y cabeza LM), BF16 (resto); cuantizacion por bloques (block floating point) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/` |

Variantes publicadas:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | Expertos enrutados `bfloat4_b`; atencion y LM head `bfloat8_b`; resto BF16 | 13,246 | 0,0636 |
| `bfp8-packed/` | Atencion, expertos enrutados y LM head `bfloat8_b`; resto BF16 | 22,802 | 0,0488 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `gpt-oss-20b`: un transformer con capas de mezcla de expertos, 21B parametros totales y 3,6B activos por token. OpenAI lo post-entreno con cuantizacion MXFP4 de los pesos MoE, lo que permite que el modelo base quepa en 16 GB de memoria. El modelo se entreno con el formato de respuesta `harmony` y la model card advierte que debe usarse exclusivamente con ese formato, ya que en caso contrario no funciona correctamente.

Esta variante de Xylolabs no reentrena el modelo: aplica una cuantizacion GPTQ por bloques adaptada al formato `bfloat4_b`/`bfloat8_b` nativo de Tensix, que es el formato de coma flotante por bloques que consumen los nucleos Tensix de Tenstorrent. El empaquetado lo realiza la herramienta `tensix-bfp-gptq` (con utilidades como `tensix_bfp.packed unpack` para desempaquetar a BF16) y la inferencia se ejecuta con `tensix-runner` v0.2.0 o superior. No se dispone de datos sobre el numero de tokens de calibracion, la composicion del dataset de cuantizacion ni si se aplico destilacion o ajuste fino adicional.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (bajo, medio, alto).
- Cadena de pensamiento completa accesible mediante etiquetas think, pensada para depuracion y no para mostrarse al usuario final.
- Llamada a funciones (function calling) y salidas estructuradas (structured outputs).
- Capacidades agenticas: navegacion web y ejecucion de codigo Python en el ecosistema del modelo base.
- Capacidades multilingues: la evaluacion de fidelidad cubre ingles y coreano; el conjunto completo de idiomas no esta documentado.
- Ajuste fino (fine-tuning) permitido por la licencia Apache 2.0 del modelo base.
- Ejecucion en aceleradores Tenstorrent Tensix con decodificacion trazada y paralelismo tensorial (TP2, TP4).

## Casos de uso

- Inferencia de bajo consumo en edge y servidores Tenstorrent: con la variante `bfp4-packed/` en un unico chip Blackhole `p300c` se obtienen 123,60 tok/s en tg128 y 138,46 tok/s en regimen estable con 78,7 W, lo que lo hace adecuado para despliegues con restricciones termicas y electricas.
- Razonamiento local con presupuesto de latencia ajustable: el esfuerzo de razonamiento (low/medium/high) permite degradar o ampliar la cadena de pensamiento segun el SLA del servicio.
- Agentes con llamada a herramientas: el soporte nativo de function calling y structured outputs lo hace apto para orquestadores que necesitan respuestas en JSON validado.
- Asistencia de codigo y ejecucion de Python: el modelo base incluye capacidades de ejecucion de codigo, util para entornos de analisis de datos asistido.
- Evaluacion y prototipado en hardware alternativo: sirve para medir el impacto real de la cuantizacion por bloques en calidad (KL 0,0636 frente a 0,0488) antes de comprometerse con un despliegue en produccion.
- Servicio multi-chip escalado: con TP2 en `bfp4-packed/` se alcanzan 183,63 tok/s en tg128 y 1.146,40 tok/s en pp512, adecuado para cargas de varios usuarios concurrentes en un TT-QuietBox 2.
- Investigacion sobre formatos de coma flotante por bloques: el repositorio y su paper asociado (arXiv:2508.10925) permiten reproducir experimentos de cuantizacion BFP4/BFP8.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP por chip, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`, `tensix-runner` del 2026-12-15, paridad codiciosa 32/32):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Estable | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1.146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1.050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Fidelidad respecto al modelo de referencia: KL medio de 0,0636 (`bfp4-packed/`) y 0,0488 (`bfp8-packed/`) sobre 8.188 posiciones de texto plano en ingles y coreano. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Los pesos empaquetados ocupan 13,246 GB (`bfp4-packed/`) y 22,802 GB (`bfp8-packed/`); el repositorio completo pesa 34,2 GB.
- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole `p300c`, TT-QuietBox 2). No hay soporte documentado para GPU NVIDIA o AMD en esta ficha.
- Configuracion minima: 1 chip en `bfp4-packed/` con 78,7 W medidos y 138,46 tok/s en regimen estable.
- Configuracion escalada: 2 chips en TP2 mejoran el rendimiento a 186,39 tok/s (bfp4) y 155,79 tok/s (bfp8); con 4 chips en TP4 el throughput por vatio empeora (1,065 y 1,112 J/tok).
- Despliegue: `tensix-runner` v0.2.0 o superior; descarga con `hf download` seleccionando la carpeta `bfp4-packed/*`; desempaquetado a BF16 con `tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- No se dispone de datos de latencia ni throughput en GPU consumer para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este modelo (`bfp4-packed/`) | 21B totales / 3,6B activos | no disponible | `bfloat4_b` + `bfloat8_b` | Apache 2.0 | Tenstorrent Tensix |
| `openai/gpt-oss-20b` | 21B totales / 3,6B activos | no disponible | MXFP4 | Apache 2.0 | GPU (16 GB de memoria) |
| `openai/gpt-oss-120b` | 117B totales / 5,1B activos | no disponible | MXFP4 | Apache 2.0 | GPU de 80 GB (H100, MI300X) |

La comparativa con cuantizaciones GGUF o AWQ de `gpt-oss-20b` para GPU no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo funciona correctamente con el formato de respuesta `harmony`; usarlo con otras plantillas produce resultados incorrectos.
- La cadena de pensamiento completa no debe mostrarse a usuarios finales.
- La cuantizacion introduce deriva medible: KL 0,0636 en `bfp4-packed/` y 0,0488 en `bfp8-packed/`; la variante de 4 bits es mas rapida y ligera, pero menos fiel.
- El rendimiento con TP4 es peor que con TP2 en `bfp4-packed/` (670,45 pp512 frente a 1.146,40), por lo que el escalado no es lineal.
- La evaluacion de fidelidad solo cubre ingles y coreano; no hay datos de otros idiomas ni de sesgos conocidos.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- La licencia Apache 2.0 del modelo base permite uso comercial; deben revisarse `LICENSE`, `USAGE_POLICY` y `NOTICE` del repositorio.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- No hay informacion sobre el riesgo de alucinacion ni sobre el contexto maximo efectivo tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo hermano: https://huggingface.co/openai/gpt-oss-120b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gpt-oss-20b-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper (arXiv:2508.10925): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Sitio del modelo: https://gpt-oss.com
