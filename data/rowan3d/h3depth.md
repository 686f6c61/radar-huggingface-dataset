# Rowan3D/H3Depth

## Resumen

H3Depth es un adaptador (LoRA más una pequeña cabeza de profundidad) que convierte el modelo de vídeo MiniMax-H3 de MiniMaxAI en un estimador de profundidad por vídeo. Lo desarrolla Rowan3D y se publica en Hugging Face bajo el identificador `Rowan3D/H3Depth`. Resuelve la generación de mapas de profundidad densos y coherentes a lo largo del tiempo para clips de vídeo de cualquier duración, manteniendo el detalle fino en pelo, gotas, chispas, humo o cables en lugar de suavizarlo.

Su relevancia técnica estriba en que necesita un único paso de muestreo, procesa vídeos de longitud arbitraria de forma secuencial (cada tramo continúa a partir del anterior para preservar la consistencia temporal) y, según el autor, funciona en una tarjeta gráfica de 16 GB. Además, el repositorio pesa 22,5 GB e incluye una aplicación para ComfyUI orientada a flujos 2D-a-3D estereoscópico.

No se dispone de datos sobre arquitectura interna, número de parámetros ni longitud de contexto del modelo base más allá de lo indicado en la model card; todos esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA y cabeza de profundidad sobre MiniMax-H3 (arquitectura interna no disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (modelo denso; dato no disponible) |
| Longitud de contexto | No disponible; procesa vídeos de cualquier longitud por tramos con continuidad temporal |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | minimax-h3-community-license-agreement (`license: other`) |
| Formato de pesos | No disponible; el repo ocupa 22,5 GB y requiere la librería `minimax-h3` |

Otros datos del repositorio: pipeline `depth-estimation`, 867 descargas, 14 me gusta, creado el 28 de diciembre de 2026 y actualizado el 30 de diciembre de 2026.

## Arquitectura y entrenamiento

H3Depth no es un modelo generativo de texto, sino un adaptador de estimación de profundidad: una LoRA junto con una cabeza de profundidad añadida sobre MiniMax-H3. El autor indica que la inferencia requiere un solo paso de muestreo y que el vídeo se procesa por partes encadenadas, de modo que la salida de una parte condiciona la siguiente y así se mantiene la consistencia temporal a lo largo de vídeos de cualquier duración.

El entrenamiento se realizó únicamente con vídeo sintético en el que la profundidad es exacta, según la model card; la lista de fuentes de datos se remite a `TRAINING_DATA.md`. No se especifican número de tokens, número de pasos ni uso de RLHF o DPO, ni el tamaño del modelo base. La salida es un mapa de profundidad de 16 bits sin pérdida, con una única escala para todo el vídeo, donde lo cercano es brillante y lo lejano es oscuro.

## Capacidades

- Estimación de profundidad por vídeo con consistencia temporal entre tramos y salida de 16 bits (PNG de 16 bits).
- Detalle fino en sujetos difíciles: personas y pelo, agua y gotas, chispas, humo, partículas, cables y acción rápida con desenfoque de movimiento.
- Vídeo de anime con cortes rápidos y acción veloz.
- Procesamiento de imágenes fijas en múltiples formatos: JPG, PNG, WebP, AVIF, TIFF, BMP, GIF, JPEG XL, JPEG 2000, PSD, TGA, DDS, EXR y HDR. El modelo está entrenado con vídeo, por lo que la calidad en imágenes fijas varía.
- Generación automática de vídeo 3D estereoscópico en formato cruzado (cross-eyed) o paralelo, con intensidad y convergencia calculadas por plano.
- Intensidad 3D automática según el tipo de plano (general, medio, primer plano) y convergencia automática colocando el sujeto principal en el plano de la pantalla.
- Sincronización con el montaje: el vídeo completo se analiza antes de generar el 3D, de modo que los valores cambian exactamente en el corte y son continuos dentro del plano.
- Reproducción en el monitor glasses-free Owl3D Shift desde la aplicación (requiere Windows y una copia propia de Owl3D).
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni otros idiomas distintos del inglés.

## Casos de uso

- Postproceso 2D-a-3D de catálogos de vídeo: la aplicación calcula intensidad y convergencia plano a plano para generar versiones estereoscópicas listas para visores VR o pantallas 3D, sin ajuste manual por corte.
- Rotoscopia y composición con mapas de profundidad: el PNG de 16 bits con una sola escala para todo el clip sirve como matte de profundidad para insertar elementos, generar desenfoque de campo o crear capas parallax.
- Efectos visuales en planos con agua, humo, chispas o partículas: al asignar profundidad propia a gotas y partículas en lugar de suavizarlas, resulta útil para generar dobles capas de profundidad y multiplicar sistemas de partículas en composición.
- Material de animación japonesa: el manejo de cortes rápidos y acción veloz permite obtener mapas estables plano a plano en episodios con montaje agresivo, un escenario donde los estimadores por fotograma producen parpadeo.
- Preparación de contenido para pantallas 3D sin gafas (por ejemplo, Owl3D Shift): la aplicación envía directamente el SBS al monitor en sincronía con el reproductor, útil para salas de exposición o demostraciones.
- Flujos de trabajo en ComfyUI: al estar empaquetado como LoRA con aplicación propia, se integra en pipelines nodales existentes de generación y edición de vídeo para encadenar profundidad, segmentación y generación 3D.
- Análisis de imágenes fijas en formatos científicos o de alto rango dinámico: los formatos EXR y HDR soportados permiten estimar profundidad sobre fotogramas de render sin conversiones previas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta datos operativos: un paso de muestreo, ejecución en una tarjeta gráfica de 16 GB y soporte de vídeo de cualquier longitud.

## Requisitos de hardware

- Memoria de vídeo: el autor indica ejecución en una tarjeta gráfica de 16 GB; no se detallan valores para cuantizaciones intermedias ni requisitos de memoria del sistema.
- GPU recomendadas: no disponibles. El único dato concreto es el umbral de 16 GB de VRAM.
- GPU de consumo: cabe en tarjetas de consumo con 16 GB o más; no se especifican modelos concretos.
- Despliegue: aplicación para ComfyUI (compatible con el soporte de MiniMax-H3 en ComfyUI) con interfaz gráfica propia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Modelos auxiliares: la intensidad 3D automática necesita dos modelos adicionales de 180 MB en total, que la aplicación ofrece descargar; se pueden desactivar y fijar los valores a mano.
- Almacenamiento: el repositorio ocupa 22,5 GB.
- Latencia y throughput: no disponibles; solo se conoce el requisito de un único paso de muestreo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H3Depth (Rowan3D) | LoRA + cabeza de profundidad sobre MiniMax-H3 | No disponible | Vídeos de cualquier longitud por tramos | minimax-h3-community-license-agreement | Hugging Face + GitHub + app ComfyUI |
| MiniMax-H3 (MiniMaxAI) | Modelo base de vídeo | No disponible | No disponible | Comunidad de MiniMax H3 | Hugging Face |
| Otros estimadores de profundidad por vídeo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. El entrenamiento se realizó solo con vídeo sintético, por lo que la generalización a dominios reales no está cuantificada en la información disponible.
- Alucinación y errores de profundidad: no hay métricas publicadas; los ejemplos de la model card son demostrativos y no sustituyen una evaluación cuantitativa.
- Imágenes fijas: el propio autor advierte de que el modelo está entrenado con vídeo y que la calidad en imágenes varía.
- Idioma: el campo `language` es solo `en`; no hay declaración de soporte multilingüe.
- Licencia: se rige por el acuerdo de comunidad de MiniMax H3 (`other`, `minimax-h3-community-license-agreement`), no por una licencia permisiva; debe revisarse el archivo LICENSE antes de cualquier uso comercial o redistribución derivada.
- Dependencias: requiere una versión de ComfyUI con soporte de MiniMax-H3 y la librería `minimax-h3`; el acceso al monitor Owl3D Shift solo está disponible en Windows y con licencia propia de Owl3D.
- Los clips de stock usados en las demostraciones tienen marcas de agua añadidas después; el modelo no las vio durante el entrenamiento, lo que conviene tener en cuenta al valorar la respuesta a marcas de agua reales.
- No se especifican volúmenes de datos, ni límites de resolución, ni si existe una política de uso aceptable adicional a la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rowan3D/H3Depth
- Repositorio y aplicación ComfyUI: https://github.com/Rowan3D/H3Depth
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Lista de datos de entrenamiento: https://huggingface.co/Rowan3D/H3Depth/blob/main/TRAINING_DATA.md
- Licencia: https://huggingface.co/Rowan3D/H3Depth/blob/main/LICENSE
- Proyecto iw3-auto3d (intensidad 3D automática): https://github.com/Rowan3D/iw3-auto3d
- Monitor Owl3D Shift: https://www.owl3d.com/shift
- Apoyo al autor: https://ko-fi.com/rowan3d
