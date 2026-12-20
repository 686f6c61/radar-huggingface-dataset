# sliderforthewin/DeepSeek-V4.1-Flash-1214-XRay-T1-Sushi

## Resumen

DeepSeek-V4.1-Flash-1214-XRay-T1-Sushi es un adaptador LoRA de rango 16 publicado por el usuario sliderforthewin sobre el checkpoint base deepseek-ai/DeepSeek-V4.1-Flash (en concreto, según la model card, sobre la variante cuantizada beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw). No es un modelo completo, sino un ajuste fino orientado a una tarea muy concreta: optimizar kernels de GPU Metal en Apple Silicon (metal-xray) y kernels de CPU en múltiples lenguajes (cpu-xray).

El adaptador se distribuye en el formato del runtime Sushi, con un manifiesto loop.json en modo no recurrente (T=1, campo "control": true), pesos LoRA en safetensors para las capas L24-L35 (núcleo) y L36-L37 (coda), y un placeholder de entrada recurrente que se omite en modo control. El repositorio ocupa aproximadamente 0,1 GB y se publica bajo licencia MIT.

Su relevancia es acotada pero específica: demuestra un flujo de entrenamiento con verificación hardware (benchmarks ejecutados con bloqueos exclusivos y cancelación de deriva térmica ABBA) para mejorar la generación y reparación de kernels optimizados en Metal y en lenguajes como C11, C++20, Rust seguro, Zig, Go, Python, Objective-C++ y ensamblador ARM64, manteniendo además la calidad general de programación del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre el transformer del modelo base DeepSeek-V4.1-Flash; capas L24-L35 (núcleo) y L36-L37 (coda), con L38-L39 congeladas como guarda de lectura |
| Parametros totales | No disponible (el adaptador ocupa ~0,1 GB en el repositorio; los parámetros del modelo base no se detallan) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El checkpoint base referenciado usa STQ a 2,7 bpw; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible (la model card no lista idiomas; el entrenamiento cubre 12 lenguajes de programación y niveles) |
| Licencia | MIT |
| Formato de pesos | safetensors (core/adapter.safetensors, coda/adapter.safetensors, entry.safetensors) y manifiesto loop.json para el runtime Sushi |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las capas L24-L35 (núcleo) y L36-L37 (coda) del modelo base, con rango 16 y pesos LoRA sobre los módulos wq_a, wq_b, wkv, wo_a, wo_b, w1, w3 y w2. Las capas L38-L39 permanecen congeladas como guarda de lectura. El modo de ejecución es de una sola pasada (T=1, "control": true en loop.json), lo que elimina la sobrecarga de pasadas recurrentes y mantiene la velocidad de inferencia completa del modelo base.

El entrenamiento se realizó con la pila jasontitus/layerstream (pre-caché de frontera-20, L0-L20) y jasontitus/mlx-stq-trainer (H128-QMM con ruta rápida FWHT-128 fusionada en Metal-XRay), partiendo del checkpoint general step-000240 (23/26, 88,5 %) del modelo 1214. El corpus consta de 901 trazas X-Ray verificadas en hardware: 791 de metal-xray (Metal-3, Apple10 metal4_msl, MSL embebido en Zig y cabeceras C++ de MLX) y 110 de cpu-xray (C11, C++20, Rust seguro, Zig 0.17.1, Go, Python, Objective-C++ y ensamblador ARM64). El 81,4 % de la supervisión corresponde a reparaciones con retroalimentación de herramientas en los turnos 2 y 3. La descontaminación se verificó con 0 % de solapamiento por task_id y por función frente a los conjuntos de validación sellados (NLL de val_32: 3,4760 a 0,4662 en el paso 000048).

## Capacidades

- Generación de código especializado en kernels de GPU Metal para Apple Silicon (Metal-3, metal4_msl, MSL embebido en Zig y cabeceras C++ de MLX).
- Generación y optimización de kernels de CPU en 12 combinaciones de lenguaje y nivel: C11, C++20, Rust seguro, Zig 0.17.1, Go, Python, Objective-C++ y ensamblador ARM64.
- Reparación iterativa con retroalimentación de herramientas (supervisión de turnos 2 y 3 en el 81,4 % del corpus), orientada a corregir kernels que no compilan o no alcanzan el umbral de velocidad.
- Calibración de parada anti-bloqueo: en el panel de retención general reduce los casos incompletos de 1 a 0 y los tokens totales un 14,6 %.
- Retención de calidad general de programación: 9/11 en el panel general frente a 8/11 del modelo base.
- Soporte de tool calling y flujos multi-turno implícito en el entrenamiento (reparación con feedback de herramientas), aunque no se documenta un protocolo de function calling específico.
- Capacidades multilingües naturales: no disponibles en la información proporcionada.

## Casos de uso

- Optimización de kernels Metal en Apple Silicon: el adaptador genera y repara kernels Metal-3 y metal4_msl que superan el umbral de 1,1093× de speedup verificado en hardware; en la validación sellada val_m3_36 pasa de 2/36 a 11/36 en el turno 1 y de 4/36 a 18/36 en el turno 3.
- Reparación automática de kernels que fallan: con 81,4 % de supervisión de reparación en turnos 2 y 3, el adaptador corrige kernels incorrectos o lentos a partir del feedback de compilación y medición, alcanzando 17/36 reparaciones verificadas en el turno 2.
- Portabilidad de kernels entre lenguajes: la cobertura de C11, C++20, Rust seguro, Zig 0.17.1, Go, Python, Objective-C++ y ARM64 permite reescribir y optimizar rutinas entre estos lenguajes; en cpu-xray el turno 1 verificado sube de 4/12 a 7/12 y el turno 2 de 6/12 a 9/12.
- Integración en pipelines de evaluación de kernels: el adaptador se sirve con el runtime Sushi (sushi --serve --loop ... --loop-depth 1) y puede conectarse a evaluadores automáticos (eval_kbench.py) que miden speedup y corrección en hardware real.
- Asistencia a desarrolladores de MLX y Metal: útil para quienes escriben kernels personalizados en MLX o Metal y necesitan una primera versión funcional y rápida antes de la revisión manual.
- Evaluación de técnicas de ajuste fino con verificación hardware: el repositorio incluye el informe completo de benchmarks y checksums SHA-256, lo que lo convierte en un caso reproducible para estudiar LoRA con validación en hardware y control de deriva térmica.
- Mantenimiento de calidad general en tareas de código: el panel general de 11 tareas muestra 9/11 de acierto y un 14,6 % menos de tokens, por lo que el adaptador puede usarse en tareas de programación general sin degradación apreciable en la muestra evaluada.

## Benchmarks y rendimiento

Resultados de los conjuntos de validación sellados frente al modelo base DeepSeek-V4.1-Flash-1214 en modo T=1, medidos en hardware con bloqueos exclusivos y cancelación de deriva térmica ABBA:

| Benchmark | Metrica | Base 1214 (T=1) | Adaptador step-000048 (T=1) | Delta |
|---|---|---|---|---|
| val_m3_36 (36 tareas Metal-3) | Turn-1 is_verified_fast (>= 1,1093×) | 2/36 (5,56 %) | 11/36 (30,56 %) | +25,0 pp (5,50×) |
| val_m3_36 | Turn-2 is_verified_fast | no disponible | 17/36 (47,22 %) | +6 reparaciones |
| val_m3_36 | Turn-3 is_verified_fast | 4/36 (11,11 %) | 18/36 (50,00 %) | +38,9 pp (4,50×) |
| val_m3_36 | Correcto funcional turno 1 a turno 3 | 3/36 a 6/36 (16,7 %) | 15/36 (41,7 %) a 22/36 (61,1 %) | +44,4 pp (3,67×) |
| val_m3_36 | Geomean speedup (kernels correctos) | 1,79× (T1) / 2,27× (T3) | 2,06× (T1) / 2,22× (T3) | sobre 22 frente a 6 tareas |
| cpu-xray (12 tareas, 5 lenguajes) | Turn-1 verificado rápido | 4/12 (33,33 %) | 7/12 (58,33 %) | +25,0 pp (1,75×) |
| cpu-xray | Turn-2 verificado rápido | 6/12 (50,00 %) | 9/12 (75,00 %, 13,15× geomean) | +25,0 pp |
| panel11 (11 tareas generales) | Tasa de acierto | 8/11 (72,73 %) | 9/11 (81,82 %) | +1, 0 pérdidas |
| panel11 | Incompletos / tokens totales | 1 / 32.045 | 0 / 27.351 | -14,6 % tokens |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa ~0,1 GB; el requisito real lo marca el modelo base DeepSeek-V4.1-Flash-1214 en STQ a 2,7 bpw, cuyo tamaño en VRAM no se detalla en la información disponible.
- Orientado a Apple Silicon con GPU Metal: la model card menciona equipos de 128 GiB (M1 Ultra a M5 Max) y benchmarks ejecutados en un Apple9 M4 Pro.
- No se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con CUDA.
- Despliegue mediante el runtime Sushi: sushi --serve --model <checkpoint base> --loop <directorio del adaptador> --loop-depth 1.
- En Macs de 128 GiB se recomienda omitir --prefix-cache-mem para mantener activo el layout de KV comprimido CED de DeepSeek-V4.1 (946 B/token frente a 4.730 B/token).
- Latencia y throughput: no disponibles; la model card solo indica que el modo T=1 evita la sobrecarga de pasadas recurrentes.
- Para benchmarks de kernels, apagar completamente sushi --serve o puntuar en un Mac trabajador separado para evitar contención con los pesos y buffers KV.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-XRay-T1-Sushi | Adaptador LoRA rango 16 sobre DeepSeek-V4.1-Flash | No disponible (repo ~0,1 GB) | No disponible | val_m3_36 T1 11/36; cpu-xray T2 9/12; panel11 9/11 | MIT | Hugging Face (0 descargas, 0 likes) |
| DeepSeek-V4.1-Flash-1214 (base) | Modelo completo | No disponible | No disponible | val_m3_36 T1 2/36; cpu-xray T2 6/12; panel11 8/11 | No disponible | Referenciado como base_model |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | Checkpoint cuantizado STQ 2,7 bpw | No disponible | No disponible | No disponible | No disponible | Referenciado en la model card |

No se dispone de datos de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere el checkpoint base DeepSeek-V4.1-Flash-1214 y el runtime Sushi para funcionar.
- El entrenamiento está muy especializado en kernels Metal y CPU; su rendimiento en tareas generales solo se ha medido en un panel de 11 tareas, muestra pequeña.
- Los benchmarks provienen de conjuntos sellados propios (val_m3_36, cpu-xray, panel11) y no de suites estándar como MMLU o HumanEval, por lo que la comparación con otros modelos es limitada.
- El repositorio registra 0 descargas y 0 likes, sin validación independiente de la comunidad.
- La model card no documenta sesgos, idiomas naturales soportados ni riesgos de alucinación; al ser un adaptador de código, el riesgo de generar kernels incorrectos o no verificables persiste y exige compilación y medición reales.
- Las mediciones de speedup dependen del hardware (Apple9 M4 Pro) y de condiciones de bloqueo exclusivo; en entornos compartidos los resultados pueden variar.
- La licencia MIT del adaptador no exime de verificar la licencia del modelo base y del checkpoint cuantizado referenciado, que no se detalla.
- El modo T=1 (control) anula la ruta recurrente; no se documenta el comportamiento del adaptador en modos con más pasadas.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/DeepSeek-V4.1-Flash-1214-XRay-T1-Sushi
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Checkpoint cuantizado referenciado: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Repositorio de entrenamiento layerstream: https://github.com/jasontitus/layerstream
- Repositorio de entrenamiento mlx-stq-trainer: https://github.com/jasontitus/mlx-stq-trainer
