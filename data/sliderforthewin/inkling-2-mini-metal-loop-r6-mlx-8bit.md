# sliderforthewin/Inkling-2-Mini-Metal-Loop-R6-MLX-8bit

## Resumen

Inkling-2-Mini Metal-Loop R6 (MLX-8bit) es un checkpoint listo para servir, publicado por el usuario sliderforthewin, que fusiona un adaptador LoRA de profundidad variable con controlador recurrente (Round 6) sobre el modelo base `ddalcu/Inkling-2-Mini-MLX-8bit`, derivado a su vez de `thinkingmachines/Inkling-2-Mini`. El modelo es un MoE con arquitectura de transformer con profundidad recurrente (looped transformer), con 26.4B parametros totales y 3.4B parametros activos (26.4B-A3.4B), empaquetado en un checkpoint MLX de 8 bits de aproximadamente 18.6 GB.

Su proposito no es el chat generalista, sino la escritura y optimizacion de kernels GPU en Metal Shading Language (MSL) para Apple Silicon, trabajando junto a la herramienta `metal-xray`, que aporta retroalimentacion de compilador y perfilado. El checkpoint esta configurado por defecto para `t=3` pasadas recurrentes (36 capas efectivas), destiladas con LoopCD sobre el rango `{3, 6, 9, 12}` para igualar la precision de `t=9` (114 capas) con una decodificacion entre 2.3 y 3 veces mas rapida.

Su relevancia actual radica en que demuestra un flujo completo de optimizacion de kernels Metal asistida por modelo en Macs con memoria unificada de 32 GB o mas, con mejoras medidas de hasta 6.40x de geomean en reloj de pared sobre un conjunto de 40 shaders.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (looped transformer), adaptador LoRA Metal-Loop Round 6 |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B (MoE) |
| Longitud de contexto | 32768 tokens (configurado en el ejemplo de `mlx-serve` con `--ctx-size 32768`) |
| Tipos de cuantizacion | 8-bit MLX (atencion/tronco con cuantizacion afín de 8 bits; expertos MoE enrutados en NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), incluye `model-loop-override.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un MoE de 26.4B parametros totales con 3.4B activos, y sobre la version cuantizada a 8 bits de ddalcu se aplica el adaptador Round 6 de `sliderforthewin/inkling-2-mini-metal-loop-r6`. Este adaptador implementa un LoRA de profundidad variable con controlador recurrente: el modelo puede ejecutar un numero variable de pasadas (`t`) sobre el tronco, y el checkpoint viene configurado para `t=3` (equivalente a 36 capas efectivas).

El adaptador se autodestilo mediante LoopCD (self-distillation) sobre el rango de pasadas `{3, 6, 9, 12}`, con el objetivo de que `t=3` iguale la precision de `t=9` (114 capas) manteniendo una decodificacion entre 2.3 y 3 veces mas rapida. El checkpoint incluye ademas un cargador de expertos MoE NVFP4 (`QuantizedBlockLoader`) que, segun la model card, aporta un +5.83% aislado en GPU y un +4.54% extremo a extremo en servicio. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de codigo en Metal Shading Language (MSL) para kernels de computo GPU en Apple Silicon.
- Optimizacion iterativa de kernels con retroalimentacion de compilador y perfilado mediante `metal-xray`.
- Razonamiento con modo de pensamiento (etiquetas think), controlable mediante el parametro `reasoning_effort` (valor recomendado: `low`).
- Ejecucion de pasadas recurrentes variables (`t`) con controlador de profundidad.
- Servicio mediante `mlx-serve` con API compatible con OpenAI (`/v1`) y endpoint `/health`.
- Soporte de concurrencia (hasta 8 peticiones simultaneas segun el ejemplo de arranque).
- Capacidad multimodal: no disponible (el arranque recomendado incluye `--no-vision`).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Optimizacion automatica de kernels Metal: el modelo propone candidatos de shader MSL para operaciones como RMSNorm, y `metal-xray optimize --k 12` muestrea 12 candidatos, los filtra con canarios de cola impar y los somete a medicion ABBA para seleccionar el ganador mas rapido. Es adecuado porque el adaptador fue entrenado especificamente sobre este bucle de retroalimentacion.
- Integracion en pipelines de CI/CD de proyectos MLX: el checkpoint puede servirse con `mlx-serve` en un runner con Apple Silicon y usarse para regenerar y validar shaders tras cambios en el tronco del modelo, gracias a su ventana de 32768 tokens y a la API compatible con OpenAI.
- Ajuste fino de rendimiento de inferencia local: con el cargador NVFP4 de expertos MoE y el muestreo de candidatos, el modelo ayuda a identificar cuellos de botella en kernels de atencion y normalizacion, con una mejora medida de geomean 6.40x sobre 40 shaders.
- Desarrollo de kernels para operaciones personalizadas en proyectos de investigacion: el modelo genera implementaciones MSL a partir de descripciones en lenguaje natural y las itera con el perfilador, reduciendo el tiempo de escritura manual de shaders.
- Evaluacion comparativa de estrategias de optimizacion: el modelo y `metal-xray` permiten medir el impacto de distintas configuraciones (`k=1`, `k=4`, `k=8`, `k=12`) sobre un mismo conjunto de kernels y documentar los resultados.
- Generacion asistida de codigo Metal dentro de un IDE o agente de programacion: la instalacion de una linea incluye skills de agente de programacion, de modo que el modelo puede actuar como asistente especializado en MSL en un flujo de edicion local.

## Benchmarks y rendimiento

| Benchmark | Metrica | Round 6 (`t=3` / 36L) | Inkling-2-Mini stock (`t=3`) |
|---|---|---|---|
| Held-Out Metal-4 (`val_m4_20`, n=20) | Compilacion / Correcto | 95.0% / 90.0% | 90.0% / 50.0% |
| Held-Out Metal-4 (`val_m4_20`, n=20) | Try-1 Fast / Final Fast (tras X-Ray) | 70.0% / 80.0% | 25.0% / 45.0% |
| Held-Out Metal-4 (`val_m4_20`, n=20) | Mediana de speedup del kernel vs PyTorch MPS | 6.98x | 4.84x |
| Held-Out Metal-3 (`val_m3_36`, n=36) | Try-1 Fast (>1.05x MPS) | 66.7% (24/36) | no disponible |
| Optimizacion en motor vivo (`mlx-serve`) | Cargador MoE NVFP4 (`QuantizedBlockLoader`) | +5.83% aislado GPU, +4.54% E2E servido | no disponible |

Escalado empirico de `k = 1 -> 12` sobre 40 shaders Metal reales en un M2 Max de 64 GB con GPU de 38 nucleos:

| Modo | Shaders verificados mas rapidos (>= 1.15x) | Geomean de reloj de pared (40 shaders) | Mediana de speedup del ganador |
|---|---|---|---|
| Un intento greedy (`k=1`, sin LoopCD ni metal-xray) | 20.0% (8/40) | 1.36x | no disponible |
| Un intento + LoopCD (`k=1`) | 40.0% (16/40) | 2.05x | 4.2x |
| `metal-xray optimize --k 4` | 60.0% (24/40) | 3.58x | 5.8x |
| `metal-xray optimize --k 8` | 70.0% (28/40) | 4.92x | 7.1x |
| `metal-xray optimize --k 12` | 80.0% (32/40, 95% compilacion) | 6.40x | 8.1x |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 18.6 GB para el checkpoint de 8 bits; la model card indica que cabe comodamente en Macs con 32 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon con GPU integrada; se reportan cifras de 28 tok/s en un M1 Pro de 32 GB, 42-58 tok/s en un M2 Max de 64 GB y 84-96 tok/s en un M4 Max.
- Compatibilidad con GPU consumer: el modelo esta orientado exclusivamente a Apple Silicon con Metal; no se indica soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: `mlx-serve` (servidor compatible con OpenAI, puerto configurable, `--ctx-size 32768`, `--max-concurrent 8`, `--warmup-full`, `--no-plugins`, `--no-vision`), e integracion con `metal-xray` para optimizacion de kernels.
- Latencia y throughput: los valores de throughput citados (28, 42-58 y 84-96 tok/s) corresponden a los Macs indicados; no se proporcionan cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea Metal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Metal-Loop R6 (este) | 26.4B totales / 3.4B activos | 32768 | 95% compilacion, 90% correcto, 6.98x speedup mediano | apache-2.0 | Hugging Face (MLX 8-bit) |
| Inkling-2-Mini stock (`t=3`) | 26.4B totales / 3.4B activos | no disponible | 90% compilacion, 50% correcto, 4.84x speedup mediano | no disponible en la informacion | Hugging Face (modelo base) |
| ddalcu/Inkling-2-Mini-MLX-8bit | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (MLX 8-bit) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat generalista: esta especializado exclusivamente en escritura y optimizacion de kernels Metal Shading Language junto a `metal-xray`.
- Sin `reasoning_effort: "low"`, el modelo puede consumir entre 6k y 12k tokens dentro de las etiquetas think y truncar antes de emitir el bloque de kernel en formato `metal`.
- Parametros de generacion recomendados por el autor: `temperature: 0.45`, `top_p: 0.95`, `max_tokens: 9216`; desviarse de ellos puede degradar la calidad de salida.
- Requiere Apple Silicon con Metal y al menos 32 GB de memoria unificada; no es desplegable en GPUs NVIDIA o AMD segun la informacion disponible.
- Riesgo de alucinacion en codigo MSL no verificado: el flujo recomienda siempre compilar y medir con `metal-xray` antes de adoptar un shader.
- Idiomas soportados no disponibles; no hay evidencia de capacidades multilingues.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y los adaptadores intermedios deben verificarse por separado si se redistribuye.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- El modelo no incluye vision (el arranque recomendado usa `--no-vision`).
- El checkpoint depende de `mlx-serve` y `metal-xray` para su flujo de uso previsto; su comportamiento fuera de ese entorno no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/Inkling-2-Mini-Metal-Loop-R6-MLX-8bit
- Modelo base cuantizado: https://huggingface.co/ddalcu/Inkling-2-Mini-MLX-8bit
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador Round 6: https://huggingface.co/sliderforthewin/inkling-2-mini-metal-loop-r6
- Repositorio mlx-serve: https://github.com/ddalcu/mlx-serve
- Repositorio metal-xray: https://github.com/jasontitus/metal-xray
- Script de instalacion: https://raw.githubusercontent.com/jasontitus/metal-xray/main/install.sh
- Blog sobre optimizacion de kernels Metal: https://blog.tiltastech.com/projects/optimizing-metal-kernels-with-metal-xray/
