# netprojects/Qwen3.5-4B-LayerFit-MLX-4bit

## Resumen

Qwen3.5-4B-LayerFit-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal Qwen3.5-4B de Qwen, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El trabajo lo firma netprojects (Paris Michalas), que aplica una tecnica propia denominada LayerFit: en lugar de asignar el mismo numero de bits a todas las capas, realiza una busqueda por capa que mide la sensibilidad de cada bloque (atencion, bloques de atencion lineal, MLP, embeddings y cabeza de salida) y distribuye el presupuesto de bits donde mas reduce el error. El resultado ocupa 3,0 GB en disco y mantiene entrada de texto e imagen.

El modelo base, Qwen3.5-4B, es un transformer de 4.539.265.536 parametros con capacidades de razonamiento (modo thinking activado por defecto), generacion de codigo y comprension de imagenes. Esta build conserva la licencia Apache-2.0 del original y esta pensada para ejecutarse en Macs con 8 GB de memoria unificada o mas, mediante mlx-vlm o LM Studio.

Su relevancia practica es doble: por un lado, demuestra que una cuantizacion con asignacion heterogenea de bits mejora la fidelidad respecto a un 4 bits uniforme al mismo tamano (89,7 % frente a 88,4 % de acuerdo top-1 con bf16, y una divergencia KL un 18 % menor); por otro, permite desplegar localmente un modelo multimodal con tool calling y razonamiento en hardware de consumo Apple sin renunciar a la ventana de contexto del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen); el modelo base Qwen3.5-4B combina atencion estandar y bloques de atencion lineal, segun la receta LayerFit |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits con precision mixta por capa (LayerFit); existe una build alternativa de 3 bits del mismo autor |
| Idiomas soportados | No disponible (la model card menciona pasajes de evaluacion en varios idiomas sin enumerarlos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer de 4,54 B de parametros con entrada multimodal image-text-to-text. La model card de esta build menciona explicitamente tres tipos de componentes cuya sensibilidad se mide durante la cuantizacion: la atencion, los bloques de atencion lineal y el MLP de cada capa, ademas de los embeddings y la cabeza de salida. Esto indica una arquitectura hibrida que combina mecanismos de atencion completa con capas de atencion lineal, aunque la proporcion exacta y los detalles de entrenamiento del modelo original no se detallan en la informacion disponible.

El aporte tecnico de esta ficha no es el entrenamiento sino la compresion. LayerFit realiza una busqueda por capa: mide cuanto degrada cada bloque la salida a baja precision y asigna mas bits a los componentes mas sensibles dentro de un presupuesto de tamano fijo. La receta exacta se publica en `layerfit-recipe.json`. La evaluacion del autor compara contra una cuantizacion 4 bits uniforme usando pesos en bf16 convertidos a MLX como referencia, pasajes reservados en varios idiomas y GSM8K con el modo thinking desactivado, medido en un MacBook Pro M5 Max el 28 de noviembre de 2026. No se indica si el modelo base recibio RLHF o DPO, ni el volumen o composicion del dataset de entrenamiento original.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (etiquetas think).
- Generacion de codigo: la model card lo etiqueta como modelo de coding y el autor reporta resultados en LiveCodeBench v6 y OJBench para el modelo base.
- Entrada de imagenes: pipeline image-text-to-text, con soporte de `--image` en mlx-vlm.
- Tool calling y function calling: el modelo base reporta BFCL-V4 y TAU2-Bench, lo que implica soporte de llamadas a funciones y uso de herramientas.
- Razonamiento multi-paso y comportamiento agentico: TAU2-Bench evalua tareas de agente en multiples turnos.
- Capacidades multilingues: la evaluacion de LayerFit usa pasajes en varios idiomas, aunque no se enumeran los idiomas soportados.
- Despliegue con servidor compatible con la API de OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Asistente de codigo local en Mac: el modelo genera funciones y explica codigo en el propio portatil sin conexion, con 3,0 GB en disco y 8 GB de memoria recomendados. Adecuado para entornos con requisitos de privacidad o sin acceso a la nube.
- Revision de capturas y diagramas: gracias a la entrada de imagen, se pueden pasar capturas de pantalla de errores, diagramas de arquitectura o tablas y pedir explicaciones o codigo asociado mediante `--image`.
- Automatizacion de tareas con herramientas: el soporte de function calling del modelo base permite construir agentes que consulten APIs, ejecuten comandos o consulten bases de datos en flujos multi-paso.
- Prototipado de agentes en local antes de pasar a produccion: el servidor compatible con OpenAI permite apuntar clientes existentes al endpoint local y validar prompts y flujos sin coste de inferencia.
- Asistencia en analisis de datos exploratorio: combinando generacion de codigo Python y lectura de graficos o tablas en imagen, el modelo puede proponer scripts de analisis a partir de una visualizacion.
- Educacion y tutoria tecnica: el modo thinking por defecto produce cadenas de razonamiento utiles para explicar problemas de matematicas o algoritmia paso a paso en un portatil de consumo.
- Procesamiento por lotes en estaciones de trabajo Apple: con mlx-vlm se pueden lanzar generaciones por lotes de resumenes o clasificaciones sobre texto e imagenes aprovechando la memoria unificada del chip.

## Benchmarks y rendimiento

Datos publicados por el autor de esta build (MacBook Pro M5 Max, 28 de noviembre de 2026):

| Metrica | 4 bits estandar | LayerFit 4 bits |
|---|---|---|
| Acuerdo top-1 con bf16 | 88,4 % | 89,7 % |
| Divergencia KL (menor es mejor) | 0,0611 | 0,0500 (18 % menos) |
| GSM8K (20 problemas, thinking off) | 19/20 | 19/20 |

Resultados publicados por Qwen para el modelo base a precision completa (Qwen3.5-4B):

| Benchmark | Resultado |
|---|---|
| LiveCodeBench v6 | 55,8 |
| OJBench | 24,1 |
| BFCL-V4 | 50,3 |
| TAU2-Bench | 79,9 |

No se han publicado en la informacion disponible resultados de esta build cuantizada en LiveCodeBench, OJBench, BFCL-V4 ni TAU2-Bench; los valores anteriores corresponden al modelo sin cuantizar.

## Requisitos de hardware

- Memoria recomendada: 8 GB de memoria unificada en Mac (misma recomendacion que la build de 3 bits, que ocupa 2,5 GB).
- Tamano en disco: 3,0 GB (repositorio de 3,1 GB).
- GPU: exclusivamente Apple Silicon; probado en un MacBook Pro con chip M5 Max. No es compatible con GPUs NVIDIA ni con CUDA.
- Cabe en equipos de consumo Apple con 8 GB o mas de memoria unificada; no aplica a GPUs de consumo tipo RTX 4090 porque el formato MLX no las soporta.
- Despliegue: mlx-vlm (probado con la version 0.7.11) para generacion por linea de comandos y servidor compatible con OpenAI; tambien referenciado para LM Studio y mlx-lm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-LayerFit-MLX-4bit (esta build) | 4,54 B | No disponible | MLX, Apple Silicon | Apache-2.0 | 89,7 % de acuerdo top-1 con bf16; 3,0 GB |
| netprojects/Qwen3.5-4B-LayerFit-MLX-3bit | 4,54 B | No disponible | MLX, Apple Silicon | Apache-2.0 | 2,5 GB; misma tecnica LayerFit con menos bits |
| Qwen/Qwen3.5-4B (original) | 4,54 B | No disponible | safetensors bf16, cualquier hardware | Apache-2.0 | Precision completa; referencia de calidad, mayor huella de memoria |
| Cuantizacion 4 bits estandar del mismo modelo | 4,54 B | No disponible | MLX u otros | Apache-2.0 | 88,4 % de acuerdo top-1 y KL 0,0611 segun la evaluacion del autor |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otros fabricantes del mismo tamano (por ejemplo, alternativas de 3-5 B de otras familias) en terminos de benchmarks o contexto.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad respecto a bf16: el acuerdo top-1 medido es del 89,7 %, no del 100 %; tareas sensibles a la precision numerica pueden degradarse.
- Los benchmarks propios de la build se limitan a acuerdo top-1, divergencia KL y GSM8K con 20 problemas y thinking desactivado; no hay evaluacion publicada de codigo, agentes o vision en la version cuantizada.
- El modelo piensa antes de responder por defecto (etiquetas think), lo que incrementa la latencia y el consumo de tokens; en produccion conviene desactivar el modo thinking cuando no sea necesario.
- Riesgo de alucinacion inherente a los modelos de 4 B de parametros, especialmente en tareas de conocimiento factual extenso y en tool calling con esquemas complejos.
- Solo funciona en Apple Silicon mediante MLX; no es desplegable en CUDA, vLLM ni TGI, lo que limita su uso en servidores tradicionales.
- La model card no enumera los idiomas soportados ni la longitud de contexto; conviene verificar ambos en la ficha del modelo base antes de disenar aplicaciones multilingues o de contexto largo.
- La licencia Apache-2.0 permite uso comercial, pero LayerFit es una marca registrada de NetProjects; el autor declara no estar afiliado a Qwen.
- El modelo base es de noviembre de 2026 y la build se actualizo por ultima vez el 30 de noviembre de 2026; con solo 57 descargas, la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.5-4B-LayerFit-MLX-4bit
- Build de 3 bits del mismo autor: https://huggingface.co/netprojects/Qwen3.5-4B-LayerFit-MLX-3bit
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
