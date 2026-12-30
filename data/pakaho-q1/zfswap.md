# Pakaho-q1/ZFSwap

## Resumen
ZFSwap es un repositorio de pesos en formato ONNX preparados para el nodo personalizado ComfyUI-ZFSwap, orientado a la sustitución de rostros (face swap) y a la restauración facial dentro de flujos de ComfyUI. Lo publica el usuario Pakaho-q1 y no es un modelo entrenado desde cero, sino una recopilación curada de checkpoints de terceros (LivePortrait, además de modelos de restauración facial de KISR2 que se descargan de forma automática) empaquetados para su uso directo en el ecosistema ComfyUI.

El uso previsto es la manipulación de vídeo e imagen mediante nodos de ComfyUI: extracción de características y de movimiento facial, generación de retratos animados y restauración de rostros con modelos de difusión. No se ha publicado información sobre arquitectura propia, parámetros, longitud de contexto, idiomas ni cuantizaciones, por lo que las fichas de especificaciones se completan con "no disponible" en todo lo que el autor no documenta.

Su relevancia es acotada y práctica: elimina la fricción de localizar y colocar manualmente los ONNX de LivePortrait (con una estructura de carpetas fija) y deja documentada la descarga de los checkpoints externos necesarios para la restauración KISR2. El repositorio ocupa 4.7 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de pesos ONNX; incluye módulos de LivePortrait y hace referencia a un modelo de difusión KISR2 externo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible para los ONNX; el checkpoint externo de restauración se denomina W4A8 (cuantización de 4 bits de pesos y 8 de activaciones) |
| Idiomas soportados | No disponibles (tarea de visión, no de texto) |
| Licencia | other |
| Formato de pesos | ONNX (LivePortrait: `live_portrait_feature_extractor.onnx`, `live_portrait_generator.onnx`, `live_portrait_motion_extractor.onnx`); safetensors para los checkpoints externos KISR2 y VAE |

## Arquitectura y entrenamiento
El repositorio no describe una arquitectura entrenada por el autor. Su contenido principal son tres ficheros ONNX de LivePortrait: un extractor de características (3.2 MB), un generador (212.0 MB) y un extractor de movimiento (107.4 MB). Estos módulos se corresponden con el pipeline de LivePortrait, que extrae puntos y parámetros de control facial de la imagen de origen, extrae el movimiento de la imagen de conducción y sintetiza el rostro animado en el generador. Al ser un espejo de pesos, no hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de ajuste.

De forma complementaria, la model card documenta que ComfyUI-ZFSwap descarga automáticamente, en el primer uso, los checkpoints de restauración facial de difusión KISR2 Flash W4A8 ConvRot (`Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot.safetensors`) y el VAE de FLUX.1 (`ae.safetensors`). No se detallan pasos de entrenamiento, innovaciones técnicas ni esquemas de muestreo, más allá del prefijo W4A8 que indica cuantización de pesos a 4 bits y activaciones a 8 bits.

## Capacidades
- Sustitución de rostros (face swap) en imagen y vídeo mediante nodos de ComfyUI.
- Animación de retratos: transferencia de movimiento facial desde una imagen o vídeo de conducción gracias a los módulos de extracción de movimiento y generación de LivePortrait.
- Extracción de características faciales y de parámetros de movimiento como etapas separadas del pipeline.
- Restauración y mejora de rostros con un modelo de difusión externo (KISR2 Flash W4A8) y el VAE de FLUX.1.
- Integración nativa en ComfyUI con una ruta de carpetas determinista (`ComfyUI/models/zfswap/`).
- Descarga automatizada de checkpoints externos desde el nodo ComfyUI-ZFSwap.
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües y modo de razonamiento: no aplica.
- Visión, audio o generación de texto: no disponibles.

## Casos de uso
- Prototipado de filtros de intercambio facial en producción audiovisual: el usuario coloca los ONNX en `ComfyUI/models/zfswap/liveportrait/` y encadena los nodos del nodo personalizado para generar clips con el rostro sustituido sin gestionar manualmente dependencias.
- Animación de retratos para contenidos de archivo: a partir de una fotografía fija y un vídeo de referencia, los módulos de extracción de movimiento y el generador producen un retrato animado, útil para digitalizar material histórico o avatares en comunicación interna.
- Restauración de rostros en material degradado: el pipeline descarga automáticamente KISR2 Flash W4A8 y el VAE de FLUX.1 para recuperar detalle facial en imágenes de baja resolución antes de aplicar el intercambio.
- Pruebas de previsualización en VFX y preproducción: el flujo permite iterar sobre el aspecto de un personaje o doble facial antes de contratar un pipeline de render más costoso.
- Integración en flujos de trabajo de estudio con ComfyUI: al ser pesos ONNX y respetar una estructura de carpetas fija, el repositorio se puede desplegar por lotes en varias máquinas de un estudio mediante `snapshot_download` con patrones de exclusión de README y `.gitattributes`.
- Investigación sobre transferencia de movimiento facial: los tres ONNX separados permiten reutilizar el extractor de movimiento o el de características en experimentos propios sin cargar el pipeline completo.
- Documentación reproducible de dependencias: el repositorio sirve como fuente versionada de los pesos necesarios para reconstruir un entorno ComfyUI-ZFSwap, algo útil en auditorías de reproducibilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad, latencia ni comparaciones cuantitativas.

## Requisitos de hardware
- VRAM estimada para los ONNX de LivePortrait: no disponible en la documentación; por el tamaño de los ficheros (hasta 212.0 MB en el generador), cabe esperar requisitos moderados, pero el autor no publica cifras.
- VRAM para la restauración KISR2 Flash W4A8: no disponible; el checkpoint es de difusión con cuantización W4A8 y requiere también el VAE de FLUX.1, lo que incrementa el consumo frente a los ONNX base.
- GPU recomendadas: no disponibles. No se especifican modelos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada por el autor; los ficheros ONNX son pequeños, pero la etapa de difusión es la que determinará el requisito real.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-ZFSwap (repositorio en GitHub); ejecución de los ONNX mediante el runtime de ONNX integrado en ese nodo. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / repositorio | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pakaho-q1/ZFSwap | Repositorio de pesos ONNX para ComfyUI (face swap) | 4.7 GB de repo; ONNX de 3.2, 212.0 y 107.4 MB | No aplica | other | Hugging Face, 0 descargas, 0 likes |
| LivePortrait (repositorio original) | Modelo de animación de retratos | No disponible en la información proporcionada | No aplica | No disponible en la información | Repositorio de referencia citado indirectamente por los nombres de fichero |
| KISR2 (Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot) | Modelo de difusión para restauración de imagen | No disponible en la información proporcionada | No aplica | No disponible en la información | Checkpoint externo en Hugging Face, enlazado desde la model card |
| ComfyUI-ZFSwap | Nodo personalizado de ComfyUI | No aplica | No aplica | No disponible en la información | GitHub |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de face swap; la única comparación posible es de naturaleza y disponibilidad.

## Limitaciones y advertencias
- El repositorio no contiene un modelo propio: agrupa pesos de terceros (InsightFace, FaceFusion, GFPGAN, CodeFormer, GPEN, RestoreFormer, BiSeNet, XSeg, LivePortrait y KISR2) cuyas licencias originales siguen vigentes y pueden imponer restricciones adicionales al uso comercial.
- La licencia declarada es "other" sin texto de licencia en la información disponible: no se puede determinar si el uso comercial está permitido.
- La model card no documenta sesgos, tasas de error ni calidad esperada; no hay benchmarks que respalden afirmaciones de rendimiento.
- No se especifican requisitos de hardware, por lo que el despliegue en equipos concretos requiere pruebas propias.
- El uso de sustitución de rostros tiene implicaciones legales y éticas (suplantación de identidad, contenido no consentido); el autor incluye un aviso de propiedad de los pesos de terceros, pero no una política de uso aceptable.
- Las rutas de carpetas deben respetarse exactamente para que ComfyUI localice los ficheros; cambiar los nombres rompe el pipeline.
- El repositorio tiene 0 descargas y 0 likes y se creó el 27 de diciembre de 2026, por lo que no cuenta con validación de la comunidad.
- Los checkpoints externos de KISR2 y el VAE de FLUX.1 se descargan por separado: sin ellos, la restauración facial no funciona.
- No hay información sobre idiomas, contexto ni capacidades de texto porque el modelo no es de lenguaje natural.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Pakaho-q1/ZFSwap
- Nodo ComfyUI-ZFSwap: https://github.com/Pakaho-q1/ComfyUI-ZFSwap
- Checkpoint KISR2 Flash W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot/resolve/main/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot.safetensors
- VAE de FLUX.1 (ae.safetensors): https://huggingface.co/Comfy-Org/Lumina_Image_2.0_Repackaged/resolve/main/split_files/vae/ae.safetensors
