# prebix/nca

## Resumen

NCA-10M es un modelo de segmentación y seguimiento de instancias en vídeo desarrollado por el usuario prebix (repositorio `prebix/nca` en Hugging Face). Se trata de un modelo pequeño de 10.007.338 parámetros entrenado al 100% desde cero, sin pesos preentrenados ni modelo base subyacente, que segmenta automáticamente los objetos de un vídeo, les asigna una etiqueta de clase y los sigue fotograma a fotograma sin necesidad de prompts, cajas ni listas de clases.

El modelo está especialmente orientado a contenido digital nativo: gráficos en movimiento, interfaces de usuario, texto cinético y formas, que trata como categorías de primera clase en lugar de datos fuera de distribución. Su arquitectura combina un codificador CNN con tres núcleos comunicantes (geometría, apariencia y movimiento), una memoria recurrente entre fotogramas y un módulo de agrupación de fragmentos en la decodificación. El entrenamiento se realizó en GPU de nivel gratuito en ejecuciones por bloques.

Es relevante ahora como publicación de investigación (investigación abierta, no producto) que demuestra que un modelo de 10M de parámetros entrenado desde cero puede realizar búsqueda, etiquetado y seguimiento autónomos en vídeo, con rendimiento destacado en escenas sintéticas de gráficos en movimiento donde los detectores entrenados con imágenes reales fallan estrepitosamente.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN encoder + 3 núcleos comunicantes (geometría, apariencia, movimiento) + memoria recurrente entre fotogramas; todas las cabezas operan sobre una rejilla de 40×64 |
| Parámetros totales | 10.007.338 (10M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo; ventana recurrente entre fotogramas, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión sobre vídeo, sin capacidades de lenguaje) |
| Licencia | mitnc-1.0 (etiquetada como "other" en los metadatos, con licencia personalizada) |
| Formato de pesos | checkpoint `nca-10m.pt` (PyTorch, carga con `weights_only`) |
| Resolución de entrada | RGB de tamaño arbitrario, redimensionado internamente a 256×160 |
| Rejilla de salida | 40×64 |
| Clases de etiqueta | 8: human, animal, vehicle, object, ui, text, nature, background |
| Paso de checkpoint | step 4.500 (mejor en validación combinada real-first) |
| SHA-256 del checkpoint | 0b3ec053e8b831979124eab6c105e141aa486f0cc03145239edf50b676323e34 |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura recibe fotogramas RGB de cualquier tamaño, que se comprimen internamente a 256×160, y produce todas las cabezas sobre una rejilla de 40×64. Un codificador CNN alimenta tres núcleos comunicantes especializados en geometría, apariencia y movimiento, que intercambian características en cada fotograma, junto con un estado de memoria recurrente entre fotogramas. Las cabezas incluyen máscara de instancia con color, mapa de calor de centros, voto de desplazamiento por celda (para separar objetos que se tocan), tamaño, etiqueta de 8 clases, embedding de identidad de 16 dimensiones, cabezas de movimiento y cambio, máscara de prompt y caracteres de texto. En la decodificación se aplica agrupación de fragmentos para fusionar piezas de un mismo objeto antes del seguimiento, operación descrita por el autor como carga estructural y no cosmética. El modelo admite opcionalmente modo prompt (clic o caja para máscara objetivo) y pasos de pensamiento variables (1 a 4 entrenados; ×1 resultó el mejor medido en este checkpoint).

El entrenamiento usa dos mitades con etiquetas por instancia en todo momento: escenas sintéticas generadas por el autor (gráficos en movimiento, UI, texto cinético, partículas, efectos de edición, escenas de calle, parque y aves) con verdad de terreno exacta por construcción, y clips reales derivados de COCO, DanceTrack y DAVIS convertidos a seguimientos por instancia. No se redistribuye contenido de esos datasets en la release, solo los pesos y la demo generada. El entrenamiento completo se hizo desde cero en GPU de nivel gratuito en ejecuciones por bloques; la ejecución final constó de 6.000 pasos y se publicó el checkpoint del paso 4.500.

## Capacidades

- Segmentación de instancias autónoma en vídeo, sin prompts, listas de clases ni detector previo.
- Asignación automática de etiqueta de clase a cada instancia (`ID3: vehicle`, etc.).
- Seguimiento de entidades a través de fotogramas mediante memoria recurrente e embeddings de identidad de 16 dimensiones.
- Agrupación de fragmentos: reelaboración de piezas de un mismo objeto antes del seguimiento.
- Separación de objetos que se tocan mediante voto de desplazamiento por celda.
- Modo prompt opcional (clic o caja) para obtener la máscara de un objetivo concreto.
- Pasos de pensamiento variables (1 a 4 entrenados).
- Manejo de contenido digital nativo: gráficos en movimiento, UI, texto cinético, formas, partículas y transparencias.
- Cabezas adicionales para movimiento/cambio y reconocimiento de caracteres de texto.
- No dispone de capacidades de lenguaje, generación de texto, código, matemáticas ni audio.

## Casos de uso

- Análisis automático de vídeos de operaciones con gráficos en movimiento y grafismo broadcast: el modelo segmenta y etiqueta textos, tarjetas UI y elementos animados sin prompts, escenario donde los detectores entrenados con imágenes reales fallan.
- Seguimiento de objetos en escenas sintéticas para generación de datos de entrenamiento: al asignar identidades y clases a entidades generadas, se puede construir pipelines de etiquetado automático para datasets de vídeo.
- Control de calidad de renders y animaciones: detección de elementos presentes o ausentes entre fotogramas, con etiquetas por clase y centro de cada instancia.
- Segmentación de clips con componentes de interfaz de usuario para investigación en análisis de pantalla, dado que `ui` es una clase nativa.
- Seguimiento ligero en entornos con recursos limitados: al tener 10M de parámetros, puede ejecutarse en CPU o GPU pequeña en escenarios sin requisitos de tiempo real.
- Investigación en seguimiento de entidades con identidad: escenarios donde interese más la búsqueda y etiquetado autónomo que la estabilidad de ID a largo plazo, como recuento de objetos o clasificación por fotograma.
- Segmentación con prompt puntual o de caja para tareas interactivas de aislamiento de objetivos, cuando se dispone de una referencia manual.

## Benchmarks y rendimiento

Escena difícil de gráficos en movimiento generada, 150 fotogramas, 10 entidades GT, mismo clip para todos los modelos, CPU.

| Modelo | Modo | Parámetros | IoU (matched) | Recall | IDF1 |
|---|---|---:|---:|---:|---:|
| NCA-10M | autónomo | 10.0M | 0.499 | 0.875 | 0.318 |
| NCA v0.1 | autónomo | 1.23M | 0.380 | 0.754 | 0.305 |
| YOLO11n-seg + tracker | autónomo | 2.9M | 0.894¹ | 0.024 | 0.026 |
| SAM 2.1 hiera_small | con prompts (caja GT cada fotograma) | ~46M | 0.959 | 1.000² | — |

¹ Promedio solo sobre el 2,4% de objetos que detectó.
² Correcto por construcción: recibió la caja de la respuesta en cada fotograma.

Validación hold-out por dominio: IoU real 0.583 (instancias humanas 0.398), IoU sintético 0.958. El autor señala explícitamente que NCA no supera a SAM en precisión de máscara con prompts; su valor está en la búsqueda, etiquetado y seguimiento autónomos, incluyendo contenido digital/UI que los detectores entrenados con fotos reales pasan por alto.

## Requisitos de hardware

- VRAM estimada: no disponible (el repo pesa 0,1 GB, lo que sugiere que la inferencia en GPU requiere muy poca memoria; sin cifras oficiales).
- GPU recomendadas: no disponible específicamente; por tamaño de 10M de parámetros, cabe en cualquier GPU consumer con holgura.
- Cabe en GPU consumer: sí, previsiblemente cualquier GPU reciente (RTX 4090, RTX 30/40, etc.); el autor mide en CPU.
- Despliegue: el repo proporciona `run_nca.py` y carga directa con PyTorch (`load_v4`, `decode_instances`, `LabelTracker`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento CPU: aproximadamente 0,5 a 1 fps en una máquina pequeña compartida de 4 vCPU (incluyendo decodificación y seguimiento).
- Rendimiento GPU, latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Requiere prompts | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NCA-10M | 10.0M | Segmentación + etiquetado + seguimiento autónomos | No | mitnc-1.0 | Repo Hugging Face + GitHub |
| NCA v0.1 | 1.23M | Versión anterior autónoma | No | no disponible | Propiedad del autor |
| YOLO11n-seg + tracker | 2.9M | Detección + segmentación + seguimiento | No (clases predefinidas) | no disponible (depende de Ultralytics) | Ecosistema Ultralytics |
| SAM 2.1 hiera_small | ~46M | Segmentación de vídeo promptable | Sí (caja/punto) | no disponible | Meta |

Frente a YOLO11n-seg, NCA-10M obtiene 87,5% de recall frente al 2,4% en la escena de gráficos en movimiento, pero con menor IoU sobre los objetos que YOLO sí detecta. Frente a SAM 2.1, NCA pierde en precisión de máscara cuando se le dan prompts, pero no requiere ninguna indicación y además etiqueta las instancias.

## Limitaciones y advertencias

- Inestabilidad de identidad: 165 cambios de ID y IDF1 de 0.318 en la escena difícil. Encuentra objetos mucho mejor de lo que los recuerda; no es adecuado si se requieren IDs estables a largo plazo.
- Rendimiento lento en CPU: ~0,5–1 fps en una máquina compartida de 4 vCPU.
- Gran brecha entre dominios: IoU 0.958 en sintético frente a 0.583 en real; dentro del dominio real, instancias humanas solo alcanzan IoU 0.398.
- Es una release de investigación hecha por una sola persona, no un producto; el autor advierte de límites honestos.
- Licencia personalizada `mitnc-1.0`: es necesario revisar el archivo LICENSE antes de cualquier uso comercial; los metadatos la marcan como "other".
- Los datasets de origen (COCO, DanceTrack, DAVIS) tienen condiciones propias: COCO es CC BY 4.0, mientras DanceTrack y DAVIS son de uso exclusivo para investigación; si se reentrena, hay que obtener los datos de sus fuentes y respetar sus términos.
- La inferencia con prompts adicionales o pasos de pensamiento extras no mejora este checkpoint (×1 medido como mejor).
- Alucinación: no aplica en el sentido de lenguaje, pero puede haber falsos positivos de segmentación en escenas reales complejas; no se documentan tasas concretas.
- Sesgos: no documentados por el autor; al proceder en parte de datasets públicos de seguimiento, puede heredar sus sesgos de representación.

## Enlaces

- Hugging Face: https://huggingface.co/prebix/nca
- GitHub: https://github.com/adnqcr7-code/nca
- Repositorio: `prebix/nca`
- Documentación de benchmarks: `BENCHMARKS.md` en el repositorio
- Demo incluida: `run_nca.py --video demo-input.mp4 --out demo-10m.mp4`
