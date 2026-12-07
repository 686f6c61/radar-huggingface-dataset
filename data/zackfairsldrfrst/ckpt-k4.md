# zackfairsldrfrst/ckpt-k4

## Resumen

ckpt-k4 es una cuantización de 4 bits en formato GPTQ del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario zackfairsldrfrst en Hugging Face. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el autor parte de los pesos del modelo base de Qwen y los comprime mediante cuantización de 4 bits para reducir el espacio en disco y los requisitos de memoria en inferencia. El repositorio tiene un tamaño de 66,9 GB y contiene 56.823.261.843 parámetros en safetensors, un dato que llama la atención porque el nombre del modelo base sugiere una arquitectura MoE con 35B de parámetros totales y 3B activos.

La relevancia de esta ficha es limitada y conviene decirlo con claridad: el modelo tiene cero descargas y cero likes, el pipeline no está declarado, los idiomas no están especificados y el acceso está restringido (gated), de modo que requiere aceptar condiciones en Hugging Face antes de poder descargarlo. Además, la información pública disponible no incluye model card detallada, datos de entrenamiento, benchmarks ni instrucciones de uso. Todo lo que se puede afirmar con rigor procede de los metadatos del repositorio y de la relación con el modelo base.

Por tanto, esta ficha documenta lo que se sabe y marca explícitamente como "no disponible" todo aquello que no se puede verificar. Cualquier evaluación de calidad, rendimiento o idoneidad para producción requeriría descargar el checkpoint, validar que la cuantización se ha realizado correctamente y ejecutar pruebas propias, algo que no está cubierto por la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (derivada de Qwen/Qwen4-35B-A3B; detalles no disponibles) |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible (el nombre del modelo base sugiere 3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, GPTQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizacion GPTQ de 4 bits) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GPTQ de 4 bits del checkpoint Qwen/Qwen4-35B-A3B. La arquitectura subyacente es la del modelo base, que por su nomenclatura corresponde a una mezcla de expertos (MoE) con 35B de parametros totales y 3B activos, aunque no se dispone de la model card original en la informacion proporcionada para confirmar la configuracion exacta de capas, numero de expertos, atencion o contexto maximo. La cuantizacion GPTQ reduce la precision de los pesos a 4 bits mediante una calibracion por capas que minimiza el error de reconstruccion; es un esquema ampliamente usado para servir modelos grandes en GPUs con memoria limitada.

No hay informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) ni sobre el procedimiento de calibracion empleado para esta cuantizacion concreta. Tampoco se documenta si se preservaron capas en mayor precision, si se uso group size o act-order, ni que dataset de calibracion se utilizo. Estos detalles son relevantes porque determinan en gran medida la perdida de calidad respecto al modelo original, y su ausencia impide hacer una evaluacion rigurosa.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, sin verificar en esta cuantizacion.
- Generacion de codigo y matematicas: presumiblemente soportadas por el modelo base, no confirmadas.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en el repositorio).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Formato de cuantizacion: compatible con motores de inferencia que soporten GPTQ de 4 bits, pendiente de validacion.

## Casos de uso

- Despliegue en GPUs de gama alta con memoria limitada: la cuantizacion de 4 bits reduce el espacio de pesos respecto al checkpoint original, lo que permite cargar el modelo en configuraciones donde la version en precision completa no cabria. Requiere validar primero que el checkpoint carga correctamente en el motor elegido.
- Experimentacion e investigacion: util para estudiar el impacto de la cuantizacion GPTQ en un modelo MoE de gran tamano, comparando salidas con el modelo base en tareas controladas.
- Prototipado de asistentes conversacionales: si el modelo base conserva sus capacidades tras la cuantizacion, podria emplearse para construir prototipos de chat multi-turno, aunque sin garantias hasta ejecutar pruebas.
- Evaluacion de pipelines de cuantizacion: sirve como caso de estudio de como se comporta GPTQ de 4 bits sobre arquitecturas MoE, midiendo degradacion en tareas de razonamiento y codigo.
- Fine-tuning ligero sobre la base cuantizada: en caso de que el ecosistema de herramientas lo permita, podria usarse como punto de partida para adaptaciones con QLoRA, aunque no hay documentacion que lo respalde.
- Benchmarking interno de infraestructura: para medir throughput y latencia de un modelo de este tamano en el hardware disponible antes de comprometer recursos en el checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 66,9 GB en safetensors; en 4 bits, los pesos deberian ocupar del orden de 28-30 GB, mas overhead de activaciones y cache KV que depende del contexto y del numero de parametros activos (no confirmado).
- GPU recomendadas: para servir el modelo completo en 4 bits hacen falta GPUs con 40-80 GB de VRAM (A100 40/80 GB, H100, L40S) o configuraciones multi-GPU; no se dispone de datos de rendimiento medidos.
- Cabe en GPU de consumo: probablemente no en una sola RTX 4090 (24 GB) por el tamano de pesos estimado; podria requerir offloading a CPU o particionado, sin confirmar.
- Opciones de despliegue: motores compatibles con GPTQ (vLLM, TGI, ExLlama, AutoGPTQ); llama.cpp y Ollama solo si se genera una conversion GGUF adicional, que no se incluye en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zackfairsldrfrst/ckpt-k4 | 56,8B (safetensors) | no disponible | GPTQ 4 bits | apache-2.0 | Gated, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (segun nombre) | no disponible | Completa | no disponible en esta ficha | Publico en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque no se dispone de datos verificables de otras alternativas en la informacion proporcionada. La discrepancia entre los 56,8B declarados en safetensors y los 35B del nombre del modelo base deberia resolverse antes de usar el checkpoint en produccion.

## Limitaciones y advertencias

- Checkpoint derivado sin model card: no hay documentacion sobre el proceso de cuantizacion, dataset de calibracion ni validacion de calidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para su uso en pipelines automatizados.
- Cero descargas y cero likes: no hay evidencia de uso por parte de la comunidad ni de que el checkpoint haya sido probado por terceros.
- Discrepancia de parametros: los 56,8B en safetensors no coinciden con los 35B del nombre del modelo base; conviene verificar la integridad del checkpoint antes de confiar en el.
- Riesgo de degradacion por cuantizacion: GPTQ de 4 bits puede afectar al razonamiento y al codigo, especialmente en arquitecturas MoE; no hay benchmarks que lo cuantifiquen.
- Idiomas no declarados: no se puede garantizar soporte multilingue ni calidad en castellano.
- Riesgo de alucinacion: inherente a los modelos generativos y no evaluado en esta cuantizacion.
- Licencia apache-2.0 declarada, pero su aplicabilidad depende de la licencia del modelo base, que no se detalla en la informacion disponible; conviene verificarla antes de un uso comercial.
- Sin pipeline declarado: no se especifica la tarea (text-generation u otra), lo que puede complicar la integracion con librerias como transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zackfairsldrfrst/ckpt-k4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de GPTQ (referencia del metodo de cuantizacion): https://arxiv.org/abs/2210.17323
- Repositorio AutoGPTQ: https://github.com/AutoGPTQ/AutoGPTQ
