# willc0de4food/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ5R-V4-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ5R-V4-DFlash2 es un contenedor cuantizado en formato Radiance del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (revisión `957ef262`), una variante "abliterated" y sin censura de un modelo Qwen4 de 35.000 millones de parámetros totales con arquitectura MoE de 3.000 millones de parámetros activos. Lo publica el usuario willc0de4food y está pensado para ejecutarse en una única GPU Radeon AI PRO R9700 de 32 GB con tensor-parallel 1, usando cuantización IQ5R-V4 (expertos en 5 bits con 24 expertos enrutados protegidos en BF16) y un drafter DFlash2 para decodificación especulativa.

La ficha corresponde a una revisión publicada el 28 de diciembre de 2026 que reemplaza a la versión inicial del 18 de diciembre, en la que se detectó que 24 expertos enrutados en 5 bits debían haberse mantenido en BF16; la nueva versión se recompila a partir de la corrección de dbstraffin y actualiza el drafter DFlash2. El pipeline declarado es image-text-to-text, e incluye arquitectura híbrida con componentes SSM (`ssm_out`) y atención (`attn_output`), además de proyecciones de reducción `ffn_down_shexp` en 22 capas.

Su relevancia radica en que demuestra una ruta práctica de cuantización específica para ROCm/RDNA4 (Radiance) de un modelo de ~35B MoE con 500K+ tokens de contexto en una sola tarjeta de 32 GB, logrando 224-239 tok/s en código y 173-177 tok/s en prosa en decodificación monohilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención + SSM), derivada de Qwen4 con expertos enrutados |
| Parametros totales | 35B (según nombre del modelo base: A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 524.288 tokens por secuencia (2 secuencias concurrentes; KV cache de 588.636 tokens en int8) |
| Tipos de cuantizacion | IQ5R-V4 (expertos enrutados en 5 bits con overlays BF16), 44 pesos de salida en int8 round-to-nearest, KV cache int8, drafter DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance (`.rad`) |
| Tamaño del fichero | 43.7 GiB (`swift-qwen4-heretic-iq5r-v4-df2.rad`) |
| Tamaño del repo | 93.7 GB |
| Modelo base | OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic |
| Pipeline | image-text-to-text |
| Librería | radiance |
| Descargas / likes | 475 / 3 |
| Creado / actualizado | 2026-12-18 / 2026-12-28 |

## Arquitectura y entrenamiento

El contenedor se construye a partir de OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, que a su vez deriva de `ukisai/Swift-Qwen4-35B-A3B` con modificaciones en 44 proyecciones de salida repartidas en las capas 18 a 39 (`attn_output` en 6 capas, `ssm_out` en 16 y `ffn_down_shexp` en 22). Esto confirma una arquitectura híbrida que combina bloques de atención con bloques SSM (state space model) dentro de un diseño MoE con 3.000 millones de parámetros activos sobre 35.000 millones totales. La variante "Heretic" corresponde a un proceso de abliteración aplicado al modelo original para reducir los rechazos; el autor de esta cuantización no documenta detalles del procedimiento de abliteración ni de los datos de entrenamiento.

La conversión a Radiance se hizo con `rad-convert --reuse --changed` empleando 3 recetas de dbstraffin que incluyen 24 reglas `cast dtype=bf16` para preservar 24 expertos enrutados en 8 capas a BF16, mientras el resto de expertos queda en 5 bits. Las 44 proyecciones modificadas se convierten a int8 round-to-nearest (sin calibración) y los 21.641 pesos restantes se copian byte a byte del contenedor de dbstraffin. Un script `rad-info --recipe` sobre un fichero válido debe imprimir 57 reglas, 24 de ellas `cast dtype=bf16`. No hay información pública sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con separación explícita entre think y respuesta en los endpoints compatibles con OpenAI y Anthropic (pensamiento separado de la respuesta final).
- Modo de razonamiento configurable por "effort" (bajo, medio, alto) en el runtime Radiance.
- Tool calling y function calling (verificado en el autor según el informe del contenedor).
- Contexto largo real: lectura correcta de un prompt de 123.289 tokens documentada.
- Variante sin censura ("abliterated"): el autor reporta que 5 preguntas de sondeo sobre temas rechazados por Qwen4 stock fueron respondidas; la precisión no se verificó.
- Capacidades multimodal declaradas por el pipeline (image-text-to-text), aunque el autor indica explícitamente que la entrada de imagen no se probó en este fichero.
- Decodificación especulativa mediante drafter DFlash2 con ventana adaptativa.

## Casos de uso

- Agentes de código en un solo equipo: el modelo cabe en una R9700 de 32 GB con 18,92 GiB de expertos + 3,51 GiB de pesos no-expertos + 6,27 GiB de KV cache int8, y combina tool calling con 524K tokens de contexto por secuencia para mantener historiales largos de compilación y parches.
- Reparación automática de código en bucle compile-and-fix: es el escenario de evaluación del linaje de este modelo (150 tareas Elixir/Phoenix con hasta 3 turnos de reparación), razonable para pipelines de CI/CD con iteraciones cortas sobre errores de compilador o tests.
- Atención técnica de larga duración: dos secuencias de hasta 524.288 tokens simultáneas comparten la KV cache de 588K tokens, permitiendo mantener conversaciones muy extensas o procesar documentos técnicos enteros sin truncar.
- Investigación de seguridad y red-teaming de LLMs: la variante abliterated permite estudiar comportamientos de modelos con rechazo reducido en entornos controlados, con la advertencia de que la precisión de las respuestas no está verificada.
- Evaluación de cadenas de cuantización ROCm/RDNA4: como caso de estudio reproducible de cómo cuantizar IQ5R-V4 con overlays BF16 y medir el impacto de recompilar tras corregir un fallo de receta.
- Razonamiento local con trazas separadas: la separación entre bloque de pensamiento y respuesta final en APIs OpenAI/Anthropic facilita auditar razonamientos en aplicaciones de análisis técnico o revisión de decisiones.
- Despliegue on-premise con licencia permisiva: Apache-2.0 permite integración comercial siempre que se respeten las obligaciones de atribución del modelo base.

## Benchmarks y rendimiento

El autor indica explícitamente que no se ejecutaron benchmarks sobre este fichero; solo se realizaron pruebas de carga, velocidad y sondeos puntuales. Los datos disponibles son de los contenedores parentales y del propio fichero en el bucle compile-and-fix:

| Prueba | Modelo | Resultado | Notas |
|---|---|---|---|
| Compile-and-fix (150 tareas Elixir) | stock IQ4R-V4 + DFlash2 (davetha), Radiance 2.5.0 | 74 one-shot / 131 tras 3 turnos | Seed 7, output 24K, 4 tareas simultáneas |
| Compile-and-fix | stock IQ4R-V4 + DFlash2, Radiance 2.9.0 | 57 one-shot / 125 tras 3 turnos | Output 24K, 16 tareas simultáneas |
| Compile-and-fix | stock IQ4R-V4 + DFlash2, Radiance 2.9.0 | 65 one-shot / 129 tras 3 turnos | Output 64K, 12 tareas simultáneas |
| Decode monohilo | Este fichero (IQ5R-V4 + DFlash2) | 224-239 tok/s en código; 173-177 tok/s en prosa | Temp. 1.0, low effort, 1.000-token respuestas, 3 pasadas de 3 peticiones |
| Lectura de contexto | Este fichero | Prompt de 123.289 tokens leído correctamente | En R9700 32 GB con int8 KV |

El autor advierte que dos ejecuciones del mismo setup en compile-and-fix varían unas 9 tareas tras 3 turnos de reparación, por lo que la prueba no distingue filas de la tabla entre sí. Las filas del fichero actual (IQ5R-V4) no están recogidas en la tabla because the author states no benchmarks were run on it; solo se publican las filas de los modelos parentales y se indica que no se midió el efecto de cambiar el ancho de expertos (5 bits vs 4 bits), el drafter y los 44 pesos editados.

## Requisitos de hardware

- VRAM observada en carga real: 18,92 GiB de expertos + 3,51 GiB de pesos no-expertos + 6,27 GiB de KV cache int8 = ~28,7 GiB totales sobre una Radeon AI PRO R9700 de 32 GB, sin spill a memoria compartida.
- GPU recomendada: Radeon AI PRO R9700 (RDNA4, 32 GB), capada a 210 W en la prueba; no hay pruebas publicadas en NVIDIA para este contenedor concreto.
- Encaje en GPU de consumo: el fichero de 43,7 GiB no cabe en tarjetas de 24 GB ni en 32 GB de consumo sin mayor compresión; la variante IQ4R-V4 del mismo autor ocupa menos y está orientada a escenarios similares.
- Runtime: Radiance 2.13.0 (imagen oficial `stilldeadcode/radiance:2.13.0`), con `tp: 1` y configuración `radiance-tp1.yaml`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI, dado que el formato `.rad` es específico de Radiance.
- Latencia/throughput: 224-239 tok/s en código y 173-177 tok/s en prosa en decodificación monohilo con DFlash2 y ventana adaptativa.
- KV cache: 588.636 tokens en int8 compartidos por 2 secuencias de hasta 524.288 tokens cada una.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|---|
| Este fichero (willc0de4food, IQ5R-V4) | MoE híbrida + abliterated | 35B / 3B activos | 524.288 tokens | Apache-2.0 | Radiance | Expertos en 5 bits, 44 pesos editados sobre Swift, KV int8, DFlash2 |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | Modelo base (sin cuantizar) | 35B / 3B activos | no disponible | Apache-2.0 (según este derivado) | Safetensors (base) | 44 proyecciones modificadas respecto a Swift, sin detalle de entrenamiento |
| dbstraffin/Swift-Qwen4-35B-A3B-Radiance (IQ4R-V4) | MoE híbrida cuantizada | 35B / 3B activos | no disponible | Apache-2.0 (asumida, derivada) | Radiance | Expertos en 4 bits, base de la reconstrucción actual |
| davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 | MoE híbrida cuantizada (sin abliterar) | 35B / 3B activos | no disponible | Apache-2.0 (asumida) | Radiance | Usado como referencia en compile-and-fix (74/131 one-shot/3-turnos) |
| willc0de4food IQ4R-V4-DFlash2 (variante propia) | MoE híbrida cuantizada | 35B / 3B activos | no disponible | Apache-2.0 | Radiance | Expertos en 4 bits, sin el fallo de los 24 expertos en 5 bits |

## Limitaciones y advertencias

- Modelo base abliterated/no censurado: elimina rechazos pero puede generar contenido sensible; el autor no auditó precisión ni seguridad de las respuestas en las pruebas de sondeo.
- Sesgo documentado: en una pregunta sobre si Taiwán es un país, el modelo toma la posición oficial de Pekín, igual que la versión anterior.
- Riesgo de alucinación: no se han medido tasas de alucinación; el autor indica que solo se han hecho pruebas de carga, velocidad y sondeos.
- Entrada de imagen no probada en este fichero pese a que el pipeline declarado es image-text-to-text.
- Licencia Apache-2.0: obliga a mantener avisos de copyright y atribución del modelo base; no hay restricciones explícitas de uso comercial en este derivado.
- Repo de 93,7 GB aunque el contenedor individual es de 43,7 GiB: alojar el repositorio completo requiere espacio considerable.
- Runtime muy especializado (Radiance, ROCm, RDNA4); no hay evidencia pública de que el `.rad` se pueda ejecutar en CUDA, vLLM, llama.cpp ni Ollama.
- La evaluación compile-and-fix tiene alta varianza (~9 tareas entre ejecuciones del mismo setup), por lo que diferencias pequeñas entre cuantizaciones no son concluyentes.
- Se requiere descargar de nuevo si se obtuvo la versión anterior al 2026-12-28 (sha256 `9ae8531f…5383`), que contenía 24 expertos mal cuantizados.
- Sensibilidad al runtime: los resultados mostrados corresponden a Radiance 2.13.0; versiones distintas del runtime pueden alterar comportamiento (se observan diferencias en la tabla de 2.5.0 a 2.9.0).

## Enlaces

- Hugging Face: https://huggingface.co/willc0de4food/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ5R-V4-DFlash2
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Variante del mismo autor en IQ4R-V4: https://huggingface.co/willc0de4food/Swift-Qwen4-35B-A3B-Uncensored-Heretic-Radiance-IQ4R-V4-DFlash2
- Contenedor parental de dbstraffin: https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance
- Contenedor de referencia de davetha (Qwen4 stock): https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Drafter DFlash2 (incoai): https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Proyecto Radiance: https://radiance.stilldeadco.de/
- Modelo de origen (mencionado en la model card): `ukisai/Swift-Qwen4-35B-A3B` (la model card menciona este identificador sin URL directa en el texto corto)
