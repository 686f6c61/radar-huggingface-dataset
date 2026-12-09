# shmooWang/DSAL

## Resumen

DSAL (Dynamics-Supervised Continuous Action Learning) es un método de aprendizaje por imitación para control robótico continuo desarrollado por un equipo conjunto de USTC, SJTU, HKUST(GZ), ZJU y CUHK. El repositorio de Hugging Face `shmooWang/DSAL` no contiene un único modelo, sino una colección de 33 checkpoints de inferencia finales para simulación, distribuidos en tres familias de políticas: redes visuomotoras ligeras (1,5M–48M parámetros), el VLA π₀.₅ (variantes small, full-pretrained y full-random) y el world-action model ImageWAM (small, full y full-a1). Todos están entrenados y evaluados sobre los benchmarks LIBERO y LIBERO-Plus.

La propuesta central de DSAL es tratar la evolución dinámica continua de las acciones como el objeto de aprendizaje fundamental, en lugar de muestras discretas de acción. Para ello modela la evolución de la acción con una ecuación diferencial ordinaria (EDO) y utiliza su solución analítica cerrada como objetivo de supervisión libre de error de integración en cualquier instante de consulta. Esto elimina las restricciones de base a nivel de representación y la integración secuencial a nivel de generación, permitiendo que políticas de arquitecturas muy distintas generen chunks de acción futura en paralelo mediante un único forward pass por lotes.

El interés actual del release es doble: por un lado, publica un conjunto amplio y reproducible de checkpoints con manifiesto de checksums SHA-256 y semillas múltiples; por otro, demuestra que el sesgo inductivo de tiempo continuo aplicado a nivel de supervisión mejora de forma medible el rendimiento en manipulación robótica, alcanzando hasta 99,60 % en LIBERO y 91,33 % en LIBERO-Plus. El tamaño total del repositorio es de 66,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres familias: red visuomotora (MLP/CNN), VLA π₀.₅ (transformer visión-lenguaje-acción) e ImageWAM (world-action model basado en FLUX.2 + Qwen3) |
| Parametros totales | Visuomotor: 1,5M–48M según variante; π₀.₅ e ImageWAM: no disponible |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; las políticas consumen observaciones visuales y estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; las instrucciones de tarea se codifican con CLIP en el caso visuomotor) |
| Licencia | Apache-2.0 (código DSAL); checkpoints π₀.₅ sujetos a Gemma Terms of Use; ImageWAM sujeto a términos de FLUX.2, Qwen3 e InternData-A1 |
| Formato de pesos | `.pt` (PyTorch) para visuomotor; Orbax shards para π₀.₅; pesos + config + `references/` + `text-cache/` para ImageWAM |

## Arquitectura y entrenamiento

DSAL introduce un sesgo inductivo de tiempo continuo en el nivel de supervisión. La evolución de la acción se modela mediante una EDO cuya solución analítica cerrada se usa como target de supervisión en instantes de consulta arbitrarios, lo que evita errores de integración numérica y permite generar chunks de acción en paralelo con un forward pass por lotes. El método es agnóstico a la arquitectura de política: se aplica por igual a redes visuomotoras, a VLAs y a world-action models.

Los checkpoints cubren tres familias. La visuomotora se entrena con 5–50 demos por tarea en LIBERO, con variantes de capacidad de 1,5M a 48M parámetros y tres semillas (42, 0, 1); el checkpoint principal es 24M con 50 demos y semilla 42, entrenado hasta la época 100. La familia π₀.₅ VLA incluye variantes small, full-pretrained y full-random, entrenadas hasta la época 3 (2.136 actualizaciones). La familia ImageWAM incluye small, full y full-a1 (inicializada desde InternData-A1), entrenada hasta la época 10 (23.150 actualizaciones). No se detalla en la información disponible el número de tokens ni la composición exacta de los datasets más allá de LIBERO y LIBERO-Plus, ni si se empleó RLHF o DPO.

## Capacidades

- Control robótico continuo por imitación: genera chunks de acción futura en paralelo mediante un único forward pass.
- Manipulación visuomotora a partir de observaciones visuales y estado, con instrucciones de tarea codificadas vía CLIP (40 embeddings de tarea incluidos en los checkpoints visuomotores).
- Políticas visión-lenguaje-acción (π₀.₅) que combinan instrucciones en lenguaje natural con percepción visual.
- World-action modeling (ImageWAM) con inicialización desde modelos generativos y de lenguaje (FLUX.2, Qwen3).
- Generalización evaluada en LIBERO y LIBERO-Plus, incluyendo condiciones de variación de LIBERO-Plus.
- Soporte de tool calling / function calling: no aplica (modelo de robótica, no LLM de propósito general).
- Soporte de agentes multi-paso en el sentido de LLM: no disponible.
- Capacidades multilingües: no; entrenado y evaluado en inglés.
- Modo thinking, visión general, audio: no disponible / no aplica.

## Casos de uso

- Manipulación robótica en simulación con LIBERO: usar el checkpoint visuomotor 24M/50-demos/seed-42 para reproducir los resultados publicados (94,08 % en LIBERO) mediante el script `visuomotor.infer` con `--suite libero_spatial`.
- Investigación en aprendizaje por imitación con pocos datos: las variantes de 5–50 demos permiten estudiar curvas de escalado de datos y capacidad (1,5M–48M) con tres semillas para medir varianza.
- Evaluación de VLAs para robótica: desplegar π₀.₅ full-pretrained para tareas de instrucción en lenguaje natural, con 95,75 % en LIBERO y 80,78 % en LIBERO-Plus.
- Benchmarking de world-action models: emplear ImageWAM small (98,20 % LIBERO, 91,33 % LIBERO-Plus) como referencia de alta generalización en condiciones de variación.
- Estudio de robustez ante distribución desplazada: comparar el rendimiento LIBERO vs LIBERO-Plus de cada familia para analizar la brecha de generalización.
- Reproducibilidad y auditoría: verificar integridad de pesos con `manifest.json` (rutas, tamaños y SHA-256) antes de lanzar experimentos.
- Base para transferencia a robot real: aunque los checkpoints son de simulación, sirven como inicialización o referencia para políticas visuomotoras en entornos reales, previa validación adicional.

## Benchmarks y rendimiento

| Familia de política | Configuración insignia | LIBERO (%) | LIBERO-Plus (%) |
|---|---|---:|---:|
| Visuomotor | 24M, 50 demos/tarea (3 semillas) | 94,08 ± 1,04 | 61,44 ± 1,00 |
| π₀.₅ (VLA) | full-pretrained | 95,75 | 80,78 |
| ImageWAM (WAM) | full-a1 (init InternData-A1) | 99,60 | 86,35 |
| ImageWAM (WAM) | small | 98,20 | 91,33 |

No se han publicado en la información disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los checkpoints visuomotores de 1,5M–48M parámetros son ligeros y deberían caber en GPUs de consumo; π₀.₅ e ImageWAM requieren pesos de mayor tamaño (el repo completo son 66,4 GB) y previsiblemente GPUs de datacenter.
- GPU recomendadas: no disponible. Por el tamaño del repo y la presencia de componentes tipo FLUX.2 y Qwen3 en ImageWAM, se anticipan A100/H100 para las variantes full; las visuomotoras pequeñas podrían ejecutarse en RTX 4090 o inferiores.
- ¿Cabe en GPU de consumo? Las variantes visuomotoras de 1,5M–48M sí, con alta probabilidad; las variantes full de π₀.₅ e ImageWAM, no disponible con certeza.
- Opciones de despliegue: scripts propios del repo (`python -m visuomotor.infer`), descarga vía `hf download`; π₀.₅ en formato Orbax; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Familia | Parámetros | LIBERO (%) | LIBERO-Plus (%) | Licencia |
|---|---|---:|---:|---:|---|
| DSAL Visuomotor | Visuomotor | 24M | 94,08 ± 1,04 | 61,44 ± 1,00 | Apache-2.0 |
| DSAL π₀.₅ full-pretrained | VLA | no disponible | 95,75 | 80,78 | Gemma Terms |
| DSAL ImageWAM small | WAM | no disponible | 98,20 | 91,33 | FLUX.2/Qwen3/InternData-A1 |
| DSAL ImageWAM full-a1 | WAM | no disponible | 99,60 | 86,35 | FLUX.2/Qwen3/InternData-A1 |

No se dispone en la información proporcionada de resultados de modelos alternativos (por ejemplo, otras políticas VLA o visuomotoras) para una comparación cruzada; por tanto, la comparativa se limita a las variantes internas del propio release.

## Limitaciones y advertencias

- Todos los checkpoints son de inferencia en simulación (LIBERO y LIBERO-Plus); no se han validado en robot real según la información disponible.
- La brecha entre LIBERO y LIBERO-Plus es notable en la familia visuomotora (94,08 % vs 61,44 %), lo que indica fragilidad ante variaciones de distribución.
- El modelo está entrenado y evaluado en inglés; no hay soporte multilingüe documentado.
- Licencias heterogéneas: el código es Apache-2.0, pero los checkpoints π₀.₅ incorporan parámetros derivados de Gemma (Gemma Terms of Use y Prohibited Use Policy) e ImageWAM se apoya en FLUX.2, Qwen3 e InternData-A1, con términos adicionales que deben revisarse antes de uso comercial.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de acciones incorrectas o inseguras fuera de distribución.
- No se documentan sesgos concretos ni métricas de calibración.
- El paper está anunciado como "arXiv (Coming Soon)", por lo que no hay revisión por pares disponible en el momento de la ficha.
- El repositorio ocupa 66,4 GB; conviene descargar solo la variante necesaria y verificar checksums con `manifest.json`.

## Enlaces

- Hugging Face: https://huggingface.co/shmooWang/DSAL
- Código: https://github.com/Wang-qishen/DSAL
- Manifiesto de checkpoints: https://huggingface.co/shmooWang/DSAL/blob/main/manifest.json
- README visuomotor: https://huggingface.co/shmooWang/DSAL/blob/main/visuomotor/README.md
- README VLA: https://huggingface.co/shmooWang/DSAL/blob/main/vla/README.md
- README ImageWAM: https://huggingface.co/shmooWang/DSAL/blob/main/imagewam/README.md
- Paper: arXiv (anunciado, no disponible)
- Licencia del código: https://github.com/Wang-qishen/DSAL/blob/main/LICENSE
