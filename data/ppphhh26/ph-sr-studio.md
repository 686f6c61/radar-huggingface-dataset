# ppphhh26/PH-SR-Studio

## Resumen
PH-SR Studio es un modelo de superresolución de vídeo orientado a la reconstrucción de detalle en regiones de baja resolución mediante la síntesis de bordes y texturas. Lo publica el usuario ppphhh26 en Hugging Face y se distribuye acompañado de una aplicación de escritorio para Windows y de una integración para ComfyUI. El repositorio ocupa 32,1 GB y se actualizó el 24 de diciembre de 2026 en la versión v1.2.0.

El modelo se ofrece en dos variantes: una edición Open Source, que funciona sin activación en la aplicación de Windows y en ComfyUI, y una edición denominada Latest, que requiere activación mediante una licencia en la aplicación de Windows y que, según el autor, separa mejor contornos próximos y reproduce con más fidelidad el sombreado en zonas de dedos y articulaciones. Ambas ediciones comparten el modelo base y el VAE, según la model card.

La relevancia inmediata del proyecto está en su enfoque de producto: no es solo un conjunto de pesos, sino un pipeline completo con cliente de escritorio, gestión de runtimes por GPU (CUDA y, de forma experimental, AMD Radeon), estimación de espacio en disco y exportación por lotes con pausa y reanudación. La información pública disponible no detalla arquitectura, número de parámetros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de superresolución de vídeo; se menciona un VAE compartido entre ediciones, sin detalle de la red) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo de vídeo en el sentido de ventana de tokens de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre vídeo; la interfaz tiene documentación en inglés y chino simplificado) |
| Licencia | `ltx-2.x-community` (etiquetada como `other` en los metadatos de Hugging Face) |
| Formato de pesos | `safetensors` (se menciona `Free.safetensors`); también se cita un artefacto `Studio.dsm` para la edición con licencia |
| Tarea | Superresolución y mejora de vídeo |
| Librería | `ph-sr-studio` |
| Tamano del repositorio | 32,1 GB |
| Fecha de creacion | 19 de diciembre de 2026 |
| Ultima actualizacion | 24 de diciembre de 2026 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura del modelo: no se indica si es un transformer, un modelo de difusión, una red híbrida o un esquema de restauración por parches. La model card sí confirma que existe un VAE compartido entre las ediciones Open Source y Latest, lo que sugiere un pipeline con codificador/decodificador latente, pero este extremo no se detalla. Tampoco se especifican el número de parámetros, la resolución nativa de trabajo ni el factor de escalado.

En cuanto al entrenamiento, no hay datos sobre volumen de tokens o fotogramas, composición del dataset, técnicas de alineación (RLHF, DPO) ni método de supervisión. La única referencia cualitativa al proceso es la afirmación del autor de que la edición Latest produce resultados «más consistentes entre entradas» con distintos niveles de pérdida de detalle y distintos tamaños de región, lo que apunta a un entrenamiento con degradaciones sintéticas de varios niveles, sin que se aporte evidencia técnica. Tampoco se documenta ninguna innovación de inferencia como decodificación especulativa o atención lineal.

## Capacidades
- Superresolución de vídeo con reconstrucción de bordes y texturas en regiones de baja resolución.
- Mejora de detalle en zonas pequeñas, medianas y grandes, según los ejemplos comparativos publicados (manos y pies con cinco tipos de pérdida de detalle).
- Procesado por lotes en la aplicación de Windows: añadir vídeos o carpetas, definir carpeta de salida, pausar y reanudar, omitir vídeos fallidos y reintentar solo los fallos.
- Vista previa de cinco segundos antes de lanzar una exportación larga.
- Estimación previa del tamaño de salida, del uso máximo de disco y del espacio disponible.
- Integración con ComfyUI mediante el nodo o flujo `PH-SR-Hand-ComfyUI`.
- Ejecución sin conexión con licencia verificada localmente en el mismo equipo y cuenta de Windows (edición Latest).
- Soporte de GPU NVIDIA mediante runtime CUDA y soporte experimental de GPU AMD Radeon seleccionadas.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso
- Restauración de material de archivo: digitalización de vídeo antiguo o de baja resolución en el que faltan bordes y texturas; el modelo reconstruye esas zonas y la aplicación permite procesar carpetas completas en cola con pausa y reanudación.
- Mejora de vídeo grabado con móvil o cámaras de baja calidad: útil cuando el material se grabó en condiciones de poca luz o con zoom digital y se necesita una versión con detalle aparente para publicación o archivo.
- Preparación de material para edición y postproducción: subir la resolución de clips de inserción o de plano corto antes de montarlos en una línea de tiempo, con vista previa de cinco segundos para validar el resultado antes de exportar.
- Flujos de trabajo en ComfyUI: integración del nodo `PH-SR-Hand-ComfyUI` en pipelines de vídeo ya existentes para encadenar superresolución con otros nodos de restauración o codificación.
- Procesado por lotes de catálogos de vídeo: la gestión de colas, el reintento selectivo de fallos y la estimación de espacio en disco lo hacen adecuado para convertir lotes grandes de clips en un equipo de escritorio con al menos 16 GB de RAM.
- Evaluación comparativa de técnicas de restauración: los vídeos de prueba de manos y pies publicados por el autor permiten reproducir la comparación entre original, entrada de baja resolución, edición Open Source y edición Latest.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye comparaciones visuales cualitativas (vídeos de ejemplo con manos y pies) entre el original, la entrada de baja resolución, la edición Open Source y la edición Latest, sin métricas numéricas como PSNR, SSIM, LPIPS o tiempos de procesado.

## Requisitos de hardware
- RAM del sistema: al menos 16 GB para la aplicación de Windows, según la documentación del cliente.
- Espacio en disco: unos 24 GiB para la instalación y los modelos, más el espacio necesario para los vídeos de entrada y salida. El propio Studio estima el tamaño de salida y el pico de disco antes de exportar.
- Runtimes: el cliente detecta la GPU e instala el runtime correspondiente; se citan 2,14 GiB para CUDA (NVIDIA) y entre 1,40 y 1,57 GiB para una arquitectura AMD concreta.
- GPU NVIDIA: el runtime CUDA está soportado; no se enumeran modelos concretos ni VRAM mínima.
- GPU AMD: soporte experimental en RX 7600, 7700 XT, 7800 XT, 7900, 9060 y 9070, además de 8050S y 8060S. El autor indica que las exportaciones completas en hardware Radeon físico aún están pendientes de validación y que el modo B recurre a la CPU para detección y proyecciones de la edición Latest.
- VRAM estimada: no disponible. El repositorio de 32,1 GB sugiere pesos de gran tamaño, pero al no conocerse la arquitectura ni las opciones de cuantización no se puede derivar una cifra fiable.
- Despliegue: aplicación de escritorio para Windows x64 (ZIP de 298,4 MiB que descarga los modelos por separado) y ComfyUI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a esta tarea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye comparaciones con otros modelos de superresolución de vídeo ni datos que permitan establecer equivalencias con alternativas de la misma categoría.

## Limitaciones y advertencias
- Los detalles generados por IA pueden diferir del original: el propio autor advierte de que la reconstrucción no es fiel a la escena real, lo que desaconseja su uso en contextos forenses o de evidencia.
- La edición Latest no es de uso libre: requiere un código de licencia, activación en línea en el equipo y verificación posterior sin conexión en el mismo PC y cuenta de Windows, lo que introduce una dependencia de activación en producción.
- La licencia `ltx-2.x-community` figura como `other` en Hugging Face; no se detallan en la información disponible las restricciones concretas de uso comercial, distribución o atribución, por lo que conviene revisar el archivo `LICENSE` antes de integrar el modelo.
- El soporte para GPU AMD es experimental y, según el autor, las exportaciones completas en hardware Radeon físico aún no están validadas; puede ser necesario cambiar entre los modos A y B.
- No hay información sobre sesgos del modelo, comportamiento en contenido sensible, composición del conjunto de entrenamiento ni límites de resolución de entrada.
- El modelo no está diseñado para tareas de texto, código o razonamiento; su uso fuera de la superresolución de vídeo no está documentado.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta y se publicó hace cinco días, por lo que no existe validación independiente de la comunidad.
- La documentación y la interfaz están orientadas a Windows x64; no se describe procedimiento para Linux o macOS.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ppphhh26/PH-SR-Studio
- Model card en chino simplificado: https://huggingface.co/ppphhh26/PH-SR-Studio/blob/main/README.zh.md
- Licencia: https://huggingface.co/ppphhh26/PH-SR-Studio/blob/main/LICENSE
- Descarga del cliente para Windows (v1.2.0): https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true&v=1.2.0
- Integración con ComfyUI: https://huggingface.co/ppphhh26/PH-SR-Studio/tree/main/ComfyUI/PH-SR-Hand-ComfyUI
- Vídeos de prueba (manos y pies): https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/samples/PH-SR-test-inputs.zip?download=true
- Tutorial en inglés (1080p, 2 min 23 s): https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/tutorial/PH-SR-Studio-EN.mp4?v=040b45b12b
- Espejo en China (hf-mirror): https://hf-mirror.com/ppphhh26/PH-SR-Studio
