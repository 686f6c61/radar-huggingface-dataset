# yuravolokitin/vv-relay-coco80

## Resumen

VV Relay R3 y R4 son dos checkpoints de investigación de detección de objetos derivados de H2-DETR-S, publicados por yuravolokitin (Volokitin Vision) en el repositorio `vv-relay-coco80`. El trabajo no presenta un modelo nuevo con mejoras de rendimiento, sino un resultado negativo documentado: evaluar si una cabeza de clasificación y estimación de calidad aprendida puede mejorar un detector congelado a igual profundidad de decodificador. R3 pierde 0,374 AP de caja frente al control nativo de tres bloques y R4 obtiene una ganancia estimada de 0,018 AP que el autor califica de no concluyente.

Los checkpoints son derivados no comerciales de H2-DETR-S, un detector basado en transformer (DETR) con backbone derivado de DINOv3 según los autores originales. Cada checkpoint contiene un diccionario de estado completo de PyTorch en un formato propio denominado `vv-relay/1`, con 9,36 M y 10,01 M de parámetros respectivamente. El repositorio ocupa 0,1 GB y no es compatible con las APIs `AutoModel` ni `pipeline` de Transformers.

La relevancia de esta publicación es metodológica: documenta controles emparejados, intervalos de confianza por bootstrap, latencias medidas y hashes de predicciones para que otros equipos puedan reproducir la comparación. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector tipo DETR (transformer) derivado de H2-DETR-S, con backbone y encoder congelados |
| Parametros totales | R3: 9.363.659; R4: 10.013.359 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos FP32 en los experimentos publicados) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | `other` / H2-DETR; uso exclusivamente no comercial, con licencia comercial separada de INTELLINDUST |
| Formato de pesos | `.pt` (state dict de PyTorch en formato propio `vv-relay/1`) |

Tabla adicional de checkpoints publicada por el autor:

| Checkpoint | Bloques de decodificador | Parametros | COCO box AP | AP50 | AP75 | Tamano |
|---|---:|---:|---:|---:|---:|---:|
| R3 | 3 | 9.363.659 | 52,066 | 68,97 | 56,52 | 37,7 MB |
| R4 | 4 | 10.013.359 | 52,939 | 70,24 | 57,41 | 40,3 MB |

## Arquitectura y entrenamiento

La arquitectura es un detector DETR con backbone, encoder, inicialización de queries y refinamiento de cajas congelados. R3 elimina el cuarto bloque del decodificador y su rama de cajas; R4 conserva los cuatro bloques. En ambos casos se sustituyen el clasificador y el estimador de calidad del decodificador por una cabeza nueva de 119.525 parámetros, lo que supone 87.124 parámetros adicionales en los módulos desplegados a igual profundidad. El entrenamiento combinó etiquetas de COCO con destilación de conocimiento desde el modelo completo (el detector de cuatro bloques), con asignación de etiquetas corregida sobre las 300 queries antes de muestrear 80 para entrenamiento.

El ajuste usó 12.288 imágenes de train2017, con subconjuntos separados de 512 y 1.654 imágenes para desarrollo y confirmación. El modelo padre ya había entrenado sobre train2017, lo que limita la independencia de la evaluación. R3 se seleccionó antes de evaluar val2017 y las comparaciones a igual profundidad se añadieron después de la validación. La evaluación cubre las 5.000 imágenes de COCO val2017 con 80 categorías, AP de caja promediada sobre IoU de 0,50 a 0,95 en pasos de 0,05, en escala 0-100, con un redimensionado bilineal de 640 × 640 por imagen, FP32 sobre M4 Max con MPS y batch de seis.

## Capacidades

- Detección de objetos con cajas delimitadoras sobre las 80 categorías de COCO.
- Salida de hasta 100 pares query/clase válidos por imagen, con puntuaciones de clasificación y cajas refinadas.
- Inferencia offline mediante la implementación de referencia documentada, sin necesidad de pesos padre separados.
- Carga segura con `torch.load(..., weights_only=True)`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No soportado por las APIs `AutoModel` y `pipeline` de Transformers debido al formato personalizado `vv-relay/1`.

## Casos de uso

- Reproducción de resultados negativos en investigación: el repositorio incluye el script de reproducción, los checksums SHA256 y el CSV con las nueve mediciones, lo que permite a un equipo de visión por computador replicar la comparación entre cabeza aprendida y control nativo a igual profundidad de decodificador.
- Estudio de destilación de conocimiento en detectores DETR: los checkpoints permiten analizar cómo se comporta una cabeza destilada de 119.525 parámetros cuando el resto del detector está congelado, y por qué el intercambio de puntuaciones en el modelo nativo de tres bloques cuesta 0,371 AP.
- Análisis de asignación de etiquetas en queries: el autor documenta la corrección de la asignación sobre 300 queries antes de muestrear 80, un punto de partida concreto para experimentos sobre matching en DETR.
- Evaluación metodológica de controles emparejados: el CSV con hashes de predicciones y el bootstrap emparejado de 1.000 réplicas con semilla 20261215 sirven como plantilla para diseñar evaluaciones estadísticamente rigurosas de variantes de detector.
- Benchmark de latencia en hardware Apple Silicon: las mediciones incluyen redimensionado, inferencia, conversión a CPU y decodificación top-k, con ocho calentamientos y 384 peticiones cronometradas en batch uno sobre 128 fotos predecodificadas, útiles como referencia para despliegues en MPS.
- Docencia y formación en detección de objetos: el caso ilustra de forma explícita cómo un cambio de cabeza aparentemente razonable puede degradar el rendimiento (R3 pierde en 62 de las 80 clases) y cómo detectar conclusiones no concluyentes (R4 comparte el 99,54 % de sus 100 mejores pares query/clase con el control nativo).

## Benchmarks y rendimiento

Comparación a igual profundidad de decodificador publicada por el autor:

| Bloques | AP nativo | AP Relay | Δ AP (Relay − nativo) | Intervalo 95 % emparejado | Latencia nativo / Relay (ms) |
|---|---:|---:|---:|---|---|
| 2 | 51,621 | — | — | — | — |
| 3 | 52,440 | 52,066 | −0,374 | [−0,522, −0,200] | 17,92 / 18,29 |
| 4 | 52,920 | 52,939 | +0,018 | [−0,002, +0,088] | 19,13 / 19,46 |

Datos adicionales del análisis: el control nativo de dos bloques ya superaba el umbral de 51 AP del estudio sin entrenamiento adicional. Intercambiar solo las puntuaciones en el modelo nativo de tres bloques costó 0,371 AP, y aplicar las correcciones de caja de Relay añadió otras 0,003 AP de pérdida. La latencia media proviene de la ejecución de revisión emparejada en el mismo Mac, con ocho calentamientos y 384 peticiones cronometradas en batch uno sobre 128 fotos predecodificadas; excluye E/S de disco y decodificación JPEG.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 40 MB de pesos en FP32 por checkpoint (37,7 MB en R3, 40,3 MB en R4), más el coste de activaciones del backbone y encoder congelados, no cuantificado en la información disponible.
- GPU recomendadas: no se especifican; los experimentos se ejecutaron en FP32 sobre un Apple M4 Max con backend MPS.
- Cabe en cualquier GPU de consumo: con menos de 10 M de parámetros en la cabeza y un backbone DETR estándar, cualquier RTX o GPU integrada moderna puede ejecutarlo.
- Opciones de despliegue: únicamente la implementación de referencia documentada en `REPRODUCE.md`, con `torch.load(..., weights_only=True)` y el archivo fuente upstream fijado. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, y las APIs `AutoModel` y `pipeline` de Transformers no admiten el formato `vv-relay/1`.
- Latencia y throughput: 18,29 ms (R3) y 19,46 ms (R4) de media por imagen en batch uno sobre M4 Max con MPS, incluyendo redimensionado, inferencia, conversión a CPU y decodificación top-k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COCO box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VV Relay R3 (este) | 9.363.659 | No aplica | 52,066 | H2-DETR, solo no comercial | Hugging Face, formato `.pt` propio |
| VV Relay R4 (este) | 10.013.359 | No aplica | 52,939 | H2-DETR, solo no comercial | Hugging Face, formato `.pt` propio |
| H2-DETR-S nativo, 3 bloques | No disponible | No aplica | 52,440 | H2-DETR | Checkpoint original en GitHub |
| H2-DETR-S nativo, 4 bloques | No disponible | No aplica | 52,920 | H2-DETR | Checkpoint original en GitHub |
| H2-DETR-S nativo, 2 bloques | No disponible | No aplica | 51,621 | H2-DETR | Checkpoint original en GitHub |

El resto de alternativas de la misma categoría (detectores DETR de tamaño similar) no están cubiertas en la información disponible.

## Limitaciones y advertencias

- Resultado negativo: R3 degrada el rendimiento en 0,374 AP y pierde en 62 de las 80 clases de COCO; R4 no demuestra una mejora concluyente (intervalo de confianza que cruza cero).
- Ambos checkpoints son más grandes y ligeramente más lentos que sus controles nativos a igual profundidad.
- Sesgo de evaluación: una sola semilla de entrenamiento y uso repetido de val2017, lo que limita las conclusiones estadísticas.
- El modelo padre ya había entrenado sobre train2017, por lo que las métricas de ajuste no son independientes.
- Los resultados no establecen precisión en otros conjuntos de datos, escenas nativas 4K/8K ni COCO test-dev.
- La evaluación usa un único redimensionado bilineal de 640 × 640, sin tiling, volteos ni ensembles; el rendimiento en resoluciones altas no está caracterizado.
- Restricción de licencia: uso exclusivamente no comercial. El uso comercial requiere una licencia separada de INTELLINDUST. Los términos Apache-2.0 del código de ejemplo no se extienden a los pesos.
- Formato propietario `vv-relay/1`: no es compatible con `AutoModel` ni `pipeline` de Transformers, lo que complica la integración en pipelines estándar.
- No hay información sobre sesgos, riesgo de alucinación en el sentido de falsos positivos por clase, ni cobertura multilingüe porque el modelo no procesa lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuravolokitin/vv-relay-coco80
- Checkpoint R3: https://huggingface.co/yuravolokitin/vv-relay-coco80/resolve/main/VV-Relay-R3.pt
- Checkpoint R4: https://huggingface.co/yuravolokitin/vv-relay-coco80/resolve/main/VV-Relay-R4.pt
- Guía de reproducción: https://huggingface.co/yuravolokitin/vv-relay-coco80/blob/main/REPRODUCE.md
- Checksums: https://huggingface.co/yuravolokitin/vv-relay-coco80/blob/main/SHA256SUMS
- Mediciones completas (CSV): https://huggingface.co/yuravolokitin/vv-relay-coco80/blob/main/relay-controls.csv
- Licencia H2-DETR: https://huggingface.co/yuravolokitin/vv-relay-coco80/blob/main/LICENSE-H2-DETR.md
- NOTICE: https://huggingface.co/yuravolokitin/vv-relay-coco80/blob/main/NOTICE
- Modelos VV Field (arquitectura distinta): https://huggingface.co/yuravolokitin/vv-field-coco80
- H2-DETR (proyecto): https://intellindust-ai-lab.github.io/projects/H2-DETR/
- H2-DETR (código fuente fijado): https://github.com/Intellindust-AI-Lab/H2-DETR/tree/decdc730f7b0a711d5f36fcd1bb0b4713b73b694
- Checkpoint original H2-DETR: https://github.com/capsule2077/H2-DETR/releases/tag/v1
- DINOv3 (backbone destilado según los autores): https://github.com/facebookresearch/dinov3
