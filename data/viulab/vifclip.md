# viulab/ViFCLIP

## Resumen

ViFCLIP es un modelo de recuperación vídeo-texto (video-text retrieval) desarrollado por el laboratorio viulab. Su función es puntuar la similitud entre un vídeo representado por ocho fotogramas RGB y una serie de leyendas textuales, permitiendo ordenar las descripciones por relevancia respecto al contenido visual. El modelo se distribuye en dos variantes, `base` y `large`, ambas cargables mediante el mismo cargador.

El modelo sigue un enfoque de doble codificador (texto y vídeo) con puntuación basada en la similitud coseno entre el token CLS de texto y vídeo, combinada con la similitud máxima entre el texto y cada uno de los ocho tokens de fotograma. Se publica bajo licencia MIT con pesos en formato `.pth` (PyTorch) y un repositorio de 7,4 GB que aloja ambos checkpoints.

La relevancia de ViFCLIP reside en su orientación específica a la recuperación vídeo-texto, una tarea clave en sistemas de búsqueda multimodal, indexación de vídeo y generación de subtítulos asistida. La model card es escueta y no detalla arquitectura interna ni datos de entrenamiento, por lo que buena parte de las especificaciones quedan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Doble codificador vídeo-texto (detalles internos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de 8 fotogramas RGB) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

La model card describe únicamente el mecanismo de puntuación: se calcula la similitud coseno entre el token CLS de texto y el de vídeo, y se combina con la similitud coseno máxima entre el texto y cada uno de los ocho tokens de fotograma, tomando la media de ambas. La entrada de vídeo son ocho fotogramas RGB muestreados en orden temporal, con forma `[8, 3, height, width]` en `uint8`.

No se especifica en la información disponible el tipo de codificador visual ni el codificador textual, el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino como RLHF o DPO. Tampoco se detalla ninguna innovación técnica adicional más allá del esquema de puntuación descrito.

## Capacidades

- Recuperación vídeo-texto: ordena una lista de leyendas por relevancia respecto a un vídeo dado.
- Puntuación de similitud multimodal mediante combinación de similitud CLS y similitud máxima texto-fotograma.
- Procesamiento de vídeo a partir de ocho fotogramas RGB muestreados en orden temporal.
- Carga de checkpoints `base` y `large` con el mismo cargador.
- Carga desde el Hub con fijación opcional de revisión (commit hash) para ambos ficheros.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión general ni audio.

## Casos de uso

- Búsqueda de vídeo por descripción textual: dado un vídeo representado por ocho fotogramas, ordenar un conjunto de candidatos textuales y devolver el más afín, útil en motores de búsqueda multimedia.
- Indexación de archivos audiovisuales: puntuar automáticamente pares vídeo-texto para construir índices de recuperación en bibliotecas de contenido.
- Generación asistida de subtítulos: seleccionar la leyenda más adecuada entre varias propuestas para un clip corto.
- Verificación de alineación multimodal: detectar desajustes entre un vídeo y su descripción en pipelines de control de calidad de datasets.
- Filtrado de datos de entrenamiento: descartar pares vídeo-texto con baja similitud antes de usarlos en el entrenamiento de otros modelos.
- Anotación semiautomática: priorizar descripciones candidatas para revisión humana en tareas de etiquetado de vídeo.
- Prototipado de sistemas de recomendación: puntuar la afinidad entre clips y textos descriptivos para ordenar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 7,4 GB e incluye ambos checkpoints, pero no se detalla el tamaño individual de cada uno.
- GPU recomendadas: no disponible; el código admite `cuda` si está disponible y recurre a CPU en caso contrario.
- Compatibilidad con GPU de consumo: no confirmada por falta de datos de tamaño y memoria.
- Opciones de despliegue: carga mediante la librería propia `vifclip` (`load_from_hub` y `load_model`) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViFCLIP | no disponible | 8 fotogramas | Recuperación vídeo-texto | MIT | Hugging Face (`viulab/ViFCLIP`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos de género, raza o culturales.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de puntuaciones poco fiables fuera de la distribución de entrenamiento, que no se detalla.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingüe.
- La entrada se limita a ocho fotogramas, lo que puede perder información en vídeos largos o con cambios rápidos.
- No se documentan limitaciones de contexto ni de resolución de imagen.
- Licencia MIT permite uso comercial, pero al no conocerse el origen de los datos de entrenamiento no puede descartarse riesgo de licencias de terceros en los pesos.
- Para producción, la falta de benchmarks y de especificaciones técnicas dificulta estimar calidad y coste; se recomienda validación propia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/viulab/ViFCLIP
