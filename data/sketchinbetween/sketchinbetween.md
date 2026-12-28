# SketchInbetween/SketchInbetween

## Resumen

SketchInbetween es un adaptador LoRA de interpolación de vídeo orientado a la generación de fotogramas intermedios entre una imagen inicial y una final, publicado por el usuario SketchInbetween en Hugging Face. Se enmarca en la tarea image-to-video y, según la model card, se distribuye junto a un predictor de trayectorias (`traj.pt`) y un fichero `receipt.json`, lo que sugiere un flujo en dos etapas: estimación de trayectoria y generación condicionada mediante LoRA.

El adaptador está pensado para aplicarse sobre un modelo base Wan-Move de 14 000 millones de parámetros en resolución 480P, según el comando de inferencia incluido en la model card. El repositorio ocupa 1,5 GB y no se especifican parámetros totales del adaptador, licencia, idiomas ni tipo de arquitectura interna más allá de la naturaleza LoRA.

Su relevancia radica en el caso de uso: interpolación de vídeo guiada por puntos de inicio y fin, útil en animación 2D, generación de in-betweens y pipelines de creación de contenido. No obstante, la ficha pública es mínima y gran parte de los metadatos técnicos no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo base de difusión de vídeo (Wan-Move-14B-480P según el comando de inferencia) |
| Parametros totales | No disponible (el adaptador ocupa 1,5 GB en disco; el modelo base de referencia tiene 14 000 M) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible (no aplica en un modelo de difusión de vídeo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `lora.pt`, `traj.pt` y `receipt.json` (PyTorch) |

## Arquitectura y entrenamiento

La model card describe un adaptador LoRA para interpolación de vídeo e image-to-video, que se usa junto a un predictor de trayectorias (`traj.pt`). El comando de inferencia hace referencia a un modelo base `Wan-Move-14B-480P`, un repositorio DINOv2 (`dinov2`) y los pesos `dinov2_vitb14_pretrain.pth`, lo que indica que la generación se condiciona con características de un ViT-B/14 de DINOv2 y con las imágenes inicial y final (`first.png`, `last.png`).

No se proporcionan detalles sobre el conjunto de datos de entrenamiento, el número de tokens o fotogramas empleados, la composición del dataset ni si hubo etapas de refinamiento con RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá del uso de un adaptador LoRA y de un predictor de trayectorias auxiliar.

## Capacidades

- Interpolación de vídeo entre una imagen inicial y una imagen final.
- Generación image-to-video condicionada por imágenes de primer y último fotograma.
- Predicción de trayectorias mediante el componente `traj.pt`.
- Extracción de características visuales con DINOv2 ViT-B/14 como entrada auxiliar.
- Aplicación ligera mediante adaptador LoRA sobre el modelo base Wan-Move-14B-480P.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; la única modalidad descrita es vídeo/imagen.

## Casos de uso

- Animación 2D y generación de in-betweens: dadas dos claves dibujadas por un animador, el adaptador interpola los fotogramas intermedios, reduciendo el trabajo manual en secuencias de dibujo cuadro a cuadro.
- Creación de transiciones entre imágenes fijas: en montaje de vídeo o presentaciones, se puede generar una transición fluida entre un fotograma inicial y uno final mediante interpolación condicionada.
- Previsualización de storyboards: convertir dos viñetas clave en un clip corto para validar ritmo y composición antes de producir la animación final.
- Efectos para contenido corto en redes: generar transiciones entre dos imágenes promocionales o portadas sin grabación adicional.
- Investigación en interpolación de vídeo guiada por trayectorias: el par `lora.pt` + `traj.pt` sirve como base para experimentar con control de movimiento y comparar métodos de predicción de trayectoria.
- Integración en pipelines de generación con modelos base abiertos: al ser un LoRA, se puede cargar sobre el modelo base Wan-Move y combinarse con otros adaptadores en flujos de creación de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,5 GB en disco, pero la inferencia requiere cargar el modelo base Wan-Move-14B-480P, de 14 000 millones de parámetros, además de DINOv2 ViT-B/14.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (14B) y la generación de vídeo a 480P, se espera un consumo elevado, típicamente por encima de los 24 GB en precisión de 16 bits, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponibles en la model card; por tamaño del modelo base, serían razonables GPUs de datacenter como A100 80 GB o H100, así como GPUs de consumo de gama alta solo con cuantización o técnicas de ahorro de memoria.
- Cabida en GPU de consumo: no confirmada; con 14B de parámetros y generación de vídeo, no es esperable que quepa en GPUs de consumo con 16 GB sin cuantización agresiva o descarga a CPU.
- Opciones de despliegue: inferencia mediante el script `infer.py` del repositorio SketchTraj (`SketchInbetween-release`), con pesos del adaptador y del predictor de trayectorias. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchInbetween | LoRA de interpolación de vídeo sobre Wan-Move-14B | No disponible (adaptador 1,5 GB; base 14 000 M) | No disponible | No disponible | Hugging Face + GitHub (SketchTraj) |
| Wan-Move-14B-480P | Modelo base de generación de vídeo | 14 000 M | 480P | No disponible en esta ficha | Referenciado en la model card |
| Otros modelos de interpolación de vídeo (p. ej. RIFE, FILM) | Redes dedicadas a interpolación de fotogramas | Órdenes de magnitud menores | No aplica (fotograma a fotograma) | Varía según proyecto | Repositorios públicos |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa de rendimiento con alternativas concretas; las filas anteriores son orientativas y se basan únicamente en la información del repositorio y en la naturaleza del componente base.

## Limitaciones y advertencias

- Metadatos incompletos: no se especifican licencia, idiomas, parámetros del adaptador, cuantizaciones ni requisitos de hardware. Es imprescindible contactar con el autor o revisar el repositorio de GitHub antes de usarlo en producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse en el repositorio de GitHub o consultando al autor.
- Dependencia de un modelo base grande (Wan-Move-14B-480P) y de pesos adicionales de DINOv2 (`dinov2_vitb14_pretrain.pth`), lo que incrementa el coste de despliegue y la complejidad del pipeline.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de validación por la comunidad ni de robustez en producción.
- No hay benchmarks ni evaluación cualitativa publicada en la información disponible, por lo que el riesgo de artefactos, parpadeo temporal o inconsistencias entre el primer y el último fotograma no puede cuantificarse.
- La generación de vídeo con modelos de difusión puede introducir alucinaciones visuales, deformaciones anatómicas o geométricas y deriva temporal; conviene revisar manualmente las salidas.
- No se documentan sesgos conocidos ni limitaciones idiomáticas, pero tampoco se aporta información para descartarlos.
- El procedimiento de instalación depende de rutas y ficheros concretos (`lora.pt`, `traj.pt`, `receipt.json`) y de un script `infer.py` alojado en GitHub; cualquier cambio en esas rutas o en el modelo base puede romper la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/SketchInbetween/SketchInbetween
- Repositorio de código e inferencia: https://github.com/YinHan-Zhang/SketchTraj/tree/main/SketchInbetween-release
- Comando de descarga alternativo referenciado en la model card: `hf download yxy0807/SketchInbetween lora.pt traj.pt receipt.json --local-dir models/adapter`
