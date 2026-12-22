# WaveCut/Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all

## Resumen

Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all es un repositorio de adaptadores de bucle (loop adapters) para el modelo base DeepSeek-V4.1-Flash-1214, publicado por el usuario WaveCut. No es un modelo completo: contiene dos ficheros `.ninfer` de 0,13 GiB cada uno que implementan un mecanismo de profundidad recurrente (recurrent-depth) sobre las capas 24-35 del modelo base, haciendo que se ejecuten dos o tres veces por token con una cabeza de parada (halting head) que decide si merece la pena iterar más.

El artefacto está diseñado exclusivamente para NInfer-all, un fork del motor de inferencia NInfer mantenido por el propio autor (iamwavecut/ninfer-all). El NInfer original no lo soporta. Los adaptadores se cargan al arrancar mediante la opción `--loop-adapter` y se combinan con el artefacto base cuantizado DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS y su tabla Engram.

La relevancia de este lanzamiento radica en que permite evaluar técnicas de razonamiento recurrente (looped transformers) sobre un modelo MoE de gran tamaño en hardware de consumo (una RTX 4090 de 48 GB), con métricas de rendimiento publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bucle sobre transformer MoE con profundidad recurrente (capas 24-35) |
| Parametros totales | No disponible (adaptador de 0,13 GiB en FP32; el modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se han medido prompts de hasta 64.000 tokens) |
| Tipos de cuantizacion | Adaptador en FP32 (cabezas de parada en BF16); el modelo base se distribuye en IQ2_XXS y la tabla Engram en IQ4_NL |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propietario de NInfer) |

## Arquitectura y entrenamiento

El adaptador implementa una técnica de profundidad recurrente (looped transformer) sobre el modelo base DeepSeek-V4.1-Flash-1214. Concretamente, las capas 24-35 del modelo se ejecutan dos o tres veces por token, y una cabeza de parada (halting head) decide token a token si detener las iteraciones adicionales cuando más pasadas no aportan mejora. Se incluyen dos variantes de adaptador:

- 0xMagnus (revisión `6f869ec5`): tres pasadas por defecto, LoopCD 0.3, parada en 0.5.
- Jason Titus (revisión `ff3424b7`): dos pasadas por defecto, LoopCD 0.3; su cabeza de parada opera a partir de tres pasadas.

El mecanismo LoopCD-Hidden aplica un peso configurable (por defecto 0,3) sobre la última pasada. Ambos adaptadores solo iteran mientras el modelo "piensa"; una petición sin modo de razonamiento activado se ejecuta sin LoopCD. Los adaptadores no contienen pesos del modelo base ni tokenizador.

Los datos de entrenamiento de los adaptadores (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con profundidad de cómputo adaptativa por token.
- Modo de razonamiento (thinking) con iteraciones recurrentes controladas por cabeza de parada.
- Control configurable de pasadas (`--loop-passes`, de 1 a 8), umbral de parada (`--loop-halt-threshold`) y peso LoopCD (`--loop-cd-omega`).
- Hereda las capacidades del modelo base DeepSeek-V4.1-Flash-1214 (no detalladas en la información disponible).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en razonamiento recurrente: permite comparar el rendimiento del modelo base frente a las variantes con 2 y 3 pasadas sobre las capas 24-35, evaluando el impacto de la profundidad adaptativa en tareas de razonamiento.
- Evaluación de eficiencia en hardware de consumo: con una RTX 4090 de 48 GB y expertos en memoria host, el autor publica métricas de latencia y throughput que permiten decidir si el coste de las pasadas adicionales compensa en producción.
- Inferencia con contexto largo: se han medido prompts de 64.000 tokens con tiempos de primer token de 31,3 s (base) a 37,5 s (0xMagnus), útil para tareas de análisis de documentos extensos donde el razonamiento iterativo mejora la calidad.
- Prototipado de técnicas de halting dinámico: la cabeza de parada permite estudiar cuándo un token deja de beneficiarse de más cómputo, aplicable a optimización de presupuestos de inferencia.
- Despliegue experimental en entornos NInfer-all: integración mediante `ninfer-serve` con `--loop-adapter` para servir el modelo con las variantes de bucle en pipelines de investigación.
- Comparación de adaptadores: los dos ficheros incluidos (0xMagnus y Jason Titus) permiten evaluar configuraciones distintas de pasadas y umbrales de parada sobre el mismo artefacto base.

## Benchmarks y rendimiento

Mediciones publicadas por el autor el 22 de diciembre de 2026 en una RTX 4090 (450 W, 48 GB), con el artefacto IQ2_XXS y su tabla Engram, expertos en memoria host fijada, caché de expertos de 6.912 MiB y sin drafts:

| Ejecución | Tokens de entrada | Tiempo al primer token | Prompt | Decodificación |
|---|---:|---:|---:|---:|
| Modelo base | 4.096 | 5,6 s | 727 tok/s | 28,7 tok/s |
| Modelo base | 64.000 | 31,3 s | 2.050 tok/s | 27,8 tok/s |
| 0xMagnus | 4.096 | 8,9 s | 460 tok/s | 23,0 tok/s |
| 0xMagnus | 64.000 | 37,5 s | 1.709 tok/s | 20,3 tok/s |
| Jason Titus | 4.096 | 7,2 s | 568 tok/s | 27,4 tok/s |
| Jason Titus | 64.000 | 33,3 s | 1.923 tok/s | 24,4 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: 0,13 GiB en FP32 por fichero; el modelo base cuantizado IQ2_XXS con tabla Engram IQ4_NL requiere memoria adicional no detallada.
- GPU recomendada según las mediciones del autor: RTX 4090 de 48 GB con expertos en memoria host fijada y caché de expertos de 6.912 MiB.
- Cabe en GPU de consumo: sí, en una RTX 4090 de 48 GB (versión de 48 GB), con residencia de expertos en host.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), build `2026-12-22.4` o posterior, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer original no lo soporta.
- Latencia y throughput: según la tabla anterior, entre 20,3 y 28,7 tok/s de decodificación y entre 5,6 y 37,5 s de tiempo al primer token según configuración y longitud de prompt.

## Comparativa con modelos similares

| Modelo | Tipo | Pasadas por token | Licencia | Motor | Rendimiento publicado |
|---|---|---|---|---|---|
| Este adaptador (0xMagnus) | Adaptador de bucle | 3 por defecto | MIT | NInfer-all | 23,0 tok/s (4k), 20,3 tok/s (64k) |
| Este adaptador (Jason Titus) | Adaptador de bucle | 2 por defecto | MIT | NInfer-all | 27,4 tok/s (4k), 24,4 tok/s (64k) |
| Modelo base DeepSeek-V4.1-Flash-1214 | MoE sin bucle | 1 | No disponible | NInfer-all | 28,7 tok/s (4k), 27,8 tok/s (64k) |

No se dispone de datos sobre otros adaptadores de bucle comparables ni sobre el rendimiento de calidad de las variantes frente al modelo base.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el artefacto no funciona con el NInfer original ni con otros motores de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Requiere el modelo base DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS y la tabla Engram IQ4_NL, que no están incluidos en el repositorio.
- Los adaptadores no contienen pesos del modelo base ni tokenizador; su uso aislado no es posible.
- El bucle solo se activa en modo de razonamiento; las peticiones sin thinking se ejecutan sin LoopCD, por lo que el beneficio depende de la configuración de la petición.
- Coste computacional: las pasadas adicionales reducen el throughput de decodificación entre un 5 % y un 20 % según la variante y la longitud del prompt.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.
- Licencia MIT en el adaptador; las condiciones del modelo base deben consultarse en su propio repositorio.
- El proyecto depende de financiación externa según el autor, lo que puede afectar al mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adaptador 0xMagnus original: https://huggingface.co/0xMagnus/Looped-DeepSeek-V4.1-Flash-1214
- Adaptador Jason Titus original: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash-1214
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-22.4
- Documentación técnica: https://iamwavecut.github.io/ninfer-all/docs/looped-deepseek.html#looped-deepseek-v41
- Artefacto base IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Contacto del autor: https://selit.ski/#contact
