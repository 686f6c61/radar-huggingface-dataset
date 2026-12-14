# strangelab/BSRGAN-x2-stable-diffusion.cpp-GGUF

## Resumen

BSRGAN-x2-stable-diffusion.cpp-GGUF es una conversión a formato GGUF del modelo de superresolución BSRGAN x2 (originalmente publicado por kadirnar como BSRGANx2), empaquetada específicamente para su uso con stable-diffusion.cpp (sd-cli). El modelo realiza un escalado 2x de imágenes, con especial énfasis en la restauración de fotografías JPEG comprimidas, y está diseñado para ejecutarse de forma local y autónoma sin necesidad de un pipeline de difusión completo.

La relevancia de esta conversión radica en que tanto el checkpoint PTH original como una conversión GGUF estándar fallaban al cargarse en sd-cli (registraban un error pero guardaban el archivo sin aumentar las dimensiones). Esta versión mapea los 700 tensores a nombres reconocidos por la aplicación, consiguiendo que el modelo cargue correctamente y produzca una salida de 256x256 a partir de una entrada de 128x128.

Con 16.661.059 parámetros y un archivo F16 de 33,4 MB, el modelo es extremadamente ligero y está pensado para ejecutarse en hardware de consumo, incluyendo Apple Silicon con Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BSRGAN (red de superresolución basada en ESRGAN, según tags del repositorio) |
| Parametros totales | 16.661.059 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | F16 (GGUF); otros tipos no disponibles |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (stable-diffusion.cpp) |

## Arquitectura y entrenamiento

El modelo base es BSRGANx2, un modelo de superresolución de imágenes de la familia BSRGAN/ESRGAN, orientado a la restauración de imágenes degradadas (especialmente comprimidas en JPEG) y al escalado 2x. La información disponible no detalla la arquitectura interna concreta (número de bloques residuales, mecanismos de atención, etc.), pero los tags del repositorio lo clasifican como ESRGAN/BSRGAN.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si se empleó algún tipo de ajuste fino adicional. La conversión a GGUF realizada por strangelab no modifica los pesos, sino que reorganiza el mapeo de los 700 tensores para que sd-cli los reconozca. El modelo fue evaluado en Apple M4 con backend Metal usando sd-cli master-1247-bb5af6a.

## Capacidades

- Superresolución de imágenes 2x (duplica ancho y alto).
- Restauración de fotografías JPEG comprimidas, con mejora de artefactos de compresión.
- Procesamiento de imágenes limpias (sin compresión) con reconstrucción fiel.
- Ejecución autónoma en sd-cli sin necesidad de pipeline de difusión.
- Soporte de tiling para imágenes grandes (probado con una entrada de 256 píxeles).
- Procesamiento local en hardware de consumo (probado en Apple M4 con Metal).
- No dispone de capacidades de texto, tool calling, agentes ni multilingüismo (es un modelo de imagen).

## Casos de uso

- Restauración de archivos fotográficos comprimidos: el modelo logra una SSIM mediana de 0,7423 en entradas JPEG, superando a 2xPSNR en 19 de 24 fotos comprimidas, lo que lo hace adecuado para recuperar calidad en colecciones de imágenes con compresión agresiva.
- Escalado 2x de miniaturas y avatares: con un archivo de 33,4 MB y ejecución local, puede integrarse en aplicaciones de escritorio o móviles para ampliar imágenes pequeñas antes de mostrarlas en pantalla.
- Preparación de imágenes para impresión o visualización en alta resolución: duplica las dimensiones de fotografías de baja resolución de forma local, sin enviar datos a servicios en la nube.
- Integración en pipelines de procesamiento por lotes: al ejecutarse en sd-cli de forma autónoma, puede encadenarse en scripts para procesar directorios completos de imágenes.
- Restauración de capturas de pantalla y documentos escaneados: aunque el modelo puede inventar textura, su rendimiento en SSIM sobre JPEG lo hace útil como primer paso de mejora, con verificación posterior de detalles pequeños.
- Prototipado y pruebas en hardware de consumo: su reducido tamaño permite ejecutarlo en Apple Silicon (M4 con Metal) y GPUs modestas, facilitando experimentos de superresolución sin infraestructura dedicada.
- Comparación y selección de upscalers: el repositorio incluye benchmarks frente a 2xPSNR, 2x-ESRGAN, StarSample V2 y Lanczos, lo que permite evaluar qué método conviene según el tipo de entrada (JPEG o limpia).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 24 recortes centrales del dataset Kodak, en dos condiciones (JPEG y limpia), ejecutados en Apple M4 Metal con sd-cli master-1247-bb5af6a. Las métricas son medianas en RGB; valores más altos indican mayor fidelidad respecto al original.

| Metodo | JPEG PSNR (dB) | JPEG SSIM | Clean PSNR (dB) | Clean SSIM |
|---|---:|---:|---:|---:|
| BSRGAN x2 F16 | 26,93 | 0,7423 | 27,76 | 0,8114 |
| 2xPSNR | 26,55 | 0,7255 | 30,12 | 0,8958 |
| 2x-ESRGAN | 26,57 | 0,7197 | 30,02 | 0,8788 |
| 2x StarSample V2 | 26,40 | 0,7159 | 28,96 | 0,8565 |
| Lanczos | 27,01 | 0,7233 | 29,51 | 0,8676 |
| FFmpeg deblock + Lanczos | 27,01 | 0,7222 | no disponible | no disponible |

Métricas adicionales declaradas:

| Metrica | Valor |
|---|---:|
| Tamano del archivo F16 GGUF (MB) | 33,4 |
| Entradas controladas comparadas con el modelo original | 48 |
| Mayor MAE por imagen frente a PyTorch (niveles de 8 bits) | 0,0314 |
| MAE de tiling por defecto frente a PyTorch (entrada mariposa de 256 px) | 0,0829 |
| Recortes comprimidos con SSIM superior a 2xPSNR (de 24) | 19 |
| Recortes limpios con SSIM superior a 2xPSNR (de 24) | 0 |

## Requisitos de hardware

- VRAM estimada: muy baja; el archivo F16 ocupa 33,4 MB, por lo que la inferencia cabe en cualquier GPU con unos pocos cientos de MB libres, dependiendo de la resolución de la imagen y del uso de tiling.
- GPU recomendadas: no se especifican modelos concretos; el autor probó en Apple M4 con backend Metal.
- Cabe en GPU de consumo: sí, con margen amplio, dado el reducido tamaño del modelo.
- Opciones de despliegue: stable-diffusion.cpp (sd-cli), en concreto la build master-1247-bb5af6a o posterior; no se mencionan otras opciones de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (JPEG SSIM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BSRGAN x2 F16 (este) | 16.661.059 | no aplica | 0,7423 | apache-2.0 | GGUF en HF |
| 2xPSNR | no disponible | no aplica | 0,7255 | no disponible | incluido en benchmark |
| 2x-ESRGAN | no disponible | no aplica | 0,7197 | no disponible | incluido en benchmark |
| 2x StarSample V2 | no disponible | no aplica | 0,7159 | no disponible | incluido en benchmark |
| Lanczos (clásico) | no aplica | no aplica | 0,7233 | no aplica | algoritmo estándar |

En entradas JPEG, BSRGAN x2 obtiene la mayor SSIM mediana (0,7423) frente a los demás métodos comparados. En entradas limpias, 2xPSNR y 2x-ESRGAN superan a BSRGAN x2 en PSNR y SSIM. Lanczos obtiene un PSNR ligeramente superior en JPEG (27,01 frente a 26,93), pero menor SSIM.

## Limitaciones y advertencias

- La superresolución puede inventar textura; se recomienda verificar letras pequeñas, rostros y otros detalles contra la imagen de entrada.
- El modelo está optimizado para entradas JPEG comprimidas; en entradas limpias, 2xPSNR y 2x-ESRGAN ofrecen mejor reconstrucción.
- Las métricas PSNR y SSIM no miden la preferencia del espectador.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- La conversión está pensada para sd-cli; el checkpoint PTH original y una conversión GGUF estándar fallaban al cargarse en la build probada.
- No se dispone de información sobre sesgos, idiomas ni restricciones adicionales de uso comercial más allá de la licencia apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- No se especifican otros tipos de cuantización aparte de F16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/BSRGAN-x2-stable-diffusion.cpp-GGUF
- Modelo base: https://huggingface.co/kadirnar/BSRGANx2
- Benchmark y detalles de conversión: https://huggingface.co/strangelab/BSRGAN-x2-stable-diffusion.cpp-GGUF/blob/main/benchmark.json
- stable-diffusion.cpp (release probada): https://github.com/leejet/stable-diffusion.cpp/releases/tag/master-1247-bb5af6a
- GGUF alternativos de upscalers: https://huggingface.co/wbruna/upscalers-sdcpp-gguf
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
