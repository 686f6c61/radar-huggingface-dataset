# RogueWeights/Loom-Core-150M-v1

## Resumen

Loom-Core-150M-v1 (nombre interno `LoomVResLoopPlus`) es un modelo de lenguaje de 144,33 millones de parámetros únicos desarrollado por RogueWeights. Se presenta como un "Contractive Looped Reasoning Core OS", es decir, un transformer con un bloque central de capas recurrentes (looped transformer) diseñado para razonamiento multi-salto y copia verbatim de contexto largo. El modelo se distribuye en formato MLX para Apple Silicon y está pensado para ejecutarse en hardware de consumo.

Su rasgo distintivo es la arquitectura `2L + 3L x k + 2L` con una profundidad efectiva ajustable en tiempo de inferencia (`k=2..16`, equivalente a 10-52 capas), junto con un mecanismo de "Knowledge Cartridges" de coste cero en FLOPs que permite montar módulos de conocimiento de dominio sin modificar el chasis del modelo. Se entrenó sobre 3.000 millones de tokens en una única H200 durante 5,37 horas.

Es relevante ahora porque propone una alternativa de bajo coste computacional a los modelos densos de tamaño similar para tareas de razonamiento estructurado y copia de contexto, con pesos FP32 completos (551 MiB) y una versión cuantizada de 100 MiB, aunque su naturaleza de modelo base sin ajuste de instrucciones limita su uso directo en aplicaciones conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer contractivo: 2 capas de preludio con atención completa + 3 capas de núcleo recurrente repetidas k veces + 2 capas de salida con atención completa (`2L + 3L x k + 2L`) |
| Parametros totales | 144,33 M (parámetros únicos) |
| Parametros activos | No aplica (no es MoE; la profundidad efectiva varía con k entre 10 y 52 capas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 completo (`weights_fp32.safetensors`) y `GeoQ4` (cuantización de 4 bits con geometría, manteniendo `ContractiveGate`, `g_proj` y normas en precisión completa) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) y directorio `geoq4/`; librería MLX |
| Dimensiones del modelo | `d=1024`, 16 cabezas de query / 4 KV, `d_ff=4096` |
| Tokenizador | BPE de dígitos únicos con vocabulario de 32.768 tokens |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo looped: un preludio de 2 capas de atención completa (la capa L0 usa GQA cruzada para capturar un "tape" V0 de solo lectura), un núcleo de 3 capas que se repite k veces (`k=2..16`), y una salida de 2 capas de atención completa. Incorpora innovaciones técnicas específicas: Softmax1 exacto, QK-Norm, SandwichNorm, `g_proj` por cabeza, Split-RAM `v_lambda` sobre V0, una `ContractiveGate` de tipo Krasnoselskii-Mann habilitada para reset con `g_max=0.92`, y un `CartridgeSlot` de coste cero en FLOPs. La capa de salida aplica un logit soft-cap de 30,0.

El entrenamiento se realizó sobre 3.000 millones de tokens en una sola GPU H200 durante 5,37 horas, con un dataset compuesto por FineWeb-Edu, Cosmopedia-v2, CodeParrot y FineMath-4plus. Las pruebas de múltiples saltos se entrenaron hasta 3 saltos. El autor reporta una métrica de salud espectral "scry" de 0/112 cabezas muertas, un `pole_margin` de 0,9967 (holomorfa estricta en el disco unidad) y un `CV` de altura de bucle de 4,2e-5. No se menciona el uso de RLHF ni DPO.

Además, el modelo emplea 7 "Knowledge Cartridges" FP32 de 12,6 MB cada uno, montables sin coste en FLOPs: 4 dominios (tensor_math, mlx_pytorch, exp_design, bash_git_sql) mantenidos fuera del pretraining base, y 3 cartuchos destilados en BF16 desde otros modelos (tarot_wf2, welsh_wf2, finnish_wf2) con un regulador de apilamiento de 0,99062.

## Capacidades

- Generación de texto para completado de lenguaje natural y código (modelo base, sin ajuste de instrucciones).
- Razonamiento multi-salto sobre entidades de vocabulario abierto: 100% en 1 salto, 98,4% en 2 saltos y 90,6% en 3 saltos con k=4.
- Generalización fuera de distribución a 4 saltos: 48,4% (50,0% con parada adaptativa), pese a no haberse entrenado con más de 3 saltos.
- Copia verbatim de contexto largo: 100% en copia verbatim de 3x, estable desde k=2 (10 capas) hasta k=16 (52 capas) con 7 cartuchos montados.
- Trazado de ejecución de Python: 51,6% en 4 pasos y 28,1% en 8 pasos fuera de distribución, midiendo el valor exacto del registro final (mod 32).
- Montaje de Knowledge Cartridges: enrutamiento exacto top-1 de 24/24 con el router Weber-Fechner 3D SwiGLU de loop-0, y divergencia KL de 0,00000 en inglés neutro.
- Profundidad adaptativa en tiempo de inferencia (parada adaptativa) y control de k entre 2 y 16.
- Soporte de tool calling: no disponible.
- Capacidades de agentes: no disponibles de forma explícita (las cartuchos de bash_git_sql son conocimiento, no agentes).
- Capacidades multilingües: solo inglés declarado; los cartuchos welsh_wf2 y finnish_wf2 sugieren cierto traspaso léxico desde otros modelos, sin que se documente como capacidad multilingüe general.
- Capacidad especial: modelo "base completion", pensado para prefijos limpios y no para plantillas de chat.

## Casos de uso

- Completado de código en local sobre Apple Silicon: el modelo en FP32 corre a 162-185 tok/s en MLX, y la versión GeoQ4 de 100 MiB permite integrarlo en editores y scripts de autocompletado sin dependencia de nube.
- Razonamiento multi-salto sobre grafos de entidades: los resultados de 1/2/3 saltos (100/98,4/90,6%) lo hacen adecuado para consultas encadenadas sobre bases de conocimiento en inglés, como resolución de entidades o trazado de relaciones en pipelines de análisis.
- Copia y transformación verbatim de documentos largos: la copia 3x al 100% desde k=2 habilita tareas de reescritura controlada, extracción con preservación exacta de cadenas y plantillas.
- Experimentación con modelos looped y profundidad adaptativa: es un banco de pruebas pequeño y reproducible para investigar transformers recurrentes, gates contractivos y mounted cartridges en entornos académicos.
- Enrutamiento y mezcla de dominios con cartuchos: los 4 cartuchos de dominio (tensor_math, mlx_pytorch, exp_design, bash_git_sql) permiten montar conocimiento especializado sin reentrenar, útil en asistentes internos de documentación técnica.
- Verificación e integridad de pesos en entornos regulados: la CLI incluye `inspect --verify` con SHA-256, pensado para pipelines donde importa la trazabilidad del artefacto.
- Educación e investigación sobre salud espectral de transformers: las métricas scry (cabezas muertas, pole_margin, CV) pueden usarse como indicadores de diagnóstico en estudios reproducibles.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| PPL de validación (held-out) | 9,44 | FineWeb-Edu, Cosmopedia-v2, CodeParrot, FineMath-4plus |
| Razonamiento 1/2/3 saltos (no visto) | 100 / 98,4 / 90,6% | Entidades de vocabulario abierto (5k/10.6k + alnum), k=4 |
| Razonamiento 4 saltos OOD zero-shot | 48,4% (50,0% adaptativo) | No visto en entrenamiento (entrenado hasta 3 saltos) |
| Copia verbatim 3x | 100,0% | Plano de k=2 (10L) a k=16 (52L) con 7 cartuchos montados |
| Trazado Python 4 pasos / 8 pasos OOD | 51,6% / 28,1% | Valor final exacto del registro (mod 32) |
| Stack de 7 cartuchos FP32 (top1, thr=0.25) | 14/24 WF2, 0,00000 KL neutro | Enrutamiento exacto 24/24, Regulator 0,99062, 162,3 tok/s |
| Velocidad FP32 en Apple Silicon MLX | 162-185 tok/s | Con todos los cartuchos montados: 162,3 tok/s |

No hay comparaciones con modelos de referencia (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,6 GB para la versión FP32 (551 MiB de pesos); alrededor de 0,12 GB para GeoQ4 (100 MiB) más los cartuchos de 12,6 MB cada uno.
- GPU recomendadas: cualquier GPU de consumo moderna; la implementación publicada es MLX para Apple Silicon (M1 y superiores).
- Cabe en GPU de consumo: sí, holgadamente en cualquier Apple Silicon y en GPUs con 1 GB o más de memoria para FP32.
- Opciones de despliegue: MLX con la librería `rogueweights-loom` (comandos `loom pull`, `loom native console`, `loom native generate`). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 162-185 tok/s en Apple Silicon MLX con los pesos FP32; 162,3 tok/s con los 7 cartuchos montados. No se reporta latencia específica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom-Core-150M-v1 | 144,33 M (profundidad efectiva 10-52L) | No disponible | PPL 9,44; razonamiento 1/2/3 saltos 100/98,4/90,6% | Apache 2.0 | Hugging Face, MLX |
| GPT-2 124M | 124 M | 1.024 | No comparable en los mismos benchmarks | MIT | Hugging Face |
| SmolLM2-135M | 135 M | 32.768 (según versión) | No comparable en los mismos benchmarks | Apache 2.0 | Hugging Face |
| Pythia-160M | 160 M | 2.048 | No comparable en los mismos benchmarks | Apache 2.0 | Hugging Face |

La comparación directa es limitada: los benchmarks reportados por Loom-Core (razonamiento multi-salto y copia verbatim) no tienen equivalentes publicados en los modelos alternativos de la misma escala, y los benchmarks estándar (MMLU, HumanEval, GSM8K) no están disponibles para Loom-Core.

## Limitaciones y advertencias

- Es un modelo base, no instruido: rinde mejor con prefijos de completado natural o de código que con plantillas de chat. Su uso en aplicaciones conversacionales requiere ajuste previo.
- La información solo declara soporte de inglés; los resultados en otros idiomas no están documentados.
- La precisión en tareas de razonamiento profundo se estanca: los saltos 5 y 6 y el trazado Python de 8 pasos presentan un plateau, y el propio autor anuncia una versión v1.2 para corregirlo con Householder de rango 2.
- Riesgo de alucinación inherente a un modelo de 144 M de parámetros con solo 3.000 millones de tokens de entrenamiento; no se documentan mediciones de calibración de confianza salvo la KL neutra del enrutador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; la reproducibilidad de los benchmarks depende únicamente del material del autor (paper en Zenodo y cargas en Hugging Face).
- La licencia Apache 2.0 permite uso comercial, pero el modelo no ha sido evaluado en producción ni se han publicado auditorías de sesgo.
- El stack de cartuchos destilados (`tarot_wf2`, `welsh_wf2`, `finnish_wf2`) se apoya en destilación desde modelos donantes no identificados; los resultados de 14/24 en WF2 son prometedores pero no se acompañan de una evaluación independiente.
- La estacionalidad: el modelo es reciente (creado el 27 de diciembre de 2026) y no cuenta con ecosistema de herramientas fuera de MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RogueWeights/Loom-Core-150M-v1
- Paper de referencia (DOI): https://doi.org/10.5281/zenodo.25676413
- Paquete Python (instalación MLX): `pip install "rogueweights-loom[mlx]"`
