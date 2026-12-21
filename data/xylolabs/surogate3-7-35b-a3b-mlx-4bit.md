# Xylolabs/Surogate3.7-35B-A3B-MLX-4bit

## Resumen

Surogate3.7-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo base surogate/Surogate3.7-35B-A3B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base emplea una arquitectura de mezcla de expertos (tag `qwen3_5_moe`) con 35B parametros totales y 3B activos, y la variante cuantizada conserva la modalidad image-text-to-text del original, lo que la habilita para tareas de vision y lenguaje.

La relevancia de esta publicacion radica en que reduce el peso del modelo a 21,39 GB, permitiendo ejecutarlo en equipos Mac con 36 GB de memoria unificada o superior, con una ventana de contexto de 32K segun la tabla de hardware del autor. La cuantizacion emplea calibracion OBS basada en Hessiano con precision mixta (4, 6 y 8 bits, grupo affine g=64 y normas, escalas y sesgos en BF16), y el autor reporta una divergencia KL media de 0,026673 y una coincidencia top-1 del 93,07 % frente a la referencia BF16 en WikiText-2.

Se distribuye con licencia Apache 2.0 y libreria MLX, orientada exclusivamente al ecosistema Apple (mlx-lm). No es un modelo entrenado desde cero por Xylolabs, sino una cuantizacion derivada del modelo base de surogate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tag `qwen3_5_moe` |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit con precision mixta 4/6/8-bit, affine g=64, normas/escalas/sesgos en BF16, calibracion OBS con Hessiano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base surogate/Surogate3.7-35B-A3B sigue una arquitectura de mezcla de expertos (MoE) identificada por el tag `qwen3_5_moe`, con 35B parametros totales de los que 3B estarian activos por token. La variante aqui descrita no modifica la arquitectura: es una cuantizacion post-entrenamiento del checkpoint `29246e71` del modelo base, realizada con MLX y calibracion OBS (Optimal Brain Surgeon) basada en Hessiano.

La cuantizacion aplica precision mixta de 4, 6 y 8 bits con agrupacion affine de tamano 64, manteniendo normas, escalas y sesgos en BF16. El autor evalua la fidelidad frente a la referencia BF16 mediante divergencia KL media y coincidencia top-1 en WikiText-2 y en prosa reservada. No se dispone de informacion sobre los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional, segun los tags `conversational` y el pipeline `image-text-to-text`.
- Procesamiento de imagen y texto (image-text-to-text), heredado del modelo base.
- Capacidad de mezcla de expertos con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Ventana de contexto de 32K tokens segun la tabla de hardware del autor.
- Soporte multilingue: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en un MacBook Pro con 36 GB de memoria unificada mediante `mlx_lm.generate`, gestionando conversaciones multi-turno con hasta 32K tokens de contexto sin depender de la nube.
- Analisis de imagenes y documentos en escritorio: al conservar la modalidad image-text-to-text, permite describir imagenes, extraer texto de capturas o responder preguntas sobre figuras en un flujo local sobre Apple Silicon.
- Prototipado de aplicaciones de vision-lenguaje: desarrolladores que necesitan validar pipelines multimodales en macOS pueden usar esta cuantizacion de 21,39 GB como alternativa ligera al modelo base BF16.
- Generacion de codigo asistida en local: con 3B parametros activos y contexto de 32K, es adecuado para autocompletado y explicacion de codigo en entornos de desarrollo sobre Mac, siempre que se valide la calidad frente al modelo base.
- Investigacion sobre cuantizacion: la publicacion incluye metricas de divergencia KL y coincidencia top-1 frente a BF16, lo que la convierte en una referencia util para estudiar el impacto de la cuantizacion OBS de 4 bits en modelos MoE.
- Despliegue en Mac Studio para cargas de inferencia dedicadas: con 64 GB o mas de memoria unificada, el modelo puede mantener la ventana de 32K y servir peticiones concurrentes en un entorno de desarrollo o laboratorio.
- Evaluacion comparativa de cuantizaciones: el autor publica tambien una variante MLX 8-bit (36,83 GB), lo que permite comparar fidelidad y requisitos de memoria en el mismo ecosistema.

## Benchmarks y rendimiento

El autor reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 21,39 GB | 0,026673 | 93,07 % | 0,041799 | 92,94 % |
| Xylolabs MLX 8-bit | 36,83 GB | 0,012688 | 95,15 % | 0,014562 | 95,72 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 36 GB en MacBook Pro para ejecutar la variante 4-bit con contexto de 32K, segun la tabla del autor.
- Equipos recomendados: MacBook Pro (36, 48 y 64 GB), Mac mini (48 GB), Mac Studio (64 y 128 GB) y Mac Studio Ultra (256 GB), todos con contexto de 32K segun el autor.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta orientado a Apple Silicon y no se documenta despliegue en GPU NVIDIA.
- Cabe en GPU consumer: no en el sentido habitual; requiere Apple Silicon con memoria unificada de al menos 36 GB.
- Opciones de despliegue: `mlx_lm.generate` (mlx-lm) y el Model Zoo run guide de Xylolabs. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Surogate3.7-35B-A3B-MLX-4bit | 35B totales / 3B activos | 32K | MLX 4-bit, 21,39 GB | Apache 2.0 | Cuantizacion OBS, KL 0,026673 en WikiText-2 |
| Xylolabs/Surogate3.7-35B-A3B-MLX-8bit | 35B totales / 3B activos | no disponible | MLX 8-bit, 36,83 GB | Apache 2.0 | Mayor fidelidad (KL 0,012688), mayor tamano |
| surogate/Surogate3.7-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 (referencia) | no disponible | Modelo base del que derivan las cuantizaciones |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce perdida de fidelidad: el autor reporta una coincidencia top-1 del 93,07 % en WikiText-2 y del 92,94 % en prosa reservada frente a BF16, con divergencia KL de 0,026673 y 0,041799 respectivamente.
- El modelo esta limitado al ecosistema Apple Silicon (MLX); no es directamente desplegable en GPU NVIDIA ni en servidores x86 sin conversion adicional.
- El contexto maximo documentado es de 32K tokens; no se especifica si el modelo base soporta ventanas mayores.
- No se dispone de informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni comportamiento en tareas especificas.
- El recuento de parametros (35B totales, 3B activos) proviene del nombre del modelo y no ha sido verificado, segun la propia ficha de Hugging Face.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base surogate/Surogate3.7-35B-A3B, cuya licencia no se detalla en la informacion disponible.
- No se han publicado benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), por lo que la calidad en tareas concretas no puede evaluarse con los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
