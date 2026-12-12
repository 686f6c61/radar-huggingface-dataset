# otama3/image-studio-models

## Resumen

`otama3/image-studio-models` no es un modelo de lenguaje ni un modelo generativo de propósito general, sino un paquete de recursos de inferencia orientado a navegador para la aplicación Image Studio 1.1.2. Contiene grafos ONNX y artefactos de runtime para tareas de *image matting* (extracción de alfa y recorte de primer plano), empaquetados para ejecutarse localmente en el navegador del usuario mediante WebGPU y WASM. El autor es `otama3` y el repositorio actúa como distribución de recursos, no como endpoint de inferencia: las fotos se procesan en el cliente y no se envían al Hub.

El paquete integra tres modelos base de matting: MODNet (vía la conversión a ONNX de Xenova), BiRefNet_HR-matting de ZhengPeng7 y ViTMatte-base-distinctions-646 de hustvl. Cada uno se ofrece en variantes explícitas de CPU y GPU, con grafos y catálogos de etapas no intercambiables entre ambos backends. El repositorio pesa 3,2 GB y se distribuye en cinco packs ZIP_STORED con recuento de bytes y SHA-256 por entrada, pensados para un importador de caché verificado.

Su relevancia es acotada pero concreta: documenta un caso de despliegue de matting de alta calidad en el navegador con separación estricta de licencias upstream, identidad de release inmutable y ausencia de *fallback* silencioso entre rutas de calidad. No es un modelo que se pueda cargar con `transformers` de forma genérica, y su licencia es una agregación de licencias de terceros, no una licencia única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafos ONNX de matting: MODNet, BiRefNet_HR-matting y ViTMatte (Swin-based) con refinamiento MultiHeadAttention |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, no de texto) |
| Tipos de cuantizacion | no disponible; MODNet CPU y GPU comparten el mismo modelo FP32 sin cambios |
| Idiomas soportados | en (etiqueta del repositorio; la tarea es de visión, no lingüística) |
| Licencia | `mixed-upstream-licenses` (agregación de licencias upstream; ver LICENSES.md) |
| Formato de pesos | ONNX, empaquetado en cinco packs ZIP_STORED |
| Modelos base | ZhengPeng7/BiRefNet_HR-matting, hustvl/vitmatte-base-distinctions-646, Xenova/modnet |
| Backends | WebGPU y WASM (CPU) |
| Tamano del repo | 3,2 GB |
| Revision fijada | 3888c6cf29bacaf2ec5a1d7ce4e5ad1ab1109823 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye pesos preentrenados convertidos a ONNX y adaptados a un grafo de ejecución específico de la aplicación. MODNet se usa como ruta ligera de matting de retrato y mantiene el mismo modelo FP32 tanto en CPU como en GPU. La ruta de alta calidad combina etapas fijas de BiRefNet_HR con un refinamiento ViTMatte basado en Swin, que emplea una variante de MultiHeadAttention con procesamiento por filas (*row8 Loop MultiHeadAttention*) y costuras de fase gestionadas desde CPU.

La implementación difiere entre backends: la variante GPU de HR + ViTMatte usa las etapas de grafo HR fijas más un refinamiento de tres fases, mientras que la variante CPU emplea las etapas HR registradas y un derivado de ViTMatte con *query chunking* en tres fases. El autor advierte explícitamente que los catálogos de etapas de CPU y GPU no son intercambiables. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, algo esperable al tratarse de modelos de visión preentrenados por terceros. Como innovación de despliegue destaca el empaquetado ZIP_STORED con bytes exactos, verificación SHA-256 por entrada y streaming a través de un importador de caché, que evita la expansión completa del archivo en RAM.

## Capacidades

- Extracción de alfa y matting de retrato de alta calidad sobre imágenes, con rutas separadas de CPU y GPU.
- Recorte de primer plano (*foreground extraction*) mediante MODNet en su variante ligera.
- Refinamiento de bordes y detalles finos mediante ViTMatte en la ruta de alta calidad.
- Ejecución local en el navegador con WebGPU o WASM, sin envío de imágenes a servidores.
- Sin soporte de *tool calling*, agentes, razonamiento multi-paso ni generación de texto.
- Sin capacidades multilingües relevantes: la tarea es puramente visual.
- Sin modo *thinking*, visión general, audio ni otras modalidades fuera del matting.

## Casos de uso

- **Edición fotográfica en el navegador**: la aplicación puede aplicar matting de retrato sin subir la imagen a un servidor, usando MODNet para previsualización rápida y la ruta HR + ViTMatte para el resultado final.
- **Generación de recortes para diseño gráfico**: extracción de primer plano con alfa para componer sobre nuevos fondos en herramientas web, aprovechando el refinamiento de bordes de ViTMatte en detalles como cabello.
- **Previsualización en tiempo real con WebGPU**: la variante GPU permite iterar sobre el recorte mientras el usuario ajusta parámetros, reservando la ruta CPU para equipos sin aceleración gráfica.
- **Procesamiento por lotes en cliente**: un importador de caché verificado permite descargar los packs una vez y reutilizarlos en sesiones posteriores, útil para flujos de trabajo repetidos sin conexión constante.
- **Aplicaciones de privacidad estricta**: al no enviarse fotos al Hub, encaja en escenarios donde el tratamiento de imágenes personales debe permanecer en el dispositivo del usuario.
- **Integración en pipelines de publicación web**: los packs con SHA-256 por entrada permiten verificar la integridad de los recursos antes de servirlos desde un CDN o Pages, reduciendo el riesgo de artefactos corruptos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que la evidencia existente sobre retratos sintéticos, cancelación y caché es acotada y no constituye una certificación general de calidad, de rendimiento en dispositivos móviles ni de impresión física. Tampoco se ofrecen cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio no publica cifras por variante.
- GPU recomendadas: no disponible; la ruta GPU requiere un navegador con soporte de WebGPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; depende del soporte WebGPU del navegador y del dispositivo.
- Despliegue: ejecución en navegador mediante WebGPU o WASM; no está pensado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- La ruta CPU de alta calidad se describe como lenta y con uso intensivo de memoria.
- No se proporcionan estimaciones de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|
| otama3/image-studio-models | Pack de matting ONNX (MODNet, BiRefNet_HR, ViTMatte) | WebGPU / WASM | Mixta de upstream | Hugging Face, 3,2 GB |
| Xenova/modnet | Modelo de matting ONNX | ONNX Runtime | Según upstream | Hugging Face |
| ZhengPeng7/BiRefNet_HR-matting | Modelo de matting de alta resolución | PyTorch / ONNX | Según upstream | Hugging Face |
| hustvl/vitmatte-base-distinctions-646 | Modelo de matting ViTMatte | PyTorch | Según upstream | Hugging Face |

La comparación directa de parámetros y contexto no aplica: son modelos de visión para matting, no modelos de lenguaje, y el repositorio de `otama3` es un agregador de los tres anteriores con adaptaciones de despliegue.

## Limitaciones y advertencias

- No es un modelo de propósito general ni cargable con el layout estándar de Transformers; son packs específicos de aplicación.
- La licencia es una agregación de licencias upstream; el MIT de la aplicación no relicencia los pesos ni el código de los modelos, y el uso comercial queda sujeto a cada licencia original.
- Los catálogos de etapas de CPU y GPU no son intercambiables; mezclarlos puede producir resultados incorrectos.
- No hay *fallback* silencioso entre rutas de calidad: si falla la ruta elegida, no se degrada automáticamente a otra.
- Las descargas interrumpidas pueden requerir bajar de nuevo un pack completo; los límites de servicio del Hub y la expulsión de caché afectan a la disponibilidad.
- La ruta CPU de alta calidad es lenta y consume mucha memoria.
- No se garantiza arranque completamente offline, ni cumplimiento automático de normativas de fotografía de identidad.
- La validación es acotada: no certifica calidad general, rendimiento en móviles ni impresión física; conviene inspeccionar las salidas guardadas.
- Riesgo de sesgos y alucinación: no aplica en el sentido lingüístico, pero el matting puede fallar en condiciones de iluminación, fondos complejos o tipos de cabello no representados en los datos de entrenamiento de los modelos base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/otama3/image-studio-models
- Licencias agregadas: https://huggingface.co/otama3/image-studio-models/blob/main/LICENSES.md
- Código fuente de la aplicación (release fijada): https://huggingface.co/otama3/image-studio-models/resolve/3888c6cf29bacaf2ec5a1d7ce4e5ad1ab1109823/releases/app-1.1.2-01791fc98d226aef/source/app-source.tar.gz
- Modelo base MODNet (ONNX): https://huggingface.co/Xenova/modnet
- Modelo base BiRefNet_HR-matting: https://huggingface.co/ZhengPeng7/BiRefNet_HR-matting
- Modelo base ViTMatte: https://huggingface.co/hustvl/vitmatte-base-distinctions-646
