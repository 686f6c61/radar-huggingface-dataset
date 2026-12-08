# tysirai/Qwen3-VL-32B-FP8-STR

## Resumen

Qwen3-VL-32B-FP8-STR es un modelo alojado (hosted) publicado por TysirAI sobre los pesos de Qwen/Qwen3-VL-32B-Instruct-FP8. No se trata de un entrenamiento nuevo: es una envoltura de inferencia que expone la tarea de reconocimiento de texto en escena (scene text recognition, STR) sobre un VLM de 32.000 millones de parametros cuantizado en FP8. El autor declara uso zero-shot, sin ajuste fino, y los pesos se cargan directamente desde el repositorio original de Qwen mediante un commit fijado.

La relevancia es doble. Por un lado, demuestra un patron de publicacion ligero: el repositorio no contiene pesos (0.0 GB) y la reproducibilidad se garantiza fijando el commit del modelo base. Por otro, valida el uso de un VLM generico de gran tamano como motor de OCR sin entrenamiento especifico, algo relevante para equipos que quieren evitar mantener un pipeline de deteccion y reconocimiento separado.

El modelo base, Qwen3-VL-32B-Instruct, se describe en el informe tecnico de Bai et al. (arXiv:2511.21631, 2025) y se distribuye bajo licencia Apache-2.0. La ficha que sigue distingue de forma explicita entre los datos verificables del modelo base y los de esta envoltura, que son escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) del modelo base Qwen3-VL-32B-Instruct; la envoltura es un grafo de inferencia TysirAI |
| Parametros totales | 32.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 en los pesos del modelo base; la model card indica ejecucion en bfloat16 para la evaluacion de fidelidad |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors en el repositorio base; este repositorio no contiene pesos (0.0 GB) |

## Arquitectura y entrenamiento

La envoltura no entrena nada. El grafo carga Qwen/Qwen3-VL-32B-Instruct-FP8 en el commit 4bf2c2f39c37c0fede78bede4056e1f18cdf8109 y aplica un protocolo de decodificacion fijo: decodificacion greedy, un maximo de 16 tokens nuevos, pesos en bfloat16 y eliminacion de espacios en blanco y de los caracteres `'.,!?` en ambos extremos de la respuesta. La salida se expone en dos ranuras: `text:labels` (texto reconocido) y `text:clean` (tensor booleano por muestra que indica si la respuesta paso el filtrado).

No hay informacion sobre el dataset de entrenamiento del modelo base ni sobre el conjunto de evaluacion `fidelity` mas alla de sus tolerancias (atol 0, rtol 0 para `text:labels`). La model card advierte que la fidelidad se midio en tres GPU NVIDIA L4 con `device_map` automatico y que un VLM puede responder de forma distinta en otro hardware o version de libreria, lo que es una advertencia honesta sobre la reproducibilidad de la inferencia generativa.

## Capacidades

- Reconocimiento de texto en escena (STR) zero-shot sobre imagenes, sin ajuste fino.
- Salida estructurada con dos ranuras: etiquetas de texto y un flag booleano de limpieza.
- Decodificacion determinista (greedy) y acotada a 16 tokens, adecuada para cadenas cortas.
- Al heredar Qwen3-VL-32B-Instruct, el modelo base aporta capacidades de VLM general (descripcion de imagen, VQA, razonamiento visual), aunque esta envoltura solo expone la tarea STR.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada para esta envoltura.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de tickets y recibos: el modelo recibe la imagen y devuelve el texto reconocido con un flag de limpieza, util para decidir si la lectura es aceptable antes de pasarla a un sistema de contabilidad.
- Lectura de matriculas y senalizacion en imagenes de trafico: la decodificacion greedy y el limite de 16 tokens encajan con cadenas cortas y reducen latencia.
- Extraccion de texto de capturas de pantalla en herramientas de soporte: el flag `text:clean` permite descartar automaticamente lecturas con caracteres espurios.
- Procesado por lotes de documentos escaneados: al ser un grafo hosted, se puede invocar sobre lotes de imagenes sin gestionar infraestructura propia de GPU.
- Validacion cruzada de pipelines OCR clasicos: usar este VLM como referencia zero-shot para detectar discrepancias en un motor OCR tradicional.
- Prototipado rapido de funciones de lectura de texto: la API `tysirai.load` con commit fijado permite integrar la tarea en un notebook o servicio sin descargar 32.000 millones de parametros en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada es la tabla de fidelidad del conjunto `fidelity`, con tolerancias atol 0 y rtol 0 para la salida `text:labels`, medida en tres NVIDIA L4.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un modelo de 32.000 millones de parametros en FP8 ocupa del orden de 32 GB solo en pesos, mas memoria para activaciones y cache KV; en bfloat16 se duplica aproximadamente.
- GPU recomendadas: no disponibles en la informacion proporcionada. La evaluacion de fidelidad se hizo en tres NVIDIA L4 con `device_map` automatico, lo que sugiere despliegue multi-GPU.
- Cabe en GPU de consumo: no disponible; por el tamano del modelo base, no es esperable en tarjetas de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: la via documentada es el runtime `tysirai` (`tysirai.load("hf://tysirai/Qwen3-VL-32B-FP8-STR@v1")`). Para el modelo base subyacente, no se detallan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-32B-FP8-STR (esta ficha) | 32.000 M (base) | no disponible | STR zero-shot sobre VLM | Apache-2.0 | Hosted, sin pesos en el repo |
| Qwen/Qwen3-VL-32B-Instruct-FP8 | 32.000 M | no disponible | VLM general | Apache-2.0 | Pesos en Hugging Face |
| OCR clasico (detector + reconocedor) | no disponible | no aplica | STR especializado | variable | Amplia |

La comparativa con motores OCR clasicos no se puede cuantificar con los datos disponibles; la diferencia cualitativa es que esta envoltura no requiere entrenamiento especifico pero tampoco ofrece garantias de precision medidas.

## Limitaciones y advertencias

- Repositorio sin pesos (0.0 GB): depende por completo de la disponibilidad del repositorio base en el commit fijado.
- Datos de entrenamiento no divulgados (`undisclosed`), lo que impide auditar sesgos o composicion del corpus.
- Riesgo de alucinacion inherente a un VLM generativo: puede producir texto plausible que no aparece en la imagen, especialmente con cadenas de mas de 16 tokens.
- Limite duro de 16 tokens nuevos: no apto para parrafos largos o documentos densos.
- Eliminacion de los caracteres `'.,!?` en los extremos: puede alterar el texto real si forma parte del contenido.
- Resultados dependientes del hardware y de la version de la libreria, segun advierte el propio autor.
- Idiomas soportados y contexto no documentados; no se debe asumir cobertura multilingue.
- Licencia Apache-2.0 para codigo y pesos, pero la procedencia de los datos de entrenamiento queda sin declarar, lo que puede ser un problema en auditorias de compliance.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tysirai/Qwen3-VL-32B-FP8-STR
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-FP8
- Informe tecnico: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631 (2025), https://arxiv.org/abs/2511.21631
