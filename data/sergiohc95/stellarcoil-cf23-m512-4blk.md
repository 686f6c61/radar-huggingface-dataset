# SergioHC95/stellarcoil-cf23-m512-4blk

## Resumen

StellarCoil-CF23-M512-4blk (`fixed_shape`) es un modelo compacto en formato ONNX para la generacion de coilsets de estellaradores, desarrollado por SergioHC95 en el marco del benchmark CoilStellaration (track `fixed_shape`, con NFP=3 y Nc=5). No es un modelo de lenguaje: resuelve un problema de fisica de fusion por confinamiento magnetico, produciendo configuraciones de bobinas de forma directa en una unica pasada (single-pass) a partir de la frontera de plasma.

El modelo tiene 4.342.194 parametros, una arquitectura de 4 bloques de anchura 512 con capa `Gemm` en FP32 puro y equivarianza fisica ("CoilFlash backbone"). El artefacto es un unico fichero `model.onnx` de 16,57 MiB, sin operaciones de control de flujo ni nodos `Cast`, lo que facilita su despliegue en entornos ligeros y en Spaces de Hugging Face.

Su relevancia radica en que combina una precision alta en la generacion de coilsets (score medio de 0.9451 y 0.8110 de factibilidad estricta sobre 1.000 muestras `val_test`) con una latencia proyectada de ~0,30 ms por inferencia, entrenado sin exposicion alguna al conjunto `eval` oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoilFlash backbone, 4 bloques de anchura 512, capa `Gemm`, equivariante fisica, FP32 puro |
| Parametros totales | 4.342.194 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo no autoregresivo; no disponible en sentido de contexto de texto) |
| Tipos de cuantizacion | No disponible (entrenado e inferido en FP32 puro; no se mencionan cuantizaciones) |
| Idiomas soportados | No disponibles (modelo no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 17.371.737 bytes / 16,57 MiB) |

## Arquitectura y entrenamiento

La arquitectura es un backbone `CoilFlash` de 4 bloques y anchura 512, implementado en FP32 puro con capa `Gemm` y equivarianza fisica. El grafo ONNX contiene 0 nodos `Constant` y 0 operaciones `Cast` o de control de flujo (`0` control-flow ops), lo que lo hace determinista y adecuado para ejecucion rapida en CPU o GPU sin recompilacion de grafo. El modelo opera sobre el track `fixed_shape`, con numero de periodos de campo NFP=3 y numero de bobinas Nc=5.

El entrenamiento utiliza estrictamente el split `train_fit` de `proxima-fusion/coilstellaration` (con fronteras disjuntas) augmentado con fronteras limpias y deduplicadas del dataset `proxima-fusion/constellaration`, verificado con la condicion `8-gauge L_inf > 1e-3`. Segun la model card, existe exposicion nula al conjunto `eval` oficial (`no_eval_training`), lo que refuerza la validez de la evaluacion held-out reportada.

## Capacidades

- Generacion single-pass de coilsets de estellaradores para el track `fixed_shape` (NFP=3, Nc=5).
- Equivarianza fisica integrada en la arquitectura (no requiere preprocesado especial).
- Inferencia determinista en ONNX sin control de flujo ni casts, apta para despliegue en producción latencia-baja.
- Evaluada con las utilidades oficiales `metrics_utils_v2` (DESC) sobre 1.000 muestras estratificadas de `val_test`.
- No soporta generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes: es un modelo especifico de dominio fisico.
- No se documenta multilingue ni capacidad conversacional (no aplica).

## Casos de uso

- Generacion rapida de coilsets candidatos en el benchmark CoilStellaration (track `fixed_shape`): permite evaluar miles de fronteras de plasma en segundos gracias a una latencia proyectada de ~0,30 ms por inferencia, acelerando la exploracion de diseño de estellaradores.
- Precribado de fronteras en pipelines de optimizacion: el modelo puede actuar como filtro previo para descartar fronteras de baja factibilidad (0.8110 de factibilidad estricta) antes de pasar a optimizadores caros en DESC.
- Prototipado en Hugging Face Spaces: al ser un único `model.onnx` de 16,57 MiB con 0 operaciones de control de flujo, se puede servir en Spaces ligeros con ONNX Runtime sin infraestructura GPU especializada.
- Integracion en bucle de diseño de bobinas para NFP=3 y Nc=5: el modelo genera el coilset de forma directa en una pasada, reduciendo la necesidad de inversiones iterativas costosas.
- Validacion y benchmarking de pipelines de evaluacion: sobre 1.000 muestras `val_test` permite comprobar tu propio stack frente a las metricas oficiales (strict feasibility 0.8110, mean score 0.9451) y las tres dificultades (tight/med/loose: 68.97%/72.22%/97.67%).
- Reproduccion de resultados para investigacion en física de plasmas: el hash SHA-256 del archivo y los splits documentados permiten reproducir el track `fixed_shape` en entornos academicos con hardware modesto.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 1.000 muestras estratificadas de `val_test` (verificacion verbatim con `metrics_utils_v2` oficial de DESC):

| Track | Muestras | Strict feasibility | Mean score | Tight / Med / Loose strict | x86_64 vs `coillean-l` | Latencia proyectada HF |
|---|---:|---:|---:|---|---|---:|
| `fixed_shape` | 1.000 | 0.8110 | 0.9451 | 68.97% / 72.22% / 97.67% | 0.954x (8T) / 0.979x (2T) | 0.298-0.305 ms |

No se han publicado resultados de benchmarks adicionales frente a otros modelos de la misma tarea en la informacion disponible (la model card solo cita la comparacion de velocidad frente a `coillean-l`).

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 50-100 MB pesos + overhead del runtime ONNX (fichero de 16,57 MiB en FP32); cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4070, RTX 4090) y en CPU x86_64.
- GPU recomendadas: no requiere GPU dedicada; en `x86_64` la latencia proyectada es de 0.298-0.305 ms segun la model card (comparativa 0.954x con 8 threads y 0.979x con 2 threads frente a `coillean-l`).
- Cabe en consumer GPU y en CPU: si.
- Opciones de despliegue: ONNX Runtime (recomendado, es el formato nativo), ejecucion en Hugging Face Spaces con ONNX Runtime, contenedores ligeros basados en Python; no aplica vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput estimados: ~0,30 ms por inferencia proyectada en HF Spaces; throughput alto derivado de esos tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| StellarCoil-CF23-M512-4blk | 4.342.194 | Coilset generation (`fixed_shape`, NFP=3, Nc=5) | No aplica | Mean score 0.9451, strict 0.8110 | Apache-2.0 | ONNX, 16,57 MiB |
| `coillean-l` | No disponible | Coilset generation (referencia comparativa) | No aplica | Referencia de velocidad (ratio 0.954x/0.979x) | No disponible | No disponible |
| Otros modelos de CoilStellaration | No disponible | Coilset generation | No aplica | No disponible | No disponible | No disponible |

Solo se dispone de una comparativa implicita frente a `coillean-l` (ratio de velocidad x86_64 0.954x con 8 threads y 0.979x con 2 threads); no se han publicado datos de comparacion de rendimiento frente a otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: no es un LLM y no debes usarlo para tareas de lenguaje, codigo, vision, audio ni agentes.
- Restringido al track `fixed_shape` (NFP=3, Nc=5): fuera de esas condiciones no hay garantia de aplicabilidad ni rendimiento.
- La cifra de latencia (~0,30 ms) es una proyeccion desde el entorno de HF Spaces; no se han publicado medidas de throughput en produccion fuera de ese entorno.
- No se documenta comportamiento frente a fronteras fuera de la distribucion de entrenamiento; la factibilidad estricta de 0.8110 implica ~18,9% de no factibilidad estricta sobre `val_test`.
- Riesgo de alucinacion en sentido figurado: no aplica como en LLM, pero el modelo puede generar coilsets que violen restricciones fisicas o de ingenieria no evaluadas en `metrics_utils_v2`.
- Licencia Apache-2.0: uso comercial permitido con atribucion y avisos de licencia estandares; no se imponen restricciones adicionales conocidas.
- No se proporcionan tipificaciones de sesgo linguistico ni social (no aplica), pero conviene reportar la version del fichero (`SHA-256 d09efa7b1d4f0bca02d87dee40d3c707bb7feaa3e81270af9aeb43cea4ee6e33`) para reproducibilidad.
- El modelo no expone interfaz de texto ni de chat; la advertencia sobre etiquetas think no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-cf23-m512-4blk
- Benchmark CoilStellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset `proxima-fusion/coilstellaration`: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Dataset `proxima-fusion/constellaration`: https://huggingface.co/datasets/proxima-fusion/constellaration
- Paper CoilStellaration (arXiv:2611.12689): https://arxiv.org/abs/2611.12689
- Paper ConStellaration (arXiv:2506.19583): https://arxiv.org/abs/2506.19583
