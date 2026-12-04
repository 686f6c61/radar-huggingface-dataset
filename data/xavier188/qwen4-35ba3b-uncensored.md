# xavier188/Qwen4-35BA3B-Uncensored

## Resumen

Qwen4-35BA3B-Uncensored es un modelo publicado en Hugging Face por el usuario xavier188 bajo licencia Apache 2.0. El nombre sugiere una variante del supuesto modelo Qwen4 con arquitectura de mezcla de expertos (MoE), 35 mil millones de parametros totales y 3 mil millones de parametros activos por token, ademas de una supuesta eliminacion de los mecanismos de alineacion o censura. Sin embargo, la model card publicada no contiene ninguna descripcion tecnica, ni datos de entrenamiento, ni especificaciones, ni ejemplos de uso. El repositorio fue creado y actualizado el 4 de diciembre de 2026 y no registra descargas ni interacciones.

La ausencia total de documentacion impide verificar las caracteristicas que el nombre declara. No hay evidencia de que exista un modelo base oficial denominado Qwen4, ni de que la arquitectura MoE con 35B totales y 3B activos corresponda a una configuracion real. Tampoco se puede confirmar el proceso de "uncensoring" ni el origen de los pesos.

Por todo ello, esta ficha debe interpretarse como una evaluacion del repositorio tal como se publica, no del modelo que su nombre promete. Cualquier uso en produccion requeriria una verificacion independiente de los pesos, del tokenizador y del comportamiento real del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE) |
| Parametros totales | no disponible (el nombre sugiere 35B) |
| Parametros activos | no disponible (el nombre sugiere 3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El identificador del repositorio incluye la cadena "35BA3B", que en la convencion de nombres de modelos MoE suele indicar 35 mil millones de parametros totales con 3 mil millones activos por token, pero no existe documentacion que lo confirme ni configuracion de modelo publicada en la informacion disponible.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset, ni sobre posibles fases de ajuste supervisado, RLHF o DPO. La etiqueta "Uncensored" del nombre no viene acompanada de ninguna explicacion tecnica sobre que capas o comportamientos se habrian modificado.

## Capacidades

- No se documenta ninguna capacidad especifica en la model card.
- No hay informacion sobre generacion de texto, razonamiento, codigo o matematicas.
- No hay informacion sobre soporte de tool calling o function calling.
- No hay informacion sobre capacidades de agente o razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- No hay informacion sobre modos especiales (thinking, vision, audio).

## Casos de uso

- Evaluacion experimental de modelos MoE: solo tendria sentido tras verificar que los pesos existen, cargan correctamente y producen texto coherente; el repositorio no ofrece garantias al respecto.
- Investigacion sobre alineacion y censura: un modelo etiquetado como "uncensored" podria servir para estudiar diferencias de comportamiento frente a su base, pero sin model card ni modelo base identificado no es posible establecer una comparacion controlada.
- Pruebas de robustez y red teaming: se podria emplear para explorar respuestas ante prompts adversarios, asumiendo que el modelo funcione y documentando que su procedencia no esta verificada.
- Fine-tuning posterior: la licencia Apache 2.0 permitiria teoricamente reentrenar los pesos, pero la ausencia de formato, tokenizador y configuracion documentados lo hace inviable sin ingenieria inversa.
- Despliegue en local con llama.cpp u Ollama: solo si el autor publicase pesos en GGUF, algo que la informacion disponible no confirma.
- Benchmarking interno de infraestructura: podria usarse como caso de prueba para validar pipelines de carga de modelos, aunque sin garantias de que el checkpoint sea valido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; si el nombre refleja la realidad (35B totales, 3B activos), la inferencia en FP16 requeriria del orden de 70 GB de VRAM para los pesos completos, y en cuantizacion de 4 bits alrededor de 20-25 GB, pero son estimaciones basadas solo en el nombre y no en datos publicados.
- GPU recomendadas: no disponible; por el tamano hipotetico, un modelo de 35B en FP16 requeriria A100 80 GB o H100, y en 4 bits podria caber en una RTX 4090 de 24 GB.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable porque no se ha confirmado la existencia ni las especificaciones del modelo. Como referencia de categoria, si se tratase de un MoE de 35B totales y 3B activos, los comparables habituales serian modelos como Qwen3-30B-A3B o Mixtral 8x7B, pero no hay datos de este repositorio para confrontarlos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35BA3B-Uncensored | no disponible (nombre sugiere 35B/3B) | no disponible | Apache 2.0 | repositorio sin documentacion |
| Qwen3-30B-A3B | 30B totales / 3B activos (segun documentacion publica de Qwen) | no disponible en esta ficha | Apache 2.0 | no verificado en esta busqueda |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | no disponible en esta ficha | Apache 2.0 | no verificado en esta busqueda |

Los datos de los modelos comparables no se han verificado en la informacion proporcionada y se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay descripcion, ni configuracion, ni tokenizador documentado, ni ejemplos.
- El nombre del modelo hace afirmaciones (Qwen4, 35B, 3B activos, uncensored) que no estan respaldadas por ningun dato publicado.
- No se puede verificar la procedencia de los pesos ni que correspondan a un modelo base legitimo; existe riesgo de checkpoint corrupto, mal etiquetado o generado de forma sintetica.
- La etiqueta "uncensored" implica, si es cierta, una reduccion de los filtros de seguridad, con el consiguiente riesgo de generar contenido danino, sesgado o ilegal.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no existir evaluacion publicada.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre un modelo sin documentacion de origen.
- No apto para produccion sin una auditoria tecnica completa de pesos, tokenizador, licencia de los datos de entrenamiento y comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored
