# rigstudio/ai-effects

## Resumen

`rigstudio/ai-effects` es un repositorio de modelos ONNX empaquetados por rigstudio para su uso en Editrig (editrig.app), una aplicación de edición de imagen con efectos basados en IA. El repositorio agrupa tres exportaciones ONNX ya publicadas en Hugging Face por terceros: un modelo de eliminación de fondo BiRefNet lite en fp16, un modelo de superresolución Swin2SR ×2 lightweight y un modelo de superresolución ×4 real-world con eliminación de ruido. rigstudio no ha entrenado ni modificado los pesos, sino que redistribuye copias sin cambios para su ejecución con ONNX Runtime sobre GPU.

El interés del repositorio es práctico: reúne en un único lugar los artefactos necesarios para dos tareas clásicas de procesado de imagen (segmentación de primer plano y upscaling) con licencias permisivas (MIT y Apache-2.0) y tamaños reducidos (0,2 GB en total), lo que facilita su integración en pipelines locales o aplicaciones de escritorio sin depender de servicios en la nube. No es un modelo de lenguaje ni un modelo multimodal generativo, por lo que las secciones habituales sobre contexto, parámetros o benchmarks de razonamiento no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de visión: BiRefNet lite para segmentación y Swin2SR para superresolución) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de imagen) |
| Tipos de cuantizacion | fp16 (BiRefNet lite); los modelos Swin2SR se distribuyen en el formato ONNX original del exportador |
| Idiomas soportados | No aplica (modelos de imagen) |
| Licencia | MIT (BiRefNet lite) y Apache-2.0 (Swin2SR); el repositorio declara `mit-and-apache-2.0` |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio contiene tres archivos ONNX independientes, cada uno correspondiente a un modelo de visión por computador. `birefnet-lite/model_fp16.onnx` (114.538.221 bytes) es una exportación fp16 de BiRefNet lite, un modelo de segmentación de primer plano orientado a eliminación de fondo, tomado de `onnx-community/BiRefNet_lite-ONNX` (commit `de15b22ba131738a16dff04aab8bdf8dc32e3ac1`), a su vez derivado de `ZhengPeng7/BiRefNet_lite` bajo licencia MIT. `swin2sr-lightweight-x2/model.onnx` (8.078.888 bytes) y `swin2sr-realworld-x4/model.onnx` (52.772.645 bytes) son exportaciones de Swin2SR de `Xenova`, procedentes de los modelos `caidas/swin2SR-lightweight-x2-64` y `caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr`, ambos Apache-2.0, basados en el trabajo Swin2SR de Marcos V. Conde et al.

Swin2SR es una arquitectura basada en transformer de ventanas (Swin) para superresolución de imagen; la variante lightweight ×2 está pensada para ampliación rápida con bajo coste computacional, mientras que la variante real-world ×4 con BSRGAN y objetivo PSNR está orientada a ampliación de mayor factor con eliminación de ruido en imágenes reales degradadas. No se dispone de información sobre el número de parámetros, los datos de entrenamiento ni el proceso de ajuste de ninguno de los tres modelos en la información proporcionada. Editrig los ejecuta con ONNX Runtime sobre GPU.

## Capacidades

- Eliminación de fondo mediante segmentación de primer plano con BiRefNet lite.
- Superresolución de imagen ×2 con Swin2SR lightweight.
- Superresolución de imagen ×4 con Swin2SR real-world, incluyendo reducción de ruido.
- Ejecución local con ONNX Runtime en GPU (según la model card).
- No incluye generación de texto, razonamiento, código ni capacidades multimodales de lenguaje.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Eliminación de fondo en aplicaciones de edición de imagen: BiRefNet lite genera una máscara de primer plano que permite sustituir el fondo de retratos o productos; su tamaño reducido (114 MB en fp16) lo hace adecuado para ejecución local en escritorio.
- Ampliación de miniaturas y fotografías de baja resolución: Swin2SR lightweight ×2 permite duplicar la resolución con un coste muy bajo (8 MB de pesos), útil para previsualizaciones o catálogos.
- Restauración de imágenes reales degradadas: Swin2SR real-world ×4 con BSRGAN y PSNR está pensado para ampliar imágenes con ruido o compresión, por ejemplo capturas antiguas o material de archivo.
- Integración en pipelines de procesado por lotes: al ser archivos ONNX autocontenidos, pueden encadenarse en un flujo (eliminar fondo, luego ampliar) ejecutado con ONNX Runtime sin servicios externos.
- Aplicaciones de escritorio con privacidad: al ejecutarse en GPU local, las imágenes no salen del dispositivo, lo que encaja en herramientas de edición personales.
- Prototipado de efectos de IA en Editrig: el repositorio sirve como origen reproducible de los modelos que la aplicación descarga, con hashes SHA-256 documentados para verificar integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los tamaños de los archivos (114 MB, 8 MB y 52 MB) sugieren requisitos moderados, compatibles con GPU de consumo, pero no se documenta el pico de memoria en inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; la model card indica únicamente ejecución con ONNX Runtime sobre GPU.
- Compatibilidad con GPU de consumo: plausible por el tamaño de los modelos, pero no confirmada en la documentación.
- Opciones de despliegue: ONNX Runtime (GPU), según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rigstudio/ai-effects (BiRefNet lite fp16) | Eliminación de fondo | No disponible | No aplica | MIT | ONNX en este repo |
| onnx-community/BiRefNet_lite-ONNX | Eliminación de fondo | No disponible | No aplica | MIT | Hugging Face |
| ZhengPeng7/BiRefNet_lite | Eliminación de fondo | No disponible | No aplica | MIT | Hugging Face |
| rigstudio/ai-effects (Swin2SR ×2 lightweight) | Superresolución ×2 | No disponible | No aplica | Apache-2.0 | ONNX en este repo |
| caidas/swin2SR-lightweight-x2-64 | Superresolución ×2 | No disponible | No aplica | Apache-2.0 | Hugging Face |
| caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr | Superresolución ×4 | No disponible | No aplica | Apache-2.0 | Hugging Face |

Los modelos de este repositorio son copias sin cambios de los originales citados; la diferencia respecto a ellos es el empaquetado conjunto y la verificación por hash, no el rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento ni capacidades conversacionales.
- Los pesos no han sido entrenados ni modificados por rigstudio; cualquier limitación de los modelos originales (BiRefNet lite, Swin2SR) se hereda.
- No se documentan sesgos, tasas de alucinación ni métricas de calidad en la información disponible.
- La licencia del repositorio es compuesta (`mit-and-apache-2.0`): cada archivo tiene su propia licencia, y las repositorios de Xenova no declaran licencia propia, aplicándose la de los pesos originales.
- El uso comercial está permitido por MIT y Apache-2.0, pero conviene revisar las condiciones de los modelos originales y de las exportaciones de terceros antes de redistribuir.
- No se especifican requisitos de memoria, latencia ni compatibilidad de versiones de ONNX Runtime, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rigstudio/ai-effects
- BiRefNet lite ONNX (onnx-community): https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- BiRefNet lite original: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Swin2SR lightweight ×2 (Xenova): https://huggingface.co/Xenova/swin2SR-lightweight-x2-64
- Swin2SR real-world ×4 (Xenova): https://huggingface.co/Xenova/swin2SR-realworld-sr-x4-64-bsrgan-psnr
- Swin2SR original (caidas): https://huggingface.co/caidas/swin2SR-lightweight-x2-64 y https://huggingface.co/caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr
- Código de Swin2SR: https://github.com/mv-lab/swin2sr
- Aplicación Editrig: https://editrig.app
