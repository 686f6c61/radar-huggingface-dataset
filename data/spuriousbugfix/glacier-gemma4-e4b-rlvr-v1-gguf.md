# spuriousbugfix/Glacier-Gemma4-E4B-RLVR-v1-GGUF

## Resumen

Glacier-Gemma4-E4B-RLVR-v1-GGUF es un ajuste fino del modelo Gemma 4 E4B instruct (variante cuantizada QAT en Q4_0) publicado por el usuario spuriousbugfix. El ajuste se realizó íntegramente en C# .NET 10 con la herramienta Glacier.Tune v1.15.0, sin usar Python ni conversiones intermedias, aplicando aprendizaje por refuerzo verificado (RLVR) con los algoritmos Dr. GRPO y DAPO sobre adaptadores PiSSA y LoRA+.

El modelo está orientado a tareas de programación y razonamiento con verificación automática: compilación de C# con Roslyn, validación de HLSL con DXC, comprobación de HTML/CSS/JS con `node --check` y ejecución aislada de Python. El resultado es un GGUF autocontenido de 4,80 GiB con 168 proyecciones adaptadas fusionadas directamente en los pesos Q4_0, manteniendo compatibilidad con el borrador especulativo F16 MTP de Google.

Es relevante ahora porque demuestra un pipeline completo de RLVR (generación de rollouts, verificación por compilador y fusión de adaptadores) ejecutado en hardware de consumo (RTX 4060 de 8 GB) y en un stack ajeno a Python, con una mejora medida de +10 puntos sobre el modelo base en el conjunto Gauntlet v2.0 (de 45/70 a 55/70) sin regresiones en la validación held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4 E4B); detalles internos de capas no disponibles |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible (el modelo base E4B puede ser de tipo eficiente, sin datos confirmados en la informacion) |
| Longitud de contexto | 32.768 tokens en llama.cpp (`-c 32768`); hasta 36.864 en Glacier.Engine |
| Tipos de cuantizacion | Q4_0 (pesos base cuantizados con QAT) |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | GGUF (fichero `Glacier-Gemma4-E4B-RLVR-v1-Q4_0.gguf`, 4,80 GiB, 498 tensores) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it-qat-q4_0-gguf`, una versión instruct con cuantización consciente del entrenamiento (QAT) en Q4_0. Sobre ella se aplicaron adaptadores PiSSA (r=8) con LoRA+ (factor 8x), y posteriormente se fusionaron 168 proyecciones adaptadas directamente en los tensores Q4_0 mediante `GgufMerger.Merge` (proceso de 6,5 s), preservando bit-exactos los 498 tensores restantes. La fusión mantiene la compatibilidad con el borrador especulativo F16 MTP (`mtp-gemma-4-E4B-it-F16.gguf`) en Metal 4, CUDA y Vulkan 1.4.

El entrenamiento RLVR se realizó con `Glacier.Tune v1.15.0` en C# .NET 10 sobre CUDA (RTX 4060 de 8 GB), usando Dr. GRPO + DAPO (clip 0,20 / 0,28), en 28 pasos de optimización (2 épocas, PpoEpochs=2, activaciones con checkpointing), con un tiempo total de 3.590,6 s, sin NaN ni OOM y con ratios de clip entre el 1,6 % y el 19,0 %. El corpus de entrenamiento consta de 379 prompts repartidos en 8 dominios de verificación real (355 en el pool de entrenamiento y 24 en validación held-out), con auditoría de zero-leakage frente a benchmarks: 0 colisiones en 10.540 13-gramos. Los rollouts fueron on-policy con G=4 y MaxTok=320, con 14 grupos registrados (35 all-pass, 31 all-fail).

## Capacidades

- Generación de texto y razonamiento de tipo instruct conversacional.
- Generación de código C# verificable con Roslyn (se observa 1/3 aciertos en el dominio `csharp_roslyn`, frente a 0/3 en la base).
- Generación de HLSL validable con DXC `cs_6_6`.
- Generación de HTML/CSS/JS verificable con `node --check`.
- Ejecución de código Python aislada (`python -I -B`) como señal de verificación.
- Generación de parches `unified_diff` coherentes (3/3 en validación).
- Tool calling / function calling (3/3 en `tool_call`).
- Capacidad de agente en varios pasos (6/6 en la categoría Agent/Security del Gauntlet v2.0).
- Aprendizaje en contexto de largo alcance (10/10 en NIAH con ventana de 32K en 12,5 s).
- Compatibilidad con decodificación especulativa mediante el borrador F16 MTP.
- Modo de verificación "verify-first" en Glacier.Serve para validación de compiladores/runtime.

## Casos de uso

- Asistente de refactorización de C# en producción: el modelo puede emitir cambios de código que se validan con el compilador Roslyn antes de aplicarse; este es precisamente el dominio en el que el ajuste RLVR mejoró sobre la base (de 0/3 a 1/3 con truncamiento a 384 tokens).
- Corrección de errores de compilación C# (por ejemplo, CS1503) en pipelines CI/CD: el Gauntlet v2.0 reporta 6/6 en agent/security con auto-curación Roslyn, lo que permite integrarlo en agentes que detectan y reparan fallos de compilación antes de desplegar.
- Generación de shaders HLSL validados por DXC: útil en pipelines de videojuegos o renderizado donde cada shader emitido puede verificarse contra el compilador antes de incluirlo en el build.
- Generación y validación de snippets HTML/CSS/JS mediante `node --check`: integrable en editores web o generadores estáticos que requieran garantizar que el fragmento producido compila sin errores de sintaxis.
- Autocompletado y generación de código Python en entornos aislados: el modelo ha sido entrenado con señales reales de `python -I -B`, lo que lo hace adecuado para asistentes de IDE que ejecutan y validan soluciones en sandbox.
- Agentes de programación multi-paso con tool calling: el modelo logra 3/3 en el dominio `tool_call` y 6/6 en Agent/Security, y además reduce los bucles de sobre-razonamiento (de 12 a 2), lo que ahorra tiempo y tokens en flujos agenticos.
- Recuperación y respuesta de largo contexto (NIAH): con 10/10 en NIAH a 32K, puede usarse para asistentes que responden preguntas sobre repositorios, documentación o registros extensos dentro de una sola ventana.
- Despliegue de bajo coste con decodificación especulativa: al ser compatible con el borrador F16 MTP y con Q4_0, permite servir el modelo en una GPU de gama media (por ejemplo RTX 4060) con un throughput de ~120 tok/s según el benchmark del autor.

## Benchmarks y rendimiento

| Conjunto | Modelo | Aciertos | Ratio | Formato limpio | Tiempo (s) | Decode |
|---|---|---:|---:|---:|---:|---:|
| Validación held-out (24 prompts, 8 dominios, T=0, MaxTok=384) | Base `gemma-4-E4B_q4_0-it.gguf` | 13/24 | 54,2 % | no disponible | no disponible | no disponible |
| Validación held-out (mismo) | RLVR Epoch 1 (14 pasos) | 14/24 | 58,3 % | no disponible | no disponible | no disponible |
| Validación held-out (mismo) | RLVR Epoch 2 (28 pasos, exportado) | 14/24 | 58,3 % | no disponible | no disponible | no disponible |
| Gauntlet v2.0 (70 retos, seed=202612, Apple M6 Metal 4, F16 MTP, verify-first) | Stock Gemma 4 E4B + F16 MTP (sin verify) | 45/70 | 64,3 % | 77,1 % | 510,7 | 109,8 t/s |
| Gauntlet v2.0 (mismo) | Stock Gemma 4 E4B + F16 MTP + verify + `gpt-oss-20b` critic | 55/70 | 78,6 % | 97,1 % | 911,6 | 104,5 t/s |
| Gauntlet v2.0 (mismo) | Glacier-Gemma4-E4B-RLVR-v1 (llama-server + F16 MTP + verify) | 55/70 | 78,6 % | 97,1 % | 857,3 | 122,1 t/s |

Por dominio en la validación held-out de 24 prompts, el checkpoint exportado obtiene: `csharp_roslyn` 1/3 (base 0/3), `python_runtime` 3/3, `tool_call` 3/3, `regex` 3/3, `unified_diff` 3/3, `final_answer` 1/3. Zero regresiones en los 8 dominios.

## Requisitos de hardware

- Tamaño del fichero GGUF: 4,80 GiB (5.154.941.280 bytes) en Q4_0. La inferencia requiere aproximadamente esa cantidad de VRAM más los overheads de KV cache en fp16 para el contexto elegido; a 32K de contexto la KV cache añade varios GB adicionales según la arquitectura (dato exacto no disponible).
- El modelo fue entrenado en una RTX 4060 de 8 GB con checkpointing de activaciones; la inferencia en Q4_0 cabe en GPUs de consumo como RTX 4060 Ti 8/16 GB, RTX 4070, RTX 4080 o RTX 4090 según el contexto elegido.
- Para contextos largos (32K–36K) se recomienda una GPU con al menos 12–16 GB de VRAM o cuantización de KV (fp16 es lo indicado en los ejemplos de uso).
- Opciones de despliegue: `llama-server` de llama.cpp con `-ngl 99 -c 32768`, `Glacier.Engine` (`strix-serve` con Metal 4/Vulkan 1.4), `Glacier.Cli` (`glacier serve` con CUDA/CPU/Metal) y `Glacier.Serve` como servidor compatible con la API de OpenAI.
- Se recomienda usar el borrador especulativo F16 MTP (`mtp-gemma-4-E4B-it-F16.gguf`) para acelerar la decodificación; en el benchmark del autor se obtiene ~122,1 tok/s de decodificación frente a 104,5–109,8 tok/s de la base.
- Latencia reportada: 10/10 en NIAH con 32K de contexto resueltos en 12,5 s; tiempos totales de Gauntlet v2.0 en 857,3 s frente a 911,6 s de la base + crítico de 20B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponible |
|---|---|---|---|---|---|
| Glacier-Gemma4-E4B-RLVR-v1-GGUF (este) | 7,46 B | 32K–36K | 55/70 Gauntlet v2.0; 14/24 held-out | Gemma | Hugging Face |
| `google/gemma-4-E4B-it-qat-q4_0-gguf` (base) | 7,46 B (aprox.) | mismo | 45/70 Gauntlet v2.0; 13/24 held-out | Gemma | Hugging Face |
| `unsloth/gemma-4-E4B-it-qat-GGUF` | 7,46 B (aprox.) | mismo | compatible con el borrador F16 MTP; resultados no disponibles | Gemma | Hugging Face |
| `gpt-oss-20b` (usado como crítico en el benchmark del autor) | ~20 B | no disponible en la informacion | 55/70 Gauntlet v2.0 con 21 llamadas al crítico | no especificada en la informacion | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no hay evaluación de sesgos publicada; al estar entrenado con foco en código y verificación, no se asegura comportamiento neutral en poblaciones o temas sensibles.
- Alucinación: persiste la limitación estructural del modelo base; el ajuste RLVR solo en dominios cubiertos por verificación (C#, Python, HLSL, HTML/CSS/JS, tool calling, regex y `unified_diff`).
- Contexto/idioma: la ventana práctica es de 32K (36K con Glacier.Engine); el único idioma declarado es inglés, y los dominios de verificación son en ese idioma.
- Truncamientos: el autor reporta que los fallos restantes en `csharp_roslyn`, `hlsl_dxc`, `html_css_js` y `final_answer` se debieron a truncamientos a 384 tokens en la evaluación, lo que sugiere sensibilidad a la longitud del turno.
- Licencia Gemma: no es permisiva como BSD/MIT; el uso comercial está sujeto a los términos de la Gemma Terms of Use, que incluyen obligaciones de redistribución de la licencia y avisos, y posible restricción en modelos derivados (consultar términos oficiales).
- Stack propietario: la parte del ecosistema Glacier (entrenamiento,`.Serve`, `.Cli`) es código propio con sus propias licencias no especificadas en la información; la interoperabilidad con llama.cpp está documentada.
- Reputación del repositorio: 0 descargas y 0 likes en el momento de la consulta; el autor no es el propietario del modelo base (spuriousbugfix, no Google).
- El check de "zero-leakage" se realizó contra un conjunto específico de benchmarks (Gauntlet v1/v2, Broad-66, Sleep A/B, Agentic Coding) y no garantiza ausencia de contaminación en conjuntos externos más amplios.
- La métrica de `final_answer` (1/3) y `csharp_roslyn` (1/3) indica que el modelo aún falla de forma consistente en tareas de respuesta final y corrección C# avanzada; en producción conviene usar verificación de compilador o runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spuriousbugfix/Glacier-Gemma4-E4B-RLVR-v1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
- Borrador especulativo MTP (referencia del autor): https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- Glacier.Engine: https://github.com/ian-cowley/Glacier.Engine
- Glacier.Inference: https://github.com/ian-cowley/Glacier.Inference
- Glacier.Serve: https://github.com/ian-cowley/Glacier.Serve
- Glacier.Tune: https://github.com/ian-cowley/Glacier.Tune
- Glacier.Cli: https://github.com/ian-cowley/Glacier.Cli
