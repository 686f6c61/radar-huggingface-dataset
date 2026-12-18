# strangelab/NAFNet-Compact-Darktable

## Resumen

NAFNet-Compact-Darktable es un modelo de eliminación de ruido (denoising) de imágenes RGB en formato ONNX/FP16 desarrollado por el usuario strangelab, pensado para integrarse en el editor de fotografía open source darktable (versión 5.6.2) y en la aplicación web FilmLab. Se trata de una versión compacta de la arquitectura NAFNet (Nonlinear Activation Free Network para restauración de imágenes) que reduce a la mitad el tamaño del paquete respecto al modelo de referencia de darktable: 54,04 MB frente a 108,41 MB, manteniendo una salida prácticamente idéntica (diferencia máxima de 0,053 niveles de 8 bits antes del redondeo en 18 recortes de prueba).

El modelo resuelve la eliminación de ruido fotográfico en el flujo de revelado raw después del demosaicing, tanto en escritorio (darktable con ONNX Runtime sobre CPU Apple Silicon) como en navegador (FilmLab con ONNX Runtime Web sobre WebGPU o WASM). Su relevancia radica en que permite denoising neuronal offline en el navegador con un paquete ligero y sin dependencia de servidores, algo poco habitual en el ecosistema de edición fotográfica open source. El repositorio ocupa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (Nonlinear Activation Free Network) para restauracion de imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-image) |
| Tipos de cuantizacion | FP16 (pesos almacenados en FP16, expandidos a FP32 en inferencia) |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado como `.dtmodel` para darktable y archivado para FilmLab) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura NAFNet, una red de restauración de imágenes que elimina las funciones de activación no lineales tradicionales (ReLU, GELU) en favor de bloques con normalización y puertas simples, lo que reduce coste computacional manteniendo capacidad de representación. En esta variante "Compact" los tensores grandes de pesos se almacenan en FP16 y se expanden a FP32 durante la inferencia, lo que explica la reducción de tamaño del paquete (54,04 MB frente a 108,41 MB del modelo stock) sin penalización medible en tiempo de proceso: ambos tardan aproximadamente 1,42 segundos por recorte de 512 × 512 en CPU Apple Silicon.

No se dispone de información sobre el conjunto de entrenamiento, el número de tokens o imágenes, la composición del dataset ni si hubo técnicas de ajuste fino específicas. El autor indica que el modelo se ha validado frente al NAFNet de referencia de darktable usando el importador oficial de darktable 5.6.2 y su denoiser RGB por tiles con ONNX Runtime, obteniendo diferencias máximas de 0,053 niveles de 8 bits en 15 pares con ruido de cámara PolyU y tres controles limpios, y de 0,049 niveles en un recorte de 1.152 × 1.152 procesado en cuatro tiles. Se trata de una destilación o compresión de pesos del modelo original, no de un entrenamiento desde cero documentado.

## Capacidades

- Eliminación de ruido RGB en fotografías, orientada a imágenes con ruido de cámara (dataset PolyU Real-World Noisy Images).
- Procesamiento por tiles: soporta recortes de 512 × 512 y composiciones mayores (probado con 1.152 × 1.152 en cuatro tiles).
- Integración nativa en darktable 5.6.2 como tarea "denoise" tras el demosaicing, dentro del módulo Neural Restore.
- Integración en FilmLab (aplicación web) mediante ONNX Runtime Web, con ejecución en WebGPU o CPU WASM.
- Funcionamiento offline en navegador una vez cacheado el modelo y el runtime.
- Control de intensidad configurable: en FilmLab se recomienda empezar al 50 % de fuerza; el autor reporta mejora de PSNR en 9 de 10 escenas al 50 % y en 7 de 10 al 100 %.
- No soporta tool calling, agentes, razonamiento multilingüe ni capacidades de texto: es exclusivamente un modelo image-to-image.

## Casos de uso

- Revelado raw en darktable: el modelo se importa como archivo `.dtmodel` desde Preferencias → AI y se selecciona como modelo activo para la tarea denoise; se aplica en Neural Restore → denoise después del demosaicing, sustituyendo al NAFNet stock con la mitad de espacio en disco y el mismo tiempo de proceso (≈1,42 s por recorte de 512 × 512).
- Denoising offline en navegador con FilmLab: el usuario abre Detail → AI denoise, el paquete se descarga y cachea en la primera conexión, y a partir de ahí el procesamiento funciona sin red; útil para flujos de edición en portátiles o entornos sin conexión.
- Procesamiento por lotes en estaciones de trabajo con CPU Apple Silicon: al no requerir GPU dedicada y mantener ~1,42 s por tile de 512 × 512, es adecuado para lotes moderados de fotografías en equipos Mac.
- Edición fotográfica en dispositivos con GPU integrada vía WebGPU: en Chrome sobre Apple M4 el tiempo mediano por recorte cálido es de 1,58 s, lo que permite denoising interactivo con previsualización razonable.
- Pipeline de restauración de imágenes en aplicaciones web propias: el archivado contiene `model.onnx` extraíble, por lo que puede integrarse en cualquier frontend que use ONNX Runtime Web sin depender de la interfaz de FilmLab.
- Comparación y validación de algoritmos de denoising: al estar empaquetado y ser reproducible (el autor verificó píxeles idénticos tras recarga sin red en CPU), sirve como referencia ligera en pruebas de calidad frente a NIND o non-local means de OpenCV.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el repositorio, `verified: false`):

| Metrica | Valor |
|---|---|
| Tamano del paquete compacto | 54,04 MB |
| Tamano del paquete de referencia | 108,41 MB |
| Diferencia maxima absoluta frente al stock (niveles 8-bit, antes de redondeo) | 0,053 |
| Tiempo mediano por recorte calido en FilmLab WebGPU (s) | 1,58 |
| Tiempo mediano por recorte calido en FilmLab CPU WASM (s) | 6,59 |
| Escenas con mejora de RGB PSNR al 50 % de fuerza | 9 de 10 |
| Escenas con mejora de RGB PSNR al 100 % de fuerza | 7 de 10 |
| PSNR medio antes del denoising | 34,90 dB |
| PSNR medio al 50 % de fuerza | 35,70 dB |
| PSNR medio al 75 % de fuerza | 35,65 dB |
| PSNR medio al 100 % de fuerza | 35,34 dB |
| PSNR medio del NAFNet stock en 15 pares PolyU | 38,09 dB |
| PSNR medio de NIND por defecto | 37,07 dB |
| PSNR medio de OpenCV non-local means | 38,05 dB |
| Tiempo por recorte 512 × 512 en darktable (CPU Apple Silicon) | ≈1,42 s (igual que el stock) |
| Tiempo en imagen de 1.152 × 1.152 en cuatro tiles | ≈6 s |

Las pruebas de darktable se realizaron con darktable 5.6.2 sobre CPU Apple Silicon; las de FilmLab con Chrome 158/159 en un Mac con Apple M4, excluyendo la primera llamada de cada backend y sin contar decodificación de archivo ni exportación.

## Requisitos de hardware

- VRAM estimada: no aplica en el flujo principal; el modelo corre en CPU (darktable con ONNX Runtime sobre Apple Silicon) o en WebGPU/CPU WASM en navegador. El paquete ocupa 54,04 MB en disco y los tensores se expanden a FP32 en inferencia, por lo que la huella en memoria es del orden de decenas de MB adicionales, no disponible con precisión.
- GPU recomendadas: no se documentan GPU discretas; el autor solo reporta mediciones en Apple M4 con WebGPU y CPU Apple Silicon. No hay datos para A100, H100 ni RTX 4090 porque el caso de uso no las requiere.
- Cabe en GPU de consumo: sí, en cualquier GPU con soporte WebGPU en navegador (probado en Apple M4); en darktable se ejecuta en CPU sin GPU.
- Opciones de despliegue: darktable 5.6.2 (importación de `.dtmodel` vía Preferencias → AI), FilmLab en navegador con ONNX Runtime Web, y cualquier aplicación que cargue el `model.onnx` incluido en el archivo con ONNX Runtime.
- Latencia y throughput: ≈1,42 s por recorte de 512 × 512 en darktable sobre CPU Apple Silicon; 1,58 s medianos por recorte cálido en FilmLab WebGPU y 6,59 s en CPU WASM (Chrome 158, Apple M4); ≈6 s para una imagen de 1.152 × 1.152 en cuatro tiles.

## Comparativa con modelos similares

| Modelo | Tamano del paquete | Tiempo por 512 × 512 (CPU Apple Silicon) | Diferencia frente a stock | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAFNet-Compact-Darktable | 54,04 MB | ≈1,42 s | 0,053 niveles 8-bit max | MIT | Hugging Face (strangelab) |
| NAFNet stock de darktable 5.6.2 | 108,41 MB | ≈1,42 s | referencia | la de darktable | incluido en darktable |
| NIND (denoiser por defecto de darktable) | no disponible | no disponible | PSNR medio 37,07 dB en 15 pares PolyU | la de darktable | incluido en darktable |
| OpenCV non-local means | no disponible | no disponible | PSNR medio 38,05 dB en 15 pares PolyU | Apache 2.0 (OpenCV) | libreria OpenCV |

El modelo compacto iguala en calidad al NAFNet stock (diferencia máxima de 0,053 niveles de 8 bits) con la mitad de tamaño y el mismo tiempo de proceso, y supera en PSNR medio al denoiser NIND por defecto de darktable (38,09 dB frente a 37,07 dB en los 15 pares PolyU medidos por el autor).

## Limitaciones y advertencias

- Modelo especializado exclusivamente en denoising RGB tras demosaicing; no debe usarse para datos raw de sensor (para eso darktable ofrece la tarea raw denoise).
- El autor recomienda 50 % de fuerza en FilmLab: al 100 % solo 7 de 10 escenas mejoran en PSNR, y el PSNR medio baja de 35,70 dB (50 %) a 35,34 dB (100 %), por lo que el exceso de fuerza puede degradar detalle fino.
- En navegador, el modo offline requiere ejecutar AI denoise una vez con conexión antes de desconectarse; el runtime de ONNX se cachea por separado del modelo y un borrado selectivo de caché HTTP puede dejar el modelo pero eliminar el runtime.
- Las mediciones de rendimiento son del autor en un único Mac con Apple M4 y Chrome 158/159; no hay datos de latencia en otras plataformas ni en GPU discretas.
- No se documenta el dataset de entrenamiento ni el proceso de compresión, por lo que no es posible evaluar sesgos heredados del modelo original ni el impacto de la cuantización a FP16 en dominios distintos al ruido de cámara PolyU.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías sobre resultados en imágenes fuera de la distribución de prueba.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta y los resultados de benchmarks están marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/NAFNet-Compact-Darktable
- Archivo del modelo para darktable: https://huggingface.co/strangelab/NAFNet-Compact-Darktable/resolve/main/denoise-nafnet-compact.dtmodel
- Datos de benchmark: https://huggingface.co/strangelab/NAFNet-Compact-Darktable/blob/main/benchmark.json
- FilmLab: https://dwnickerson.github.io/FilmLab/
- Loader de ONNX Runtime Web en FilmLab: https://github.com/dwnickerson/FilmLab/blob/97164c7412508c8c2801e750a350851d714a7666/js/ai.js#L54-L99
- Blend de FilmLab: https://github.com/dwnickerson/FilmLab/blob/97164c7412508c8c2801e750a350851d714a7666/js/main.js#L1663-L1675
- Documentacion de importacion de IA en darktable: https://docs.darktable.org/usermanual/5.6/en/preferences-settings/ai/
- Dataset PolyU Real-World Noisy Images: https://github.com/csjunxu/PolyU-Real-World-Noisy-Images-Dataset/tree/3af0f2646b267a00446fe4b7113a15e67bc80b4e/CroppedImages
