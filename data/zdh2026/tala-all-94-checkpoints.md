# zdh2026/TALA-All-94-Checkpoints

## Resumen

TALA-All-94-Checkpoints es un repositorio de investigacion publicado por el usuario zdh2026 que agrupa 94 checkpoints publicos (seis modelos independientes y 88 carpetas) asociados al paper arXiv:2611.39694v2 sobre la arquitectura TALA. El paquete esta pensado para reproducir las tablas y figuras del articulo: comparaciones entre TALA y LT-MLA, modelos de paso unico, ablaciones de profundidad de recursion y compresion de KV, y trayectorias de gates. El repo pesa 135,1 GB en Hugging Face (148,96 GB el conjunto completo segun la model card).

La relevancia de este release es metodologica: cada checkpoint tiene una revision inmutable, su configuracion de inferencia y un manifiesto SHA-256, de modo que cualquier resultado del paper puede verificarse de forma reproducible. La model card indica que tambien se distribuye un paquete de codigo `tala-reproduction.zip` con los loaders y el registro de los 94 modelos, sin pesos, para ejecutar comprobaciones de paridad en CPU (la primera comprobacion descarga unos 577 MB del modelo).

El modelo de mayor escala del conjunto es el de 100B de tokens de preentrenamiento (TALA-1.2B-100B), comparado con LT-MLA en la Tabla 3. El idioma declarado es unicamente ingles y la licencia es Apache 2.0. La model card advierte que se excluyen el barrido de escalado, los datos de entrenamiento y el estado del optimizador, y que no se pudieron verificar pesos de B500.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes/looped (TALA); variantes LT-MLA, atencion completa, ventana 64 y untied |
| Parametros totales | No disponible de forma global; hay checkpoints de 450M, 1,2B de parametros (100B tokens), 3B, 10B y 20B de tokens de entrenamiento segun la model card |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible de forma global; se evalua RULER-13 a 4K tras SFT con UltraChat |
| Tipos de cuantizacion | No disponible (la model card menciona checkpoints con cuantizacion latente, p. ej. r02_lt_mla_q096, sin detallar esquemas GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TALA es una arquitectura de transformer con bloques recurrentes (looped): la model card menciona configuraciones como 26 capas x 4 loops, 18 capas x 4, y modelos de paso unico con 18 capas. Se compara contra LT-MLA (multi-head latent attention con rango 240 en el caso de 100B) y contra controles de atencion completa, atencion con ventana de 64 y variantes untied. El paper tambien cubre ablaciones de sharing span, profundidad de recursion y compresion de KV.

El entrenamiento se describe en terminos de tokens vistos: 100B de tokens de preentrenamiento para el modelo de 1,2B, 20B para el par de 450M, y modelos de 10B y 20B de tokens en paso unico. Hay checkpoints tras SFT con UltraChat (100M de posiciones adicionales, paso 00000763) que se usan para evaluar RULER-13. No se detalla la composicion del dataset ni si se emplearon RLHF o DPO. La model card menciona trayectorias de gates (B150) y un diagnostico de gates en 10B con 24 snapshots.

## Capacidades

- Modelado de lenguaje autoregresivo en ingles (checkpoints base para tareas de language modeling y commonsense).
- Razonamiento de contexto largo evaluado con RULER-13 a 4K tras SFT con UltraChat.
- Iteracion recursiva de capas (loop depth configurable), lo que permite variar el coste computacional en inferencia.
- Variantes de compresion de KV y atencion latente (LT-MLA) para reducir memoria.
- Inferencia en CPU verificable con el paquete `tala-reproduction` (comprobacion de paridad de tokens greedy).
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Reproduccion de resultados de investigacion: verificar las tablas 3, 15 y 24 del paper descargando pares concretos (TALA 100B vs LT-MLA, TALA 450M vs LT-MLA) y comparando los JSON/CSV generados por `tala-models compare`.
- Validacion de arquitecturas looped frente a atencion completa: usar los 36 checkpoints de 10B y 20B en paso unico para medir el efecto de la recursion en perplejidad y tareas de commonsense.
- Estudio de compresion de KV y atencion latente: los controles de ventana 64, untied y LT-MLA permiten aislar el impacto de cada decision de diseno en memoria y calidad.
- Auditoria de reproducibilidad: el manifiesto SHA-256 y las revisiones inmutables de cada checkpoint permiten construir pipelines de verificacion de integridad en entornos de investigacion.
- Analisis de dinamica de gates: los 24 snapshots de B150 (dos condiciones, 12 por condicion) sirven para estudiar como evolucionan los gates durante el entrenamiento.
- Evaluacion de SFT ligero: los checkpoints tras 100M de posiciones de UltraChat permiten medir cuanto mejora RULER-13 con una fase de ajuste supervisado minima.
- Pruebas de integracion en CPU sin GPU: `tala-models tiny` y `tala-models check` permiten validar loaders y paridad de salida en CI antes de descargar pesos en un cluster.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card unicamente referencia las tablas y figuras del paper (Tabla 3, 15, 24, 2, 5, 6, 16-21; Figuras 2, 3, 6, 8) y la evaluacion con RULER-13 a 4K, sin incluir las cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. La model card indica que la primera comprobacion en CPU descarga unos 577 MB de un modelo; el par de 450M ocupa unos 3,44 GB y el par de paso unico unos 3,51 GB.
- GPU recomendadas: no disponible. El conjunto completo requiere 148,96 GB de almacenamiento (135,1 GB en este repo), por lo que el almacenamiento en disco es el requisito dominante frente a la VRAM.
- Cabe en GPU de consumo: no se especifica; los checkpoints de menor tamano (450M, y el ejemplo de dos loops con 12 capas fisicas y ancho latente 96) son los candidatos, pero no hay datos de VRAM publicados.
- Opciones de despliegue: el flujo documentado es el paquete Python `tala-reproduction` con los comandos `tala-models list`, `fetch`, `check` y `compare`, ejecutable en CPU con Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card senala que la reproduccion de puntuaciones de calidad y los tiempos en GPU requieren los datos y el hardware correspondientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TALA (este repo) | 450M a 1,2B (segun checkpoint) | No disponible (RULER-13 a 4K) | Looped transformer, comparado con LT-MLA | Apache 2.0 | Hugging Face, 94 checkpoints |
| LT-MLA-450M-20B | 450M | No disponible | Atencion latente multi-cabeza | No disponible | Hugging Face (zdh2026/LT-MLA-450M-20B) |
| TALA-1.2B-100B | 1,2B | No disponible | TALA preentrenado con 100B tokens | Apache 2.0 | Hugging Face (zdh2026/TALA-1.2B-100B) |
| TALA-450M-20B | 450M | No disponible | TALA preentrenado con 20B tokens | Apache 2.0 | Hugging Face (zdh2026/TALA-450M-20B) |

No hay comparativas publicadas frente a modelos de proposito general de tamano equivalente en la informacion disponible.

## Limitaciones y advertencias

- Es un release de investigacion, no un modelo listo para produccion: la model card lo etiqueta como "research" y no documenta pipeline de inferencia estandar.
- Solo soporta ingles; no hay evaluacion multilingue.
- No se publican cifras de benchmarks en la informacion disponible, por lo que no se puede evaluar su calidad frente a alternativas sin consultar el paper.
- La model card advierte de que se excluyen el barrido de escalado, los datos de entrenamiento y el estado del optimizador, y que no se pudieron verificar pesos de B500.
- G12 comparte checkpoint con R04 TALA, por lo que no son ejecuciones independientes.
- Los tests en CPU solo verifican identidad y paridad de salida; no garantizan la reproduccion de las puntuaciones de calidad ni de los tiempos en GPU.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de checkpoints de investigacion sin documentacion de robustez conviene validar antes cualquier despliegue.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/zdh2026/TALA-All-94-Checkpoints
- Indice de tablas y figuras: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/blob/main/INDEX.md
- Comparativa de los 94 settings: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/blob/main/SETTINGS.md
- settings.csv: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/resolve/main/settings.csv
- catalog.csv: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/resolve/main/catalog.csv
- checkpoints.json: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/resolve/main/checkpoints.json
- Paquete de reproduccion: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/resolve/main/tala-reproduction.zip
- Paper v2: https://arxiv.org/abs/2611.39694v2
- Codigo: https://github.com/ddshif/TALA/tree/c21d902430ae15808b721544eadce13285ce4851
- Instrucciones de evaluacion: https://github.com/ddshif/TALA/blob/c21d902430ae15808b721544eadce13285ce4851/README.md
- Coleccion de modelos TALA: https://huggingface.co/collections/zdh2026/tala-research-models
- TALA-1.2B-100B: https://huggingface.co/zdh2026/TALA-1.2B-100B
- TALA-450M-20B: https://huggingface.co/zdh2026/TALA-450M-20B
- LT-MLA-450M-20B: https://huggingface.co/zdh2026/LT-MLA-450M-20B
