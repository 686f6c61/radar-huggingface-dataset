# ovi-distill/qwen2.5-distillation-students

## Resumen

`qwen2.5-distillation-students` es un repositorio de artefactos de investigacion del proyecto ovi-distill, publicado por el usuario ovi-distill. No es un modelo unico, sino una coleccion de decenas de ejecuciones de destilacion on-policy en las que se entrenan estudiantes de las familias Qwen2.5-0.5B-Instruct, Qwen2.5-1.5B-Instruct y Qwen2.5-7B-Instruct a partir de profesores Qwen2.5-7B-Instruct y Qwen2.5-14B-Instruct. Cada carpeta del repositorio corresponde a una ejecucion concreta, nombrada con el esquema `<grupo>__<celda>__s<semilla>`, y contiene los pesos finales del estudiante en formato Hugging Face con la LoRA ya fusionada.

El objetivo del proyecto es comparar variantes de destilacion directa on-policy (OVI) frente a lineas base como GKD, barriendo tasas de aprendizaje, tamanos de estudiante y profesor, y tecnicas de replay. El repositorio ocupa 292,2 GB y se distribuye bajo licencia Apache 2.0. Los propios autores advierten de que se trata de artefactos de investigacion subidos para permitir la reevaluacion de los experimentos y que no estan ajustados para ningun uso en produccion.

La relevancia es metodologica: permite reproducir y auditar experimentos de destilacion on-policy con estudiantes y profesores de la familia Qwen2.5, incluyendo comparativas de escalado de profesor (1.5B, 7B y 14B) sobre tareas de matematicas como GSM8K y MATH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Instruct) |
| Parametros totales | Variable segun ejecucion: 0,5B, 1,5B o 7B (estudiantes Qwen2.5) |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Hugging Face, LoRA fusionada) |

## Arquitectura y entrenamiento

Cada ejecucion parte de un estudiante Qwen2.5-Instruct (0,5B, 1,5B o 7B) y aplica destilacion on-policy con un profesor Qwen2.5-Instruct de mayor tamano (7B o 14B). El algoritmo principal es OVI directo, comparado en el proyecto con GKD y otras lineas base. Las ejecuciones varian la tasa de aprendizaje (desde 3e-7 hasta 3e-4), el uso de `replay4` (repeticion de datos con factor 4), la semilla (0, 1, 2) y el conjunto de tareas (GSM8K y MATH en los experimentos de escalado de profesor).

Los pesos publicados son los del estudiante final con la LoRA fusionada, cargables con `AutoModelForCausalLM.from_pretrained` indicando la subcarpeta de la ejecucion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO adicionales. La innovacion tecnica destacable es el propio protocolo de destilacion on-policy directa (OVI) y su evaluacion sistematica frente a GKD.

## Capacidades

- Generacion de texto y razonamiento heredados de la base Qwen2.5-Instruct del estudiante correspondiente.
- Razonamiento matematico, con experimentos especificos sobre GSM8K y MATH.
- Capacidades de instruccion y conversacion multi-turno heredadas del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende de la base Qwen2.5-Instruct).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Reevaluacion de experimentos de destilacion: cargar una ejecucion concreta con `subfolder="<run>"` y medir su rendimiento en GSM8K o MATH para reproducir los resultados del proyecto ovi-distill.
- Estudio de escalado de profesor: comparar estudiantes de 0,5B destilados desde profesores de 1,5B, 7B y 14B para analizar la relacion entre capacidad del profesor y calidad del estudiante.
- Analisis de sensibilidad a la tasa de aprendizaje: las ejecuciones cubren tasas de 3e-7 a 3e-4, lo que permite estudiar la estabilidad del entrenamiento on-policy en funcion del lr.
- Comparativa de algoritmos de destilacion: usar los estudiantes OVI directo como referencia frente a lineas base GKD en el mismo estudiante y profesor.
- Investigacion sobre replay de datos: las variantes `replay4` permiten evaluar el efecto de repetir datos cuatro veces en la destilacion on-policy.
- Experimentos de destilacion de razonamiento matematico: los grupos `SizeDirect` sobre GSM8K y MATH sirven para estudiar la transferencia de habilidades matematicas de profesores 7B y 14B a estudiantes de 0,5B y 7B.
- Punto de partida para ajuste posterior: los pesos fusionados pueden servir como inicializacion para experimentos propios, aunque los autores advierten de que no estan ajustados para uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB para estudiantes de 0,5B, 3 GB para 1,5B y 14-16 GB para 7B, mas overhead de contexto y KV cache.
- GPU recomendadas: estudiantes de 0,5B y 1,5B caben en cualquier GPU consumer (RTX 3060, RTX 4090); el estudiante de 7B requiere al menos 16 GB de VRAM en bf16, por lo que cabe en RTX 4090 (24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, para las variantes de 0,5B y 1,5B en todas las configuraciones habituales; la de 7B cabe en RTX 4090 en bf16 y con cuantizacion en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (carga directa por subcarpeta), vLLM, TGI y llama.cpp/Ollama si se convierten los pesos a GGUF (no documentado en la informacion disponible).
- Latencia y throughput estimados: no disponible.
- Nota de almacenamiento: el repositorio completo ocupa 292,2 GB, por lo que conviene descargar solo la subcarpeta de la ejecucion deseada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ovi-distill/qwen2.5-distillation-students | 0,5B / 1,5B / 7B (segun ejecucion) | No disponible | No disponible | Apache 2.0 | Hugging Face (repo unico con subcarpetas) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | Base de referencia del estudiante | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | Base de referencia del estudiante | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | Base de referencia y profesor | Apache 2.0 | Hugging Face |

La comparativa directa de rendimiento frente a las bases Qwen2.5-Instruct no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefactos de investigacion: los autores indican explicitamente que no estan ajustados para ningun uso; no deben desplegarse en produccion sin validacion propia.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser estudiantes destilados de modelos de 0,5B a 7B, el riesgo es al menos el de la base correspondiente.
- Sesgos conocidos: no documentados; heredados de los modelos Qwen2.5 y de los datos de destilacion no especificados.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de artefacto de investigacion desaconseja su uso directo en producto.
- Caveat de despliegue: el repositorio contiene decenas de ejecuciones en un solo repo de 292,2 GB; es necesario seleccionar la subcarpeta correcta al cargar y evitar descargar el repositorio completo.
- Algunas celdas de la tabla de ejecuciones aparecen con algoritmo `?` en la model card, por lo que la configuracion exacta de ciertas ejecuciones no esta documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ovi-distill/qwen2.5-distillation-students
- Modelo base estudiante (0,5B): https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base estudiante (1,5B): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base estudiante y profesor (7B): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo profesor (14B): https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
