# pnd4189/colorprompt-pro-holiday-onnx

## Resumen

ColorPrompt Pro holiday es una exportación a ONNX del modelo Qwen3.5-2B, publicada por el usuario pnd4189 bajo licencia Apache-2.0. El autor indica que se ha ajustado fino (fine-tuning) sobre prompts compuestos por plantillas para cuadernos de colorear e historias infantiles, y que su uso previsto es la redacción de prompts de este tipo de contenido para su posterior revisión humana. El modelo base, Qwen3.5-2B, pertenece a la familia Qwen desarrollada por el equipo Qwen de Alibaba.

La relevancia de esta ficha es limitada: se trata de una publicación de terceros con 19 descargas, sin likes y sin resultados de benchmarks publicados. El interés técnico reside en que el formato ONNX y la librería transformers.js permiten ejecutar el modelo en el navegador o en entornos JavaScript sin necesidad de infraestructura Python, lo que facilita prototipos ligeros de generación de texto e imagen-texto.

La información disponible es escasa: no se detallan los datos de entrenamiento del ajuste fino, la composición del dataset ni los hiperparámetros utilizados. Las especificaciones que se recogen a continuación proceden de la model card y de los metadatos del repositorio, y cualquier dato no documentado se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 2B (heredados del modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion ONNX; el repo pesa 3,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (libreria transformers.js) |

## Arquitectura y entrenamiento

El modelo es una exportacion a ONNX de Qwen3.5-2B, un transformer de 2.000 millones de parametros del que no se documentan en esta ficha ni el numero de capas, ni las dimensiones ocultas, ni el mecanismo de atencion concreto. El pipeline declarado es image-text-to-text, lo que sugiere que el modelo base incorpora capacidades multimodales de entrada de imagen y texto, aunque la model card no detalla como se conservan esas capacidades tras la exportacion.

Respecto al entrenamiento, el autor solo indica que se ha realizado un ajuste fino sobre prompts compuestos por plantillas para cuadernos de colorear e historias infantiles. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otra fase de alineamiento, ni los hiperparametros del ajuste. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.) mas alla de la propia conversion a ONNX para su uso con transformers.js.

## Capacidades

- Generacion de texto conversacional en el pipeline image-text-to-text, segun los metadatos del repositorio.
- Redaccion de prompts para cuadernos de colorear e historias infantiles, que es el uso previsto declarado por el autor.
- Entrada multimodal de imagen y texto, de acuerdo con el pipeline declarado; el alcance real de la comprension de imagen no esta documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Generacion de prompts para cuadernos de colorear: el modelo se ha ajustado sobre plantillas de este dominio, por lo que puede producir descripciones de escenas y estilos listas para revision humana, que es exactamente el uso previsto por el autor.
- Redaccion de historias infantiles breves: a partir de una plantilla o una idea, el modelo puede completar relatos cortos orientados a publico infantil, siempre con supervision editorial posterior.
- Prototipado en navegador con transformers.js: al estar exportado a ONNX, puede integrarse en una aplicacion web JavaScript para generar borradores de prompts sin backend Python, util para demos y validacion de producto.
- Herramienta interna de ideacion creativa: un equipo editorial puede usarlo para generar variantes de prompts de forma masiva y seleccionar las mejores, reduciendo el trabajo repetitivo de redaccion.
- Filtrado y clasificacion de entradas imagen-texto: el pipeline image-text-to-text permite experimentar con tareas de descripcion o emparejamiento de imagen y texto en entornos ligeros, aunque sin garantias documentadas de calidad.
- Educacion y talleres: sirve como ejemplo didactico de exportacion ONNX y de ajuste fino de un modelo de 2B para una tarea acotada, adecuado para ensenar el flujo completo de publicacion en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2B parametros, una cuantizacion de 8 bits requeriria del orden de 2-3 GB y una de 4 bits alrededor de 1,5-2 GB, aunque el repositorio ONNX pesa 3,6 GB y no se detalla el tipo de cuantizacion.
- GPU recomendadas: no disponibles; por tamano, el modelo deberia caber en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter como A100 o H100 sin problema de memoria.
- Compatibilidad con GPU de consumo: probable por el tamano de 2B parametros, pero no confirmada por el autor.
- Opciones de despliegue: transformers.js (libreria declarada) y, en general, runtimes compatibles con ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ColorPrompt Pro holiday (este) | 2B | no disponible | Apache-2.0 | ONNX | Ajuste fino de terceros, 19 descargas, sin benchmarks |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache-2.0 | safetensors (previsible) | Modelo original del equipo Qwen, referencia directa |
| Alternativas de 2B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La unica comparacion solida es con el modelo base Qwen3.5-2B, del que este repositorio es una exportacion ajustada. No se dispone de informacion verificada sobre otros modelos comparables en la misma categoria para esta ficha.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta dataset, hiperparametros, contexto ni idiomas, lo que impide evaluar la calidad y la robustez del ajuste fino.
- Riesgo de alucinacion: al ser un modelo de 2B ajustado sobre plantillas, es probable que genere contenido plausible pero incorrecto, especialmente fuera del dominio de prompts de colorear e historias infantiles.
- Sesgos conocidos: no documentados; el ajuste sobre contenido infantil y plantillas puede introducir sesgos de estilo o de tematica no evaluados.
- Limitaciones de contexto e idioma: no disponibles; no se puede garantizar un rendimiento adecuado en castellano ni en conversaciones de contexto largo.
- Restricciones de licencia: la licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre el cumplimiento de derechos de terceros en las plantillas de entrenamiento.
- Caveat para produccion: el modelo esta pensado para generar borradores sujetos a revision humana; no deberia desplegarse en atencion al cliente ni en flujos automatizados sin supervision, y su adopcion en produccion requeriria una evaluacion propia de calidad.
- Publicacion de terceros: al no ser un modelo oficial de Qwen, no cuenta con el soporte ni las garantias de la organizacion original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pnd4189/colorprompt-pro-holiday-onnx
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Libreria transformers.js: https://github.com/huggingface/transformers.js
- Formato ONNX: https://onnx.ai/
