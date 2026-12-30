# Octoborg/remove-photo-bg

## Resumen

Octoborg/remove-photo-bg es un repositorio de distribucion de pesos ONNX para eliminacion de fondos y matting de imagenes, no un modelo entrenado de nuevo. Lo publica el autor Octoborg (proyecto SmartCut AI) y su funcion es servir los bytes que consume el cliente web `remove-photo-bg`, que ejecuta la inferencia integramente en el navegador mediante onnxruntime-web. El repositorio empaqueta cinco artefactos: un modelo por defecto de 512x512 cuantizado a int8/fp16 y cuatro paquetes opcionales de mayor resolucion (1024 y 2048) en fp16.

Tecnicamente, todos los pesos proceden de arquitecturas de segmentacion binaria de imagen de la familia BiRefNet (Zheng Peng et al.) y BEN2 (Prama LLC), ambas con licencia MIT. El modelo por defecto es un BiRefNet Lite re-cuantizado de forma sin perdida: almacenamiento int8 por canal de salida en el backbone y decodificador fp16, materializado a computo fp32, con IoU@0.5 medio de 0,981 sobre un conjunto de evaluacion de 62 imagenes. El repositorio ocupa 1,9 GB, aunque el total de los cinco ficheros listados suma 1.359.220.361 bytes.

Su relevancia actual es practica: permite segmentacion de primer plano de alta calidad sin servidor, sin GPU y sin enviar imagenes a terceros, ya que todo el procesamiento ocurre en el dispositivo del usuario. Cada fichero esta fijado por tamano en bytes y SHA-256, lo que permite verificacion de integridad en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de segmentacion de imagen BiRefNet y BEN2 (familia BiRefNet: encoder multi-escala con atencion delegada; BEN2: segmentacion de primer plano) |
| Parametros totales | No disponible como recuento de parametros; tamano de fichero ONNX: 60,7 MB (por defecto), 114,5 MB, 222,9 MB, 471,3 MB y 489,7 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada: 512x512 por defecto, 1024x1024 y 2048x2048 en los paquetes VIP |
| Tipos de cuantizacion | int8 por canal de salida (backbone) + fp16 (decodificador) en el modelo por defecto; fp16 en los cuatro paquetes VIP; computo materializado en fp32 |
| Idiomas soportados | No aplica (modelo de imagen); no se declaran idiomas |
| Licencia | MIT (heredada de los modelos upstream) |
| Formato de pesos | ONNX (ejecutable con onnxruntime y onnxruntime-web) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los cinco artefactos son exportaciones ONNX de modelos de terceros: BiRefNet Lite (ZhengPeng7/BiRefNet_lite), BiRefNet General, BiRefNet HR Matting y BEN2 Base. La arquitectura subyacente de BiRefNet combina un backbone de extraccion de caracteristicas multiescala con modulos de atencion delegada hacia la rama de segmentacion, orientados a prediccion de mascara de alta resolucion con bordes finos; BEN2 es un modelo de segmentacion de primer plano de Prama LLC.

El unico procesamiento propio es la re-cuantizacion del modelo por defecto: parte de un export ONNX de 193.514.682 bytes (`Phoenix-ActuallyFree/BiRefNet_lite_512-ONNX`) y aplica almacenamiento int8 por canal de salida en `m.bb.*` y `m.squeeze_module.*` junto con un decodificador fp16. El autor declara que el resultado es bit-identico al profesor fp32 en las imagenes de prueba de la aplicacion y que obtiene un IoU@0.5 medio de 0,981 en un conjunto de evaluacion de 62 imagenes, con un fallo de mascara vacia. Los ficheros de `models/vip/*` son copias byte a byte de los artefactos upstream, renombradas, y sus SHA-256 coinciden con los identificadores LFS de origen.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO, al no haber entrenamiento en este repositorio.

## Capacidades

- Eliminacion de fondo y segmentacion de primer plano en imagenes (salida de mascara binaria).
- Matting de imagen con bordes suaves, disponible en la variante BiRefNet HR Matting a 2048x2048.
- Segmentacion a 512x512 (modelo por defecto) y a 1024x1024 (paquetes VIP BiRefNet Lite, BEN2 Base y BiRefNet General).
- Inferencia 100% en navegador mediante onnxruntime-web, sobre WebGPU o WASM segun el entorno del cliente.
- Verificacion de integridad por tamano en bytes y SHA-256 antes de cachear el fichero.
- Ejecucion de un unico modelo a la vez: el usuario elige un paquete y solo descarga ese.
- No soporta tool calling, function calling, agentes, generacion de texto ni capacidades multilingues; no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Retoque de fotografia en el navegador: el modelo por defecto de 60,7 MB ofrece mascaras precisas a 512x512 y se cachea localmente, por lo que el usuario puede procesar fotos de producto sin instalar nada ni subir archivos.
- Fondos virtuales en videollamadas y aplicaciones web: la variante BiRefNet Lite 1024 fp16 produce recortes de mayor resolucion adecuados para composicion en tiempo real cuando la calidad del borde importa.
- Publicacion en el propio cliente SmartCut AI: el repositorio actua como origen de activos con hash fijado, lo que asegura que el cliente descarga exactamente la version auditada.
- Catalogo de e-commerce: procesado por lotes en cliente de imagenes de producto para generar miniaturas con fondo transparente, sin coste de servidor de inferencia.
- Flujos con privacidad estricta: al ejecutarse todo en onnxruntime-web, ninguna imagen abandona el dispositivo del usuario, lo que encaja en entornos sanitarios, legales o corporativos con restricciones de exportacion de datos.
- Email marketing y diseno grafico: recorte de retratos con matting fino usando BiRefNet HR Matting a 2048x2048 para composiciones con pelo y bordes semitransparentes.
- Prototipado rapido en aplicaciones moviles o de escritorio basadas en web: integracion via `curl` o fetch directo al fichero ONNX para experimentar con segmentacion sin levantar un backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento declarado por el autor es el IoU@0.5 medio de 0,981 del modelo por defecto sobre un conjunto de evaluacion de 62 imagenes, con un fallo de mascara vacia. No se comparan con otros modelos cuantizados ni con los paquetes VIP.

## Requisitos de hardware

- No requiere GPU dedicada: el objetivo es ejecucion en navegador con onnxruntime-web, usando WASM como via universal y WebGPU cuando el dispositivo lo soporta.
- Tamano de descarga por modelo: 60,7 MB (por defecto), 114,5 MB (BiRefNet Lite 1024), 222,9 MB (BEN2 Base 1024), 471,3 MB (BiRefNet HR Matting 2048) y 489,7 MB (BiRefNet General 1024). El uso de memoria en inferencia es aproximadamente el del fichero cargado en fp16/int8; no se publican cifras medidas.
- El pico de memoria de los modelos de 2048 puede ser sensible al navegador y al ancho de banda de memoria, sobre todo en entornos sin WebGPU.
- Caben en GPU de consumo: cualquier RTX o iGPU moderna con WebGPU puede ejecutar el modelo por defecto y los de 1024; los de 2048 son mas exigentes pero siguen dentro de rangos de GPU de consumo si se ejecutan en escritorio.
- Opciones de despliegue confirmadas: onnxruntime-web en navegador. Al ser ONNX estandar, tambien es compatible teoricamente con onnxruntime Python/C++ y con descarga directa por HTTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de estas caracteristicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Octoborg/remove-photo-bg (por defecto, BiRefNet Lite int8/fp16) | 60,7 MB en disco | 512x512 | MIT | ONNX en este repo |
| onnx-community/BiRefNet_lite-ONNX | 114,5 MB fp16 | 1024x1024 | MIT | ONNX en HF |
| moonbox-dev/BEN2-ONNX | 222,9 MB fp16 | 1024x1024 | MIT | ONNX en HF |
| PinkPixel/birefnet-hr-matting-onnx | 471,3 MB fp16 | 2048x2048 | MIT | ONNX en HF |
| onnx-community/BiRefNet-ONNX | 489,7 MB fp16 | 1024x1024 | MIT | ONNX en HF |

La diferencia de este repositorio frente a sus fuentes es el empaquetado: agrupa los cinco artefactos con hashes y tamanos documentados para un cliente web concreto, y aporta un modelo por defecto de menor peso obtenido por cuantizacion int8/fp16 que las fuentes no ofrecen. El resto de paquetes son mirrors byte a byte.

## Limitaciones y advertencias

- Repositorio de distribucion, no de investigacion: no incluye entrenamiento, no documenta datos y el modelo por defecto es una cuantizacion, no un modelo nuevo.
- La cuantizacion int8 del backbone puede degradar bordes finos en imagenes no probadas; el unico aval es una evaluacion de 62 imagenes.
- Riesgo de fallo de mascara vacia documentado (un caso en 62 en el modelo por defecto).
- No se proporcionan resultados de benchmarks comparativos con los modelos VIP ni con alternativas del mercado; el rendimiento fuera de las imagenes de prueba es desconocido.
- Los ficheros estan fijados por tamano y SHA-256: editar un fichero en su sitio invalida la verificacion del cliente. Cualquier actualizacion exige publicar un fichero nuevo y actualizar el manifiesto de la aplicacion.
- Licencia MIT en todos los pesos, heredada de los upstream, lo que permite uso comercial y redistribucion siempre que se conserve la atribucion a Zheng Peng et al. (BiRefNet) y Prama LLC (BEN2).
- La inferencia en navegador depende de WebGPU o WASM del cliente; el rendimiento puede variar drasticamente entre dispositivos y no se publican cifras de latencia.
- El repositorio declara 1,9 GB de tamano frente a 1.359.220.361 bytes sumados de los cinco ficheros listados; puede haber ficheros adicionales de documentacion o legales no detallados.
- No es un modelo de lenguaje: no tiene capacidades multilingues, de razonamiento textual ni de herramientas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Octoborg/remove-photo-bg
- Cliente web SmartCut AI / remove-photo-bg: https://github.com/octoborg-x/remove-photo-bg
- Upstream BiRefNet Lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Codigo fuente BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Export ONNX BiRefNet Lite 512: https://huggingface.co/Phoenix-ActuallyFree/BiRefNet_lite_512-ONNX
- onnx-community/BiRefNet_lite-ONNX: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- onnx-community/BiRefNet-ONNX: https://huggingface.co/onnx-community/BiRefNet-ONNX
- moonbox-dev/BEN2-ONNX: https://huggingface.co/moonbox-dev/BEN2-ONNX
- Upstream BEN2: https://github.com/PramaLLC/BEN2
- PinkPixel/birefnet-hr-matting-onnx: https://huggingface.co/PinkPixel/birefnet-hr-matting-onnx
