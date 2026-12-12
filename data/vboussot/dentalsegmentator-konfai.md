# VBoussot/DentalSegmentator-KonfAI

## Resumen

DentalSegmentator-KonfAI es una adaptación al framework KonfAI del modelo DentalSegmentator, una red de segmentación semántica 3D para imágenes de tomografía computarizada (CT) y tomografía computarizada de haz cónico (CBCT) del complejo dento-maxilo-facial. Lo desarrolla VBoussot a partir de los pesos originales publicados por Dot et al. (Universidad de Ginebra), y resuelve un problema concreto en radiología dental y cirugía maxilofacial: delimitar automáticamente el maxilar superior, la mandíbula, los dientes superiores e inferiores y el canal mandibular en un volumen 3D.

Técnicamente no es un modelo de lenguaje ni un transformer generativo, sino una U-Net convolucional 3D configurada por nnU-Net v2 (PlainConvUNet, variante `3d_fullres`), entrenada sobre el dataset Dataset111_453CT. La conversión a KonfAI es weight-exact: no hay reentrenamiento, solo un cambio de formato de pesos y de motor de inferencia, con el objetivo de acelerar la ejecución y reducir el consumo de memoria.

Su relevancia ahora es práctica: mantiene la calidad de segmentación del modelo original (Dice entre 0,950 y 0,985 frente a las salidas del nnU-Net original) mientras reduce el tiempo de inferencia de 60,7 s a 15,9 s y el pico de RAM de 6,4 GB a 2,3 GB sobre el mismo hardware (NVIDIA RTX PRO 5000 de 24 GB). El repositorio ocupa 0,6 GB y la licencia es CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 `3d_fullres`, PlainConvUNet (U-Net convolucional 3D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en el formato nativo de KonfAI) |
| Idiomas soportados | no aplica (modelo de segmentacion de imagen medica) |
| Licencia | CC BY 4.0 (pesos); ficheros de configuracion y `build.py` en Apache-2.0 |
| Formato de pesos | formato propio de KonfAI (convertido desde nnU-Net, weight-exact) |

Datos adicionales de la model card: parche de entrada `[160, 128, 112]`, reescalado a 0,45 × 0,45 × 0,31 mm, 5 etiquetas de salida, 1 solo modelo en el ensemble, fold 0 del Dataset111_453CT.

## Arquitectura y entrenamiento

La arquitectura es una U-Net convolucional 3D completa (PlainConvUNet) generada por la configuración automática de nnU-Net v2, en la variante `3d_fullres`. El modelo procesa volúmenes de CT/CBCT reescalados a una resolución de vóxel de 0,45 × 0,45 × 0,31 mm y trabaja con parches de 160 × 128 × 112 vóxeles. La salida son cinco clases: maxilar superior y cráneo superior, mandíbula, dientes superiores, dientes inferiores y canal mandibular. Se trata del fold 0 del Dataset111_453CT, con un único modelo en el ensemble.

No hay información disponible sobre el número exacto de volúmenes de entrenamiento, la composición del dataset ni el número de épocas. Sí se indica que el entrenamiento original usó aumento de datos con espejado (mirroring) en todos los ejes, lo que permite aplicar TTA con hasta 7 copias espejadas aleatorias en inferencia. La conversión a KonfAI se realizó con el script `build.py` y es exacta en pesos: no hubo reentrenamiento ni ajuste fino, por lo que las capacidades del modelo son idénticas a las del DentalSegmentator original.

## Capacidades

- Segmentación semántica 3D de cinco estructuras anatómicas en CT y CBCT: maxilar superior y cráneo superior, mandíbula, dientes superiores, dientes inferiores y canal mandibular.
- Procesamiento de volúmenes completos de TC/CBCT con reescalado automático a la resolución de entrenamiento.
- Test-time augmentation (TTA) con hasta 7 copias espejadas aleatorias, aprovechando que el modelo se entrenó con mirroring en todos los ejes.
- Estimación de incertidumbre por vóxel mediante la varianza de las etiquetas entre las copias TTA (opción `-uncertainty`).
- Ejecución mediante un runner genérico de línea de comandos (`konfai-apps infer`) y de forma interactiva a través de SlicerKonfAI.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.

## Casos de uso

- Planificación de cirugía maxilofacial: la segmentación de mandíbula, maxilar y canal mandibular permite generar modelos 3D de la anatomía del paciente para planificar osteotomías y evaluar la posición del nervio mandibular antes de intervenir.
- Implantología dental: la separación de dientes superiores e inferiores y del hueso maxilar facilita la medición de volumen óseo disponible y la selección de la posición del implante.
- Ortodoncia y análisis cefalométrico: la delimitación automática de dientes y maxilares permite calcular angulaciones, apiñamientos y relaciones esqueléticas sin trazado manual.
- Extracción del canal mandibular para evaluación de riesgo nervioso: la etiqueta 5 aísla el nervio mandibular, útil en cirugía de terceros molares y en la evaluación de proximidad a estructuras críticas.
- Generación de mallas para impresión 3D e impresión de modelos quirúrgicos: la salida de segmentación se puede postprocesar para obtener superficies del maxilar y la mandíbula destinadas a guías quirúrgicas.
- Investigación retrospectiva a gran escala: el bajo consumo de memoria (2,3 GB de pico) y los 15,9 s por volumen permiten procesar cohortes grandes de CBCT en un solo equipo con GPU de 24 GB.
- Control de calidad y cuantificación de incertidumbre: la opción `-uncertainty` permite marcar regiones donde el modelo duda, útil para revisión asistida por radiólogo.

## Benchmarks y rendimiento

La model card no incluye métricas Dice frente a una referencia manual (ground truth), sino un acuerdo con las salidas del modelo original de nnU-Net sobre el CBCT `PostDentalSurgery` de Slicer (360 × 360 × 330, 0,5 mm), con los mismos pesos y build de PyTorch (2.12.1, cu13.0) sobre una NVIDIA RTX PRO 5000 de 24 GB, sin TTA.

| Herramienta | Tiempo | Pico de RAM |
|---|---|---|
| KonfAI | 15,9 s | 2,3 GB |
| Original (nnU-Net) | 60,7 s | 6,4 GB |

| Etiqueta | Dice KonfAI vs. original | Dice original con/sin TTA |
|---|---|---|
| 1 Maxilar superior y cráneo | 0,976 | 0,988 |
| 2 Mandíbula | 0,985 | 0,985 |
| 3 Dientes superiores | 0,984 | 0,988 |
| 4 Dientes inferiores | 0,982 | 0,982 |
| 5 Canal mandibular | 0,950 | 0,934 |

No se han publicado resultados de benchmarks contra anotaciones manuales independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pico de RAM reportado es de 2,3 GB con parche `[160, 128, 112]` y sin TTA. Con TTA de 7 copias el consumo de memoria y el tiempo de cómputo aumentan aproximadamente en proporción al número de pasadas.
- GPU recomendadas: el benchmark se realizó sobre una NVIDIA RTX PRO 5000 de 24 GB. Dado el bajo consumo de memoria, es razonable esperar que funcione en GPUs consumer con 8-12 GB de VRAM, aunque no se aportan medidas concretas.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 (8-12 GB) y superiores, aunque no hay cifras publicadas para esos modelos.
- Opciones de despliegue: runner `konfai-apps infer` (línea de comandos), SlicerKonfAI (interfaz interactiva en 3D Slicer) y el propio framework KonfAI. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 15,9 s por volumen de 360 × 360 × 330 vóxeles sin TTA en RTX PRO 5000; el modelo original tarda 60,7 s en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Modalidad | Etiquetas | Licencia | Inferencia |
|---|---|---|---|---|---|
| DentalSegmentator-KonfAI | nnU-Net v2 PlainConvUNet 3D | CT / CBCT | 5 | CC BY 4.0 | 15,9 s, 2,3 GB RAM (RTX PRO 5000) |
| DentalSegmentator (original, nnU-Net) | nnU-Net v2 PlainConvUNet 3D | CT / CBCT | 5 | CC BY 4.0 | 60,7 s, 6,4 GB RAM (RTX PRO 5000) |
| nnU-Net genérico | nnU-Net v2 (configuración automática) | Cualquier modalidad 3D | Depende del dataset | Apache-2.0 | Depende de la configuración |

La comparación más directa es con el DentalSegmentator original, del que este modelo es una conversión weight-exact: misma calidad (Dice 0,950-0,985 frente a las salidas del original) y menor coste computacional. Frente a nnU-Net genérico, la ventaja es que este modelo ya está entrenado y configurado para la anatomía dental, sin necesidad de reentrenar. No se dispone de datos de otros segmentadores dentales open source en la información proporcionada.

## Limitaciones y advertencias

- Modelo de segmentación de imagen médica: no genera texto, no razona y no admite instrucciones en lenguaje natural. Cualquier uso fuera de segmentación de CT/CBCT dento-maxilo-facial no está soportado.
- El modelo se distribuye sin garantías clínicas. No se han publicado métricas contra anotaciones manuales independientes en la información disponible, por lo que no debe usarse como única fuente en decisiones clínicas.
- Riesgo de error en anatomías atípicas, artefactos metálicos (implantes, prótesis, ortodoncia) o volúmenes con campo de visión limitado; la incertidumbre por vóxel puede ayudar a detectarlos, pero no los corrige.
- La resolución de entrada está fijada por el reescalado a 0,45 × 0,45 × 0,31 mm; volúmenes con vóxeles muy anisotrópicos o fuera de ese rango pueden degradar la segmentación.
- El canal mandibular es la etiqueta con menor acuerdo (Dice 0,950 frente al original), lo que sugiere mayor variabilidad en estructuras finas.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a los autores originales (Dot et al.) y citar los artículos indicados en la model card. Los ficheros de configuración y `build.py` están bajo Apache-2.0.
- El modelo se apoya en el framework KonfAI y en la librería `konfai`; la reproducibilidad fuera de ese ecosistema requiere el runner adecuado o la conversión de pesos.
- No hay información sobre sesgos demográficos ni sobre el equilibrio del dataset de entrenamiento (edad, sexo, procedencia), lo que limita la evaluación de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VBoussot/DentalSegmentator-KonfAI
- DentalSegmentator original (SlicerDentalSegmentator): https://github.com/gaudot/SlicerDentalSegmentator
- Release v1.0.0-alpha del modelo original: https://github.com/gaudot/SlicerDentalSegmentator/releases/tag/v1.0.0-alpha
- Pesos originales en Zenodo: https://doi.org/10.5281/zenodo.10829674
- Framework KonfAI: https://github.com/vboussot/KonfAI
- SlicerKonfAI (interfaz interactiva): https://github.com/vboussot/SlicerKonfAI
- Artículo DentalSegmentator (Journal of Dentistry, 2024): https://doi.org/10.1016/j.jdent.2024.105130
- Artículo nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
