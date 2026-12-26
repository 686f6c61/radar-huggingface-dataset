# taipham1803/rustpdf-models

## Resumen

`taipham1803/rustpdf-models` es un repositorio de modelos Core ML convertidos a partir de modelos open source de restauracion de imagen para documentos, publicados por el autor `taipham1803` como soporte del escaner de documentos RustPDF para iOS. No es un modelo de lenguaje ni un modelo generativo: es un paquete de cinco modelos de imagen a imagen (eliminacion de desenfoque de movimiento, eliminacion de sombras en documentos, mejora de apariencia, superresolucion 4x y desarrugado de paginas) mas un modelo auxiliar de reduccion de ruido incluido dentro de la aplicacion.

El problema que resuelve es la restauracion de fotos de documentos capturadas con movil: paginas curvadas o arrugadas, sombras proyectadas, desenfoque por movimiento y baja resolucion. Cada modelo se distribuye como un ML Program en fp16 para iOS 17 o superior, empaquetado en Apple Archive (`.mlpackage.aar`) y descargado bajo demanda por la aplicacion, con un `catalog.json` que incluye tamano, SHA-256 y el plan de teselado.

La relevancia es acotada pero clara: permite ejecutar en el dispositivo (sin nube) modelos de investigacion recientes como NAFNet, DocShadow-SD7K, DocRes, Real-ESRGAN y UVDoc, con licencias permisivas (MIT, BSD-3-Clause), en un repositorio de 0,2 GB. No hay datos de benchmarks estandar de IA, pero si metricas propias de fidelidad de la conversion (PSNR y SSIM frente a la implementacion original en PyTorch).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples CNN de restauracion de imagen: NAFNet (DeblurPro), FSENet (ShadowRemove, DocShadow-SD7K), Restormer (MagicDoc, DocRes), RRDBNet (HDUpscale, Real-ESRGAN), UVDoc (Unwarp); todos convertidos a Core ML ML Program en fp16 |
| Parametros totales | No disponible (no se declara el conteo; solo NAFNet se describe como "width32") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada fija por modelo: tesela de 384x384 (deblur), 1024x1024 (shadow), 512x512 (magic-doc), 256x256 con factor 4 (upscale) y 488x712 completos (unwarp) |
| Tipos de cuantizacion | fp16 (ML Program); no se ofrecen otras precisiones |
| Idiomas soportados | No aplica (modelos de vision; no hay capacidades linguisticas) |
| Licencia | Mixta permisiva (`mixed-permissive`): MIT para NAFNet, DocShadow-SD7K, DocRes, Restormer y UVDoc; BSD-3-Clause para Real-ESRGAN |
| Formato de pesos | Core ML ML Program `.mlpackage.aar` (Apple Archive; se desempaqueta con `aa extract -i <file> -d <dir>`), mas `catalog.json` con tamanos y SHA-256 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: convierte a Core ML pesos ya entrenados de proyectos open source y mantiene su matematica. `DeblurPro` parte de NAFNet width32 con pesos GoPro; `ShadowRemove` de DocShadow-SD7K (FSENet) con pesos `SD7K.pth`; `MagicDoc` de DocRes (basado en Restormer) con `docres.pkl` y tarea "appearance"; `HDUpscale` de `RealESRGAN_x4plus`; `Unwarp` de UVDoc con `model/best_model.pkl`; y la "Quick Clean" integrada en la app usa FFDNet color de KAIR (`ffdnet_color.pth`) con nivel de ruido 10 seguido de una mascara de enfoque suave.

Las modificaciones durante la conversion son de grafo, no de comportamiento: en NAFNet se sustituye la LayerNorm personalizada por una de operadores simples (a T = 384 el pooling TLC de NAFNetLocal equivale a un average pooling global); en DocShadow los redimensionados bicubicos se escriben como multiplicaciones de matriz constantes, y la atencion por capas (TAA) y LayerNorm se reescriben en forma segura para fp16; en DocRes la entrada de 6 canales (BGR mas prompt de apariencia) se construye dentro del grafo, con la estimacion de fondo (dilate-7 y mediana-21 en el original) calculada a media resolucion mediante una pseudo-mediana separable y normalizacion fija para que teselas vecinas coincidan; en UVDoc solo se conserva la salida de rejilla 2D. Las herramientas usan coremltools 9 y PyTorch 2.15, y el contrato de los modelos de imagen a imagen es entrada `[1, 3, T, T]` en float32 RGB 0..1 y salida `[1, 3, T*s, T*s]` en 0..1 recortada, procesando paginas grandes por teselas con solapes difuminados.

## Capacidades

- Eliminacion de desenfoque por movimiento en fotografias de documentos (`DeblurPro`), tesela 384x384, factor de escala 1.
- Eliminacion de sombras en documentos (`ShadowRemove`), tesela 1024x1024, factor 1.
- Mejora de apariencia de documentos (`MagicDoc`), tesela 512x512, factor 1, con estimacion de fondo integrada en el grafo.
- Superresolucion 4x (`HDUpscale`), tesela 256x256, factor 4.
- Desarrugado de paginas plegadas y curvadas (`Unwarp`): enter de 488x712 y salida de rejilla de muestreo hacia atras `[1, 2, 45, 31]` con coordenadas x e y normalizadas en -1..1 (`align_corners=True`); la aplicacion reescala y remuestrea la foto a resolucion completa fuera de Core ML.
- Reduccion de ruido ("Quick Clean") con FFDNet color a nivel de ruido 10, incluida en la app y no descargada.
- Procesado de paginas grandes por teselado con solapes difuminados.
- Ejecucion en dispositivo sin conectividad, con descarga bajo demanda desde el catalogo.
- Nosoporta tool calling, agentes, razonamiento multi-paso, texto, vision semantica ni capacidades multilingues: es exclusivamente procesamiento de imagen a imagen.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Escaner movil en iOS: captura de una pagina con el movil y paso por `ShadowRemove` y `MagicDoc` para obtener un escaneo limpio; el modelo adecuado porque ambos trabajan con teselas de 1024 y 512 respectivamente y la app compone la pagina completa por teselas.
- Digitalizacion de libros y apuntes con paginas curvadas: `Unwarp` calcula la rejilla de desarrugado de 45x31 que la app reescala para remuestrear la foto de 12 MP, con SSIM de 0,96 a 0,98 frente al pipeline oficial de UVDoc.
- Recuperacion de fotos con desenfoque de movimiento: `DeblurPro` sobre teselas de 384x384 antes de la mejora de apariencia, con fidelidad de 64,6 dB de PSNR frente a la referencia en PyTorch.
- Mejora de legibilidad antes de OCR: `HDUpscale` con factor 4 sobre teselas de 256x256 eleva la resolucion de recortes de texto de baja calidad, con 58,5 dB de PSNR en el pipeline teselado.
- Escaneo de recibos y facturas en exteriores con sombras duras: `ShadowRemove` ataca directamente el modelo de sombreado (FSENet entrenado en SD7K), evitando tecnicas de umbralado que destruyen trazos finos.
- Reduccion de ruido previa en capturas con poca luz: modo "Quick Clean" con FFDNet color a nivel de ruido 10 y mascara de enfoque suave, integrado en la aplicacion sin descarga adicional.
- Pipeline offline de digitalizacion en lote en macOS/iOS: reutilizar los `.mlpackage.aar` desempaquetados con `aa extract` en un flujo Core ML propio, verificando integridad con los SHA-256 de `catalog.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no son modelos de lenguaje. La model card si reporta metricas propias de fidelidad de la conversion, comparando Core ML en fp16 frente a PyTorch en fp32 a traves del pipeline teselado de la aplicacion:

| Modelo | Metrica | Valor |
|---|---|---|
| DeblurPro (NAFNet) | PSNR | 64,6 dB |
| ShadowRemove (DocShadow-SD7K) | PSNR | 66,9 dB |
| MagicDoc (DocRes) | PSNR | 73,6 dB |
| HDUpscale (Real-ESRGAN) | PSNR | 58,5 dB |
| Unwarp (UVDoc) | Diferencia maxima de rejilla | 0,0012 en unidades normalizadas (unos 2,5 px en una foto de 12 MP) |
| Unwarp (UVDoc) | SSIM frente al pipeline oficial | 0,96 a 0,98 en cinco fotos de paginas plegadas y curvadas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo completo ocupa 0,2 GB y los modelos son fp16, por lo que el consume de memoria unificada en un SoC Apple es del orden de cientos de megabytes, cifra no confirmada por el autor.
- GPU recomendadas: no se indican; el requisito declarado es Core ML ML Program en iOS 17 o superior, lo que implica ejecucion en Apple Neural Engine y/o GPU del SoC.
- Cabe en hardware de consumo: si, en iPhone y iPad compatibles con iOS 17; no hay soporte documentado para GPU NVIDIA o AMD.
- Opciones de despliegue: Core ML nativo en iOS/macOS (desempaquetando antes los `.mlpackage.aar` con `aa extract`); no se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos Core ML de imagen.
- Latencia y rendimiento estimados: no disponible. El coste por pagina depende del teselado: una pagina grande se recorre por teselas de 384, 512, 1024 o 256 px segun el modelo, con solapes difuminados.
- Nota de ejecucion: en UVDoc se midio con todas las unidades de computo activadas; la rejilla resultante difiere de PyTorch en 0,0012 como maximo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Contexto / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `taipham1803/rustpdf-models` | Paquete Core ML de restauracion de documentos | Imagen RGB; teselas 384, 512, 1024, 256 (x4) y 488x712 | Core ML ML Program fp16, iOS 17+ | PSNR 58,5 a 73,6 dB frente a PyTorch; SSIM 0,96-0,98 en unwarp | Mixta permisiva (MIT y BSD-3-Clause) | Hugging Face y release `models-v2` de GitHub |
| NAFNet (original) | Red de restauracion de imagen | Imagen RGB completa | Pesos PyTorch | Referencia upstream | MIT | GitHub megvii-research/NAFNet |
| DocRes (original) | Modelo generalista de restauracion de documentos | Imagen RGB mas prompt de tarea | Pesos PyTorch (`docres.pkl`) | Referencia upstream | MIT | GitHub ZZZHANG-jx/DocRes |
| UVDoc (original) | Desarrugado de documentos por rejilla | Foto completa 488x712 | Pesos PyTorch | Referencia upstream | MIT | GitHub tanguymagne/UVDoc |
| Real-ESRGAN (original) | Superresolucion ciega | Imagen RGB | Pesos PyTorch, `RealESRGAN_x4plus` | Referencia upstream | BSD-3-Clause | GitHub xinntao/Real-ESRGAN |

No se dispone de comparativa cuantitativa frente a otras soluciones de escaneo en dispositivo (por ejemplo, paquetes de OCR o pipelines de terceros), porque el autor no publica esas mediciones.

## Limitaciones y advertencias

- No son modelos de lenguaje: no existe generacion de texto, razonamiento, codigo ni capacidades multilingues; cualquier uso fuera de restauracion de imagen es invalido.
- La licencia es `mixed-permissive`: cada archivo hereda la licencia de su proyecto de origen (MIT o BSD-3-Clause) y conviene revisar `LICENSES/` antes de un uso comercial; BSD-3-Clause exige mantener el aviso de copyright y la clausula de no endoso.
- Los modelos estan restringidos a Core ML en fp16 y a iOS 17 o superior; no hay pesos en safetensors, GGUF ni PyTorch en este repositorio, lo que impide su uso directo en servidores Linux con GPU.
- Las entradas son de tamano fijo por modelo: no admiten imagenes completas sin teselado, y el teselado con solapes puede introducir costuras si se usa fuera del pipeline previsto.
- En DocRes la estimacion de fondo se simplifica (media resolucion, pseudo-mediana separable y normalizacion fija) para que las teselas vecinas coincidan; el resultado es equivalente en la practica, pero no identico bit a bit al original.
- En UVDoc el remuestreo final se hace fuera de Core ML y los muestreos fuera de la foto repiten el borde, en lugar de la interpolacion bilineal del original.
- No se declaran sesgos, tasas de alucinacion ni evaluaciones en dominios distintos al de documentos; el comportamiento en imagenes no documentales no esta caracterizado.
- La ficha del repositorio no incluye conteo de parametros, latencias, consumo de memoria ni requisitos minimos de dispositivo: cualquier planificacion de produccion debe medirse en el dispositivo objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el soporte y mantenimiento dependen de un unico autor y de una aplicacion propietaria asociada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/taipham1803/rustpdf-models
- Textos de licencias: https://huggingface.co/taipham1803/rustpdf-models/tree/main/LICENSES
- Espejo de los modelos (release `models-v2`): https://github.com/taipham1803/rustpdf-releases/releases/tag/models-v2
- NAFNet: https://github.com/megvii-research/NAFNet
- DocShadow-SD7K: https://github.com/CXH-Research/DocShadow-SD7K
- DocRes: https://github.com/ZZZHANG-jx/DocRes
- Restormer: https://github.com/swz30/Restormer
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- UVDoc: https://github.com/tanguymagne/UVDoc
- KAIR (FFDNet): https://github.com/cszn/KAIR
- BasicSR: https://github.com/XPixelGroup/BasicSR
