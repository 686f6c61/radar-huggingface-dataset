# Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

`Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts` es un reempaquetado cuantizado de `openai/gpt-oss-20b` orientado específicamente al hardware de Tenstorrent (Tensix / Blackhole). El autor, Xylolabs, convierte los pesos del modelo base a formatos de coma flotante por bloques propietarios del stack `tt-metal`/`ttnn` (`bfloat4_b` y `bfloat8_b`), de modo que el modelo pueda ejecutarse directamente sobre aceleradores Tenstorrent mediante su runtime `tensix-runner`.

El modelo base es un transformer de mezcla de expertos (MoE) de OpenAI con 21 000 millones de parámetros totales y 3 600 millones activos, pensado para razonamiento, tareas agénticas y uso local. La variante de Xylolabs ofrece dos carpetas: `bfp4-packed/` (expertos enrutados en `bfloat4_b`, atención y cabeza LM en `bfloat8_b`, resto en BF16, 13,246 GB empaquetados) y `bfp8-packed/` (atención, expertos y cabeza LM en `bfloat8_b`, 22,802 GB).

Es relevante porque demuestra la viabilidad de ejecutar un MoE de 21B en un único chip Blackhole `p300c` (180 W TDP) con tasas de generación de 123-138 tokens/s en el formato de 4 bits, y porque publica métricas de degradación (KL media de 0,0636 y 0,0488) y de eficiencia energética (J/token) que permiten evaluar el compromiso precisión/rendimiento antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`) |
| Parametros totales | 21B (según model card del base; recuento del repo sin verificar) |
| Parametros activos | 3,6B |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados), `bfloat8_b` (atención, cabeza LM y expertos según carpeta), BF16 para el resto; block floating point |
| Idiomas soportados | no disponible (la evaluación KL cubre 8 188 posiciones en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en formato Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `openai/gpt-oss-20b`: 21B parámetros totales con 3,6B activos por token, entrenado sobre el formato de respuesta `harmony` de OpenAI, que es obligatorio para su uso correcto. El modelo base fue post-entrenado con cuantización MXFP4 de los pesos del MoE, lo que permite ejecutarlo en torno a 16 GB de memoria en GPU convencional. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

La contribución de esta ficha es la conversión de pesos a block floating point de Tenstorrent: `bfloat4_b` para los expertos enrutados en la variante de 4 bits y `bfloat8_b` para atención y cabeza LM, mientras el resto permanece en BF16. La variante de 8 bits aplica `bfloat8_b` también a los expertos. El proceso se apoya en el proyecto `tensix-bfp-gptq` (GPTQ sobre formatos BFP de Tensix) y se ejecuta con `tensix-runner` (versión `>= ce67aea`), con soporte de decodificación trazada y MTP desactivado en las mediciones publicadas. La degradación medida en KL media es de 0,0636 para `bfp4-packed/` y 0,0488 para `bfp8-packed/` sobre 8 188 posiciones de texto plano en inglés y coreano.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (bajo, medio, alto).
- Cadena de pensamiento completa accesible (etiquetas think), útil para depuración; no pensada para mostrarse al usuario final.
- Capacidades agénticas nativas: function calling, navegación web, ejecución de código Python y salidas estructuradas.
- Soporte de tool calling y razonamiento multi-paso.
- Ajuste fino (fine-tuning) permitido por licencia y por diseño del modelo base.
- Capacidades multilingües: no disponibles de forma explícita; la evaluación de cuantización cubre inglés y coreano.
- No se documentan capacidades de visión ni audio en la información proporcionada.

## Casos de uso

- Inferencia local sobre aceleradores Tenstorrent: desplegar el modelo en un único chip Blackhole `p300c` (180 W) para entornos con restricciones de consumo energético, aprovechando los 138,46 tokens/s en régimen estable de `bfp4-packed/` con un solo chip.
- Servicio de razonamiento con presupuesto de latencia ajustable: usar el nivel de esfuerzo de razonamiento (low/medium/high) para equilibrar calidad y latencia en tareas de análisis o clasificación compleja.
- Agentes autónomos con tool calling: integrar el modelo en pipelines que requieran function calling y ejecución de código Python para automatizar tareas de extracción, cálculo o consulta a APIs.
- Generación de salidas estructuradas: emplear el soporte nativo de structured outputs para producir JSON validado en flujos de extracción de datos o rellenado de formularios.
- Evaluación de cuantización en producción: comparar `bfp4-packed/` y `bfp8-packed/` con las métricas KL publicadas para decidir el compromiso precisión/rendimiento antes de desplegar en clústeres con varios chips (TP2/TP4).
- Investigación en formatos block floating point: usar el modelo como banco de pruebas para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en modelos MoE, con paridad greedy 32/32 verificada frente al modelo base.
- Despliegue en clúster multi-chip: escalar a 2 o 4 chips en configuración tensor-parallel (TP2/TP4) para aumentar el throughput agregado (hasta 186,39 tokens/s estables en TP2 con `bfp4-packed/`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de cuantización y de rendimiento en hardware Tenstorrent Blackhole `p300c` (180 W TDP por chip, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`, `tensix-runner ce67aea`, paridad greedy 32/32):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Estable | W | J/tok | KL media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 | 0,0636 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 | 0,0488 |
| `bfp4-packed/` | 2 (TP2) | 1 146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 | 0,0636 |
| `bfp8-packed/` | 2 (TP2) | 1 050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 | 0,0488 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 | 0,0636 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 | 0,0488 |

## Requisitos de hardware

- VRAM/DRAM: no aplica en el sentido habitual de GPU; los pesos empaquetados ocupan 13,246 GB (`bfp4-packed/`) y 22,802 GB (`bfp8-packed/`). El repositorio completo pesa 34,2 GB.
- Hardware objetivo: aceleradores Tenstorrent Blackhole, en concreto el chip `p300c` de 180 W TDP por chip; el autor cita TT-QuietBox 2 como plataforma de referencia.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4).
- GPU convencionales: la información disponible no documenta ejecución en GPU NVIDIA/AMD para esta variante empaquetada; el modelo base `openai/gpt-oss-20b` está diseñado para caber en torno a 16 GB de memoria con MXFP4.
- Despliegue: `tensix-runner` (>= ce67aea) con `ttnn 0.83.0`; descarga con `hf download` y desempaquetado a BF16 con `tensix_bfp.packed unpack` del proyecto `tensix-bfp-gptq`.
- Throughput y latencia: ver tabla de benchmarks (pp512, tg128, d4096, régimen estable, vatios y J/token). El mejor J/token es 0,569 con `bfp4-packed/` en un chip.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts` | 21B | 3,6B | no disponible | Apache 2.0 | Tenstorrent Blackhole | Cuantización BFP4/BFP8 de Tenstorrent; KL 0,0636/0,0488 |
| `openai/gpt-oss-20b` | 21B | 3,6B | no disponible | Apache 2.0 | GPU (≈16 GB) | Modelo base con MXFP4; formato harmony obligatorio |
| `openai/gpt-oss-120b` | 117B | 5,1B | no disponible | Apache 2.0 | GPU 80 GB (H100, MI300X) | Versión mayor para producción y razonamiento intensivo |
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` | 21B | 3,6B | no disponible | Apache 2.0 | Tenstorrent Blackhole | Variante Tenstorrent citada en instrucciones de descarga; no se detallan diferencias |

## Limitaciones y advertencias

- Debe usarse con el formato de respuesta `harmony` de OpenAI; con otros formatos no funciona correctamente.
- La cuantización `bfloat4_b` introduce una degradación medible (KL media 0,0636 frente a 0,0488 en 8 bits); para tareas sensibles a la precisión puede ser preferible `bfp8-packed/`.
- La evaluación de la degradación KL solo cubre 8 188 posiciones de texto plano en inglés y coreano; no hay evidencia sobre otros idiomas ni sobre tareas de razonamiento o código.
- El modelo está empaquetado para el stack Tenstorrent (`tt-metal`/`ttnn`/`tensix-runner`); no se documenta compatibilidad con `llama.cpp`, vLLM, Ollama o TGI para estos pesos.
- La cadena de pensamiento completa no está pensada para mostrarse al usuario final.
- El recuento de parámetros del repositorio está sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; aplican los del modelo base `openai/gpt-oss-20b`.
- Licencia Apache 2.0: permite uso comercial sin restricciones copyleft; deben respetarse `LICENSE`, `USAGE_POLICY` y `NOTICE` del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (120b): https://huggingface.co/openai/gpt-oss-120b
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Paper gpt-oss: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guías: https://cookbook.openai.com/topic/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Sitio del modelo: https://gpt-oss.com
