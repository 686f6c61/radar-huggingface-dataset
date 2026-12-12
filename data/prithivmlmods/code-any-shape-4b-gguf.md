# prithivMLmods/code-any-shape-4b-GGUF

## Resumen

Code-Any-Shape-4B es un modelo multimodal vision-lenguaje de 4.326 millones de parámetros (4,33B) desarrollado por investigadores de Johns Hopkins University, UIUC, Lambda y Stanford, con ajuste fino end-to-end a partir de Qwen/Qwen3.5-4B. Su tarea es reconstruir programas 3D paramétricos editables a partir de una única imagen de un objeto, generando código Python GeoFunc con constantes dimensionales nombradas que reconstruyen la malla en Blender 5.0.1. Esta versión GGUF, publicada por prithivMLmods, incorpora Multi-Token Prediction (MTP) para decodificación especulativa integrada en los propios pesos.

El modelo se entrenó mediante supervisión fina sobre 617K tripletas imagen-3D-programa verificadas por ejecución del dataset CAS-600K, que cubre 19.8K categorías de objetos, seguidas de aprendizaje por refuerzo GSPO con recompensas geométricas ancladas en la ejecución real dentro de Blender. En el benchmark CAS-Bench (2.000 formas) recupera el 80,7% de las formas con distancia Chamfer inferior a 0,02, superando a modelos frontera de un solo paso que escriben Python de Blender (47,5%) y equiparando a agentes multi-turno de render-and-compare con un coste de inferencia unas 200 veces menor.

La relevancia actual reside en que ofrece síntesis de programas 3D ejecutables en un único paso feedforward, con licencia Apache 2.0, pesos BF16 y un conjunto amplio de cuantizaciones GGUF (de IQ3_XXS a BF16) que permiten ejecución local en GPU de consumo. Incluye el runtime `geofunc` y la CLI `cas`, y funciona con Transformers y vLLM con el modo thinking desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen3.5-4B) con cabezas MTP para decodificacion especulativa |
| Parametros totales | 4.326.350.848 (4,33B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0 (y superiores en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (con licencias heredadas de la fuente en partes de CAS-600K) |
| Formato de pesos | GGUF (repo de cuantizaciones); pesos originales BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal vision-lenguaje, y se ajusta de extremo a extremo para la tarea image-to-3D. La entrada es un renderizado en escala de grises de 518×518 de un objeto sin texturas sobre fondo negro; la salida es un programa Python GeoFunc con constantes dimensionales nombradas que reconstruye la malla en Blender 5.0.1. El entrenamiento consta de dos fases: supervisión fina sobre 617K tripletas imagen-3D-programa verificadas por ejecución del dataset CAS-600K (19.8K categorías de objetos), seguida de aprendizaje por refuerzo Group Sequence Policy Optimization (GSPO) con recompensas geométricas ancladas en la ejecución real en Blender.

La innovación técnica destacable es la integración de Multi-Token Prediction (MTP) en los pesos GGUF: a diferencia de la decodificación especulativa clásica, que requiere un modelo draft separado, las cabezas MTP predicen varios tokens futuros en un único forward pass, acelerando la inferencia local. El modelo debe ejecutarse con el modo thinking desactivado (`enable_thinking=False`).

## Capacidades

- Generación de código Python GeoFunc a partir de una imagen de objeto, con constantes dimensionales nombradas.
- Reconstrucción de mallas 3D paramétricas editables ejecutables en Blender 5.0.1.
- Modelado procedural y síntesis de programas (program synthesis) con verificación por ejecución.
- Procesamiento vision-lenguaje (image-text-to-text) sobre renderizados de 518×518 en escala de grises.
- Decodificación especulativa integrada mediante MTP para acelerar la inferencia local.
- Inferencia local en GPU de 16 GB mediante Transformers, vLLM y llama.cpp/llama-cli.
- Capacidades multilingües: solo inglés (en).

## Casos de uso

- Reconstrucción de assets 3D para pipelines de videojuegos: a partir de un render de referencia, el modelo genera un programa GeoFunc editable que reconstruye la malla en Blender, integrable en un pipeline de producción de assets.
- Generación de CAD paramétrico: el código GeoFunc con constantes dimensionales nombradas permite modificar dimensiones del objeto sin rehacer el modelado, útil en prototipado de piezas.
- Automatización de modelado procedural en Blender: la CLI `cas` y el runtime `geofunc` permiten lanzar la reconstrucción por lotes sobre catálogos de imágenes de objetos.
- Herramienta de autoría para artistas 3D: el modelo convierte una foto o render en un script editable, reduciendo el trabajo manual de modelado inicial.
- Investigación en síntesis de programas y visión-lenguaje: el modelo y el dataset CAS-600K sirven como referencia para tareas image-to-3D con verificación por ejecución.
- Despliegue local en estaciones de trabajo con GPU de 16 GB: las cuantizaciones IQ4_XS o Q4_K_M (2,6-2,8 GB) permiten ejecutar el modelo en hardware de consumo para prototipado rápido.

## Benchmarks y rendimiento

| Benchmark | Metrica | Code-Any-Shape-4B | Modelos frontera de un solo paso escribiendo Python de Blender | Agentes multi-turno render-and-compare |
|---|---|---|---|---|
| CAS-Bench (2.000 formas) | % de formas recuperadas con distancia Chamfer < 0,02 | 80,7% | 47,5% | equiparable (a ~200x menor coste de inferencia) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 8,67 GB de pesos; las cuantizaciones IQ4_XS (2,62 GB) y Q4_K_M (2,82 GB) reducen el requisito a unos 3-4 GB de VRAM.
- GPU recomendadas: el modelo corre en una GPU NVIDIA de 16 GB según la model card; adecuado para RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, con cuantizaciones de 4 bits (IQ4_XS, Q4_K_M) en GPUs de 8 GB o más.
- Opciones de despliegue: Transformers, vLLM, llama.cpp, llama-cli y la CLI `cas` con el runtime `geofunc`.
- Latencia y throughput: no disponible; la model card indica aceleración por MTP frente a decodificación especulativa con modelo draft separado, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Code-Any-Shape-4B | 4,33B | no disponible | Image-to-3D / síntesis de programas GeoFunc | Apache 2.0 | GGUF y BF16 en Hugging Face |
| Modelos frontera de un solo paso escribiendo Python de Blender | no disponible | no disponible | Generación de código Blender desde imagen | no disponible | no disponible |
| Agentes multi-turno render-and-compare | no disponible | no disponible | Reconstrucción 3D iterativa | no disponible | no disponible |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparables en la información proporcionada; la comparación se limita a la métrica CAS-Bench recogida en la model card.

## Limitaciones y advertencias

- Entrada restringida a renderizados en escala de grises de 518×518 de objetos sin texturas sobre fondo negro; no se ha validado con imágenes naturales o con textura.
- Solo soporta inglés (en) según los metadatos del modelo.
- Requiere ejecución con el modo thinking desactivado (`enable_thinking=False`); su uso con thinking activo puede degradar los resultados.
- Dependencia del runtime `geofunc` y de Blender 5.0.1 para ejecutar y verificar los programas generados.
- Riesgo de alucinación y de programas GeoFunc no ejecutables o geométricamente incorrectos; la verificación por ejecución en Blender es recomendable en producción.
- Licencia Apache 2.0 con licencias heredadas de la fuente en partes del dataset CAS-600K; conviene revisar las condiciones de uso comercial de esos componentes.
- El repo GGUF ocupa 62,5 GB por la multiplicidad de cuantizaciones; el despliegue debe seleccionar el archivo adecuado.
- No se han publicado datos de sesgos, contexto máximo ni rendimiento en tareas de propósito general.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/prithivMLmods/code-any-shape-4b-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Dataset CAS-600K: https://huggingface.co/datasets/Dyfcalid/CAS-600K
