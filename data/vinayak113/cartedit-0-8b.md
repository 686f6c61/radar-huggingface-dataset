# vinayak113/CartEdit-0.8B

## Resumen

CartEdit 0.8B es un modelo de texto pequeno derivado de Qwen/Qwen3.5-0.8B, desarrollado por el usuario vinayak113, especializado en previsualizar correcciones de pedidos de la compra a partir de conversaciones en ingles, hindi, marati y chat romanizado. Recibe tres articulos etiquetados y hasta tres turnos de conversacion, y devuelve un array JSON con listas de ediciones por turno que un interprete externo valida (IDs de articulo y cantidades) antes de mostrar el pedido actualizado. No autoriza transacciones.

Se trata de un ajuste fino mediante LoRA supervisado sobre las ultimas ocho capas de texto del modelo base, con rango 16 y escala 2, fusionado en los tensores originales. El checkpoint corresponde a un experimento local con MLX, entrenado con 4.800 ejemplos sinteticos generados por simulador y asistidos por IA. Su relevancia radica en que aborda un caso de uso muy concreto (edicion semantica de carritos de la compra con code-switching) con un modelo de menos de mil millones de parametros, ejecutable en portatiles Apple Silicon.

La torre de vision del modelo base no ha sido entrenada ni evaluada, por lo que las capacidades multimodales no estan disponibles en este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B) con adaptador LoRA fusionado en las ultimas 8 capas de texto |
| Parametros totales | 0,8B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor menciona ejecucion con MLX en Apple Silicon) |
| Idiomas soportados | Ingles (en), hindi (hi), marati (mr) y chat romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); el autor usa MLX |
| Tamano del repositorio | 1,8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Pipeline | text-generation (image-text-to-text en los tags, pero sin vision entrenada) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y aplica un ajuste fino con LoRA supervisado sobre las ultimas ocho capas de texto, con rango 16, escala 2, tasa de aprendizaje 0,0001 y tamano de lote 2. El entrenamiento se reinicio desde el adaptador del paso 1050 con un optimizador nuevo y semilla de barajado 2026, seleccionando el paso 2400 por precision de estado en el conjunto de desarrollo. Los pesos aprendidos se fusionan en los tensores originales. La torre de vision no se entreno ni se evaluo.

Los datos de entrenamiento son completamente sinteticos y asistidos por IA: primero 2.400 ejemplos y despues un curriculo revisado de 4.800 ejemplos. El autor detecto que todos los ejemplos V1 de dos turnos empezaban con una operacion de tipo "set", y en V2 solo 1.246 de 2.400 lo hacian. Se usaron las columnas de prompt y completion verificadas por simulador de la version V2. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto estructurado: devuelve un array JSON de listas de ediciones por turno a partir de tres articulos etiquetados y hasta tres turnos de conversacion.
- Edicion semantica de pedidos: interpreta operaciones como eliminar, anadir o cambiar cantidades sobre articulos de la compra.
- Soporte multilingue limitado: ingles, hindi, marati y chat romanizado (code-switching).
- Previsualizacion de correcciones: el interprete externo valida IDs de articulo y cantidades antes de mostrar el pedido actualizado.
- Modo de razonamiento: el autor indica usar la plantilla de chat del tokenizer con el pensamiento desactivado (etiquetas think desactivadas).
- Vision: los tags incluyen image-text-to-text, pero la torre de vision no esta entrenada ni evaluada.
- Tool calling y agentes: no disponible.

## Casos de uso

- Previsualizacion de correcciones en pedidos de la compra: el modelo recibe los articulos actuales del carrito y los turnos del usuario ("Coffee ek hi rakho") y devuelve ediciones JSON que el interprete valida antes de aplicar cambios. Es adecuado porque el formato de salida es estructurado y verificable.
- Asistentes de compra conversacionales en India: soporta ingles, hindi, marati y chat romanizado, lo que permite atender usuarios que mezclan idiomas en una misma frase.
- Validacion previa a transacciones: al no autorizar transacciones y devolver solo ediciones propuestas, encaja como capa de previsualizacion en flujos donde un sistema posterior confirma el pedido.
- Prototipado en Apple Silicon: el checkpoint esta pensado para ejecutarse con MLX en portatiles Apple, util para experimentar localmente con edicion semantica sin GPU dedicada.
- Investigacion sobre parsing semantico con modelos pequenos: sirve como referencia de ajuste LoRA en menos de mil millones de parametros con datos sinteticos verificados por simulador.
- Evaluacion de robustez ante ambiguedad: el autor documenta fallos concretos (por ejemplo, "Coffee do hi rakho" con cinco cafes producia una eliminacion) utiles para disenar pruebas de regresion en sistemas de edicion de pedidos.
- Deteccion de conflictos de cantidad: con el preprocesado opcional que convierte "do hi" en "2 hi", el modelo puede usarse para comprobar conflictos entre la cantidad pedida y la existente.

## Benchmarks y rendimiento

Resultados ejecutados por el autor con el checkpoint fusionado, decodificacion greedy en MLX y limite de 64 tokens de respuesta. Un estado correcto exige acertar los tres recuentos y el estado de aclaracion; un par solo pasa si ambos lados pasan. Las salidas mal formadas cuentan como error.

| Split | Modelo | Validos | Programa exacto | Estado | Ambos en par |
|---|---|---:|---:|---:|---:|
| test | Retrieval | 581/600 | 324/600 | 334/600 (55,7 %) | 124/300 |
| test | CartEdit | 582/600 | 323/600 | 326/600 (54,3 %) | 127/300 |
| challenge | Retrieval | 300/300 | 134/300 | 156/300 (52,0 %) | 54/150 |
| challenge | CartEdit | 293/300 | 69/300 | 81/300 (27,0 %) | 20/150 |
| stress | Retrieval | 32/40 | 12/40 | 12/40 (30,0 %) | 6/20 |
| stress | CartEdit | 40/40 | 27/40 | 27/40 (67,5 %) | 9/20 |

El modelo base directo estricto no devolvio ningun programa totalmente valido en el conjunto principal; con seis demostraciones produjo 124/600 estados correctos. En el conjunto de test, CartEdit empata practicamente con la linea base de recuperacion (54,3 % frente a 55,7 %), rinde peor en el desafio de composicion (27,0 % frente a 52,0 %) y mejor en el conjunto de estres (67,5 % frente a 30,0 %). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 0,8B parametros, una estimacion orientativa seria de unos 1,6 GB en fp16 y menos de 1 GB en cuantizacion de 4 bits, pero el autor no publica cifras y el recuento de parametros no esta verificado.
- GPU recomendadas: el autor documenta ejecucion en Apple Silicon con MLX; para transformers se indica instalar torch. No se especifican GPU NVIDIA concretas.
- Cabe en GPU de consumo: muy probablemente si, dado el tamano del repositorio (1,8 GB), pero no hay datos confirmados.
- Opciones de despliegue: MLX (serve.py y predict.py del repositorio del autor), transformers con torch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que distintos runtimes y tipos de dato pueden cambiar las decisiones greedy.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. La unica referencia interna es la linea base de recuperacion (Retrieval) entrenada con los mismos 4.800 ejemplos, cuyos resultados aparecen en la tabla de benchmarks. Como referencia estructural, el propio modelo base Qwen/Qwen3.5-0.8B es el punto de partida, pero no hay datos comparativos publicados frente a otros modelos de edicion semantica de pedidos.

## Limitaciones y advertencias

- En el conjunto de desafio de composicion (conversaciones mas largas), CartEdit obtiene 27,0 % de estado correcto frente al 52,0 % de la linea base de recuperacion.
- En la redaccion de alcance retenida, tanto la recuperacion como CartEdit fallaron 100 de 100 solicitudes, eligiendo a menudo el articulo a conservar como el que hay que eliminar.
- El caso "Coffee do hi rakho" con cinco cafes producia una eliminacion; el preprocesado opcional que convierte "do hi" en "2 hi" corrige este caso, pero las puntuaciones publicadas excluyen esa intervencion.
- La ambiguedad, los productos desconocidos, las unidades inconsistentes y la negacion pueden generar ediciones erroneas aunque el JSON sea valido.
- Las puntuaciones no establecen seguridad en produccion, precision de campo ni competencia multilingue general; las plantillas estan correlacionadas.
- Se recomienda revisar cada previsualizacion y comparar el articulo y la operacion previstos con el cambio propuesto.
- La torre de vision no esta entrenada ni evaluada: no debe asumirse capacidad multimodal pese a los tags.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no autoriza transacciones y su salida requiere validacion externa.
- Todos los datos de entrenamiento son sinteticos y asistidos por IA, lo que puede introducir sesgos de plantilla.

## Enlaces

- Hugging Face: https://huggingface.co/vinayak113/CartEdit-0.8B
- Codigo, datasets, evaluacion y previsualizacion interactiva: https://github.com/Vinayak150/CartEdit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
