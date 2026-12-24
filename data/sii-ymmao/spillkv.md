# SII-YmMao/SpillKV

## Resumen

SpillKV es un conjunto de adaptadores ligeros y routers de memoria diseñados por Yingming Mao (Universidad Xi'an Jiaotong) y Siyuan Feng (Shanghai Innovation Institute) para extender el contexto efectivo de modelos híbridos recurrentes-atencion como Qwen3.5-9B y Qwen3.6-35B-A3B hasta millones de tokens manteniendo un uso de memoria GPU prácticamente constante (O(1) respecto a la longitud de la secuencia). En lugar de almacenar toda la caché KV, SpillKV organiza la memoria en cuatro niveles jerárquicos (L0 a L3) con caché KV acotada (≤ 768 tokens) y externaliza y recupera páginas de información cuando el modelo detecta que las necesita.

El repositorio aloja pesos plug-in compactos: adaptadores de activación GDN para la capa L1, routers de página compartidos de 8 tokens para L2 y LoRAs de política entrenadas con RL sobre prefill congelado para L3. Ninguno requiere preentrenamiento completo y todos representan menos del 1 % de los parámetros del modelo base (el mayor es un LoRA r=16 de 58,3 MB sobre Qwen3.5-9B). Es relevante porque valida una aproximación práctica al contexto «ilimitado» en LLMs híbridos con compresión GQA de hasta 5.461×, con resultados medidos a 4M de tokens y un consumo de VRAM estable en torno a 17 GiB en 9B y 34 GiB en 35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de memoria sobre LLMs híbridos recurrentes-atencion (Gated DeltaNet + atencion con GQA); arquitectura de memoria jerárquica de cuatro niveles L0-L3 |
| Parametros totales | Depende del modelo base: Qwen3.5-9B (9B) o Qwen3.6-35B-A3B (35B totales). Los artefactos SpillKV suman entre ~0,47 MB y ~58 MB según el adaptador |
| Parametros activos | En Qwen3.6-35B-A3B el backbone es MoE con 3B activos; el número de parámetros activos de los adaptadores SpillKV no está distribuido |
| Longitud de contexto | Hasta 4.194.304 tokens verificados en las pruebas descritas; caché KV activa acotada a ≤ 768 tokens (hasta ≤ 2048 en evaluaciones de capacidad general) |
| Tipos de cuantizacion | No disponible (los artefactos se publican en BF16; no se indican cuantizaciones específicas del adaptador) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (sujeta a las licencias de Qwen3.5 / Qwen3.6) |
| Formato de pesos | No disponible en la información proporcionada (no se especifica si safetensors u otro); el modelo base usa safetensors |

## Arquitectura y entrenamiento

SpillKV se apoya en la arquitectura híbrida del modelo base (Gated DeltaNet combinado con atención con GQA) e introduce una jerarquía de memoria de cuatro niveles. Un adaptador «Dual-Mode L1 GDN Awakening Adapter» activa selectivamente el estado recurrente GDN en L1; un router de página compartido de 8 tokens (L2) decide qué páginas externas recuperar; y un LoRA de política (r=16) entrenado con RL (con prefill congelado) decide en L3 cuándo y dónde hacer llamadas de recuperación externa. Los adaptadores son pesos plug-in compactos sobre pesos preentrenados sin modificar globalmente.

Los datos de entrenamiento utilizados para los LoRAs de política no se detallan en la información disponible (no se especifica número de tokens, composición del dataset ni si se usó RLHF/DPO convencional). El entrenamiento declarado del módulo L3 es mediante RL sobre prefill congelado, lo que sugiere que el backbone se mantiene sin cambios y solo se entrena la política de decisión sobre la memoria. La innovación clave es el uso de los modos L0+L1+L2 con ruido bajo (K ≤ 10) sin lookups externos, y el cambio adaptativo de L3 con conciencia de telemetría que comienza a invocar recuperación externa a partir de K=10.

## Capacidades

- Generación de texto y razonamiento con contexto extendido (hasta 4M de tokens verificados).
- Recuperación selectiva de información de contexto longue distancia con caché KV acotada (≤ 768 tokens).
- Decisión adaptativa de cuándo consultar memoria externa: la política L3 escala las llamadas de herramientas en función de la densidad de la información (0 % a K=1, 70 % a K=10, 100 % a K ≥ 100).
- Soporte de llamadas a herramientas/recuperación externa como mecanismo de memoria paginada.
- Capacidad de «borrado inteligente»: olvidar lo que es recuperable está permitido sin degradar tareas que requieren razonamiento sobre información dispersa.
- Multílingüe limitada al inglés (según la model card).
- Evaluaciones con LongBench-v2, ∞Bench (Code.Debug), AA-LCR y LongMemEval (suites públicas).

## Casos de uso

- Análisis forense o auditoría de logs largos: procesar flujos de eventos de millones de tokens manteniendo VRAM constante (17 GiB en 9B) y recuperando eventos concretos cuando el modelo lo solicita.
- Revisión de códigos en repositorios extensos: el modelo puede operar sobre codebases que exceden la ventana clásica y consultar archivos específicos mediante el router L2 (LongBench-v2 CodeRepo 66,7 % en 9B frente a 0 % del modelo base sin adaptador).
- Sistemas de asistencia con memoria de conversaciones extremadamente largas: usar la política L3 para llamar a una base vectorial o almacén externo cuando la información no está en la caché activa (LongMemEval 45,0 en 9B frente a 26,0 del modelo base).
- Depuración de trazas de código y ejecución: ∞Bench Code.Debug con resultados superiores (37,5 % en 9B frente a 25 % referencia sin adaptador; +12,5 puntos).
- Búsqueda documental de largo alcance: responder preguntas tipo «aguja en pajar» en corpus millones de tokens con recuperación selectiva (8/9 de recall a 4M de tokens en 9B).
- Despliegue en entornos con VRAM restringida: mantener contexto efectivo de millones de tokens con GPUs de consumo (9B en 17,06 GiB en BF16) y sin reentrenar el backbone.
- Evaluación de capacidades generales bajo memoria acotada: comparación de degradación entre contexto completo y caché KV=2048 (84,38 % frente a 80,31 % en 9B).

## Benchmarks y rendimiento

| Evaluación | Qwen3.5-9B (SpillKV Dual-Mode) | Base 9B | Qwen3.6-35B-A3B (SpillKV Dual-Mode) | Base 35B-A3B |
|---|---|---|---|---|
| Capacidad general (5 benchmarks, n=64) | 84,38 % | 82,50 % | 83,13 % | 80,94 % |
| Capacidad general con KV=2048 | 80,31 % | — | 80,63 % | — |
| Recall selectivo a 4M tokens (9B) | 8/9 (88,9 %) | 1/9 (11,1 %, con YaRN 16×) | 3/3 (100 %) en 1M-4M | — |
| LongBench-v2 CodeRepo | 66,7 % (2/3) | 0/3 | 33,3 % | — |
| ∞Bench Code.Debug | 37,5 % (3/8) | 25,0 % | 12,5 % | — |
| AA-LCR | 16,7 | 9,3 (+7,4 pts) | 13,4 | 10,5 (+2,9 pts vs ventana deslizante) |
| LongMemEval | 45,0 | 26,0 (+19,0 pts) | 45,3 | 20,5 (ventana deslizante) / 38,3 zero-shot |
| Hot/Cold/Overwrite 1M | 100 % / 100 % / 100 % | — | 100 % / 100 % / 100 % | — |

Nota: en densidad 1M con K hasta 10^4, SpillKV L0-L3 adaptativo mantiene 100 % con llamadas a herramientas crecientes (0 % en K=1, 70 % en K=10, 100 % en K ≥ 100) y llega a 100/100/100 % en los 100 casos Hot/Cold/Overwrite.

## Requisitos de hardware

- VRAM estimada para inferencia con adaptadores SpillKV (BF16): ~17,06 GiB en el qwen3.5-9B con caché KV ≤ 768; ~34,17 GiB/dev en el Qwen3.6-35B-A3B.
- GPU recomendadas: A100 40/80GB, H100 para 35B; RTX 4090 (24 GiB) apta para el 9B con los adaptadores en BF16 según los datos informados (17 GiB).
- Capacidad en GPU de consumo: sí en el 9B (RTX 4090 24 GiB), aunque los requisitos exactos con otras cuantizaciones no se detallan.
- Despliegue: se ha validado con modelos stock Qwen3.5 de 9B y Qwen3.6 de 35B-A3B; el paper no detalla framework concreto (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Rendimiento medido: 17,9K tokens/segundo en 9B y 10,1K tokens/segundo en 35B-A3B durante los experimentos de recall a 4M.
- Escalabilidad: la caché KV activa se mantiene constante (≤ 768 tokens) mientras que el almacenamiento paginado se externaliza; el pico de memoria GPU permanece plano independientemente de la longitud total.

## Comparativa con modelos similares

| Modelo / adaptador | Base | Contexto | Parámetros / tamaño | Rendimiento corto | Licencia |
|---|---|---|---|---|---|
| SpillKV (9B) | Qwen/Qwen3.5-9B | Hasta 4M verificados | ~9B + adaptadores (~75 MB) | 84,38 % general; 88,9 % recall 4M | Apache-2.0 (sujeta a base) |
| SpillKV (35B-A3B) | Qwen/Qwen3.6-35B-A3B | Hasta 4M verificados | ~35B (3B activos) + adaptadores (~33 MB) | 83,13 % general; 100 % recall 4M | Apache-2.0 (sujeta a base) |
| YaRN 16× (en 9B) | Qwen3.5-9B | Extensión de contexto | Sin adaptadores extra | 1/9 (11,1 %) a 4M | — |
| Frozen SlidingWin + L3 | Qwen3.5-9B | Ventana deslizante | Adaptadores SpillKV L3 | 46,1 LongMemEval, 1,12×-2,19× llamadas | Apache-2.0 |
| Full GQA sin herramientas (n=36/24) | Qwen3.5-9B / Qwen3.6-35B-A3B | Base | — | 42,5 / 56,7 LongMemEval | Apache-2.0 |

## Limitaciones y advertencias

- El repositorio figura vacío (tamaño 0,0 GB) en el momento de la ficha; los autores indican que los artefactos se subirán en las siguientes 48 horas, por lo que no hay pesos descargables todavía.
- Idoneidad multilingüe limitada: la model card solo declara «en» (inglés).
- Los adaptadores son específicos del backbone (Qwen3.5-9B o Qwen3.6-35B-A3B); no son transferibles a otras arquitecturas sin reentrenamiento.
- Licencia Apache-2.0 sujeta a las condiciones de las licencias de los modelos base Qwen, lo que implica restricciones adicionales en producción.
- Riesgo de alucinación: el mecanismo depende de que la política L3 decida cuándo recuperar; un umbral mal calibrado puede provocar llamadas innecesarias o fallos de recuperación. El comportamiento fuera de las pruebas descritas no está validado.
- El límite duro de caché KV activo (≤ 768/2048) implica pérdida información en tareas de memorización exacta si la política de recuperación no se activa correctamente. En densidad K ≤ 10 el modelo no invoca herramientas (100 % de respuestas correctas sin lookups), pero a partir de K=10 la dependencia de herramientas crece y puede incrementar latencia.
- No se dispone de información sobre cuantización de los adaptadores ni de soporte en runtime específico; la integración en pipelines productivos requiere validación propia.
- Los benchmarks proporcionados provienen de los autores y con tamaños muestrales reducidos (n=3, n=8, n=36, n=64), por lo que la significación estadística es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SII-YmMao/SpillKV
- Código y documentación: https://github.com/Yingming-Mao/SpillKV
- Paper (preprint, enlace pendiente de publicación): arXiv preprint, pendiente de publicación según model card
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
