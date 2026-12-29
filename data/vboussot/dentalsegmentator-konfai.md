# VBoussot/DentalSegmentator-KonfAI

## Resumen

DentalSegmentator-KonfAI es una adaptación al framework KonfAI del modelo DentalSegmentator, una red neuronal de segmentación volumétrica para imágenes de tomografía computarizada (CT) y tomografía computarizada de haz cónico (CBCT) del área dento-maxilo-facial. Lo desarrolla VBoussot a partir de los pesos originales de Dot et al. (SlicerDentalSegmentator), convertidos sin reentrenamiento, y resuelve la tarea de separar automáticamente maxilar superior, mandíbula, dientes superiores, dientes inferiores y canal mandibular en volúmenes 3D.

El modelo se basa en nnU-Net v2 (`3d_fullres`, arquitectura PlainConvUNet, fold 0 del Dataset111_453CT) con un parche de entrada de [160, 128, 112] vóxeles reescalado a 0,45 × 0,45 × 0,31 mm. Su relevancia actual es práctica: mantiene los resultados del modelo original (Dice de 0,950 a 0,985 frente a él) mientras reduce el tiempo de inferencia de 60,7 s a 15,9 s y el pico de RAM de 6,4 GB a 2,3 GB en una misma GPU RTX PRO 5000 (24 GB), lo que facilita su uso clínico y de investigación en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 `3d_fullres`, PlainConvUNet (red convolucional 3D) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de KonfAI) |
| Idiomas soportados | no disponible (modelo no textual) |
| Licencia | CC BY 4.0 para los pesos; Apache-2.0 para los ficheros de configuración |
| Formato de pesos | formato KonfAI (adaptación de los pesos nnU-Net originales); tamaño del repo 0,7 GB |

## Arquitectura y entrenamiento

El modelo es una red convolucional 3D de segmentación semántica derivada de nnU-Net v2, en concreto el `PlainConvUNet` de la configuración `3d_fullres` del fold 0 del Dataset111_453CT, entrenado originalmente por Dot et al. sobre datos de CT y CBCT dentales. Los pesos no se han reentrenado: se han convertido de forma exacta desde la release v1.0.0-alpha de SlicerDentalSegmentator al formato de KonfAI, manteniendo parche de [160, 128, 112] vóxeles y resolución de 0,45 × 0,45 × 0,31 mm.

El modelo predice cinco etiquetas: 1 Maxilla & Upper Skull, 2 Mandible, 3 Upper Teeth, 4 Lower Teeth y 5 Mandibular canal. Se entrenó con mirroring en todos los ejes, por lo que el despliegue permite TTA con hasta 7 copias espejo (`--tta 7`) y un mapa de incertidumbre por vóxel (`-uncertainty`) que mide la proporción de copias que discrepan de la mayoría. No se han documentado en la información disponible detalles sobre número de tokens, composición exacta del dataset ni fases de RLHF/DPO, al tratarse de un modelo de segmentación no generativo.

## Capacidades

- Segmentación semántica 3D de cinco estructuras en CT y CBCT: maxilar superior y cráneo superior, mandíbula, dientes superiores, dientes inferiores y canal mandibular.
- Procesamiento volumétrico a resolución de 0,45 × 0,45 × 0,31 mm con parches de [160, 128, 112] vóxeles.
- Inferencia con TTA especular de hasta 7 copias (`--tta 7`) para mejorar la robustez.
- Estimación de incertidumbre por vóxel (`-uncertainty`) basada en el acuerdo entre copias TTA.
- Integración con KonfAI 1.9.2 o superior mediante el runner `konfai-apps infer` y con 3D Slicer mediante SlicerKonfAI.
- No soporta tool calling, agentes, generación de texto, visión general ni capacidades multilingües por ser un modelo específico de segmentación de imagen médica.

## Casos de uso

- Planificación quirúrgica dental y maxilofacial: obtención automática de máscaras de maxilar, mandíbula, dientes y canal mandibular a partir de un CBCT para medir distancias a estructuras críticas (por ejemplo, el canal mandibular en implantes).
- Análisis de canal mandibular en implantología: la etiqueta 5 localiza el trayecto del nervio frente a la reconstrucción manual vóxel a vóxel, reduciendo el tiempo de delineado.
- Segmentación automática de dientes antes de ortodoncía o cirugía: las etiquetas 3 y 4 separan arcada superior e inferior sobre escáneres CBCT con una salida consistente entre pacientes.
- Anonimización o recorte anatómico de estudios: el modelo aísla cráneo y dientes para recortar volúmenes antes de su almacenamiento o envío a otras herramientas.
- Docencia y validación de lectores humanos: la estimación de incertidumbre (`-uncertainty`) señala vóxeles donde el propio modelo discrepa, útil para revisión cualificada en formación.
- Integración en pipelines de imagen médica: mediante KonfAI o SlicerKonfAI se puede encadenar la segmentación con mediciones y reconstrucciones 3D reproducibles en cohortes de investigación.
- Evaluación comparativa de modelos de segmentación: al ser una conversión fiel del nnU-Net original con tiempos de inferencia inferiores (15,9 s frente a 60,7 s y 2,3 GB frente a 6,4 GB), sirve como referencia de rendimiento en estudios con la misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible con métricas tipo MMLU, HumanEval o GSM8K, porque el modelo no es textual. La única comparativa disponible es funcional frente al modelo nnU-Net original en un CBCT de 3D Slicer (PostDentalSurgery, 360 × 360 × 330, 0,5 mm), con los mismos pesos, misma compilación de PyTorch (2.12.1, cu13.0) y una NVIDIA RTX PRO 5000 (24 GB), sin TTA:

| Herramienta | Tiempo | Pico RAM | Dice frente al original (etiquetas 1–5) |
|---|---|---|---|
| KonfAI | 15,9 s | 2,3 GB | 0,976 / 0,985 / 0,984 / 0,982 / 0,950 |
| nnU-Net original | 60,7 s | 6,4 GB | referencia; con TTA espejo: 0,988 / 0,985 / 0,988 / 0,982 / 0,934 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la prueba publicada usa una NVIDIA RTX PRO 5000 de 24 GB, con pico de RAM de 2,3 GB en KonfAI.
- GPU recomendadas: NVIDIA RTX PRO 5000 (24 GB) es la única probada en la documentación; no se especifican alternativas.
- Cabe en GPU de consumo: no disponible; no hay datos publicados para RTX 4090, 3090 u otras GPU de consumo.
- Opciones de despliegue: runner de KonfAI (`konfai-apps infer VBoussot/DentalSegmentator-KonfAI:DentalSegmentator -i input_cbct.nii.gz -o output/`, requiere KonfAI 1.9.2 o superior) y SlicerKonfAI como interfaz interactiva en 3D Slicer.
- Latencia y throughput: 15,9 s por volumen de 360 × 360 × 330 a 0,5 mm sin TTA con KonfAI, frente a 60,7 s del nnU-Net original; con `--tta 7` el tiempo aumentaría proporcionalmente, aunque el factor exacto no está documentado.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Licencia | Velocidad (mismo CBCT) | Disponibilidad |
|---|---|---|---|---|---|
| DentalSegmentator-KonfAI (este) | CT/CBCT dento-maxilo-facial, 5 etiquetas | nnU-Net v2 3d_fullres PlainConvUNet convertido a KonfAI | CC BY 4.0 (pesos), Apache-2.0 (configs) | 15,9 s, 2,3 GB RAM | Hugging Face, 4465 descargas, 1 like |
| DentalSegmentator original (SlicerDentalSegmentator) | Misma tarea y pesos | nnU-Net v2 3d_fullres | Apache-2.0 (código); pesos en Zenodo CC BY 4.0 | 60,7 s, 6,4 GB RAM | GitHub y Zenodo, release v1.0.0-alpha |
| Otros modelos de segmentación CBCT | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Es una conversión de pesos sin reentrenamiento: hereda sesgos y errores del DentalSegmentator original, incluido el sesgo de dominio del dataset de entrenamiento (Dataset111_453CT) y la posible degradación en protocolos de adquisición distintos.
- Riesgo de alucinación o segmentación errónea en estructuras finas: el canal mandibular (etiqueta 5) obtiene el Dice más bajo frente al original (0,950) y puede requerir revisión cualificada antes de cualquier uso clínico.
- Resolución fija de reescalado (0,45 × 0,45 × 0,31 mm) y parche [160, 128, 112]: los estudios con campos de visión o grosores de corte atípicos pueden requerir preprocesado y validación adicional.
- Requiere el framework KonfAI 1.9.2 o superior o SlicerKonfAI; no se documenta formato ONNX operativo para inferencia directa, aunque la etiqueta del repositorio es onnx.
- Licencia CC BY 4.0: el uso comercial está permitido, pero obliga a citar las publicaciones de Dot et al. y el framework nnU-Net (Isensee et al.) y a reconocer la autoría; los ficheros de configuración son Apache-2.0.
- No se documentan garantías de rendimiento fuera del hardware y muestra publicados; en producción se recomienda validar con estudios propios y usar `--tta 7` y `-uncertainty` cuando la precisión en canal mandibular sea crítica.
- No es un modelo de lenguaje ni generativo: no soporta texto, idiomas, tool calling ni otras capacidades de la categoría LLM.

## Enlaces

- Hugging Face: https://huggingface.co/VBoussot/DentalSegmentator-KonfAI
- Repositorio original DentalSegmentator: https://github.com/gaudot/SlicerDentalSegmentator
- Release original v1.0.0-alpha: https://github.com/gaudot/SlicerDentalSegmentator/releases/tag/v1.0.0-alpha
- Framework KonfAI: https://github.com/vboussot/KonfAI
- Interfaz SlicerKonfAI: https://github.com/vboussot/SlicerKonfAI
- Pesos y publicación en Zenodo: https://doi.org/10.5281/zenodo.10829674
- Paper DentalSegmentator (Journal of Dentistry, 2024): https://doi.org/10.1016/j.jdent.2024.105130
- Paper nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
