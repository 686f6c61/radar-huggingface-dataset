# netprojects/Qwen3.5-4B-LayerFit-MLX-3bit

## Resumen

Qwen3.5-4B-LayerFit-MLX-3bit es una cuantizacion de 3 bits del modelo multimodal Qwen3.5-4B de Alibaba Qwen, publicada por NetProjects (Paris Michalas) y optimizada para ejecucion en Apple Silicon mediante la libreria MLX. El modelo conserva la entrada de imagen y texto del original y ocupa 2,5 GB en disco, lo que permite ejecutarlo en Macs con 8 GB de memoria unificada. La relevancia de esta build no esta en el modelo base, sino en el metodo de cuantizacion empleado.

Frente a una cuantizacion estandar de 3 bits que asigna el mismo numero de bits a todas las capas, LayerFit realiza una busqueda por capa (atencion, bloques de atencion lineal, MLP, embeddings y cabeza de salida) para repartir el presupuesto de bits donde mas reduce el error. Segun los datos del autor, esto eleva la coincidencia top-1 con bf16 del 72,8 % al 79,0 % y reduce la divergencia KL un 41 %, manteniendo el mismo tamano en disco.

El modelo base Qwen3.5-4B ronda los 4.540 millones de parametros segun los safetensors del repo, es multimodal (image-text-to-text) y opera con modo de razonamiento activado por defecto mediante etiquetas think. Esta build esta pensada para desarrollo local en macOS, prototipado rapido y despliegue ligero con servidor compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (hibrida), derivada de Qwen3.5-4B; cuantizacion MLX por capas |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits mixta por capa (LayerFit); existe build paralela de 4 bits |
| Idiomas soportados | no disponible en la model card; el harness de evaluacion menciona pasajes en varios idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 2,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal de la familia Qwen3.5 que acepta texto e imagen. La model card de esta build menciona explicitamente "bloques de atencion lineal" junto a la atencion clasica, lo que apunta a una arquitectura hibrida con capas de atencion lineal intercaladas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion de esta build es el proceso LayerFit: se mide la sensibilidad de cada modulo (atencion, atencion lineal, MLP, embeddings, cabeza de salida) a la cuantizacion agresiva y se asigna un presupuesto de bits desigual por capa dentro de un objetivo de tamano fijo. La receta exacta se publica en `layerfit-recipe.json`. Las mediciones se realizaron el 28 de noviembre de 2026 en un MacBook Pro M5 Max con mlx-vlm 0.7.11, comparando contra una conversion bf16 propia del autor.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think).
- Entrada de imagen ademas de texto (pipeline image-text-to-text), con soporte de `--image` en mlx-vlm.
- Generacion de codigo: el modelo base reporta resultados en LiveCodeBench v6 y OJBench.
- Uso de herramientas y function calling: el modelo base reporta BFCL-V4 y TAU2-Bench.
- Razonamiento matematico: evaluado con GSM8K en el harness del autor.
- Conversacional multi-turno (tag conversational).
- Capacidades multilingues: no confirmadas de forma explicita; el harness menciona pasajes en varios idiomas.
- Despliegue como servidor compatible con OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Asistente de codigo local en macOS: con 2,5 GB en disco y 8 GB de memoria recomendados, se puede ejecutar en un MacBook para autocompletado, explicacion de funciones y generacion de tests sin conexion a la nube, aprovechando el rendimiento del modelo base en LiveCodeBench.
- Prototipado de agentes con tool calling: el servidor compatible con OpenAI permite conectar el modelo a frameworks de agentes y probar flujos multi-paso (BFCL-V4) en local antes de pasar a un modelo mayor en produccion.
- Procesamiento de capturas y documentos escaneados: al aceptar entrada de imagen, sirve para extraer texto o describir diagramas en pipelines ligeros sobre Apple Silicon.
- Razonamiento matematico asistido: el modo think por defecto y los resultados en GSM8K lo hacen util para resolver problemas paso a paso en herramientas educativas o de validacion.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de LayerFit frente a cuantizaciones estandar de 3 bits en tareas de codigo y matematicas.
- Demo y docencia sobre cuantizacion: el repo incluye la receta y las metricas, lo que permite reproducir el experimento y explicar el compromiso entre tamano, precision y calidad.

## Benchmarks y rendimiento

Datos publicados por el autor de la build (comparacion LayerFit 3 bits frente a cuantizacion estandar de 3 bits, mismo tamano):

| Metrica | 3 bits estandar | LayerFit 3 bits |
|---|---|---|
| Coincidencia top-1 con bf16 | 72,8 % | 79,0 % |
| Divergencia KL | 0,4052 | 0,2372 (41 % menor) |
| GSM8K (20 preguntas, thinking off) | 15/20 | 17/20 |

Resultados publicados por Qwen para Qwen3.5-4B en precision completa (no de esta cuantizacion):

| Benchmark | Qwen3.5-4B (full precision) |
|---|---|
| LiveCodeBench v6 | 55,8 |
| OJBench | 24,1 |
| BFCL-V4 | 50,3 |
| TAU2-Bench | 79,9 |

No se han publicado en la informacion disponible resultados de esta build de 3 bits en MMLU, HumanEval ni en los benchmarks del modelo base, por lo que no es posible cuantificar la perdida exacta frente a full precision en esas tareas.

## Requisitos de hardware

- Memoria recomendada por el autor: 8 GB de memoria unificada (Mac).
- Tamano en disco: 2,5 GB (build de 3 bits); la build de 4 bits ocupa 3,0 GB.
- Plataforma: exclusivamente Apple Silicon (MLX); no funciona en GPU NVIDIA ni en CPU x86 sin conversion.
- GPU: no aplica; requiere chip Apple M-series. Probado en MacBook Pro M5 Max.
- Despliegue: `mlx-vlm` (CLI `mlx_vlm.generate`), servidor `mlx_vlm.server` compatible con OpenAI, y etiquetas para LM Studio y mlx-lm.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo.
- Version de libreria probada: mlx-vlm 0.7.11.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.5-4B-LayerFit-MLX-3bit | 4,54 B | no disponible | 3 bits mixta | Apache-2.0 | Apple Silicon (MLX) |
| Qwen3.5-4B-LayerFit-MLX-4bit | 4,54 B | no disponible | 4 bits mixta | Apache-2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3.5-4B | 4,54 B | no disponible | bf16 | Apache-2.0 | Multiples (segun runtime) |

La comparacion con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada. La diferencia principal entre las tres variantes es el compromiso entre tamano en disco y fidelidad al modelo original: la build de 4 bits ocupa 0,5 GB mas y, segun el autor, se acerca mas al bf16, aunque no se publican sus metricas en la informacion disponible.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU generica sin reconversion.
- La cuantizacion de 3 bits introduce perdida medible: la coincidencia top-1 con bf16 es del 79,0 %, es decir, aproximadamente una de cada cinco predicciones difiere del modelo original.
- Los benchmarks propios se basan en un conjunto reducido (GSM8K con solo 20 preguntas), por lo que la significacion estadistica es limitada.
- No se publican resultados de la build cuantizada en LiveCodeBench, BFCL-V4 ni TAU2-Bench; los datos de esos benchmarks corresponden al modelo en precision completa y no deben atribuirse a esta cuantizacion.
- No se detalla la longitud de contexto soportada ni la lista de idiomas; el soporte multilingue no esta confirmado de forma explicita.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la cuantizacion agresiva.
- El modo de razonamiento esta activado por defecto, lo que aumenta el consumo de tokens y la latencia; el autor recomienda consultar los ajustes de muestreo del modelo original.
- Licencia Apache-2.0 permite uso comercial, pero NetProjects no esta afiliado a Qwen y no ofrece garantias sobre la build.
- El modelo es de noviembre de 2026 y tiene muy poca adopcion (96 descargas, 0 likes), por lo que carece de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.5-4B-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.5-4B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
