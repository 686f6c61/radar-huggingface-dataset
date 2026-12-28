# strangelab/BSRGAN-x2-stable-diffusion.cpp-GGUF

## Resumen

BSRGAN-x2-stable-diffusion.cpp-GGUF es una conversión al formato GGUF del modelo de superresolución BSRGAN x2 (kadirnar/BSRGANx2), empaquetada por el usuario strangelab para que funcione de forma nativa en stable-diffusion.cpp (sd-cli). El modelo duplica la anchura y la altura de fotografías pequeñas, con especial énfasis en la restauración de imágenes JPEG comprimidas. Su relevancia práctica es inmediata: la conversión mapea las 700 tensores del checkpoint original a nombres que la aplicación reconoce, mientras que el checkpoint original en formato PTH y una conversión GGUF estándar fallaban al cargar en la compilación de referencia. El resultado es un archivo F16 de 33,4 MB, ligero, ejecutable en local sin dependencias de PyTorch y apto para Mac Apple Silicon con Metal.

El modelo cuenta con 16.661.059 parámetros y resuelve un problema doble: la pérdida de calidad típica de fotografías JPEG de baja resolución y la falta de una distribución portable del upscaler en el ecosistema de stable-diffusion.cpp. Su pipeline es image-to-image, con licencia Apache 2.0. En el conjunto Kodak de 24 cultivos centrales, obtiene la mayor SSIM mediana sobre entradas JPEG (0,7423) frente a alternativas como 2xPSNR, 2x-ESRGAN, StarSample V2, Lanczos o deblocking + Lanczos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de superresolucion derivado de BSRGAN x2) |
| Parametros totales | 16.661.059 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | GGUF F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para stable-diffusion.cpp) |

## Arquitectura y entrenamiento

Este repositorio es una cuantizacion y conversion a GGUF del modelo kadirnar/BSRGANx2; no se ha entrenado desde cero. BSRGAN (de la familia de modelos basados en ESRGAN) es una red de superresolucion de factor 2x que aprende a reconstruir detalle en imagenes comprimidas o degradadas, manteniendo 700 tensores y 16,66 millones de parametros en el checkpoint convertido. La innovacion tecnica relevante de esta version no esta en la red, sino en la conversion: el archivo GGUF mapea los 700 tensores a los nombres exactos que espera sd-cli, algo que ni el alt checkpoint original ni una conversion estandar lograban (ambos registraban un error y devolvian una imagen de igual resolucion que la entrada).

No se dispone de informacion sobre datos de entrenamiento originales del modelo BSRGAN subyacente (numero de tokens, composicion del dataset, uso de RLHF) en la documentacion proporcionada. La evaluacion publicada por el autor usa 24 cultivos centrales de imagenes Kodak en dos condiciones (JPEG y limpia) y se ejecuta sobre Apple M4 con Metal, sd-cli master-1247-bb5af6a.

## Capacidades

- Superresolucion 2x de imagenes: duplica la anchura y la altura de la imagen de entrada.
- Restauracion de fotografias JPEG: optimizada para entradas con compresion, donde obtiene la mayor SSIM mediana de la comparativa.
- Mejora de detalle en imagenes limpias (reconstruccion controlada).
- Soporte de tileado: permite procesar imagenes grandes por teselas; se publica un error medio absoluto de 0,0829 niveles de 8 bits frente a PyTorch en un test con una mariposa de 256 pixeles.
- Ejecucion autonoma en sd-cli sin depender de PyTorch; requiere solo el upscaler y la aplicacion.
- Compatibilidad con Apple Silicon (Metal) segun la evaluacion del autor.
- No tiene capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Restauracion de archivo fotografico: para digitalizaciones pequeñas o antiguas con compresion JPEG, el modelo duplica la resolucion y la SSIM mediana sobre JPEG (0,7423) supera a 2xPSNR, 2x-ESRGAN, StarSample V2 y Lanczos en el conjunto Kodak evaluado.
- Preparatie de miniaturas para ecommerce o prensa: subir imagenes de 128x128 a 256x256 en local con un archivo de 33,4 MB y sin GPU dedicada, en un Apple M4 con Metal.
- Preprocesado antes de modelos generativos: ampliar una imagen de referencia de baja resolucion a una resolucion mayor antes de pasarla a un pipeline de img2img.
- Limpieza de capturas JPEG en aplicaciones de escritorio: integrar sd-cli en un flujo local de retoque donde el usuario introduce una imagen comprimida y recibe una version de doble tamano; el modelo es el de mayor SSIM mediana en JPEG de la comparativa.
- Procesado por lotes de documentos escaneados o fotografiados: el soporte de tiling y el bajo footprint del archivo permiten ampliar paginas o fotos pequenas en un servidor modesto.
- Evaluacion comparativa de upscalers: usar este GGUF como referencia para contrastar la calidad de reconstruccion con alternativas como 2xPSNR, 2x-ESRGAN o StarSample V2 antes de fijar uno en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 24 cultivos centrales de Kodak en dos condiciones (JPEG y limpia), en Apple M4 con Metal, sd-cli master-1247-bb5af6a. Son medianas RGB. Mayor valor indica mayor acuerdo con el original; no miden preferencia del observador.

### Comparativa de metodos 2x

| Metodo | JPEG PSNR (dB) | JPEG SSIM | Clean PSNR (dB) | Clean SSIM |
|---|---:|---:|---:|---:|
| BSRGAN x2 F16 (este modelo) | 26,93 | 0,7423 | 27,76 | 0,8114 |
| 2xPSNR | 26,55 | 0,7255 | 30,12 | 0,8958 |
| 2x-ESRGAN | 26,57 | 0,7197 | 30,02 | 0,8788 |
| 2x StarSample V2 | 26,40 | 0,7159 | 28,96 | 0,8565 |
| Lanczos | 27,01 | 0,7233 | 29,51 | 0,8676 |
| FFmpeg deblock + Lanczos | 27,01 | 0,7222 | no disponible | no disponible |

### Metricas de control y fidelidad a PyTorch

| Metrica | Valor |
|---|---:|
| Tamano del archivo F16 GGUF (MB) | 33,4 |
| Entradas controladas comparadas con el modelo original | 48 |
| Mayor MAE por imagen frente a PyTorch (niveles de 8 bits) | 0,0314 |
| MAE de tiling por defecto frente a PyTorch en una mariposa de 256 px | 0,0829 |
| Cultivos comprimidos con mayor SSIM que 2xPSNR (de 24) | 19 |
| Cultivos limpios con mayor SSIM que 2xPSNR (de 24) | 0 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del archivo F16 (33,4 MB) y la arquitectura, la inferencia cabe en memoria compartida de Apple Silicon o en una GPU consumer modesta.
- Ejecucion verificada por el autor en Apple M4 con Metal (sd-cli master-1247-bb5af6a).
- GPU recomendadas: no disponibles; el modelo es lo bastante pequeno para cualquier GPU consumer con soporte de Metal o Vulkan en stable-diffusion.cpp.
- Opciones de despliegue: stable-diffusion.cpp (sd-cli), a traves del formato GGUF; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo / metodo | Factor | Contexto | Rendimiento (SSIM JPEG / limpia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BSRGAN x2 F16 (este) | 2x | no aplica | 0,7423 / 0,8114 | apache-2.0 | GGUF en HF |
| 2xPSNR | 2x | no aplica | 0,7255 / 0,8958 | no disponible | mencionado en la comparativa |
| 2x-ESRGAN | 2x | no aplica | 0,7197 / 0,8788 | no disponible | mencionado en la comparativa |
| 2x StarSample V2 | 2x | no aplica | 0,7159 / 0,8565 | no disponible | mencionado en la comparativa |
| Lanczos (algoritmo clasico) | 2x | no aplica | 0,7233 / 0,8676 | no aplica | en ffmpeg |

Conclusiones de la comparativa publicada por el autor: BSRGAN x2 es el mejor en SSIM mediana sobre entradas JPEG y el peor en entradas limpias (2xPSNR lo supera ahi con 0,8958 frente a 0,8114). FFmpeg deblock + Lanczos obtiene un PSNR ligeramente superior en JPEG (27,01 dB frente a 26,93 dB), pero peor SSIM.

## Limitaciones y advertencias

- Superresolucion puede inventar textura: el autor recomienda comprobar letras pequenas, caras y detalles finos contra la entrada.
- En entradas limpias el modelo no supera a 2xPSNR ni a 2x-ESRGAN en PSNR ni en SSIM; usarlo para imagenes sin compresion puede degradar la fidelidad.
- El autor advierte que, en la compilacion de referencia, tanto el checkpoint original en PTH como una conversion GGUF estandar registraban un error y guardaban un archivo sin aumentar las dimensiones, saliendo con exito; solo esta conversion mapea los 700 tensores correctamente. Verificar siempre las dimensiones de salida.
- Las metricas son medianas RGB sobre 24 cultivos y no miden preferencia subjetiva del observador.
- No hay informacion sobre sesgos, idiomas ni datos de entrenamiento del modelo base en la documentacion disponible.
- Licencia apache-2.0 permite uso comercial con atribucion, pero el modelo base (kadirnar/BSRGANx2) deberia revisarse por si tiene condiciones adicionales; no consta informacion al respecto.
- El repo aparece con tamano 0.0 GB en los metadatos del Hub, dato inconsistente con el archivo de 33,4 MB; validar la descarga real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/BSRGAN-x2-stable-diffusion.cpp-GGUF
- Modelo base: https://huggingface.co/kadirnar/BSRGANx2
- Datos de benchmark: https://huggingface.co/strangelab/BSRGAN-x2-stable-diffusion.cpp-GGUF/blob/main/benchmark.json
- Alternativas GGUF: https://huggingface.co/wbruna/upscalers-sdcpp-gguf
- stable-diffusion.cpp (compilacion evaluada): https://github.com/leejet/stable-diffusion.cpp/releases/tag/master-1247-bb5af6a
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
