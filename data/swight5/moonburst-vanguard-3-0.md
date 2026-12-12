# Swight5/Moonburst-Vanguard-3.0

## Resumen

Moonburst Vanguard 3.0 es un modelo multimodal de tipo image-text-to-text publicado por el usuario Swight5 bajo licencia Apache-2.0. Se presenta como la tercera generación ("Wave-3") de la familia Moonburst, orientada a tareas de pointing de alta resolución, conteo exacto de objetos, grounding espacial dirigible y localización de bounding boxes por referencia. El modelo está diseñado específicamente para ejecutarse en memoria unificada de Apple Silicon, con un techo declarado de 18,0 GB.

El autor reporta un núcleo transformer multimodal cuantizado a 4 bits con capas DoRA fusionadas, junto con módulos en BF16/FP32 para visión, embeddings y una cabeza de predicción de puntos. El recuento de parámetros activos verificados es de 8.677.855.065, distribuidos en 8 shards que ocupan 6,865 GiB en disco. La model card insiste en la trazabilidad del entrenamiento y en la ausencia de pesos auxiliares inicializados aleatoriamente.

La relevancia del modelo radica en su enfoque declarado hacia benchmarks de pointing (PointBench, COCO val2017) con resultados antes/después de un ajuste DoRA de 100 pasos, y en su compatibilidad con `transformers` y endpoints. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que genera dudas sobre la disponibilidad efectiva de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con núcleo cuantizado a 4 bits y capas DoRA fusionadas; cabeza de predicción de puntos en BF16/FP32 |
| Parametros totales | 8.677.855.065 parámetros lógicos activos verificados (8 shards, 6,865 GiB) |
| Parametros activos | No aplica (no es MoE); se reportan 82.053.641 parámetros entrenados auditados (DoRA + point_predictor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit Affine (group_size=64) para el núcleo; BF16/FP32 para módulos de visión, embeddings y cabeza de puntos |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8 shards en `system2_vlm/`; `model.safetensors` de 298,72 MB con 444 tensores) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con un núcleo cuantizado a 4 bits Affine (group_size=64) en el que se han fusionado matemáticamente 144 capas DoRA, junto con módulos de alta precisión en BF16/FP32 para visión, embeddings y la cabeza `point_predictor` (7.514.633 parámetros). El modelo declara 156 capas fusionadas que incluyen los 12/12 tensores del `point_predictor`, con 0 NaN en los 1.007 tensores en disco. El recuento de parámetros se presenta como verificado programáticamente desde las cabeceras de los safetensors, sin doble conteo.

El entrenamiento consistió en 100 pasos de DoRA en 4 bits con MLX (r=32, alpha=64), junto con supervisión completa en BF16 del `point_predictor`, regularización KL anclada sin RAM extra (kl_beta=0.03) y revisión de errores activa cada 50 pasos sobre datos de pointing y referring deduplicados y verificados en licencia. El delta de pesos de entrenamiento reportado es ||W_mb − W_init||₂ = 17,857886, con 443/444 tensores actualizados y 0 NaN/Inf. La auditoría de fuga reporta 0 coincidencias SHA-256 y 0 coincidencias dHash perceptuales en los conjuntos de test congelados. El pico de memoria unificada fue de 15,28 GB en entrenamiento y 14,16 GB en evaluación completa.

## Capacidades

- Pointing de alta resolución con precisión sub-píxel sobre imágenes.
- Conteo exacto de múltiples objetos en escenas densas.
- Grounding espacial dirigible mediante instrucciones en lenguaje natural.
- Localización de bounding boxes por referencia (referring expression grounding).
- Procesamiento image-text-to-text multimodal.
- Evaluación reportada en PointBench (N=982) y COCO val2017 (N=500) en modos Direct System-2 y Dual-System Point-Guided.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Anotación automática de datasets de visión: el modelo puede generar puntos y bounding boxes por referencia sobre imágenes de entrenamiento, reduciendo el coste de etiquetado manual en pipelines de datos para detección y grounding.
- Conteo de objetos en inventario visual: adecuado para escenas con múltiples instancias gracias a su capacidad declarada de conteo exacto (115/196 en la métrica de counting reportada).
- Grounding espacial en asistentes de accesibilidad: un usuario describe un objeto y el modelo localiza su posición en la imagen, útil para describir escenas a personas con discapacidad visual.
- Verificación de stock en retail: localización y conteo de productos en estanterías a partir de imágenes capturadas por cámaras fijas, usando la cabeza de puntos para señalar instancias individuales.
- Robótica de manipulación guiada por referencia: integración del pointing como módulo de percepción que recibe una instrucción textual ("el vaso rojo") y devuelve coordenadas para el efector final.
- Análisis de documentos y capturas densas: la model card critica que Wave-2 degradaba texto pequeño por el downscaling a 224×224; Wave-3 declara procesar alta resolución, lo que lo hace apto para localizar campos en formularios escaneados.
- Evaluación comparativa de modelos de pointing: servir como baseline reproducible en PointBench y COCO val2017 con scripts de grading fijados y hashes SHA-256 de los JSONL.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| PointBench oficial (N=982) | Wave-2 | 138/982 (14,05%) |
| PointBench oficial (N=982) | Wave-3 entrenado | 651/982 (66,29%; 4,72× Wave-2) |
| PointBench oficial (N=982) | Base zero-shot | 695/982 (70,77%) |
| Counting | Wave-3 entrenado | 115/196 (58,67%; objetivo >45%) |
| COCO val2017 (N=500) | Zero-shot Direct System-2 | 92/500 (18,40%; mIoU 0,1923) |
| COCO val2017 (N=500) | Wave-3 entrenado Direct System-2 | 175/500 (35,00%; +16,60 pp; mIoU 0,3901; PiB 90,60%) |
| COCO val2017 (N=500) | Wave-2 Dual-System Point-Guided | 42,2% |
| COCO val2017 (N=500) | Wave-3 entrenado Dual-System Point-Guided | 438/500 (87,60%; Ref@75 80,40%; mIoU 0,8158) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 14,16 GB para evaluación completa (N=982 PointBench y N=500 COCO); 15,28 GB de pico en entrenamiento.
- Techo declarado: 18,0 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el modelo está diseñado explícitamente para Apple Silicon con memoria unificada; no se especifican GPU NVIDIA en la información disponible.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; el diseño apunta a equipos Apple con al menos 18 GB de memoria unificada.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PointBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonburst Vanguard 3.0 | 8,68 B lógicos (4-bit) | No disponible | 651/982 (66,29%) | Apache-2.0 | Repo HF con 0 descargas |
| Moonburst Wave-2 (2.0) | <1 B núcleo + 257M OCR | No disponible | 138/982 (14,05%) | No disponible | Versión previa de la misma familia |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos podrían no estar efectivamente publicados o accesibles.
- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües.
- La longitud de contexto no se especifica, lo que impide planificar cargas de trabajo con documentos o secuencias largas.
- El entrenamiento se realizó en 100 pasos de DoRA sobre un conjunto limitado; la generalización a dominios no vistos no está validada más allá de PointBench y COCO val2017.
- El modelo se presenta como ">=4B Class" pero reporta 8,68 B parámetros lógicos; la nomenclatura de la model card es internamente inconsistente.
- Los benchmarks son autoinformados por el autor y verificados con scripts propios; no hay evaluación independiente de terceros.
- Riesgo de alucinación en coordenadas y conteos fuera de la distribución de entrenamiento; el autor publica `FAILURE_CASES.md` con fallos retenidos, pero no se ha podido verificar su contenido.
- Aunque la licencia es Apache-2.0, la procedencia y licencia de los datos de entrenamiento se declaran "verificadas en licencia" sin detalle auditable en la información disponible.
- El diseño está acoplado a Apple Silicon y MLX; el despliegue en otras plataformas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Swight5/Moonburst-Vanguard-3.0
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
