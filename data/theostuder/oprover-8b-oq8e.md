# theostuder/OProver-8B-oQ8e

## Resumen

OProver-8B-oQ8e es una conversion comunitaria cuantizada del modelo m-a-p/OProver-8B, realizada por el usuario theostuder con la herramienta oMLX 0.8.7 sobre hardware Apple silicon. El modelo original pertenece a la familia Qwen3 y esta orientado a la generacion y verificacion de demostraciones formales (proof proving), un nicho especifico dentro del razonamiento automatico. Esta version concreta no anade fine-tuning: solo transforma los pesos originales a un formato cuantizado de 8 bits con tamano de grupo 64, pensado para ejecutarse en Mac con chips de la serie M.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de 8.000 millones de parametros especializado en demostraciones formales en equipos Apple sin GPU dedicada, gracias al backend MLX. El repositorio ocupa 8,7 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso tanto en investigacion como en entornos comerciales. Al ser una conversion cuantizada de terceros, las capacidades, sesgos y limitaciones heredan las del modelo base m-a-p/OProver-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio) |
| Parametros totales | 8.000 millones (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e: pesos afines de 8 bits con group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base m-a-p/OProver-8B es un transformer de la familia Qwen3 con 8.000 millones de parametros, orientado a la generacion de demostraciones formales. Los tags del repositorio confirman la arquitectura qwen3 y el pipeline text-generation con modo conversacional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

Esta version oQ8e es exclusivamente una conversion de cuantizacion: los pesos se transformaron con la funcion quantize_oq_streaming de oMLX 0.8.7, con calibracion mejorada y el dataset integrado oqe_code_multilingual. No se realizo ningun fine-tuning adicional. El resultado son pesos afines de 8 bits con tamano de grupo 64, lo que reduce el espacio en disco y memoria respecto al checkpoint original manteniendo una precision cercana a la de 8 bits estandar.

## Capacidades

- Generacion de texto y razonamiento, con especializacion en demostraciones formales (proof proving) heredada del modelo base.
- Modo conversacional, segun el tag conversational del repositorio.
- Generacion de codigo y contenido multilingue, inferido del dataset de calibracion oqe_code_multilingual empleado en la conversion (no confirmado como capacidad del modelo base).
- Ejecucion local en Apple silicon mediante MLX y oMLX.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de demostraciones formales en entornos de investigacion: el modelo genera pruebas que deben validarse con un verificador Lean externo, tal como indica la model card. Es adecuado porque el modelo base esta entrenado especificamente para esta tarea.
- Asistencia en formalizacion matematica: dado un enunciado en lenguaje natural, el modelo puede proponer una demostracion en Lean que el investigador revisa y corrige. La ventana de contexto no esta documentada, por lo que conviene limitar los enunciados a fragmentos manejables.
- Ejecucion local en portatiles Apple: al estar cuantizado a 8 bits y usar MLX, el modelo cabe en equipos con 16-32 GB de memoria unificada, lo que permite trabajar sin conexion y sin enviar datos a servicios externos.
- Prototipado de pipelines de razonamiento formal: integrable via oMLX como servidor local para experimentar con generacion de pruebas antes de escalar a infraestructura mayor.
- Docencia y formacion en logica formal: permite a estudiantes generar y comparar demostraciones candidatas en su propio equipo, con la advertencia de que toda salida debe verificarse con Lean.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de oQ8e frente al checkpoint original en tareas de proof proving.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo convertido se probo localmente para inferencia de texto, sin cifras de rendimiento.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma oficial; el repositorio ocupa 8,7 GB en disco, por lo que se necesita al menos esa cantidad de memoria unificada mas el overhead de ejecucion (orientativamente 10-12 GB).
- GPU recomendadas: hardware Apple silicon (chips de la serie M) con memoria unificada suficiente; el backend MLX no esta pensado para GPUs NVIDIA.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada; en 8 GB es probable que no quepa con comodidad.
- Opciones de despliegue: oMLX (servidor local sobre el directorio padre del modelo), libreria MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| theostuder/OProver-8B-oQ8e | 8.000 M (no verificado) | no disponible | Apache 2.0 | safetensors (MLX, oQ8e) | Conversion cuantizada para Apple silicon |
| m-a-p/OProver-8B | 8.000 M | no disponible | Apache 2.0 | safetensors | Modelo base original, sin cuantizar |
| Qwen3-8B (familia base) | 8.000 M | no disponible | no disponible | safetensors | Arquitectura de referencia de la familia |

La comparativa se limita al modelo base y a la familia Qwen3 porque no se dispone de datos de otros modelos especializados en proof proving en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion comunitaria de terceros: no ha sido validada por los autores originales de m-a-p/OProver-8B.
- La model card advierte explicitamente de que las demostraciones generadas deben comprobarse con un verificador Lean; el modelo puede producir pruebas incorrectas o incompletas.
- La cuantizacion a 8 bits con group size 64 puede introducir degradaciones de precision respecto al checkpoint original, no cuantificadas en la informacion disponible.
- No hay datos sobre sesgos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad en produccion.
- El backend MLX limita el despliegue a hardware Apple; no es directamente portable a GPUs NVIDIA sin reconversion.
- La licencia Apache 2.0 permite uso comercial, pero al heredar del modelo base conviene revisar tambien las condiciones del repositorio m-a-p/OProver-8B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theostuder/OProver-8B-oQ8e
- Modelo base: https://huggingface.co/m-a-p/OProver-8B
- Revision concreta del modelo base usada en la conversion: https://huggingface.co/m-a-p/OProver-8B/tree/cd9ffd383b584d95bf00e04b88b35b05928b211c
- Model card del modelo base: https://huggingface.co/m-a-p/OProver-8B/blob/cd9ffd383b584d95bf00e04b88b35b05928b211c/README.md
