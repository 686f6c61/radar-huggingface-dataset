# yearningLab/Vigil-4B-MLX-8bit

## Resumen

Vigil-4B-MLX-8bit es la conversion cuantizada a 8 bits en formato MLX del modelo Vigil-4B, un modelo de 4.000 millones de parametros especializado en auditoria de cambios SQL y gobierno de bases de datos. Lo desarrolla yearningLab y esta afinado a partir de Qwen/Qwen3.5-4B para integrarse de forma privada y on-premise con Yearning v4, una plataforma de auditoria y control de acceso a bases de datos.

El modelo resuelve un problema muy concreto: revisar y validar sentencias SQL antes de que se ejecuten en produccion, dentro de un flujo de gobierno de bases de datos. Su relevancia radica en que permite desplegar esa auditoria en local sobre hardware Apple Silicon sin enviar consultas ni esquemas a servicios en la nube, algo critico en entornos con datos sensibles.

Esta variante concreta esta cuantizada con `group_size=64` y 8 bits mediante `mlx-lm`, con un unico fichero `model.safetensors` de 4,47 GB (4,16 GiB), pensado para ejecutarse con `mlx-lm` en macOS sobre chips de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (familia `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 4B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit con `group_size=64` (esta variante); el modelo base ofrece BF16 y GGUF Q8_0 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); un unico `model.safetensors` de 4,47 GB |

## Arquitectura y entrenamiento

Vigil-4B es un fine-tuning de Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer de esa familia. La model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion) ni el proceso de entrenamiento: no se indica el numero de tokens utilizados, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable de esta publicacion no es arquitectonica sino de despliegue: se trata de una conversion directa desde los pesos BF16 del modelo base a MLX 8-bit con `mlx==0.33.0` y `mlx-lm==0.32.2` (`--q-bits 8 --q-group-size 64`), orientada a ejecucion local en Apple Silicon. La model card advierte explicitamente de que no se ha ejecutado todavia una evaluacion de precision especifica para esta variante MLX 8-bit, y remite al repositorio del modelo base para los resultados de evaluacion en BF16 y GGUF Q8_0.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de razonamiento (etiquetas think) y salida estructurada.
- Auditoria de cambios SQL (`sql-audit`) y gobierno de bases de datos (`database-governance`), tarea principal para la que fue afinado.
- Generacion y validacion de SQL con salida estructurada, apta para integracion en flujos automatizados.
- Integracion con Yearning v4 mediante protocolo on-premise en texto plano sobre un endpoint compatible con la API `/v1` de `mlx-lm.server`.
- Capacidades multilingues limitadas a chino e ingles.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Auditoria previa de migraciones SQL: el modelo revisa sentencias DDL/DML antes de aplicarlas en produccion y senala riesgos, integrándose en el flujo de aprobacion de Yearning v4.
- Gobierno de bases de datos en entornos regulados: al ejecutarse en local sobre Apple Silicon, las consultas y esquemas no salen de la infraestructura, lo que encaja con requisitos de confidencialidad.
- Revision de cambios en pipelines de CI/CD: la salida estructurada permite consumir el resultado de la auditoria de forma programatica y bloquear despliegues que no superen la revision.
- Asistencia a DBAs en revisiones de codigo SQL: el modelo actua como primer filtro sobre pull requests que contienen cambios de esquema o consultas criticas.
- Control de acceso y cumplimiento: validacion de que las sentencias propuestas respetan las politicas definidas en Yearning antes de conceder permisos de ejecucion.
- Despliegue de prueba en estaciones de trabajo macOS: gracias a `mlx-lm.server`, un desarrollador puede levantar el endpoint `/v1` en su Mac y conectar Yearning v4 para evaluar el flujo completo sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta variante MLX 8-bit. La model card indica explicitamente que no se ha ejecutado una evaluacion de precision separada para la cuantizacion MLX 8-bit y remite a los resultados BF16 y GGUF Q8_0 del repositorio `yearningLab/Vigil-4B`, que no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el fichero de pesos ocupa 4,47 GB (4,16 GiB); se necesita memoria adicional para el contexto y el runtime de `mlx-lm`, por lo que conviene disponer de al menos 8 GB de memoria unificada.
- GPU recomendadas: chips de Apple Silicon (serie M). No aplica a GPU NVIDIA/AMD, ya que el formato MLX es especifico de Apple.
- Cabe en equipos consumer Apple: si, en Mac con chip M y 8 GB o mas de memoria unificada; 16 GB o mas es recomendable para contextos largos y concurrencia.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.server` con endpoint `/v1`), integrable con Yearning v4 en modo on-premise. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no ejecutan pesos MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Vigil-4B-MLX-8bit | 4B | no disponible | MLX 8-bit, Apple Silicon | Apache 2.0 | Especializado en auditoria SQL y gobierno de BD |
| Vigil-4B (base) | 4B | no disponible | BF16 y GGUF Q8_0 | Apache 2.0 | Version de referencia con evaluaciones publicadas |
| Qwen/Qwen3.5-4B | 4B | no disponible | safetensors/GGUF | Apache 2.0 | Modelo base generalista del que deriva Vigil |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; en auditoria SQL conviene validar las sentencias propuestas con analisis sintactico o reglas deterministas antes de ejecutarlas.
- Limitaciones de idioma: solo chino e ingles; no se garantiza un rendimiento adecuado en castellano.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin restricciones copyleft.
- Caveat de produccion: la cuantizacion MLX 8-bit no tiene evaluacion de precision propia publicada; para cargas criticas se recomienda contrastar con los resultados BF16/Q8_0 del modelo base.
- Compatibilidad: los pesos MLX solo se ejecutan en Apple Silicon mediante `mlx-lm`; no son portables a stacks CUDA.
- Contexto: la longitud de ventana no esta documentada, lo que dificulta planificar entradas con esquemas o historiales extensos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yearningLab/Vigil-4B-MLX-8bit
- Modelo base: https://huggingface.co/yearningLab/Vigil-4B
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Yearning v4: https://v4.yearning.io
- Repositorio Yearning en GitHub: https://github.com/cookieY/Yearning
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
