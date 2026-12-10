# ShikangWang/locateanything-3b-bolt

## Resumen

locateanything-3b-bolt es un modelo de grounding visual (localización de objetos por prompt de texto) especializado en la detección de cabezas de tornillo y tuercas en entornos industriales. Lo desarrolla ShikangWang como un ajuste fino por LoRA del modelo nvidia/LocateAnything-3B, y se publica como pesos completos en bf16 ya fusionados. El modelo recibe una imagen RGB junto con una frase nominal (por ejemplo, "螺栓") y devuelve en una sola pasada forward las cajas de todos los tornillos y tuercas presentes, sin depender de generadores de propuestas de región externos.

La arquitectura hereda del modelo base de NVIDIA: una torre visual de resolución nativa combinada con decodificación paralela de cajas (PBD, parallel box decoding) sobre un LLM de aproximadamente 3.5 mil millones de parámetros. El ajuste se aplicó únicamente a la parte LLM con LoRA de rango 64, manteniendo congelado el backbone visual, y se entrenó sobre un dataset industrial propio de 2906 imágenes positivas más 617 negativas de recorte.

Su relevancia práctica está en que ofrece una precisión muy alta (F1@0.5 de 0.9558 sobre un conjunto de validación de 200 imágenes y 464 cajas) para una tarea de inspección muy concreta, con una única clase que agrupa tornillos y tuercas. Es un modelo de nicho, no un modelo generalista: su valor está en la especialización y en la ligereza relativa (3.5 B de parámetros, pesos de 6.55 GiB) frente a alternativas de detección genéricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre visual de resolución nativa + LLM con decodificación paralela de cajas, PBD) |
| Parametros totales | Aproximadamente 3.5 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (fichero único model.safetensors, 7.036.045.880 bytes, aprox. 6.55 GiB) |
| Pipeline | image-text-to-text |
| Modelo base | nvidia/LocateAnything-3B |
| Método de ajuste | LoRA r64 sobre LLM, backbone visual congelado, fusionado a pesos completos |

## Arquitectura y entrenamiento

El modelo parte de nvidia/LocateAnything-3B, que combina una torre visual que procesa la imagen a resolución nativa (internamente se escala el lado largo a 1024 píxeles) con un decodificador de cajas paralelo (PBD) que emite todas las cajas en un único forward pass. El ajuste fino se realizó con LoRA de rango 64 aplicado solo a la parte LLM, dejando el backbone visual congelado, y los adaptadores se fusionaron posteriormente en pesos bf16 completos.

El entrenamiento usó un dataset industrial propio de 2906 imágenes positivas y 617 imágenes negativas de recorte (17.5 % del total). Las negativas se construyeron recortando las regiones anotadas de imágenes etiquetadas y conservando el fondo real sin tornillos, filtrando después los falsos negativos con una versión inicial del modelo. Se aplicó aumento de datos geométrico en línea (volteos horizontal y vertical, rotaciones de 0, 90, 180 y 270 grados, escalado proporcional) más perturbación de color, remuestreado en cada epoch. El entrenamiento consistió en 542 pasos (2 epochs, batch 1 con acumulación de gradiente 8, aproximadamente 302 pasos por epoch), con scheduler cosine, learning rate máximo de 1e-4, 50 pasos de warmup y weight decay de 0.01, sobre una única GPU de 24 GB en bf16.

## Capacidades

- Grounding visual de una sola clase: localiza cabezas de tornillo y tuercas a partir de una imagen y un prompt nominal, sin distinguir modelo, especificación ni material.
- Salida de todas las cajas en una sola pasada forward, sin generador de propuestas de región.
- Coordenadas normalizadas en rango 0-1000, convertibles a coordenadas de píxel según el tamaño de la imagen original.
- Capacidad de devolver cero cajas en imágenes sin tornillos, gracias al entrenamiento con negativos (fondos texturados como chapa de diamante).
- Interfaz conversacional de tipo image-text-to-text, con plantilla de diálogo propia definida en el repositorio.
- Soporte de decodificación greedy (temperature=0) con NMS 0.5.
- Idiomas de prompt: chino e inglés.
- No se documentan capacidades de razonamiento general, código, matemáticas, tool calling ni agentes; el modelo está orientado exclusivamente a la tarea de localización.

## Casos de uso

- Inspección de calidad en línea de producción: el modelo se integra en una cámara industrial que captura la pieza y devuelve todas las cajas de tornillos y tuercas para verificar presencia y recuento antes del empaquetado, aprovechando el F1@0.5 de 0.9558 sobre validación.
- Recuento automático de tornillos y tuercas en una bandeja o contenedor: con una sola inferencia se obtienen todas las cajas, lo que permite contar elementos sin postprocesado de propuestas.
- Verificación de montaje: comparar el número y la posición de tornillos detectados contra un patrón esperado para detectar piezas faltantes o mal colocadas en un ensamblaje.
- Preetiquetado para anotación: usar las cajas generadas como propuesta inicial en una herramienta de etiquetado, reduciendo el trabajo manual en la creación de nuevos datasets industriales.
- Detección en imágenes de alta resolución mediante teselado: para imágenes 4K o escenas con tornillos pequeños, dividir la imagen en bloques y ejecutar el modelo por bloque, ya que el reescalado a 1024 reduce la detección de objetos pequeños.
- Control de inventario visual: fotografiar cajas o estanterías de tornillería y contar elementos mediante las cajas devueltas, con la salvedad de que el modelo no distingue especificaciones ni materiales.
- Filtrado de imágenes negativas: descartar automáticamente capturas sin tornillos, ya que el modelo fue entrenado para devolver cero cajas en fondos sin objetivo.

## Benchmarks y rendimiento

Validación sobre 200 imágenes y 464 cajas anotadas, con emparejamiento greedy a IoU 0.5:

| Inferencia | TP | FP | FN | Precision | Recall | F1@0.5 | F1@0.75 |
|---|---|---|---|---|---|---|---|
| Por pares en lote | 433 | 9 | 31 | 0.9796 | 0.9332 | 0.9558 | 0.9227 |
| Imagen a imagen | 432 | 12 | 32 | 0.9730 | 0.9310 | 0.9515 | 0.9183 |

Calidad de localización: IoU medio de 0.8860, mediana de 0.9013, y un 51.0 % de cajas con IoU mayor o igual a 0.9.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB en bf16 para los pesos, más memoria para activaciones y procesamiento de imagen; se recomienda al menos 16 GB para trabajar con margen.
- GPU recomendadas: A100, H100 o RTX 4090 para producción; el entrenamiento se realizó en una única GPU de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, 4090, A5000, etc.); en 12 GB puede requerir cuantización o gestión cuidadosa de memoria.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo incluye código de arquitectura propio); el repositorio incluye `generate_utils.py` y `batch_infer.py` para la plantilla de diálogo y la decodificación. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locateanything-3b-bolt | Aprox. 3.5 B | No disponible | Grounding de una clase (tornillos y tuercas) | No disponible | Hugging Face |
| nvidia/LocateAnything-3B | Aprox. 3.5 B | No disponible | Grounding visual general | No disponible | Hugging Face (modelo base) |
| Detectores genéricos tipo YOLO/DETR | Variable (desde decenas de millones) | No aplica | Detección de objetos por clases predefinidas | Variable según versión | Amplia |

Frente al modelo base, locateanything-3b-bolt sacrifica generalidad a cambio de una precisión alta en una única clase industrial. Frente a detectores clásicos como YOLO o DETR, ofrece la ventaja de un prompt nominal en lugar de clases fijas, pero con mayor coste computacional y menor madurez de despliegue. No se dispone de datos de benchmarks comparativos directos con estas alternativas.

## Limitaciones y advertencias

- Solo detecta una clase: cabezas de tornillo y tuercas se tratan como la misma categoría, sin distinguir modelo, especificación ni material.
- Recall bajo en objetos pequeños: con el lado largo escalado a 1024, los objetivos de menos de 40 píxeles y los situados en los bordes de la imagen se detectan peor, y son la principal fuente de error.
- Fallo en solapamientos: cuando dos tornillos están muy próximos y pegados al borde, ocasionalmente una caja grande cubre ambos objetivos.
- Falsos positivos en condiciones extremas: en fondos de textura fuerte (chapa de diamante) el modelo aprendió a devolver cero cajas, pero con reflejos extremos pueden aparecer uno o dos falsos positivos.
- La decodificación por muestreo degrada el recall entre 3 y 5 puntos; debe usarse decodificación greedy (temperature=0) con NMS 0.5.
- Las cajas son adecuadas para localización y recuento, pero no deben usarse como medidas dimensionales.
- Licencia no disponible: antes de un uso comercial es imprescindible verificar los términos, tanto del modelo como del modelo base nvidia/LocateAnything-3B.
- Idiomas de prompt limitados a chino e inglés.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar ese código antes de desplegarlo en producción.
- Riesgo de alucinación de cajas en escenas fuera de la distribución de entrenamiento (fondos industriales distintos a los vistos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShikangWang/locateanything-3b-bolt
- Modelo base: https://huggingface.co/nvidia/LocateAnything-3B
