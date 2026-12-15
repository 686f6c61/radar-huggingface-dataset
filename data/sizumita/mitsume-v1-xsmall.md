# sizumita/mitsume-v1-xsmall

## Resumen

`mitsume-v1-xsmall` es un modelo neuronal de conversión kana-kanji (IME japonés) desarrollado por sizumita, diseñado para inferencia en CPU con latencia ultrabaja (aproximadamente 10 ms p50 en Apple M4 y 13,7 ms en CPU Intel con F16C). Con 27,6 millones de parámetros totales y un peso de 50,9 MB en FP16, el modelo forma parte de la familia `mitsume-v1`, que cubre desde 9,95M hasta 252,5M de parámetros.

El modelo resuelve la conversión de texto kana a kanji en tiempo real sobre dispositivos locales, sin depender de servicios en la nube, mediante una arquitectura híbrida que combina un pruner CRF semi-Markov auto-condicionado con un CharLM bidireccional de 3 niveles sobre una retícula de diccionario unificada Mozc + Sudachi. En la evaluación AJIMEE Bench (200 ítems, exact match Top-1) obtiene un 90,0% de Acc@1 con un CER del 1,33%, superando a modelos de mayor tamaño como zenz-v2.5-medium (309,5M, 88,5%) o sweet-zenz-v1.2-small (90,5M, 89,0%).

Su relevancia radica en ofrecer una alternativa open source (Apache 2.0) y ejecutable en CPU para un caso de uso históricamente dominado por motores propietarios o modelos de mayor tamaño, con soporte de personalización de estilo de escritura y diccionarios de usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pruner CRF semi-Markov auto-condicionado + CharLM bidireccional de 3 niveles |
| Parametros totales | 27.574.857 (27,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 120 caracteres de contexto izquierdo y 32 de contexto inverso (CharLM) |
| Tipos de cuantizacion | FP16 (pesos) + INT8 (embeddings de palabras con hash); edición MLX pre-cuantizada en INT8 |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 (pesos y config); léxico incluido derivado de Mozc (BSD-3-Clause) y SudachiDict (Apache 2.0) |
| Formato de pesos | safetensors (`model.safetensors`, 50,9 MB) |

## Arquitectura y entrenamiento

`mitsume-v1-xsmall` combina dos componentes principales. El primero es un **Self-Conditioned Semi-Markov CRF Pruner** con un transformer de 2 capas (`d_model=160`, 4 cabezas, auto-condicionado en la capa 1), un EdgeStack de 2 capas (`ffn=320`) y embeddings de palabras con hash en INT8 (`131.071 × 16`), lo que suma 2,6M parámetros neuronales más 2,2M de embeddings con hash. El segundo es un **CharLM bidireccional compartido** de 6 capas (`d_model=512`, 8 cabezas, `ffn=2048`, 22,8M parámetros) que aporta contexto izquierdo de hasta 120 caracteres y contexto inverso de 32 caracteres.

El modelo opera sobre una retícula de diccionario unificada construida a partir de Mozc y SudachiDict, almacenada en `lexicon.dict` con mapeo de memoria. Incluye además un léxico de inglés escrito en romaji (`english.dat`). Entre las innovaciones destacables están la fusión CharLM de 3 niveles, el pruner con auto-condicionamiento y las características de personalización en 4 ejes de estilo de escritura (numerales, ancho alfanumérico, ancho de símbolos y contadores nativos), historial de 7 columnas de entradas recientes, léxico de usuario y diccionarios extra `.mdict` con copia cero.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Conversión neuronal kana-kanji para IME japonés con latencia de aproximadamente 10 ms en CPU.
- Inferencia local en macOS, Linux y Windows mediante `mitsume-engine`.
- Personalización en 4 ejes de estilo de escritura: numerales, ancho alfanumérico, ancho de símbolos y contadores nativos.
- Historial de entradas recientes de 7 columnas para adaptación contextual.
- Soporte de léxico de usuario y diccionarios extra `.mdict` con copia cero.
- Manejo de inglés escrito en romaji mediante `english.dat`.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **IME de escritorio en macOS, Linux y Windows**: integrar el modelo en un motor de entrada local mediante `mitsume-engine` para ofrecer conversión kana-kanji en tiempo real con latencia de ~10 ms en Apple M4 y ~13,7 ms en CPU Intel, sin conexión a red.
- **Teclados para dispositivos de recursos limitados**: desplegar el modelo en equipos sin GPU gracias a sus 50,9 MB en FP16 y a la variante MLX INT8 de 34,0 MB, manteniendo un 89,0% de Acc@1 en AJIMEE Bench.
- **Aplicaciones de escritura con privacidad estricta**: procesar toda la conversión en el dispositivo del usuario sin enviar pulsaciones a servidores externos, algo crítico en entornos sanitarios, legales o corporativos.
- **Personalización de estilo editorial**: ajustar los 4 ejes de estilo (numerales, ancho alfanumérico, ancho de símbolos y contadores nativos) para adaptar la salida a manuales de estilo de una publicación o empresa.
- **Diccionarios de dominio específico**: cargar léxicos de usuario y diccionarios extra `.mdict` para terminología médica, jurídica o técnica sin reentrenar el modelo.
- **Evaluación y benchmarking de motores IME**: usar `mitsume-ggml-eval` para reproducir AJIMEE Bench sobre los 200 ítems y comparar variantes de la familia `mitsume-v1` o frente a motores alternativos como zenz, nagamochi o kanakanji-edge.
- **Prototipado de IME en investigación**: partir de un modelo Apache 2.0 con pesos abiertos para experimentar con arquitecturas de pruner CRF y fusión CharLM sin restricciones de licencia.

## Benchmarks y rendimiento

Evaluación sobre AJIMEE Bench (200 ítems, exact match Top-1, `JWTD_v2/v1`):

| Modelo | Familia | Parametros totales | AJIMEE Bench (Acc@1) |
|---|---|---:|---:|
| mitsume-v1-medium | mitsume-v1 | 252,5M | 95,5% |
| mitsume-v1-small | mitsume-v1 | 47,7M | 91,0% |
| mitsume-v1-nano | mitsume-v1 | 9,95M | 90,0% |
| **mitsume-v1-xsmall** | **mitsume-v1** | **27,6M** | **90,0%** (89,0% FP16) |
| sweet-zenz-v1.2-small | sweet-zenz | 90,5M | 89,0% |
| zenz-v2.5-medium | zenz | 309,5M | 88,5% |
| zenz-v3.1-small | zenz | 90,5M | 87,0% |
| nagamochi-v1 (stage2) | nagamochi | 99,6M | 86,5% |
| zenz-v3.2-small | zenz | 90,5M | 85,0% |
| zenz-v2.5-small | zenz | 90,5M | 84,5% |
| kanakanji-edge-33m | kanakanji-edge | 33,5M | 80,5% |
| jinen-v2-small | jinen | 109,5M | 80,5% |
| shuntelligence-M5 | shuntelligence | 15,8M | 77,5% |
| jinen-v2-xsmall | jinen | 35,7M | 73,5% |
| sweet-zenz-v1.2-xsmall | sweet-zenz | 22,5M | 72,5% |
| zenz-v3.2-xsmall | zenz | 22,5M | 71,5% |
| zenz-v3.1-xsmall | zenz | 22,5M | 69,5% |

Latencia y tasa de error de caracteres (CER):

| Modelo | CER | M4 CPU p50 | Intel CPU p50 (F16C) |
|---|---:|---:|---:|
| mitsume-v1-nano | 1,22% | 6,8 ms | 8,1 ms |
| **mitsume-v1-xsmall** | **1,33%** | **10,7 ms** | **13,7 ms** |
| mitsume-v1-small | 1,09% | 18,3 ms | 21,9 ms |
| mitsume-v1-medium | 0,49% | 33,5 ms | 41,3 ms |

Notas de evaluación: los modelos `mitsume-v1` se evaluaron con `mitsume-ggml-eval` en CPU con configuración por defecto; `zenz`, `sweet-zenz`, `nagamochi` y `kanakanji-edge` en FP32 con decodificación greedy sobre los mismos 200 ítems; `shuntelligence-M5` con `shuntelligence-open-engine-v2` en C++ y léxico limpio; las cifras de `jinen-v2` provienen de sus model cards oficiales.

## Requisitos de hardware

- **VRAM estimada**: no requiere GPU; el modelo está diseñado para CPU. Los pesos ocupan 50,9 MB en FP16 y la edición MLX INT8 34,0 MB.
- **GPU recomendadas**: no aplica; el caso de uso objetivo es CPU (Apple M4, CPU Intel con F16C, CPU ARM en general).
- **Consumer GPU**: innecesaria para el despliegue objetivo; el modelo cabe en cualquier equipo con al menos unos cientos de MB de RAM libre.
- **Opciones de despliegue**: `mitsume-engine` (Rust, con binario `mitsume-ggml-eval`), que utiliza `mitsume-ggml`; edición MLX para Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: p50 de 10,7 ms en Apple M4 CPU y 13,7 ms en Intel CPU con F16C; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | AJIMEE Bench (Acc@1) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| **mitsume-v1-xsmall** | 27,6M | 90,0% | Apache 2.0 | Hugging Face |
| mitsume-v1-nano | 9,95M | 90,0% | Apache 2.0 | Hugging Face |
| mitsume-v1-small | 47,7M | 91,0% | Apache 2.0 | Hugging Face |
| sweet-zenz-v1.2-small | 90,5M | 89,0% | no disponible | no disponible |
| zenz-v2.5-medium | 309,5M | 88,5% | no disponible | no disponible |
| kanakanji-edge-33m | 33,5M | 80,5% | no disponible | no disponible |
| shuntelligence-M5 | 15,8M | 77,5% | no disponible | no disponible |

`mitsume-v1-xsmall` iguala en precisión a `mitsume-v1-nano` con casi el triple de parámetros, pero se sitúa por encima de modelos de hasta 309,5M como `zenz-v2.5-medium` en AJIMEE Bench, con un tamaño de pesos de 50,9 MB frente a 422,5 MB del medium. Frente a `kanakanji-edge-33m` (tamaño comparable, 33,5M), la diferencia es de 9,5 puntos porcentuales de Acc@1. Las licencias de los modelos comparados no se detallan en la información disponible.

## Limitaciones y advertencias

- **Idioma único**: soporta únicamente japonés (con manejo de inglés en romaji); no es un modelo de propósito general ni multilingüe.
- **Tarea específica**: no realiza generación de texto abierta, razonamiento, código ni tool calling; su salida es la conversión kana-kanji sobre la retícula de diccionario.
- **Dependencia del léxico incluido**: la calidad depende de `lexicon.dict` (Mozc + SudachiDict) y de `english.dat`; el usuario debe verificar las licencias BSD-3-Clause y Apache 2.0 de esos componentes al redistribuir.
- **Contexto limitado**: el CharLM maneja 120 caracteres de contexto izquierdo y 32 de contexto inverso, insuficiente para documentos largos o dependencias muy alejadas.
- **Riesgo de errores en nombres propios y neologismos**: al operar sobre una retícula de diccionario, los términos fuera de léxico o de reciente creación pueden convertirse incorrectamente; se recomienda el uso de léxico de usuario y `.mdict` para dominios específicos.
- **Sesgos**: no se documentan sesgos específicos en la información disponible.
- **Licencia de uso comercial**: los pesos son Apache 2.0, lo que permite uso comercial, pero el léxico incluido tiene licencias propias que deben respetarse.
- **Madurez del proyecto**: el repositorio tiene 129 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de despliegue en producción a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/sizumita/mitsume-v1-xsmall
- Motor de inferencia: https://github.com/sizumita/mitsume-engine
- AJIMEE Bench: https://github.com/azooKey/AJIMEE-Bench
- Variante MLX: https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx
- Modelo nano: https://huggingface.co/sizumita/mitsume-v1-nano
- Modelo small: https://huggingface.co/sizumita/mitsume-v1-small
- Modelo medium: https://huggingface.co/sizumita/mitsume-v1-medium
- Mozc: https://github.com/google/mozc
- SudachiDict: https://github.com/WorksApplications/SudachiDict
