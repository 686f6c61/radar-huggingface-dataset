# Remek/basal-cortex-1.0-expert-edge

## Resumen

`basal-cortex-1.0-expert-edge` es la edición mixta de precisión orientada a *edge* del modelo `basal-cortex-1.0-expert` de Remek, construida sobre `google/gemma-4-26B-A4B-it` (Apache-2.0, 3,8B parámetros activos por token). No es un modelo generativo de texto al uso: está especializado en **decisiones estructuradas sin generación de tokens** (selección entre hasta 255 opciones, sí/no, puntuación ordinal, etiquetado múltiple y acciones con control de riesgo) en inglés y polaco.

La arquitectura emplea un **transformer en bucle con profundidad recurrente** (*looped transformer*, `6 + 18×T + 6` con `T=2` y umbral `τ = 0,88`) sobre una base MoE de Gemma 4, con calibración conforme (*conformal prediction*) para controlar el riesgo de las decisiones. Se sirve exclusivamente con `basal-engine >= 3.0.5` en modo `--mode fp8` sobre GPU NVIDIA, y según el autor es un 29,8 % más rápido y consume un 28 % menos de VRAM que la variante de 16 bits, manteniendo un 81,27 % en el *Enterprise Decision Suite* de 6.000 tareas.

Es relevante porque propone un paradigma distinto al de los LLM generativos: en lugar de producir texto y parsearlo, el modelo emite directamente decisiones tipadas con probabilidades calibradas, lo que reduce latencia y facilita la integración en sistemas de producción con requisitos de fiabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (*looped transformer*) con profundidad recurrente sobre base MoE Gemma 4 (`6 + 18×T + 6`, `T=2`) |
| Parametros totales | 26B (según nombre del modelo y modelo base `gemma-4-26B-A4B-it`) |
| Parametros activos | 3,8B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (modo `--mode fp8` con calibración certificada `CALIBRATION.fp8.json`); pesos mixtos |
| Idiomas soportados | Inglés (en) y polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `basal`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, una arquitectura *mixture-of-experts* con 26B parámetros totales y 3,8B activos por token. Sobre esa base, Remek aplica un esquema de **transformer en bucle con profundidad recurrente adaptativa**: el bloque se ejecuta `6 + 18×T + 6` veces con `T=2` y un umbral de parada `τ = 0,88`, de modo que el número de iteraciones se adapta a la dificultad de cada decisión. La edición *edge* usa pesos en precisión mixta con expertos enrutados en FP8, y omite las partes multimodales no utilizadas del modelo base sin alterar las probabilidades de respuesta.

El modelo está entrenado específicamente para **decisiones tipadas** (*typed decisions*) con calibración conforme: emite una opción entre hasta 255 (`choice`), un sí/no (`noul`), una puntuación ordinal (`score`), etiquetas múltiples (`multi`) o una acción con control de riesgo (`act`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Decisiones estructuradas sin generación de tokens: selección (`choice`, hasta 255 opciones), binaria (`noul`), ordinal (`score`), multietiqueta (`multi`) y acción con control de riesgo (`act`).
- Calibración conforme (*conformal prediction*) para controlar el riesgo de las decisiones emitidas.
- Razonamiento iterativo mediante profundidad recurrente adaptativa (`T=2`, `τ = 0,88`).
- Clasificación de texto (`pipeline_tag: text-classification`).
- Multilingüe limitado a inglés y polaco.
- No soporta tool calling, agentes ni generación de texto libre según la información disponible.

## Casos de uso

- **Enrutamiento de solicitudes en atención al cliente**: el modelo puede clasificar cada ticket entrante en una de hasta 255 categorías (`choice`) con probabilidades calibradas, lo que permite derivar automáticamente al departamento correcto sin generar texto intermedio.
- **Moderación de contenido binaria**: usando la decisión `noul` (sí/no) con control de riesgo conforme, se puede integrar en un pipeline de moderación donde el umbral de confianza determine si la decisión es automática o requiere revisión humana.
- **Scoring ordinal en evaluación de riesgo**: la decisión `score` permite asignar niveles ordenados (por ejemplo, riesgo bajo/medio/alto) con calibración, adecuado para *credit scoring* o triaje de incidencias.
- **Etiquetado multietiqueta de documentos**: la decisión `multi` sirve para clasificar documentos con varias categorías simultáneas (por ejemplo, contratos con múltiples cláusulas) en inglés o polaco.
- **Toma de decisiones en agentes automatizados**: la decisión `act` con control de riesgo permite que un agente elija entre acciones predefinidas con garantías de fiabilidad, útil en flujos de automatización de procesos.
- **Despliegue en *edge* con GPU de gama profesional**: con 35,13 GiB de VRAM lista y 24,4 decisiones/s a concurrencia 16, es adecuado para servir decisiones en tiempo real en entornos con GPU de 48 GB o superiores (por ejemplo, RTX PRO 6000).

## Benchmarks y rendimiento

Datos publicados por el autor (medidos con `basal-engine 3.0.5` en una NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB):

| Modelo | Modo | Enterprise Decisions (6.000 tareas) | Enterprise Core Track | Suite general 21 benchmarks | Throughput (c=16) | VRAM lista |
|---|---|---|---|---|---|---|
| `basal-cortex-1.0-expert-edge` (26B MoE Edge) | `--mode fp8` | 81,27 % | 84,85 % | 73,76 % | 24,4 dec/s | 35,1 GiB |
| `basal-cortex-1.0-expert` (26B MoE 16-bit) | `--mode fast` | 81,66 % | 85,15 % | 73,97 % | 18,8 dec/s | 48,8 GiB |
| `basal-cortex-1.0-expert` (26B MoE 16-bit) | `T=1` | 81,28 % | 85,10 % | 73,61 % | 25,3 dec/s | 48,8 GiB |
| `basal-cortex-1.0-max` (12B) | `--mode fast` | 78,73 % | 84,25 % | 71,63 % | 14,8 dec/s | 34,4 GiB |
| `basal-cortex-1.0-ultra` (31B) | `--mode fast` | 88,02 % | 91,42 % | 77,13 % | 5,9 dec/s | 84,9 GiB |

Latencia de cliente único (p50/p95): 347,5 ms / 613,8 ms para `expert-edge` frente a 566,0 ms de p50 para la variante de 16 bits. Medido sobre 1.848 peticiones / 13.423 decisiones con 0 errores a concurrencia 16.

## Requisitos de hardware

- **VRAM para inferencia**: 35,13 GiB en estado listo (idle) y 72,33 GiB tras carga a concurrencia 16, medido en RTX PRO 6000 Blackwell Max-Q (96 GB).
- **GPU recomendadas**: NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB) es la plataforma de referencia; por el consumo en carga (72,33 GiB), se requiere una GPU con al menos 80 GB para concurrencia alta.
- **¿Cabe en GPU de consumo?**: no con los datos disponibles; la variante `expert-compact` (13,68 GiB) sería la opción para GPUs de 16 GB, pero no se ha verificado en tarjetas físicas de 12/16 GB según el autor.
- **Opciones de despliegue**: exclusivamente `basal-engine >= 3.0.5` con `--mode fp8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 24,4 decisiones/s a concurrencia 16 (3,4 req/s); p50 de 347,5 ms y p95 de 613,8 ms en cliente único.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enterprise Decisions | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `basal-cortex-1.0-expert-edge` | 26B MoE (3,8B activos) | no disponible | 81,27 % | Apache-2.0 | Hugging Face (33 descargas) |
| `basal-cortex-1.0-expert` (16-bit) | 26B MoE (3,8B activos) | no disponible | 81,66 % | Apache-2.0 | Hugging Face |
| `basal-cortex-1.0-max` | 12B | no disponible | 78,73 % | Apache-2.0 | Hugging Face |
| `basal-cortex-1.0-ultra` | 31B | no disponible | 88,02 % | Apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de otras familias (por ejemplo, clasificadores o LLM generativos) en la información proporcionada.

## Limitaciones y advertencias

- **Dependencia de motor propietario**: requiere `basal-engine >= 3.0.5` en modo `--mode fp8`; no es compatible con stacks estándar como vLLM, llama.cpp u Ollama.
- **Idiomas limitados**: solo inglés y polaco; no hay soporte documentado para español.
- **Tarea restringida**: no es un modelo generativo; solo emite decisiones tipadas. No sirve para generación de texto, código, matemáticas ni visión.
- **Contexto desconocido**: no se publica la longitud máxima de contexto, lo que impide evaluar su idoneidad para documentos largos.
- **Riesgo de calibración**: aunque emplea *conformal prediction*, la fiabilidad depende de que los datos de producción se parezcan a la distribución de calibración (`CALIBRATION.fp8.json`).
- **Verificación de hardware incompleta**: el autor indica que las tarjetas físicas de 12 GB y 16 GB no se han verificado; el despliegue en GPUs de consumo no está confirmado.
- **Adopción muy baja**: 33 descargas y 2 *likes* en Hugging Face; no hay evidencia externa de uso en producción.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-26B-A4B-it` (también Apache-2.0 según la model card).

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-cortex-1.0-expert-edge
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 16-bit: https://huggingface.co/Remek/basal-cortex-1.0-expert
- Variante compacta: https://huggingface.co/Remek/basal-cortex-1.0-expert-compact
- Variante ultra: https://huggingface.co/Remek/basal-cortex-1.0-ultra
- Variante max: https://huggingface.co/Remek/basal-cortex-1.0-max
