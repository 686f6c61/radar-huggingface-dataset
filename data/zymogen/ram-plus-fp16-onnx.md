# zymogen/ram-plus-fp16-onnx

## Resumen

RAM++ (Recognize Anything Plus) en su variante ONNX fp16, publicada por zymogen, es un modelo de clasificacion y etiquetado de imagenes de proposito general. El modelo original lo desarrollan xinyu1205 y colaboradores en el proyecto recognize-anything, y esta version es una conversion a ONNX realizada por CannotFindObject a partir del grafo fp32. El repositorio no contiene entrenamiento ni ajuste propio: aplica la misma lista de etiquetas y umbrales que la version fp32.

El modelo resuelve el reconocimiento abierto de conceptos en imagenes, incluyendo etiquetas que no aparecen en el conjunto de entrenamiento. El repo pesa 0,9 GB y el archivo ONNX mide 929.837.546 bytes. Se distribuye bajo licencia apache-2.0 y usa pesos ONNX en fp16, con entradas y salidas fp32. El contexto multimodal de este modelo no aplica: es un clasificador de imagen, no un modelo de lenguaje. La relevancia radica en que permite desplegar reconocimiento abierto de etiquetas sin depender de PyTorch, mediante runtime ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (segun upstream, modelo de reconocimiento de imagenes de RAM++) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es modelo de lenguaje; entrada y salida definidas en el grafo ONNX) |
| Tipos de cuantizacion | fp16 en pesos y aritmetica; entradas y salidas fp32 |
| Idiomas soportados | no disponible (la tarea esdeo etiquetado de imagen, no generacion de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`ram_plus_fp16.onnx`, 929.837.546 bytes) |

## Arquitectura y entrenamiento

Este repositorio es una exportacion a ONNX del modelo RAM++ de recognize-anything. La model card indica que el grafo fp16 se genero convirtiendo el grafo fp32 de `CannotFindObject/RAM_ONNX` en el commit `6c4ca81fb841e359c043c1e8f92f62bf5c3b8c18`, mediante el script `convert_ram_fp16.py`, que se incluye en el propio repositorio. El script documenta las entradas y salidas del grafo y verifica cada grafo contra su fuente antes de escribirlo.

No hay informacion disponible sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento, el numero de tokens o imagenes vistas, ni sobre el uso de RLHF o DPO. El modelo no es un transformer de lenguaje: es un clasificador de imagenes que produce etiquetas y probabilidades, con una lista de etiquetas y umbrales heredados de la version fp32 publicada aparte en `zymogen/ram-plus-onnx`.

## Capacidades

- Clasificacion y etiquetado de imagenes (image classification e image tagging).
- Reconocimiento abierto de conceptos, con etiquetas que pueden no haberse visto de forma explicita en el entrenamiento, segun la definicion del upstream RAM++.
- Salida de probabilidades por etiqueta, con umbrales tomados de la version fp32.
- Inferencia mediante runtime ONNX, sin requisito de PyTorch.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidad conversacional.
- No hay soporte de tool calling, function calling ni agentes.
- No hay capacidades multilingues declaradas: el pipeline es de vision, no de texto.
- No hay capacidades de audio, video ni thinking mode.

## Casos de uso

- Etiquetado automatico de bibliotecas de imagenes: el modelo asigna etiquetas y probabilidades a cada imagen, lo que permite construir un indice de busqueda por concepto sin etiquetado manual. Es adecuado porque la tarea de image tagging es exactamente la que declara el pipeline.
- Smart crops (recortes inteligentes): generar recortes cuadrados con ROI desplazada y escalada de forma determinista a partir de probabilidades de etiquetas y saliencia determinista. Su caso de uso mas fuerte: backup/boceto, biblioteca agrupada por diseno, o clustering por similitud.
- Monitoreo de inventario en estanterias: detectar presencia de productos por categoria visual, sujeto a validacion previa porque clutch no se declara.
- Cribado de conjuntos de datos para modelos de vision multilingue: filtrar imagenes que superan el umbral de ciertas etiquetas antes de pasarlas a tareas de captioning.
- Preanotacion en herramientas de anotacion: proponer etiquetas iniciales para revisar por un humano, dado que la salida es explicable por etiqueta y umbral.
- Deteccion de contenido sensible: cribado inicial de imagenes por categorias de riesgo, aunque requiere calibracion de umbrales y validacion humana por riesgo de falsos positivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 por los pesos (929.837.546 bytes), mas las activaciones; no se publican cifras exactas.
- GPU recomendadas: no disponible. El modelo es pequeno y cabe en GPUs de consumo; no se especifica cual.
- Cabe en consumer GPU: si, cabe en GPUs de consumo con al menos 2 GB de VRAM libres, aunque no se da una lista recomendada.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), y otros runtimes compatibles con ONNX. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporciona informacion sobre modelos comparables en la informacion disponible. Como alternativas generales de clasificacion abierta de imagenes se podria considerar CLIP, pero sus parametros, contexto y rendimiento no se detallan en la fuente proporcionada.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| zymogen/ram-plus-fp16-onnx | no disponible | no disponible | apache-2.0 | ONNX, 0,9 GB |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un modelo de reconocimiento de imagenes, puede heredar sesgos de su dataset de entrenamiento, pero no se documentan.
- Riesgo de alucinacion: en clasificacion, el equivalente son falsos positivos por etiqueta; la model card no reporta tasas de error ni calibracion.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto libre ni conversacion, y no tiene contexto de texto por tokens.
- Restricciones de licencia: apache-2.0, que permite uso comercial con atribucion y aviso de licencia. La model card pide citar a los autores originales de RAM++ en lugar de a este repo.
- Caveat importante para produccion: es una conversion comunitaria (CannotFindObject -> zymogen), sin publicacion de resultados de evaluacion; antes de usarla en produccion conviene validar que las salidas coinciden con la version fp32 y con el modelo original.
- La lista de etiquetas y umbrales no esta en este repo, sino en `zymogen/ram-plus-onnx`; hay que descargarla por separado.

## Enlaces

- Hugging Face: https://huggingface.co/zymogen/ram-plus-fp16-onnx
- Version fp32 y lista de etiquetas: https://huggingface.co/zymogen/ram-plus-onnx
- Repositorio ONNX de origen: https://huggingface.co/CannotFindObject/RAM_ONNX
- Proyecto original RAM++: https://github.com/xinyu1205/recognize-anything
- Licencia: archivo LICENSE incluido en el repositorio.
