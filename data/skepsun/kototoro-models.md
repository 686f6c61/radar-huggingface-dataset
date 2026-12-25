# Skepsun/kototoro-models

## Resumen

`Skepsun/kototoro-models` no es un modelo generativo unico, sino un repositorio espejo que agrupa copias sin modificar de archivos de modelos que la aplicacion Kototoro descarga y que faltaban en Hugging Face. El repositorio lo mantiene el usuario Skepsun y contiene seis carpetas con modelos de dos familias distintas: reconocedores OCR PP-OCRv5 en formato ONNX (latin, coreano y thai) y modelos de superresolucion de imagen en formato NCNN (RealCUGAN 2x conservative y Real-ESRGAN x4plus anime / animevideo v3).

La relevancia practica es acotada: sirve para que la app Kototoro (orientada a traduccion de manga y procesamiento de imagen) tenga disponibles sus dependencias en un unico lugar. No aporta pesos originales ni entrenamiento propio; cada carpeta conserva la licencia de su fuente (Apache-2.0 para PP-OCRv5, MIT para RealCUGAN, BSD-3-Clause y MIT para Real-ESRGAN). El tamano total del repositorio es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (mezcla de reconocedores OCR PP-OCRv5 y redes de superresolucion NCNN) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos no generativos de texto) |
| Tipos de cuantizacion | No disponible; se distribuyen en ONNX (OCR) y NCNN (superresolucion) |
| Idiomas soportados | Latin, coreano y thai (solo en los reconocedores OCR); el resto de modelos no procesa texto |
| Licencia | `other` en el repo; cada subcarpeta mantiene su licencia fuente: Apache-2.0, MIT, BSD-3-Clause y MIT |
| Formato de pesos | ONNX (`.onnx`) y NCNN (`.param` + `.bin` / `package.zip`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los reconocedores PP-OCRv5 mobile (`latin_ppocrv5_mobile_rec_onnx`, `korean_ppocrv5_mobile_rec_onnx`, `thai_ppocrv5_mobile_rec_onnx`) son conversiones a ONNX de los modelos de reconocimiento de PaddleOCR, tomadas del proyecto `hgmzhn/manga-translator-ui` en ModelScope. Se acompanan de diccionarios de caracteres (`ppocrv5_latin_dict.txt`, `ppocrv5_korean_dict.txt`, `ppocrv5_thai_dict.txt`) necesarios para la decodificacion del texto reconocido.

Los modelos de superresolucion son paquetes NCNN: `realcugan_ncnn_2x_conservative` (ficheros `up2x-conservative.param` y `.bin`, pesos de bilibili/ailab) y dos paquetes `package.zip` de Real-ESRGAN (`realesrgan_ncnn_x4plus_anime` y `realesrgan_ncnn_animevideov3_x2`), distribuidos como binarios Vulkan/NCNN. La model card incluye los hashes SHA-256 de todos los ficheros para verificacion de integridad, y copias de las licencias fuente en `LICENSES/`.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de texto en alfabeto latino, coreano y thai mediante los modelos PP-OCRv5 mobile en ONNX.
- Salida de transcripciones de texto a partir de recortes de imagen, pensada para integrarse con un traductor posterior (de ahi la etiqueta `translation`).
- Superresolucion de imagen x2 con RealCUGAN 2x conservative, orientada a escalado conservador sin artefactos.
- Superresolucion x4 con Real-ESRGAN x4plus anime, disenado para ilustracion y arte anime.
- Escalado x2 de video/animacion con Real-ESRGAN animevideo v3.
- Ejecucion en ONNX Runtime y NCNN/Vulkan (CPU y GPU), aptos para dispositivos con recursos limitados.
- Verificacion de integridad mediante SHA-256 publicado en la model card.
- No incluye generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Traduccion de manga y comic: los PP-OCRv5 latin/coreano/thai extraen el texto de los bocadillos y lo entregan a un traductor; la superresolucion de Real-ESRGAN anime x4 limpia y agranda las ilustraciones antes de recomponerlas.
- Digitalizacion de texto coreano o thai en imagenes: reconocimiento offline en aplicaciones de escritorio o moviles con ONNX Runtime, sin dependencias de nube.
- Mejora de calidad de capturas o fotogramas de anime: el paquete animevideo v3 escala video x2 con el backend NCNN Vulkan, aprovechable en GPUs modestas.
- Preprocesado para OCR de baja resolucion: aplicar Real-CUGAN 2x conservative antes de pasar por un reconocedor OCR para aumentar la tasa de acierto en texto pequeno.
- Aplicaciones offline de lectura de manga: Kototoro descarga directamente estos ficheros del repo para funcionar sin conexion a internet.
- Integracion en pipelines de extraccion de subtitulos o transcripcion de scans: OCR + diccionario de caracteres + traduccion como etapas encadenadas.
- Evaluacion de modelos OCR multilingues en entornos sin GPU: los modelos PP-OCRv5 mobile estan pensados para inferencia ligera en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los modelos PP-OCRv5 mobile y los paquetes NCNN de superresolucion estan disenados para ejecutarse en CPU y GPUs de gama baja, con un consumo previsiblemente inferior a 1-2 GB.
- GPU recomendadas: cualquier GPU compatible con Vulkan para los paquetes NCNN; los modelos ONNX funcionan en CPU o GPU via ONNX Runtime.
- GPU de consumo: si, cabe con holgura en cualquier GPU consumer (RTX 4090, RTX 3060, iGPU con Vulkan).
- Opciones de despliegue: ONNX Runtime, NCNN (con backend Vulkan, incluyendo `realcugan-ncnn-vulkan` y `realesrgan-ncnn-vulkan`) y el propio cliente Kototoro.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| `Skepsun/kototoro-models` | OCR + superresolucion | No disponible | No aplica | Licencias variadas por carpeta (Apache-2.0, MIT, BSD-3-Clause) | ONNX + NCNN |
| PP-OCRv5 mobile (PaddleOCR) | Reconocimiento OCR | No disponible | No aplica | Apache-2.0 | Paddle / ONNX |
| Real-ESRGAN (xinntao) | Superresolucion | No disponible | No aplica | BSD-3-Clause | PyTorch / NCNN |
| Real-CUGAN (bilibili/ailab) | Superresolucion anime | No disponible | No aplica | MIT | PyTorch / NCNN |

Cabe destacar que este repositorio es solo un espejo de esos modelos, por lo que las diferencias relevantes respecto a sus fuentes son meramente de empaquetado y disponibilidad, no de rendimiento.

## Limitaciones y advertencias

- No es un modelo original: las copias se mantienen sin modificar y la responsabilidad legal recae en los autores de cada carpeta segun `LICENSES/`.
- La licencia del repositorio figura como `other`; no existe una licencia unica que cubra todos los ficheros, por lo que hay que revisar la licencia individual antes de uso comercial.
- Los reconocedores OCR cubren solo latin, coreano y thai; no hay reconocedores para espanol especifico, chino, japones ni otros alfabetos.
- No se publican metricas de precision, benchmarks ni tamanos de modelo.
- El repositorio no incluye codigo de inferencia ni instrucciones de uso en la model card; el consumidor debe integrarlos con ONNX Runtime o NCNN.
- Existen modelos duplicados en tamano de fichero (`package.zip` de los dos paquetes Real-ESRGAN comparten el mismo SHA-256 segun los hashes publicados, lo que puede indicar contenido equivalente o un error en la card), por lo que conviene verificar su contenido antes de usarlos.
- No dispone de documentacion sobre sesgos ni alucinaciones por tratarse de modelos no generativos; el riesgo principal es de precision OCR en imagenes degradadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Skepsun/kototoro-models
- Proyecto Kototoro: https://github.com/Kototoro-app/Kototoro
- RealCUGAN ncnn: https://github.com/nihui/realcugan-ncnn-vulkan
- RealCUGAN pesos: https://github.com/bilibili/ailab
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Modelos originales en ModelScope: https://www.modelscope.cn/models/hgmzhn/manga-translator-ui
