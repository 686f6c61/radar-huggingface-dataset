# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix

## Resumen

`gpt-oss-20b-Tenstorrent-Tensix` es un empaquetado cuantizado del modelo `openai/gpt-oss-20b` publicado por Xylolabs, preparado específicamente para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante la pila `tt-metal`/`ttnn`. No es un modelo nuevo: es una conversión de los pesos originales de OpenAI a los formatos de bloque flotante propietarios de Tenstorrent, `bfloat4_b` y `bfloat8_b`, con dos variantes empaquetadas (`bfp4-packed/` y `bfp8-packed/`) que ofrecen distintos compromisos entre tamaño, fidelidad numérica y rendimiento.

El modelo base es un transformer de mezcla de expertos (MoE) de 21.000 millones de parámetros totales con 3.600 millones activos por token, entrenado por OpenAI con el formato de respuesta Harmony y publicado bajo licencia Apache 2.0. La aportación de Xylolabs es hacer viable su inferencia en hardware Tenstorrent: el paquete `bfp4-packed/` ocupa 13,246 GB y el `bfp8-packed/` 22,802 GB, con divergencias KL medias de 0,0636 y 0,0488 respectivamente frente al modelo en BF16.

Es relevante porque demuestra que un modelo de razonamiento de gama 20B puede ejecutarse en silicio no-GPU con cuantización de bloque flotante nativa, con cifras de rendimiento publicadas (hasta 186 tokens/s en decodificación en dos chips Blackhole) y consumo energético medido en julios por token. Para desarrolladores que trabajan con hardware Tenstorrent o que evalúan alternativas de despliegue energéticamente eficientes, es una referencia concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base `openai/gpt-oss-20b` |
| Parametros totales | 21B (modelo base) |
| Parametros activos | 3.6B (modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados) y `bfloat8_b` (atencion, expertos enrutados y LM head segun variante); resto en BF16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/` (formato Tensix packed, descomprimible a BF16 con `tensix_bfp.packed unpack`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de OpenAI con 21B de parámetros totales y 3,6B activos por token, entrenado con el formato de respuesta Harmony, que es obligatorio para que el modelo funcione correctamente. OpenAI lo post-entrenó con cuantización MXFP4 sobre los pesos del MoE, lo que permite que la versión original quepa en 16 GB de memoria. El modelo base dispone de razonamiento configurable en tres niveles (bajo, medio, alto), cadena de pensamiento completa accesible al desarrollador y capacidades nativas de llamada a funciones, navegación web y ejecución de código Python.

La conversión de Xylolabs no reentrena el modelo: aplica cuantización de bloque flotante (block floating point, BFP) propia de Tenstorrent mediante su herramienta `tensix-bfp-gptq`. En `bfp4-packed/` los expertos enrutados pasan a `bfloat4_b` y la atención y la LM head a `bfloat8_b`, con el resto en BF16; en `bfp8-packed/` atención, expertos enrutados y LM head van en `bfloat8_b` y el resto en BF16. La fidelidad se mide con divergencia KL sobre 8.188 posiciones de texto plano en inglés y coreano: 0,0636 para `bfp4-packed/` y 0,0488 para `bfp8-packed/`. El paquete también documenta paridad codiciosa 32/32 frente al modelo de referencia.

## Capacidades

- Generación de texto con razonamiento configurable en tres niveles de esfuerzo (bajo, medio, alto).
- Cadena de pensamiento completa expuesta al desarrollador mediante etiquetas think, útil para depuración y trazabilidad.
- Llamada a funciones y herramientas (tool calling / function calling) nativa.
- Capacidades agénticas: navegación web y ejecución de código Python.
- Salidas estructuradas (Structured Outputs).
- Ajuste fino (fine-tuning) permitido por licencia y por diseño del modelo base.
- Multilingüismo: la evaluación de la cuantización cubre inglés y coreano; el conjunto completo de idiomas soportados no está disponible.
- Inferencia optimizada para Tenstorrent Tensix con decodificación trazada y soporte de paralelismo tensorial (TP2, TP4).

## Casos de uso

- **Despliegue en hardware Tenstorrent Blackhole o Wormhole**: el paquete está pensado para ejecutarse con `tensix-runner` sobre chips Blackhole `p300c` o configuraciones multi-chip TP2/TP4, ofreciendo una alternativa a GPU para inferencia de modelos de razonamiento de 20B con consumo medido en julios por token.
- **Razonamiento agéntico en entornos con restricciones energéticas**: con 0,569 J/token en un solo chip Blackhole con `bfp4-packed/` y decodificación a 123,60 tokens/s, es adecuado para agentes que ejecutan bucles multi-paso donde el coste energético importa.
- **Asistentes de código con ejecución de Python**: el modelo base soporta ejecución de código Python y tool calling, por lo que puede integrarse en pipelines que resuelven tareas de programación con verificación intermedia.
- **Generación de salidas estructuradas para APIs**: el soporte de Structured Outputs permite usarlo como backend de extracción de datos o generación de JSON validado en servicios internos.
- **Evaluación de cuantización de bloque flotante**: el paquete incluye métricas KL y paridad codiciosa, lo que lo convierte en una referencia práctica para investigadores que comparan `bfloat4_b` frente a `bfloat8_b` en modelos MoE.
- **Prototipado de modelos de razonamiento en local**: con 13,246 GB empaquetados en la variante `bfp4-packed/`, es viable en estaciones con aceleradores Tenstorrent de gama de entrada para experimentación con razonamiento configurable.
- **Ajuste fino posterior sobre el modelo base**: al mantener la licencia Apache 2.0 y el formato del modelo original, se puede partir de él para especializaciones de dominio antes de volver a cuantizar.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP por chip, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`, `tensix-runner ce67aea`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1.146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1.050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Fidelidad de la cuantización:

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 13,246 | 0,0636 |
| `bfp8-packed/` | 22,802 | 0,0488 |

La KL se calcula sobre 8.188 posiciones de texto plano en inglés y coreano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria**: no aplica VRAM; el paquete está orientado a memoria de aceleradores Tenstorrent. El tamaño empaquetado es de 13,246 GB (`bfp4-packed/`) y 22,802 GB (`bfp8-packed/`), más el espacio de trabajo al descomprimir a BF16.
- **GPU recomendadas**: no es un paquete para GPU NVIDIA o AMD; requiere hardware Tenstorrent Tensix (Blackhole `p300c`, Wormhole). El modelo base `openai/gpt-oss-20b` en su formato original sí cabe en 16 GB de memoria en GPU.
- **Consumer GPU**: no aplica a este paquete; para GPUs de consumo habría que usar la versión original de OpenAI.
- **Opciones de despliegue**: `tensix-runner` (>= `ce67aea`), con soporte de TP2 y TP4; descompresión a BF16 con `tensix_bfp.packed unpack` de `tensix-bfp-gptq`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- **Latencia y throughput**: ver tabla de benchmarks; en un chip Blackhole, `bfp4-packed/` alcanza 123,60 tokens/s en tg128 d0 y 138,46 tokens/s en régimen estable; con TP2 sube a 183,63 y 186,39 tokens/s respectivamente.
- **Consumo**: 78,7 W en un chip con `bfp4-packed/` (0,569 J/token) y 117,7 W con TP2 (0,631 J/token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gpt-oss-20b-Tenstorrent-Tensix` (este) | 21B totales / 3,6B activos | no disponible | 123,60-186,39 tok/s en Blackhole segun configuracion | Apache 2.0 | Hugging Face, 125 descargas |
| `openai/gpt-oss-20b` | 21B totales / 3,6B activos | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face, modelo base |
| `openai/gpt-oss-120b` | 117B totales / 5,1B activos | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face, cabe en una GPU de 80 GB |
| Otras cuantizaciones de `gpt-oss-20b` (GGUF, MXFP4) | 21B totales / 3,6B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La diferencia clave frente a otras distribuciones del mismo modelo base es el backend: este paquete solo funciona en Tenstorrent Tensix, mientras que las versiones GGUF o MXFP4 están orientadas a GPU y CPU convencionales.

## Limitaciones y advertencias

- **Dependencia de hardware**: el paquete solo se ejecuta en aceleradores Tenstorrent Tensix con `tensix-runner`; no es portable a GPU NVIDIA/AMD ni a CPU sin descomprimir a BF16 y usar otra pila de inferencia.
- **Formato Harmony obligatorio**: el modelo base solo funciona correctamente con el formato de respuesta Harmony; usarlo fuera de ese formato produce resultados incorrectos.
- **Cadena de pensamiento no apta para usuario final**: el modelo base expone su razonamiento completo mediante etiquetas think, y OpenAI advierte explícitamente de que no debe mostrarse a usuarios finales.
- **Pérdida de fidelidad por cuantización**: la variante `bfp4-packed/` tiene una KL media de 0,0636 frente a 0,0488 de `bfp8-packed/`; para tareas sensibles a precisión conviene la variante de 8 bits.
- **Idiomas**: no se documenta la lista completa de idiomas soportados; la evaluación de la cuantización solo cubre inglés y coreano.
- **Contexto**: la longitud de contexto no está disponible en la información proporcionada; hay que consultar la model card del modelo base.
- **Riesgo de alucinación**: no se han publicado evaluaciones de alucinación en la información disponible; como cualquier LLM, requiere verificación en producción.
- **Marca y afiliación**: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones copyleft, pero deben respetarse los avisos de `LICENSE`, `USAGE_POLICY` y `NOTICE` del modelo base.
- **Madurez del ecosistema**: 125 descargas y 0 likes en el momento de la consulta; el proyecto depende de un runner concreto (`tensix-runner >= ce67aea`) y de una versión específica de `ttnn` (0.83.0) para reproducir los benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (versión 120b): https://huggingface.co/openai/gpt-oss-120b
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato Harmony: https://github.com/openai/harmony
- Repositorio gpt-oss de OpenAI: https://github.com/openai/gpt-oss
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Sitio del modelo: https://gpt-oss.com
