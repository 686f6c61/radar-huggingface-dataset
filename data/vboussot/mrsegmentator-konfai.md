# VBoussot/MRSegmentator-KonfAI

## Resumen

MRSegmentator-KonfAI es una adaptación acelerada con KonfAI del modelo MRSegmentator, un sistema de segmentación multiórgano para resonancia magnética (y también TC) que delimita 40 estructuras anatómicas. Lo desarrolla VBoussot como reimplementación del MRSegmentator original de hhaentze, y se distribuye bajo licencia Apache 2.0 a través de Hugging Face con la librería konfai.

El modelo resuelve la tarea de segmentación anatómica volumétrica en imágenes médicas 3D. Se trata de una residual UNet 3D que opera sobre parches de [96, 128, 160] vóxeles, con las imágenes remuestreadas a 1,5 mm, y que emplea un ensemble de 5 folds. Su relevancia actual radica en que consigue entre 1,2 y 1,7 veces más velocidad y entre 1,4 y 5,4 veces menos RAM de host que la implementación original, manteniendo la misma calidad de segmentación.

Frente al MRSegmentator original, esta versión traslada el acumulador de resultados a la GPU y hace streaming para acotar el consumo de memoria, lo que permite procesar volúmenes grandes con requisitos de RAM mucho menores. El paquete se instala vía pip como `mrsegmentator-konfai` y también puede ejecutarse con el runner genérico de KonfAI o de forma interactiva desde SlicerKonfAI.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Residual UNet 3D (segmentación de imágenes médicas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; parche de entrada [96, 128, 160] vóxeles, remuestreo a 1,5 mm |
| Tipos de cuantizacion | no disponible (modelo de segmentación, no LLM) |
| Idiomas soportados | no aplica (modelo de imagen); etiquetas anatómicas en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos para la librería konfai (tamaño del repo: 2,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es una residual UNet 3D que procesa parches volumétricos de [96, 128, 160] vóxeles tras remuestrear la imagen a 1,5 mm de resolución. El modelo produce 40 etiquetas anatómicas y se ejecuta como un ensemble de 5 folds, de los cuales por defecto se usan 2 (`-f 2`) para equilibrar velocidad y precisión, pudiendo activarse los 5 (`-f 5`).

No se dispone en la información proporcionada de detalles sobre el número de volúmenes de entrenamiento, la composición del dataset ni si hubo fases de ajuste fino específicas. La innovación técnica destacable de esta adaptación es de índole de inferencia: el acumulador de resultados reside en la GPU y se hace streaming para acotar la memoria, el tamaño de lote se selecciona automáticamente según la VRAM libre y se puede sobrescribir con `--patch-size` y `--batch-size`. Esto reduce el uso de RAM de host de forma drástica en volúmenes grandes (de 37,4 GB a 6,9 GB en el caso L) a costa de un mayor consumo de VRAM.

## Capacidades

- Segmentación multiórgano en resonancia magnética: delimita 40 estructuras anatómicas en imágenes 3D.
- Segmentación también aplicable a TC según la descripción corta de la model card.
- Procesamiento de volúmenes 3D completos con remuestreo interno a 1,5 mm.
- Ensemble de folds configurable (por defecto 2, hasta 5) para mejorar la robustez.
- Ejecución por línea de comandos mediante `mrsegmentator-konfai segment`.
- Ejecución con el runner genérico de KonfAI (`konfai-apps infer`).
- Integración interactiva en SlicerKonfAI con diálogo avanzado para ajustar patch size y batch size.
- Selección automática del tamaño de lote según la VRAM libre.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión/segmentación.

## Casos de uso

- Segmentación anatómica en estudios de investigación con RM: el modelo etiqueta 40 estructuras en un volumen completo, lo que permite análisis morfométrico y volumétrico automatizado sin anotación manual.
- Preprocesado para pipelines de radiómica: la segmentación de órganos sirve como paso previo para extraer regiones de interés y calcular características radiómicas de forma reproducible.
- Planificación quirúrgica y radioterapia: la delimitación de órganos de riesgo y estructuras diana sobre RM o TC facilita la planificación, con la ventaja de que el ensemble de folds aporta robustez.
- Procesamiento por lotes en servidores con GPU: gracias al streaming y a la selección automática de lote, se pueden encolar volúmenes grandes en una RTX PRO 5000 de 24 GB manteniendo la RAM de host por debajo de 7 GB.
- Integración en estaciones de trabajo clínicas con Slicer: mediante SlicerKonfAI, el personal puede lanzar la segmentación de forma interactiva y ajustar parámetros sin escribir código.
- Investigación con datasets públicos: el modelo puede aplicarse a volúmenes de referencia como los de SynthRAD2025 para generar máscaras de comparación entre métodos.
- Aceleración de estudios comparativos: al ser entre 1,2 y 1,7 veces más rápido que el original, reduce el tiempo de experimentación en barridos de parámetros o validaciones cruzadas.

## Benchmarks y rendimiento

Los datos de rendimiento publicados comparan KonfAI frente al MRSegmentator original con los cinco folds ensamblados (`-f 5`), misma build de PyTorch (2.12.1, cu13.0) y una única NVIDIA RTX PRO 5000 (24 GB). La RAM pico es el resident set del árbol de procesos y la VRAM pico se mide sobre la línea base.

| Caso (vóxeles) | Herramienta | Tiempo | RAM pico | VRAM pico |
|---|---|---|---|---|
| S (248 × 246 × 141) | KonfAI | 15 s | 5,2 GB | 18,2 GB |
| S (248 × 246 × 141) | Original | 19 s | 7,2 GB | 3,0 GB |
| M (249 × 246 × 246) | KonfAI | 21 s | 5,3 GB | 16,3 GB |
| M (249 × 246 × 246) | Original | 24 s | 8,5 GB | 3,8 GB |
| L (512 × 512 × 531) | KonfAI | 86 s | 6,9 GB | 20,6 GB |
| L (512 × 512 × 531) | Original | 143 s | 37,4 GB | 14,9 GB |

No se han publicado métricas de calidad de segmentación (Dice, IoU u otras) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 16,3 y 20,6 GB con el ensemble completo de 5 folds según el caso; con el valor por defecto `-f 2` el consumo es menor y la ejecución más rápida que la tabla.
- GPU recomendadas: NVIDIA RTX PRO 5000 (24 GB) es la referencia medida; se requiere una GPU con suficiente VRAM para el acumulador residente.
- Cabe en GPU de consumo solo si disponen de VRAM suficiente; con 16 GB o menos conviene reducir folds o ajustar `--patch-size` y `--batch-size`.
- El tamaño de lote se autoselecciona según la VRAM libre; se puede forzar con `--batch-size`.
- Opciones de despliegue: paquete pip `mrsegmentator-konfai`, runner genérico `konfai-apps infer`, e interfaz interactiva SlicerKonfAI.
- Latencia medida: 15 s (caso S), 21 s (caso M) y 86 s (caso L) con 5 folds en RTX PRO 5000.
- RAM de host: 5,2–6,9 GB en los tres casos, frente a 7,2–37,4 GB del original.

## Comparativa con modelos similares

| Modelo | Arquitectura | Estructuras | Ensemble | Licencia | Velocidad (caso L) | RAM pico (caso L) |
|---|---|---|---|---|---|---|
| MRSegmentator-KonfAI | Residual UNet 3D | 40 | 5 folds (2 por defecto) | Apache 2.0 | 86 s | 6,9 GB |
| MRSegmentator original | Residual UNet 3D | 40 | 5 folds | no disponible en la información | 143 s | 37,4 GB |

No se dispone en la información proporcionada de otros modelos comparables de segmentación multiórgano (por ejemplo, variantes de nnU-Net o TotalSegmentator) con datos verificables, por lo que la comparativa se limita al modelo original del que deriva.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Los resultados de segmentación dependen de la modalidad y del protocolo de adquisición; la model card no detalla el dominio exacto de entrenamiento ni la robustez ante artefactos.
- No se han publicado métricas de calidad (Dice, IoU) en la información disponible, por lo que la precisión clínica no puede verificarse con los datos aportados.
- El ensemble completo de 5 folds requiere hasta 20,6 GB de VRAM, lo que puede exceder GPUs de consumo.
- El modelo no sustituye la revisión de un especialista; cualquier uso clínico requiere validación externa y cumplimiento normativo.
- La licencia Apache 2.0 permite uso comercial, pero la imagen de previsualización procede de SynthRAD2025 bajo CC BY-NC 4.0, con restricciones no comerciales para ese material concreto.
- El repositorio tiene un tamaño de 2,5 GB y pocas descargas (194), lo que indica una adopción todavía limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/VBoussot/MRSegmentator-KonfAI
- MRSegmentator original: https://github.com/hhaentze/MRSegmentator
- KonfAI: https://github.com/vboussot/KonfAI
- PyPI del paquete: https://pypi.org/project/mrsegmentator-konfai/
- SlicerKonfAI: https://github.com/vboussot/SlicerKonfAI
- Dataset de la imagen de previsualización (SynthRAD2025): https://zenodo.org/records/14918089
