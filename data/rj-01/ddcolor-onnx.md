# rj-01/ddcolor-onnx

## Resumen

DDColor (ONNX) es una conversión a formato ONNX del modelo de colorización de imágenes DDColor, desarrollado originalmente por Xiaoyang Kang y colaboradores (arXiv:2212.11613). El paquete publicado por el usuario rj-01 en Hugging Face empaqueta los pesos originales de `piddnad/ddcolor_modelscope` en un grafo ONNX (opset 17) con entrada fija de 512x512, de modo que puede ejecutarse con ONNX Runtime sin depender de PyTorch.

El modelo resuelve el problema de colorizar fotografías en escala de grises de forma fotorrealista. Para ello predice únicamente los canales de cromaticidad `a` y `b` del espacio de color Lab a partir del canal de luminancia, que el usuario debe reconstruir previamente. La salida son dos mapas de 512x512 que se reescalan a la resolución original y se recombinan con la luminancia de la imagen de entrada.

Su relevancia práctica radica en que permite integrar la colorización en pipelines de producción ligeros (servicios web, aplicaciones de escritorio, procesos batch) usando únicamente el runtime de ONNX, con un tamaño de repositorio de 1,0 GB y licencia Apache 2.0. No se trata de un modelo de lenguaje: no tiene parámetros de contexto, idiomas ni capacidades de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de colorizacion de imagen con doble decodificador (DDColor, segun el paper arXiv:2212.11613); grafo ONNX opset 17 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (el paquete distribuido es un ONNX en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), archivo `ddcolor.onnx`; tamano del repo 1,0 GB |
| Entrada | float32, `1x3x512x512`, RGB normalizado de 0 a 1, con solo luminancia (Lab con a=0 y b=0 reconvertido a RGB) |
| Salida | float32, `1x2x512x512`, canales `a` y `b` de Lab |
| Modelo base | piddnad/ddcolor_modelscope |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo subyacente es DDColor, presentado en el articulo "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders" (Kang et al., 2022). Segun el titulo y la referencia del paper, la arquitectura se basa en un esquema de doble decodificador orientado a obtener colorizaciones fotorrealistas. La ficha disponible no detalla la composicion exacta del backbone, el numero de parametros, el volumen de datos de entrenamiento ni si se emplearon tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo de vision de este tipo).

La innovacion de esta publicacion concreta es de empaquetado, no de entrenamiento: los pesos originales de `piddnad/ddcolor_modelscope` se han convertido de PyTorch a ONNX (opset 17) con un tamano de entrada fijo de 512x512, sin reentrenar ni editar los pesos. El autor afirma que, en sus imagenes de prueba, la salida del modelo ONNX coincide con la del modelo PyTorch. La inferencia se realiza en dos pasos: el usuario prepara la entrada convirtiendo la imagen a Lab, anulando `a` y `b` y volviendo a RGB; el modelo devuelve los canales `a` y `b`, que se reescalan a la resolucion original y se combinan con la luminancia de la imagen de partida.

## Capacidades

- Colorizacion de imagenes en escala de grises a partir de la luminancia (canal L de Lab).
- Prediccion de los canales de cromaticidad `a` y `b` en espacio Lab, con salida de 512x512.
- Inferencia mediante ONNX Runtime, sin necesidad de PyTorch ni de GPU dedicada (segun el autor, "runs with ONNX Runtime, without PyTorch").
- Entrada de tamano fijo 512x512: las imagenes de mayor resolucion deben redimensionarse antes de la inferencia y la salida de cromaticidad se reescala despues.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision puro de tipo image-to-image.
- No dispone de modo de razonamiento (thinking mode), vision de alto nivel, audio ni generacion de texto.

## Casos de uso

- Restauracion de archivos fotograficos historicos: digitalizacion de fotografias en blanco y negro de archivos, museos o colecciones familiares, aplicando el modelo por lotes con ONNX Runtime para obtener versiones colorizadas sin depender de un stack de PyTorch.
- Servicio web de colorizacion bajo demanda: exposicion del grafo ONNX en un microservicio (por ejemplo, con ONNX Runtime Server o un wrapper en Python/Go) que recibe una imagen, prepara la entrada Lab y devuelve la imagen colorizada; el tamano de 1,0 GB y la ausencia de dependencias de PyTorch simplifican el despliegue en contenedores.
- Procesamiento batch en pipelines de medios: integracion en flujos de conversion de video o de secuencias de imagenes donde cada fotograma se redimensiona a 512x512, se coloriza y se recompone a la resolucion original.
- Aplicaciones de escritorio y moviles con runtime ligero: uso en clientes que ya incorporan ONNX Runtime (por ejemplo, aplicaciones de edicion fotografica) para ofrecer colorizacion local sin enviar imagenes a la nube.
- Previsualizacion rapida en herramientas de diseno: generacion de propuestas de color para bocetos o fotografias monocromas antes de un trabajo de color manual en programas de retoque.
- Investigacion y evaluacion de colorizacion: reproduccion de resultados del paper DDColor en entornos donde solo se dispone de ONNX Runtime, o comparacion de la salida ONNX frente a la version PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, en las imagenes de prueba del autor, la salida del modelo ONNX coincide con la del modelo PyTorch; no se aportan metricas cuantitativas (PSNR, SSIM, FID ni comparativas con otros modelos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 1,0 GB y la entrada es fija de 512x512, por lo que la huella en memoria es moderada; no se documenta el consumo exacto.
- GPU recomendadas: no disponible. Al ejecutarse con ONNX Runtime, puede funcionar en CPU y en GPU compatibles con los execution providers de ONNX Runtime (CUDA, DirectML, CoreML, etc.), aunque el autor no especifica ninguna GPU concreta.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe o no en tarjetas como RTX 4090 o similares, aunque el tamano del modelo (1,0 GB en disco) sugiere que no requiere hardware de gama alta.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JavaScript y otros bindings), ONNX Runtime Server o cualquier runtime compatible con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural, el propio modelo original en PyTorch (`piddnad/ddcolor_modelscope`) es la alternativa directa: misma arquitectura y mismos pesos, pero requiere PyTorch en lugar de ONNX Runtime. Otras alternativas de colorizacion de imagen existentes en el ecosistema abierto no se detallan en la informacion disponible.

| Modelo | Formato | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| rj-01/ddcolor-onnx | ONNX (opset 17) | 512x512 fija | Apache 2.0 | Hugging Face |
| piddnad/ddcolor_modelscope | PyTorch | no disponible | Apache 2.0 (segun el modelo base) | Hugging Face |
| Otras alternativas de colorizacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al tratarse de un modelo entrenado con datos fotograficos, es previsible que los colores generados dependan de la distribucion del conjunto de entrenamiento original, aunque no se aportan detalles.
- Riesgo de alucinacion: la colorizacion es inherentemente una prediccion de cromaticidad; el modelo puede asignar colores plausibles pero incorrectos respecto a la escena real (por ejemplo, colores de ropa o de objetos que no se corresponden con la realidad).
- Limitaciones de contexto o idioma: no aplica en el sentido de texto; la limitacion relevante es el tamano de entrada fijo de 512x512, que obliga a redimensionar imagenes de mayor resolucion y puede perder detalle.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se indican restricciones adicionales.
- Caveats para produccion: el paquete es una conversion no oficial realizada por un tercero (rj-01) a partir de los pesos de `piddnad/ddcolor_modelscope`; el autor declara que los pesos no se reentrenaron ni editaron, pero no se documenta un proceso de validacion formal. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion. La entrada debe prepararse manualmente en espacio Lab (anular `a` y `b` y reconvertir a RGB), lo que introduce un paso adicional propenso a errores si no se respeta la normalizacion 0-1 en float32.

## Enlaces

- Hugging Face: https://huggingface.co/rj-01/ddcolor-onnx
- Modelo base: https://huggingface.co/piddnad/ddcolor_modelscope
- Repositorio original DDColor: https://github.com/piddnad/DDColor
- Paper: https://arxiv.org/abs/2212.11613
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
