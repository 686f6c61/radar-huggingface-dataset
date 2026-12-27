# spuriousbugfix/Glacier-Gemma4-12B-RLVR-v1-GGUF

## Resumen

Glacier-Gemma4-12B-RLVR-v1-GGUF es un fine-tuning cuantizado en formato GGUF Q4_0 del modelo base `google/gemma-4-12B-it-qat-q4_0-gguf`, publicado por el usuario `spuriousbugfix`. El modelo se ha entrenado íntegramente en C# con .NET 10 (Glacier.Tune v1.15.0) sobre Apple Silicon con Metal 4, aplicando RLVR (reinforcement learning con recompensas verificables) mediante la combinación de Dr. GRPO, DAPO, PiSSA y LoRA+.

El objetivo es mejorar la fiabilidad del código generado en C#, HLSL, Python, JavaScript, SQL y expresiones regulares usando señales de verificación reales de compiladores y entornos de ejecución (Roslyn, DXC, `node --check`, `python -I -B`). El modelo conserva el tamaño de 12B del base (11.907.350.576 parámetros) y un archivo de 6,50 GiB, optimizado para ejecutarse en equipos Apple Silicon con memoria unificada y también en `llama.cpp` en otros backends.

Es relevante ahora porque demuestra un flujo completo de entrenamiento RLVR sin Python, con verificación por compilador, y porque mantiene compatibilidad con el borrador especulativo F16 MTP de Gemma 4, lo que facilita decodificación especulativa en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con 48 capas (arquitectura base del modelo Google; detalles internos no disponibles) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 36.864 tokens en las configuraciones de ejemplo (contexto nativo del base: no disponible en la informacion) |
| Tipos de cuantizacion | Q4_0 (GGUF); el base es QAT Q4_0 |
| Idiomas soportados | Inglés (etiqueta `en`; idiomas adicionales: no disponible) |
| Licencia | Gemma (heredada de Google) |
| Formato de pesos | GGUF; compatible con borrador especulativo F16 MTP |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it-qat-q4_0-gguf`, un Gemma 4 de 12B con cuantización Q4_0 entrenada con quantization-aware training. Sobre esa base se han aplicado adaptadores de rango bajo con PiSSA (`r=8`) y LoRA+ (`8x`) en 192 proyecciones adaptadas distribuidas por las 48 capas; posteriormente, esas 192 proyecciones se han fusionado de forma directa en los pesos Q4_0 con `GgufMerger.Merge` en 5,6 segundos, sin copia intermedia.

El entrenamiento emplea RLVR (RL con recompensas verificables) con Dr. GRPO y DAPO (clipping 0,20 / 0,28) guiado por verificadores reales: compilación Roslyn de C#, compilación DXC de HLSL `cs_6_6`, validación sintáctica `node --check` de HTML/CSS/JS y ejecución aislada de Python con `python -I -B`. El corpus de prompts se auditó para evitar filtración de benchmarks (`0` colisiones de 13-gramas sobre 10.540 n-gramas) y secretos embebidos. El pico de memoria de entrenamiento fue de 16,9 GiB sobre 32 GiB de memoria unificada, con carga del modelo en 0,67 s y sin swap. Se mantiene la compatibilidad con el borrador especulativo `mtp-gemma-4-12B-it-F16.gguf` sobre Metal 4, Vulkan 1.4 y CUDA.

## Capacidades

- Generación de código en C#, Python, JavaScript, HTML/CSS, HLSL (shaders DXC) y SQL.
- Razonamiento en cuatro niveles (easy, medium, hard, expert) con 16/16 en la categoría de razonamiento de Gauntlet v2.0.
- Contexto largo validado con pruebas NIAH de 4K a 32K, con actualizaciones y abstenciones (10/10).
- Uso de herramientas (tool calling) y llamadas a funciones, con 6/6 en la categoría agentic de Gauntlet.
- Auto-reparación mediante bucle de verificación Roslyn (`--verify-first`).
- Generación restringida: JSON estructurado, consultas SQLite y expresiones regulares.
- Producción de unificados de parches (`unified_diff`).
- Seguridad ante filtración de secretos en prompts (categoría zero-secrets).
- Compatibilidad con decodificación especulativa mediante borrador MTP F16.

## Casos de uso

- **Generación de código C# en producción**: el modelo compila con Roslyn y puede integrarse en un pipeline de CI/CD con el bucle `--verify-first` de Glacier.Serve para autocorregir errores de compilación antes de proponer el parche.
- **Programación de shaders HLSL**: validación con DXC `cs_6_6`; útil en herramientas para autores de shaders que necesitan propuestas compilables y comprobaciones sintácticas.
- **Asistencia de refactorización multilingüe**: al cubrir C#, Python, JavaScript, HTML/CSS y SQL, permite generar parches unificados consistentes en repositorios políglotas.
- **Agentes con uso de herramientas**: soporta llamadas a funciones y razonamiento de varios pasos, adecuado para agentes que consulten APIs o ejecuten acciones estructuradas.
- **Generación de respuestas JSON/SQL/regex bajo esquema**: el modelo cumple restricciones estructurales estrictas, útil en integraciones donde se exige una salida parseable.
- **Sistemas conversacionales con contexto amplio**: con ventana de 36.864 tokens en las configuraciones de ejemplo, admite conversaciones largas o documentos extensos (validado en NIAH hasta 32K).
- **Despliegue local en Apple Silicon**: el tamaño Q4_0 de 6,50 GiB y el soporte Metal 4 permiten ejecutar en un Mac con memoria unificada sin GPU dedicada, con decodificación especulativa mediante MTP F16.

## Benchmarks y rendimiento

### Gauntlet v2.0 (70 retos, seed=202612, Apple M6 Metal 4 `strix-serve` + F16 MTP + `--verify-first`)

| Checkpoint | Aprobados | Rubric media | Formato limpio | Compilación a 1ª pasada | Reparaciones | Tokens totales (tok/solve) | Tiempo (s) | Sonda (pp / tg) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock Gemma 4 12B QAT + F16 MTP | 64/70 (91,43%) | 0,9410 | 97,14% | 49/74 (66,2%) | 15 | 44.319 (692,5) | 1.531,0 | 400,9 / 41,7 t/s |
| Glacier-Gemma4-12B-RLVR-v1 | 64/70 (91,43%) | 0,9388 | 98,57% | 50/72 (69,4%) | 13 | 42.308 (661,1, -4,5%) | 1.493,4 (-37,6 s) | 403,6 / 41,9 t/s |

Resultados por categoría destacados del modelo Glacier:
- 16/16 (100%) en razonamiento de 4 niveles (Easy 4/4, Medium 4/4, Hard 4/4, Expert 4/4).
- 10/10 (100%) en NIAH de contexto largo (4K–32K + actualizaciones + abstenciones).
- 6/6 (100%) en agentic tool calling, auto-reparación Roslyn y seguridad zero-secrets.
- 5/5 (100%) en JSON estructurado, SQLite y expresiones regulares.
- 3/3 (100%) en shaders HLSL DXC (`GPU_01..03`).
- 15/16 en Python algorítmico, 4/5 en benchmarks de aplicación, 4/6 en C# SIMD (0 bucles de sobrepensamiento, `think_tokens = 0`).

### Validación fuera de muestra con verificadores (24 prompts × 8 dominios)

- 20/24 (83,3%) a 33,2 t/s, sin regresiones.
- 100% en `csharp_roslyn`, `final_answer`, `python_runtime`, `regex`, `tool_call` y `unified_diff`.
- 66,7% en `hlsl_dxc`.

## Requisitos de hardware

- **VRAM/UM estimada para inferencia**: el archivo Q4_0 ocupa 6,50 GiB; con KV cache `fp16` a 36.864 tokens el consumo total debe considerarse mayor (cifra exacta no disponible). El ejemplo del autor usa 32 GiB UMA en Apple Silicon con pico de entrenamiento de 16,9 GiB.
- **GPU recomendadas**: Apple Silicon con Metal 4 (probado en Apple M6); GPU CUDA/Vulkan también compatibles mediante `llama.cpp`/Glacier.Engine (no se citan modelos concretos como A100, H100 o RTX 4090 en la información disponible).
- **Consumer GPU**: cabe en GPUs de consumo con al menos ~8 GiB de VRAM para el archivo aislado; el margen definitivo depende de la longitud de contexto y del KV cache (valores exactos no disponibles).
- **Opciones de despliegue**: `strix-serve` (Glacier.Engine, Metal 4 / Vulkan 1.4) y `llama-server` (`llama.cpp`). Compatible con borrador especulativo MTP F16.
- **Latencia y throughput**: en Gauntlet v2.0 con MTP F16 se reportan 403,6 tok/s en prompt processing y 41,9 tok/s en generación; en validación fuera de muestra 33,2 t/s. La hermana E4B reporta hasta 122,1 t/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glacier-Gemma4-12B-RLVR-v1-GGUF | ~12B (11,9B) | 36.864 tokens en ejemplo; nativo no disponible | Gauntlet v2.0: 64/70 (91,43%); 41,9 t/s tg con MTP | Gemma | Hugging Face |
| Google Gemma 4 12B QAT Q4_0 (base) | ~12B | No disponible en la información | Gauntlet v2.0: 64/70 (91,43%); 41,7 t/s tg | Gemma | Hugging Face |
| Glacier-Gemma4-E4B-RLVR-v1-GGUF (hermana) | No disponible | No disponible | 55/70 en Gauntlet v2.0, +10 puntos frente a su base; 122,1 t/s | Gemma | Hugging Face |

Alternativas externas (Qwen, Llama, Mistral de tamaño similar) no se han documentado en la información disponible; no se aportan cifras comparativas para no inventar datos.

## Limitaciones y advertencias

- **Idioma**: la etiqueta de idioma es solo inglés; calidad en castellano u otros idiomas no está verificada.
- **Sesgos y alucinaciones**: hereda los sesgos del base Gemma 4; el RLVR reduce errores verificables por compilador, pero no elimina alucinaciones en texto libre ni en áreas sin verificador.
- **Restricción de licencia**: la licencia Gemma impone condiciones específicas de uso, incluida la redistribución y el uso comercial; es obligatorio revisar los términos antes de desplegar en producción.
- **Contexto**: las pruebas de contexto largo llegan a 32K (ejemplos a 36.864 tokens); comportamiento por encima de ese rango no está validado.
- **Despliegue**: las configuraciones de ejemplo dependen de `strix-serve` o `llama-server` y del borrador MTP F16; el rendimiento puede variar en otros backends o sin decodificación especulativa.
- **Trazabilidad y soporte**: autor individual (`spuriousbugfix`) con 0 descargas y 0 likes en el momento del registro; no es un release oficial de Google.
- **Q4_0**: cuantización agresiva que degrada ligeramente la calidad respecto a pesos completos; las métricas presentadas se obtuvieron con esa cuantización y con `--verify-first`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spuriousbugfix/Glacier-Gemma4-12B-RLVR-v1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
- Modelo GGUF auxiliar (borrador MTP): https://huggingface.co/unsloth/gemma-4-12B-it-qat-GGUF
- Modelo hermano: https://huggingface.co/spuriousbugfix/Glacier-Gemma4-E4B-RLVR-v1-GGUF
- Glacier.Engine: https://github.com/ian-cowley/Glacier.Engine
- Glacier.Inference: https://github.com/ian-cowley/Glacier.Inference
- Glacier.Serve: https://github.com/ian-cowley/Glacier.Serve
- Glacier.Tune: https://github.com/ian-cowley/Glacier.Tune
- Glacier.Cli: https://github.com/ian-cowley/Glacier.Cli
