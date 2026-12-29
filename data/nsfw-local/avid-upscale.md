# nsfw-local/avid-upscale

## Resumen
nsfw-local/avid-upscale es un repositorio de modelos de super-resolución 4x empaquetados en formato ONNX para su uso en Avid Desktop, una aplicación de reescalado de imagen. No es un modelo entrenado por el autor del repositorio: agrupa pesos de terceros (Real-ESRGAN de Xintao Wang y la familia 4xNomos/4xRealWebPhoto/4xBHI de Philip Hofmann) convertidos a ONNX y, en algunos casos, a FP16, con el propósito de que Avid Desktop pueda leerlos directamente.

El problema que resuelve es de integración y distribución: ofrece pesos ya convertidos y con una interfaz de entrada/salida documentada y uniforme (input float32 `[1,3,H,W]` normalizado 0-1, output int32 empaquetado con un píxel por valor), lo que simplifica el despliegue de upscalers 4x en un pipeline onnxruntime sin reimplementar las arquitecturas originales.

Es relevante ahora porque el repositorio se publicó el 28 de diciembre de 2026 y porque consolida en un único paquete de 0,3 GB cinco variantes de reescalado con licencias permisivas (BSD-3-Clause y CC-BY-4.0) en modelos de super-resolución que, en su mayoría, están orientados a fotografías del mundo real (web). No incluye información sobre arquitectura interna de las redes, parámetros, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de super-resolución de terceros empaquetadas en ONNX (Real-ESRGAN, 4xNomosWebPhoto, 4xRealWebPhoto, 4xBHI); arquitecturas internas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | FP16 y FP32 parcial; no se declaran cuantizaciones de baja precisión (INT8/INT4) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | BSD-3-Clause AND CC-BY-4.0 (etiqueta `other`) |
| Formato de pesos | ONNX (`.onnx`, FP16) y PyTorch (`.pth`) |

## Arquitectura y entrenamiento
El repositorio no entrena ningún modelo: distribuye cinco pesos ya entrenados con un factor de aumento fijo de 4x. Dos son checkpoints originales de Real-ESRGAN en `.pth` (`realesr-general-x4v3.pth` de la versión v0.2.5.0 y `RealESRGAN_x4plus.pth` de la versión v0.1.0, ambos de Xintao Wang y otros), sin conversión. Los otros tres son conversiones a ONNX de pesos de Philip Hofmann: `nomos-webphoto-fp16.onnx` (de 4xNomosWebPhoto_esrgan, FP16), `realwebphoto-dat2-fp16.onnx` (de 4xRealWebPhoto_v4_dat2, FP16 con algunas capas FP32 y tamaño fijo 288x224) y `bhi-real-dat2-fp16.onnx` (de 4xBHI_dat2_real, FP16 con algunas capas FP32 y tamaño fijo 288x224).

La interfaz ONNX documentada es la siguiente: entrada `input` de tipo `float32 [1,3,height,width]` en RGB con valores de 0 a 1, y salida `output` de tipo `int32 [1,height*4,width*4]`, con un píxel por valor, el azul en el byte más bajo, después verde y rojo, y el byte más alto a 0. Se desconoce el número de tokens, la composición de los datasets de entrenamiento (los modelos originales de Real-ESRGAN emplean degradaciones sintéticas y datos reales, pero el repositorio no aporta detalle) y si hubo ajuste con pérdidas perceptuales o adversariales.

## Capacidades
- Super-resolución 4x de imágenes: cada entrada de altura y anchura produce una salida de altura×4 y anchura×4.
- Reconstrucción orientada a fotografía del mundo real, según la denominación de los modelos de origen (`general-x4v3`, `webphoto`, `dat2`, `real`).
- Entrada RGB en coma flotante normalizada (0-1) y salida empaquetada en enteros de 32 bits con un píxel por valor.
- Dos modelos con tamaño de entrada fijo (288x224) y tres sin tamaño fijo declarado.
- Ejecución en runtime ONNX (onnxruntime); los `.pth` requieren PyTorch o una conversión adicional.
- No soporta tool calling, agentes, generación de texto, visión de lenguaje, audio ni multimodalidad: es un modelo puramente de imagen.

## Casos de uso
- Reescalado de fotografías de baja resolución para impresión: usar `RealESRGAN_x4plus.pth` o `realesr-general-x4v3.pth` sobre imágenes de 300-600 px de lado para obtener salidas de 1200-2400 px, aptas para impresión a tamaño moderado.
- Integración en Avid Desktop: el formato ONNX y el esquema de entrada/salida documentados permiten cargar los cinco ficheros directamente en la aplicación de escritorio sin escribir código de conversión.
- Mejora de miniaturas en galerías web: los modelos `webphoto` están pensados para imágenes de internet; aplicar un 4x sobre miniaturas de 64-128 px produce recortes de 256-512 px para tarjetas y vistas previas.
- Restauración de capturas antiguas o comprimidas: `bhi-real-dat2-fp16.onnx` y `realwebphoto-dat2-fp16.onnx`, con entrada fija 288x224, son adecuados para procesar en lotes parches de ese tamaño procedentes de archivos degradados.
- Procesamiento por lotes en servidor: cargar los ONNX con onnxruntime y encadenar el reescalado de miles de imágenes en cola sin dependencias de PyTorch, reduciendo el peso del despliegue.
- Preparación de datos para entrenamiento de modelos de difusión: subir la resolución de un dataset de imágenes de baja calidad antes de usarlo como material de partida o de referencia perceptual.
- Comparativa de algoritmos en investigación: los cinco pesos con la misma interfaz ONNX permiten evaluar variantes (general vor real, webphoto frente a BHI) sobre el mismo conjunto de prueba con un script único.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no aporta métricas de PSNR, SSIM, LPIPS ni comparativas con otros upscalers.

## Requisitos de hardware
- Peso total del repositorio: 0,3 GB, repartido entre cinco ficheros; cada modelo individual ocupa una fracción de esa cifra, por lo que la VRAM necesaria por inferencia es baja.
- Los tres modelos ONNX en FP16 son los más ligeros en memoria y en tiempo de carga; los dos `.pth` en PyTorch requieren el runtime de PyTorch y una conversión previa si se quiere usar onnxruntime.
- Cabe con holgura en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, e incluso en CPU mediante onnxruntime para imágenes pequeñas o procesamiento por lotes sin requisito de latencia.
- Opciones de despliegue: onnxruntime (CPU o GPU), PyTorch para los `.pth` y la propia aplicación Avid Desktop; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen de este tipo.
- Latencia y throughput: no disponibles. Los modelos con entrada fija 288x224 tienen un coste por parche más predecible que los de tamaño libre; para los de tamaño libre, la memoria y el tiempo crecen con la resolución de entrada al cuadrado.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de parámetros en la información proporcionada para comparar numéricamente. A continuación se compara únicamente lo documentado (factor de aumento, formato y licencia):

| Modelo | Factor | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| realesr-general-x4v3.pth | 4x | PyTorch `.pth` | BSD-3-Clause | En este repo y en Real-ESRGAN v0.2.5.0 |
| RealESRGAN_x4plus.pth | 4x | PyTorch `.pth` | BSD-3-Clause | En este repo y en Real-ESRGAN v0.1.0 |
| nomos-webphoto-fp16.onnx | 4x | ONNX FP16 | CC-BY-4.0 | En este repo y en Phhofm/models |
| realwebphoto-dat2-fp16.onnx | 4x | ONNX FP16/FP32 parcial, 288x224 | CC-BY-4.0 | En este repo y en Phhofm/models |
| bhi-real-dat2-fp16.onnx | 4x | ONNX FP16/FP32 parcial, 288x224 | CC-BY-4.0 | En este repo y en Phhofm/models |

## Limitaciones y advertencias
- El repositorio está etiquetado como `not-for-all-audiences` y el autor se identifica como `nsfw-local`: aunque los pesos son de terceros y las licencias son permisivas, el contexto de uso puede ser sensible y conviene revisar la política de contenido en despliegues públicos.
- Licencias duales: los modelos de Real-ESRGAN son BSD-3-Clause y los de Philip Hofmann son CC-BY-4.0. El uso comercial de los segundos exige atribución al autor (Philip Hofmann) y enlazar la licencia; no se indica exención alguna.
- La etiqueta de licencia del repositorio es `other`, con nombre `bsd-3-clause-and-cc-by-4.0`: no hay un texto de licencia unificado en el repositorio, sino que cada fichero conserva la de su autor original.
- Dos de los modelos ONNX tienen tamaño de entrada fijo 288x224: las imágenes de otras dimensiones deben reencuadrarse o trocearse, con el riesgo de costuras visibles en los bordes de los parches.
- La salida empaquetada en `int32` con un píxel por valor exige decodificación manual (azul en el byte bajo, luego verde y rojo, byte alto a cero); un error en esa decodificación produce imágenes con colores incorrectos.
- Los modelos de super-resolución tienden a alucinar detalle fino (textura de piel, texto, rejillas) en imágenes muy degradadas; no hay evaluación publicada en este repositorio que cuantifique ese riesgo.
- No hay información sobre sesgos ni sobre el rango de contenidos para los que fueron entrenados los modelos originales.
- El repositorio no publica benchmarks, parámetros, ni fichas técnicas de las arquitecturas; cualquier decisión de producción requiere evaluar los cinco modelos sobre datos propios.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces
- Hugging Face: https://huggingface.co/nsfw-local/avid-upscale
- Licencia declarada en el repositorio: https://huggingface.co/nsfw-local/avid-upscale/blob/main/README.md
- Real-ESRGAN v0.2.5.0: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Real-ESRGAN v0.1.0: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.1.0
- 4xNomosWebPhoto_esrgan: https://github.com/Phhofm/models/releases/tag/4xNomosWebPhoto_esrgan
- 4xRealWebPhoto_v4_dat2: https://github.com/Phhofm/models/releases/tag/4xRealWebPhoto_v4_dat2
- 4xBHI_dat2_real: https://github.com/Phhofm/models/releases/tag/4xBHI_dat2_real
- CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
