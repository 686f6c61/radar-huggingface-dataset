# Platorius/kandinsky-image-sr_onnx

## Resumen

Kandinsky Image Super-Resolution 2.0 – ONNX es una conversion independiente al formato ONNX del modelo de superresolucion de imagen Kandinsky-ImageSR-2.0, desarrollado originalmente por kandinskylab y gen-ai-team. El repositorio, publicado por el usuario Platorius, empaqueta el modelo en formato ONNX con el VAE integrado y modificaciones en el grafo de atencion orientadas a la ejecucion con TensorRT. No se trata de un modelo de lenguaje, sino de un modelo de image-to-image especializado en reescalado (upscaling) de imagenes.

El modelo resuelve el problema del aumento de resolucion de imagenes con un factor de escalado configurable (por ejemplo 2x) y un parametro de "creatividad" que controla el grado de detalle generado. La integracion del VAE procedente de FLUX.1-schnell de Black Forest Labs permite decodificar las representaciones latentes a pixeles dentro del mismo grafo ONNX, lo que simplifica el despliegue en pipelines de inferencia acelerada.

Su relevancia radica en que facilita el uso del modelo original en entornos de produccion con ONNX Runtime o TensorRT, incluyendo flujos de trabajo de posprocesado de video como VapourSynth a traves de Vapourkit. El repositorio ocupa 24,1 GB e incluye pesos en archivos ONNX con datos externos (.onnx.data).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para superresolucion de imagen con VAE integrado (procedente de FLUX.1-schnell); grafo ONNX modificado para soporte de TensorRT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | dual-license: MIT para el componente Kandinsky Image Super-Resolution y Apache 2.0 para el VAE de FLUX.1-schnell |
| Formato de pesos | ONNX con datos externos (.onnx y .onnx.data); posibilidad de compilar a .engine para TensorRT |

## Arquitectura y entrenamiento

El modelo original Kandinsky-ImageSR-2.0 es un modelo de difusion para superresolucion de imagenes. Esta conversion mantiene la arquitectura del modelo base pero la exporta a ONNX, incorporando el VAE de FLUX.1-schnell dentro del mismo grafo y aplicando modificaciones en las operaciones de atencion para permitir la ejecucion con TensorRT. El resultado es un unico grafo ONNX que abarca desde la imagen de entrada hasta la imagen de salida decodificada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que la model card no detalla el proceso de entrenamiento del modelo original. La nomenclatura de los archivos codifica dos parametros de inferencia: el factor de escalado (por ejemplo 2x) y el nivel de creatividad (por ejemplo c2), que controla cuanto detalle nuevo genera el modelo durante el reescalado. Los pesos se distribuyen como archivos ONNX con datos externos, que deben mantenerse juntos en el mismo directorio con los nombres originales.

## Capacidades

- Superresolucion de imagen con factor de escalado configurable (al menos 2x segun los archivos documentados).
- Control del nivel de creatividad mediante el parametro codificado en el nombre del archivo (c1, c2, etc.).
- Procesamiento image-to-image con VAE integrado en el grafo ONNX.
- Ejecucion acelerada mediante ONNX Runtime y compilacion a TensorRT (.engine).
- Integracion en pipelines de posprocesado de video con VapourSynth a traves de Vapourkit.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Restauracion y reescalado de imagenes de baja resolucion: el modelo aumenta la resolucion con un factor configurable, adecuado para digitalizar material antiguo o de baja calidad.
- Posprocesado de video en VapourSynth: mediante Vapourkit se compila el modelo a un archivo .engine de TensorRT y se aplica frame a frame para mejorar la resolucion de videos.
- Mejora de miniaturas y assets web: permite generar versiones de mayor resolucion de imagenes pequenas para su uso en interfaces y catalagos.
- Preprocesado para pipelines de vision por computador: el reescalado previo puede mejorar el rendimiento de modelos de deteccion o segmentacion que trabajan con imagenes de entrada de mayor calidad.
- Restauracion de fotografias y material grafico: el parametro de creatividad permite ajustar cuanto detalle se sintetiza, util para equilibrar fidelidad y nitidez.
- Despliegue en produccion con TensorRT: la conversion ONNX con modificaciones de atencion facilita la inferencia de baja latencia en GPUs NVIDIA dentro de servicios de procesamiento de imagen.
- Integracion en herramientas de edicion o upscaling por lotes: el formato ONNX con datos externos se puede cargar desde aplicaciones Python con ONNX Runtime sin depender de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 24,1 GB, por lo que se recomienda una GPU con al menos 24 GB de VRAM para cargar el modelo completo en precision nativa.
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para ejecucion comoda; el soporte de TensorRT esta orientado a GPUs NVIDIA.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 (24 GB) si el grafo completo se ajusta a la VRAM; no confirmado para GPUs de 8-16 GB.
- Opciones de despliegue: ONNX Runtime, TensorRT (compilacion a .engine), VapourSynth con Vapourkit.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Notas |
|---|---|---|---|---|
| Platorius/kandinsky-image-sr_onnx | Superresolucion de imagen (ONNX) | ONNX + .onnx.data | Dual (MIT + Apache 2.0) | Conversion independiente con VAE integrado y soporte TensorRT |
| kandinskylab/Kandinsky-ImageSR-2.0 | Superresolucion de imagen (original) | no disponible | MIT | Modelo base original, sin conversion ONNX |
| black-forest-labs/FLUX.1-schnell | Generacion de imagen (difusion) | no disponible | Apache 2.0 | Origen del VAE integrado; no es un modelo de superresolucion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion no oficial: no esta afiliada, patrocinada ni respaldada por kandinskylab, gen-ai-team ni Black Forest Labs.
- El modelo original es de superresolucion de imagen; no procesa texto ni soporta tareas de lenguaje.
- El parametro de creatividad puede introducir detalle sintetico no presente en la imagen original, con riesgo de artefactos o alteraciones.
- Los archivos .onnx y .onnx.data deben mantenerse juntos con los nombres originales; separarlos impide la inferencia.
- La licencia es dual: MIT para el componente Kandinsky y Apache 2.0 para el VAE de FLUX.1-schnell; deben conservarse los avisos de copyright al redistribuir.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque el modelo no opera sobre texto.
- El soporte de TensorRT depende de las modificaciones del grafo; puede requerir validacion adicional en distintas versiones de TensorRT y drivers.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Platorius/kandinsky-image-sr_onnx
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Repositorio GitHub original: https://github.com/kandinskylab/kandinsky-image-sr
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
