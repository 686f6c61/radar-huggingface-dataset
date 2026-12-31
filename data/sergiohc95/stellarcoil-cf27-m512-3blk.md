# SergioHC95/stellarcoil-cf27-m512-3blk

## Resumen

StellarCoil-CF27-M512-3blk es un modelo generador de conjuntos de bobinas (coilsets) para estelaradores optimizados, desarrollado por SergioHC95 y publicado bajo licencia Apache 2.0. Se trata de un artefacto ONNX de inferencia en FP32 con 3.292.594 parametros y arquitectura "CoilFlash" de 3 bloques y anchura 512, disenada para predecir directamente un coilset a partir de la forma de la frontera del plasma en la pista `fixed_shape` (NFP=3, Nc=5) del benchmark CoilStellaration.

El modelo resuelve el problema inverso de generar bobinas de campo magnetico para un estelarador con geometria fija, una tarea habitualmente resuelta mediante optimizacion numerica iterativa y costosa. Su relevancia inmediata radica en la velocidad: la model card reporta una latencia proyectada de aproximadamente 0,23 ms por inferencia en un HF Space con hardware `2T`, entre 0,23 y 0,74 ms en x86_64 comparado con `coillean-l` (0,741x mas rapido, 4/4 mediciones), lo que lo convierte en un generador de un solo paso (single-pass) apto para evaluacion masiva dentro del benchmark o como inicializador de pipelines de optimizacion.

El modelo pertenece a un dominio muy especifico (fisica de fusion) y no es un modelo de lenguaje general: no dispone de capacidades de generacion de texto, codigo, razonamiento ni de tool calling. Su produccion se apoya en destilacion de un profesor Newton y en aumento de datos con `constellaration`, con separacion estricta entre entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoilFlash de 3 bloques, anchura 512, equivariante a fisica (operadores `Gemm` en FP32) |
| Parametros totales | 3.292.594 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo autoregresivo de texto) |
| Tipos de cuantizacion | FP32 unicamente (no se reportan GGUF, INT8 ni otros formatos cuantizados) |
| Idiomas soportados | no disponible (dominio numerico/geometrico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 13.173.204 bytes / 12,56 MiB) |
| Tamano del repositorio | 0,0 GB segun la ficha de Hugging Face |
| Tarea | Generacion de coilset `fixed_shape` (NFP=3, Nc=5) |
| Pista / configuracion | `fixed_shape` |
| SHA-256 | `27ed051b0bef0902...` |
| Dataset de entrenamiento | `proxima-fusion/coilstellaration`, `proxima-fusion/constellaration` |
| Pipeline de inferencia | no disponible |
| Idiomas | no disponibles |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-31T18:20:58Z |
| Ultima actualizacion | 2026-12-31T18:21:03Z |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura "CoilFlash", descrita en su model card como equivariante a fisica, compuesta por 3 bloques con anchura 512 y operaciones `Gemm` puras en FP32. El grafo ONNX contiene 3.292.594 parametros, coneo `official == recursive == 3.292.594` y 0 nodos `Constant`, lo que indica un grafo limpio sin constantes embebidas redundantes. El modelo opera en un unico pase (single-pass) sobre la frontera del plasma de entrada para predecir el coilset correspondiente, sin decodificacion iterativa.

El entrenamiento combina dos tecnicas: destilacion de un profesor "Newton" (es decir, aproximacion a soluciones de optimizacion de referencia) y aumento de datos con fronteras limpias y deduplicadas de `proxima-fusion/constellaration`. La model card enfatiza la higiene de evaluacion: el modelo se entreno estrictamente sobre fronteras disjuntas del split `train_fit` de `proxima-fusion/coilstellaration` (`split="train"`), con verificacion de que las fronteras aumentadas de `constellaration` tienen `8-gauge L_inf > 1e-3` y no pertenecen al `eval` oficial. La model card declara un regimen `no_eval_training` con exposicion cero al `eval` oficial, lo que evita fuga de datos en la evaluacion publica de la pista.

No se detalla en la informacion disponible el volumen de tokens o de muestras de entrenamiento, el numero de epocas, la composicion exacta de hiperparametros ni si se aplico RLHF/DPO (no aplicable en este dominio). Tampoco se especifica si se emplea decodificacion especulativa u otras optimizaciones de inferencia; la velocidad reportada ya proviene de un grafo ONNX de un solo pase.

## Capacidades

- Generacion directa de conjuntos de bobinas para estelaradores en la pista `fixed_shape` (NFP=3, Nc=5) a partir de la frontera del plasma.
- Inferencia en un solo pase (single-pass) con latencia aproximada de 0,23 ms en proyeccion HF Spaces y 0,74x respecto a `coillean-l` en x86_64 con hardware `2T` (4/4 mediciones mas rapidas).
- Ejecucion pura en FP32 sobre ONNX Runtime, sin dependencia de kernels personalizados ni de cuantizacion.
- Destilacion de profesor Newton: el modelo busca aproximar soluciones de optimizacion fisica de referencia, no solo minimizar perdida de reconstruccion.
- Compatibilidad con el flujo de evaluacion oficial `metrics_utils_v2` de DESC y con el espacio `coilstellaration-bench` de proxima-fusion.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso: es un regresor fisico de un unico pase.
- Capacidades multilingues: no aplica (dominio geometrico y numerico).
- Modo "thinking": no disponible; tampoco se menciona vision, audio ni otras modalidades.

## Casos de uso

- Evaluacion automatica en el benchmark CoilStellaration: integrar `model.onnx` como generador de referencia dentro del espacio `coilstellaration-bench` para obtener un score rapido (0,23 ms por muestra) en lotes de 1.000 fronteras sin ejecutar optimizacion numerica completa.
- Inicializador de optimizacion de bobinas: usar el coilset predicho como punto de partida de un optimizador local (por ejemplo, metodologias Newton) para reducir el numero de iteraciones necesarias en disenos `fixed_shape` con NFP=3 y Nc=5.
- Exploracion de espacios de diseno: generar rapidamente candidatos de coilset para grandes conjuntos de fronteras QI-like procedentes de `constellaration` y filtrar los mas prometedores antes de simulaciones fisicas mas costosas.
- Prototipado educativo e investigacion en fisica de fusion: servir como linea base rapida y reproducible para comparar nuevas arquitecturas de generacion de bobinas frente a `coillean-l` en la misma pista.
- Pruebas de regresion en pipelines de datos fisicos: verificar que el modelo cumple criterios de estricta factibilidad (0,7590 sobre 1.000 `val_test`) en un proceso de CI antes de incorporar nuevas fronteras al pipeline.
- Generacion on-device o en espacios sin GPU dedicada: al ser un ONNX de 12,56 MiB en FP32 y con latencia submilisegundo proyectada, es viable su despliegue en CPU o en inferencia de bajo coste dentro de demonstradores interactivos.
- Comparacion reproducibilidad de benchmarks: usar el modelo como referencia fija para medir la "estricta factibilidad" y el "mean score" bajo las metricas oficiales `metrics_utils_v2` en nuevas variantes del dataset.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre `val_test` estratificado (n = 1.000) y verificacion con `metrics_utils_v2` oficial de DESC:

| Track | n | Strict Feasibility | Mean Score | Tight / Med / Loose Strict | Velocidad vs `coillean-l` (x86_64, 2T) |
|---|---:|---:|---:|---|---|
| `fixed_shape` | 1.000 | 0,7590 | 0,9228 | 56,90% / 66,05% / 98,45% | 0,741x (4/4 mas rapido) → 0,231 ms proyectado |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros modelos (por ejemplo, MMLU, HumanEval o GSM8K no aplican a este dominio). Tampoco se desglosan metricas por subconjunto de `val_test` mas alla de las tres bandas tight/med/loose ya indicadas. No se han publicado resultados de benchmarks en la informacion disponible para comparativas con terceros modelos de coilset.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 12,56 MiB en FP32 y tiene 3.292.594 parametros; en inferencia en FP32, el pico de memoria es del orden de decenas de MiB (peso + activaciones), sin necesidad de cuantizacion para caber en GPU de gama entrada.
- GPU recomendadas: la model card reporta mediciones en un entorno `2T` (GPU de 2 terabytes de memoria, presumiblemente clase H100/B200 o similar) con una proyeccion HF Spaces de ~0,23 ms; dado el tamano del grafo, cabe en cualquier GPU consumer moderna.
- GPU consumer: si, cabe ampliamente en RTX 3060, RTX 4060, RTX 4090 y equivalentes, ya que el modelo completo ocupa 12,56 MiB. Tambien es viable en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto). No se reportan soportes especificos de vLLM, llama.cpp, Ollama ni TGI; no disponible en la informacion proporcionada.
- Latencia y throughput: 0,231 ms proyectado en HF Spaces (`2T`), y 0,741x frente a `coillean-l` en x86_64 con hardware `2T` según 4/4 mediciones. No se reporta throughput en muestras por segundo ni latencias en configuraciones CPU-only.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|---|
| StellarCoil-CF27-M512-3blk | 3.292.594 | Generacion de coilsets `fixed_shape` (NFP=3, Nc=5) | no disponible | Apache 2.0 | ONNX en HF | Strict Feasibility 0,7590; Mean Score 0,9228; 0,741x vs `coillean-l` |
| `coillean-l` | no disponible | Generacion de coilsets (pista del benchmark) | no disponible | no disponible | no disponible | Referencia de velocidad 1,0x en la comparativa del autor |
| Profesor Newton (referencia de destilacion) | no disponible | Optimizacion fisica de coilsets | no disponible | no disponible | no disponible | Maestro de destilacion, no comparable en latencia |
| Otros modelos de la pista `fixed_shape` | no disponible | Generacion de coilsets | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de una comparativa completa con modelos de la misma categoria fuera de la referencia a `coillean-l` y al profesor Newton. Se indica "no disponible" para el resto de filas.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo cubre la pista `fixed_shape` con NFP=3 y Nc=5; no se ha validado en otras configuraciones (otras NFP, Nc u otras pistas del benchmark) y no se reporta capacidad de generalizacion fuera de esa configuracion.
- Sesgos conocidos: no se documentan sesgos en la model card; no obstante, al entrenarse solo con datos de `proxima-fusion/coilstellaration` y `constellaration`, puede heredar los sesgos de cobertura de esos datasets.
- Riesgo de alucinacion: no es un modelo de lenguaje, por lo que "alucinacion" en sentido textual no aplica; el riesgo equivalente es predecir coilsets fisicamente no factibles, lo que se refleja en la Strict Feasibility del 0,7590 (aproximadamente un 24,1% de las muestras no son estrictamente factibles en `val_test`).
- Cobertura de evaluacion: los resultados proceden de un `val_test` estratificado de 1.000 muestras; la varianza fuera de esa distribucion no esta cuantificada.
- Licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no obstante, el uso debe respetar ademas las condiciones de los datasets de origen (`proxima-fusion/coilstellaration`, `proxima-fusion/constellaration`), cuyas licencias no se detallan en la informacion disponible.
- Formato unico: solo se distribuye ONNX en FP32; no hay versiones GGUF, INT8 ni safetensors, lo que puede limitar la integracion en frameworks distintos de ONNX Runtime.
- Memoria y despliegue: no se reportan consumos de memoria detallados ni latencias en CPU; la cifra de 0,23 ms es una proyeccion en HF Spaces y debe validarse en el entorno objetivo.
- Entrenamiento con datos aumentados: la model card declara separacion estricta frente al `eval` oficial, pero no se proporciona el codigo de verificacion ni el tamano exacto del conjunto de aumento.
- Sin soporte multilingue, tool calling ni agentes: no debe emplearse como componente conversacional ni como orquestador; su uso esta limitado a generacion de coilsets en el dominio fisico.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-cf27-m512-3blk
- Benchmark CoilStellaration (HF Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset `proxima-fusion/coilstellaration`: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Dataset `proxima-fusion/constellaration`: https://huggingface.co/datasets/proxima-fusion/constellaration
- Paper CoilStellaration (Ewers et al., arXiv:2611.12689): https://arxiv.org/abs/2611.12689
- Paper ConStellaration (Cadena et al., arXiv:2506.19583): https://arxiv.org/abs/2506.19583
