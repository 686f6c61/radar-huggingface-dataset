# netprojects/Looped-Qwen4

## Resumen

Looped-Qwen4 es un adaptador de profundidad recurrente (recurrent-depth) para el modelo Qwen4-35B-A3B, empaquetado por netprojects para su ejecución en MLX y en GGUF/llama.cpp. El adaptador original fue diseñado y entrenado por Jason Titus y liberado bajo licencia MIT; netprojects no entrena nada, sino que convierte y empaqueta esos pesos para que funcionen con una única bandera en Mac, Windows y Linux. La idea central es reutilizar las capas centrales del modelo (capas 12 a 27, es decir, 16 de 40) ejecutándolas dos o tres veces, con capas de mezcla adicionales entre pasadas, para mejorar el razonamiento sin cambiar los pesos del modelo base.

El modelo base es Qwen4-35B-A3B, un Mixture-of-Experts de Qwen con 35B de parámetros totales (de ahí el sufijo A3B, que indica aproximadamente 3B activos). El repositorio de Looped-Qwen4 es muy ligero (0,1 GB) y contiene únicamente los pesos del bucle: un GGUF de 94 MB en F32 y dos carpetas MLX de 24 MB (2 pasadas) y 25 MB (3 pasadas). Los parámetros totales reportados en safetensors (23.412.746) corresponden solo a los ficheros del adaptador, no al modelo base completo.

La relevancia actual de este proyecto radica en que permite aumentar el cómputo en tiempo de inferencia (test-time compute) mediante razonamiento latente recurrente, una línea de investigación descrita en el artículo de Geiping et al. (2025) sobre recurrent depth. Con dos pasadas se obtiene un macro score de 76,5 frente a 75,4 en modo plano, y con tres pasadas se llega a 81,1, a costa de una reducción de velocidad de aproximadamente el 75 % y el 60 % respectivamente respecto al modelo plano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente sobre transformer MoE (Qwen4-35B-A3B); capas centrales 12-27 (16 de 40) reejecutadas 2 o 3 veces con capas de mezcla entre pasadas |
| Parametros totales | 23.412.746 (solo pesos del adaptador en safetensors); modelo base Qwen4-35B-A3B con 35B totales |
| Parametros activos | No disponible (el modelo base es MoE A3B, aproximadamente 3B activos; el adaptador no añade parámetros activos significativos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en F32 (GGUF) y en MLX (2 y 3 pasadas); los builds del modelo base empaquetados por netprojects incluyen MLX 3-bit, 4-bit y 5-bit, y GGUF Q4_K_XL |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos del bucle de Jason Titus; el modelo base es de Qwen) |
| Formato de pesos | GGUF (looped-qwen4-loop.gguf, 94 MB F32) y MLX (mlx/default_t2/, 24 MB; mlx/default_t3/, 25 MB) |

## Arquitectura y entrenamiento

El adaptador implementa profundidad recurrente sobre el transformer MoE Qwen4-35B-A3B. Concretamente, las capas centrales del modelo (capas 12 a 27, 16 de las 40 totales) se ejecutan dos o tres veces seguidas, y entre cada pasada se aplican unas capas de mezcla ligeras que combinan las representaciones. El modelo base permanece intacto: el adaptador solo añade los pesos de mezcla necesarios para que las pasadas sucesivas sean coherentes. Este esquema se inspira en el enfoque de razonamiento latente recurrente descrito por Geiping et al. (2025) en el artículo "Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach" (arXiv:2502.05171).

Los pesos del bucle fueron entrenados por Jason Titus para dos y tres pasadas, y se publican bajo licencia MIT. Netprojects solo ha realizado la conversión de formato (copia MLX sin cambios y conversión a GGUF) y el empaquetado para su ejecución. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el adaptador. Tampoco se documenta ninguna innovación adicional más allá de la propia recurrencia de profundidad y del mecanismo LoopCD (LoopCD-Hidden) descrito en el write-up de Titus, que actúa como control de la dinámica de las pasadas.

## Capacidades

- Generación de texto y razonamiento mejorado: al ejecutar las capas centrales dos o tres veces, el modelo gana capacidad de razonamiento sobre los mismos pesos, con un macro score que sube de 75,4 (plano) a 76,5 (2 pasadas) y 81,1 (3 pasadas).
- Razonamiento multi-paso latente: la recurrencia permite cómputo adicional en tiempo de inferencia sin necesidad de generar cadenas de texto explícitas.
- Compatibilidad con el modelo base Qwen4-35B-A3B: hereda las capacidades del modelo base (generación, código, matemáticas, tool calling), aunque la model card solo verifica texto.
- Ajuste de profundidad mediante banderas: `--loop 1` / `--passes 1` (modelo plano), `--loop 2` / `--passes 2` (recomendado, LoopCD 0,20) y `--loop 3` / `--passes 3` (más profundo, LoopCD 0,15).
- Ejecución multiplataforma: soporte en MLX (Apple Silicon) y GGUF/llama.cpp (Mac, Windows, Linux) con el parche y el binario `llama-server` proporcionados.
- Igualdad exacta en modo plano: con una pasada, la salida coincide exactamente con el modelo plano (mismos tokens y top-5) en Q4_K_XL de llama.cpp (Metal) y en LayerFit 4-bit de MLX.
- No se ha verificado entrada de imagen con el bucle; las pruebas son solo de texto.

## Casos de uso

- Razonamiento matemático y lógico de mayor precisión: usar `--passes 2` o `--passes 3` en tareas de matemáticas y lógica donde el modelo plano se queda corto, aprovechando el aumento de macro score (hasta 81,1 con 3 pasadas) sin cambiar de modelo base.
- Despliegue local en Apple Silicon: ejecutar el adaptador con MLX en un Mac con chip M-series, usando los builds LayerFit 3-bit, 4-bit o 5-bit para ajustar el equilibrio entre calidad y memoria (20,8 GB de pico en 4-bit).
- Servicio de inferencia en llama.cpp: levantar un `llama-server` parcheado con `--loop 2 --jinja -ngl 99` sobre cualquier GGUF de Qwen4-35B-A3B, útil para integrar el modelo en pipelines existentes basados en llama.cpp.
- Evaluación comparativa de test-time compute: comparar el rendimiento del mismo modelo con 1, 2 y 3 pasadas para decidir el coste computacional óptimo en una aplicación concreta (por ejemplo, 90 tok/s en 1 pasada frente a 68 en 2 y 54 en 3 en M5 Max con MLX 4-bit).
- Investigación en razonamiento latente: reproducir y experimentar con el enfoque de profundidad recurrente de Geiping et al. sobre un modelo MoE grande, usando los pesos MIT de Titus y las herramientas de netprojects.
- Prototipado de asistentes con mayor profundidad de razonamiento en hardware de consumo: con menos de 1 GB de memoria adicional respecto al modelo plano, se puede activar el bucle en equipos con 24 GB de memoria unificada (GGUF Q4_K_XL con 23,9-24,9 GB de pico).
- Ajuste fino del compromiso latencia/calidad en producción: elegir 1, 2 o 3 pasadas según el presupuesto de latencia (aproximadamente 75 % de la velocidad plana con 2 pasadas y 60 % con 3).

## Benchmarks y rendimiento

Los datos de calidad proceden del scorecard de Jason Titus (vLLM, FP8, n=30-60 por suite) y no se han medido aún sobre los cuantizados de netprojects. Los datos de velocidad y memoria se midieron en un M5 Max.

| Metrica | Plano (1 pasada) | 2 pasadas | 2 pasadas + LoopCD 0,20 | 3 pasadas | 3 pasadas + LoopCD 0,15 |
|---|---|---|---|---|---|
| Macro score | 75,4 | 76,5 | 78,5 | 81,1 | 80,9 |

| Build | tok/s (1/2/3 pasadas) | Memoria pico (1/2/3 pasadas) |
|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-4bit (MLX) | 90 / 68 / 54 | 20,8 / 20,9 / 21,0 GB |
| Qwen4-35B-A3B-GGUF Q4_K_XL (llama.cpp Metal) | 88 / 64 / 50 | 23,9 / 24,4 / 24,9 GB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con el build MLX 4-bit, pico de 20,8 GB en 1 pasada y 21,0 GB en 3 pasadas; con GGUF Q4_K_XL, 23,9 GB en 1 pasada y 24,9 GB en 3 pasadas. El adaptador en sí añade menos de 1 GB.
- GPU recomendadas: Apple Silicon (M-series, probado en M5 Max) para MLX; para GGUF/llama.cpp se distribuyen binarios precompilados para Metal, CUDA, Vulkan y CPU.
- Cabe en GPU de consumo: sí, en equipos con 24 GB de memoria unificada o VRAM (por ejemplo, Mac con 24 GB o GPU con 24 GB para Q4_K_XL); los builds MLX 3-bit y 4-bit reducen el requisito por debajo de 21 GB.
- Opciones de despliegue: MLX mediante el paquete `looped-qwen4-mlx` y el comando `looped-qwen4 chat --passes N`; llama.cpp con el `llama-server` parcheado y la bandera `--loop N`. LM Studio, Ollama y llama.cpp estándar cargan los mismos ficheros pero ejecutan el modelo en modo plano, sin bucle.
- Latencia y throughput: en M5 Max, 90 tok/s (1 pasada), 68 tok/s (2 pasadas) y 54 tok/s (3 pasadas) con MLX 4-bit; 88 / 64 / 50 tok/s con GGUF Q4_K_XL en Metal. Dos pasadas rinden aproximadamente el 75 % de la velocidad plana y tres pasadas el 60 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (macro score) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4 (2-3 pasadas) | 35B totales (A3B) + adaptador de 23,4M | No disponible | 76,5 (2 pasadas) / 81,1 (3 pasadas) | MIT (adaptador) | Hugging Face, MLX y GGUF |
| Qwen4-35B-A3B plano | 35B totales (A3B) | No disponible | 75,4 | Licencia de Qwen (no especificada) | Hugging Face |
| Adaptador original de Jason Titus | 35B totales (A3B) + adaptador | No disponible | Mismos pesos que Looped-Qwen4 | MIT | Hugging Face (sliderforthewin/Looped-Qwen4-35B-A3B) |

No se dispone de información sobre otros modelos comparables de la misma categoría (adaptadores de profundidad recurrente sobre MoE) en la documentación proporcionada.

## Limitaciones y advertencias

- Solo se ha probado con texto; no se ha verificado la entrada de imagen con el bucle activo.
- MTP (drafting integrado) está desactivado mientras se usa el bucle, por lo que se pierden las aceleraciones de MTP.
- Requiere la herramienta propia (MLX) o el llama.cpp parcheado (GGUF). LM Studio, Ollama y llama.cpp estándar cargan los mismos ficheros pero ejecutan el modelo en modo plano, sin el bucle.
- Los ficheros de bucle solo existen para 2 y 3 pasadas (las que entrenó Jason Titus); no hay otras profundidades disponibles.
- Los datos de calidad provienen del scorecard de Titus (vLLM, FP8) y no se han medido sobre los cuantizados de netprojects, por lo que el rendimiento real de los builds MLX y GGUF puede diferir.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan los del modelo base Qwen4-35B-A3B.
- Licencia: el adaptador es MIT, pero el modelo base es de Qwen y su licencia no se detalla; verificar las condiciones de uso comercial del modelo base antes de desplegar en producción.
- El proyecto no está afiliado a Qwen ni al autor del bucle; el mantenimiento depende de netprojects y de los repositorios de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Looped-Qwen4
- Adaptador original de Jason Titus: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Write-up de Jason Titus: https://blog.tiltastech.com/projects/looped-qwen4-35b-recurrent-depth
- Código de Jason Titus: https://github.com/jasontitus/loopedqwen
- Herramienta, parche de llama.cpp y binarios: https://github.com/internet-projects/looped-qwen4
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Artículo sobre recurrent depth: https://arxiv.org/abs/2502.05171
