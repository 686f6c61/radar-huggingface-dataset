# VBoussot/ImpactSynth

## Resumen

IMPACT-Synth (publicado como TotalSynth en su documentación) es una familia de modelos de síntesis de TC sintético (sCT, *synthetic CT*) a partir de imágenes de resonancia magnética (MRI) y de tomografía computarizada de haz cónico (CBCT), orientada a radioterapia. Lo desarrolla VBoussot sobre el framework KonfAI y cubre la zona anatómica desde la cabeza hasta la pelvis. El repositorio contiene cuatro aplicaciones (MR, CBCT, MR_CBCT y Finetune) que comparten una única red.

La arquitectura es un U-Net++ 2.5D con codificador ResNet-34 de 26,1 M de parámetros: entran cinco cortes axiales adyacentes y se predice el corte central en unidades Hounsfield. Cada aplicación incluye cinco checkpoints de validación cruzada que pueden promediarse en inferencia, además de TTA y estimación de incertidumbre. La relevancia actual radica en que la generación de sCT es un paso crítico para planificación basada en MRI y para el guiado por imagen en radioterapia adaptativa, y estos pesos se distribuyen con licencia Apache 2.0, con utilidades para ejecución por línea de comandos, Python y extensión de 3D Slicer.

El modelo está entrenado con pares públicos de los retos SynthRAD2023 y SynthRAD2025 registrados mediante IMPACT-Reg, con los campos de deformación publicados para auditar la supervisión. Se distribuye como pesos safetensors y ONNX, con un tamaño de repositorio de 15,8 GB, y acumula más de 10 000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net++ 2.5D con codificador ResNet-34 |
| Parametros totales | 26,1 M |
| Parametros activos | No aplica (red densa, no MoE) |
| Longitud de contexto | No disponible (entrada de 5 cortes axiales adyacentes por inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de imagen; metadatos de idioma no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`CV_0.safetensors` a `CV_4.safetensors`); exportación ONNX disponible |

## Arquitectura y entrenamiento

Todas las variantes comparten una misma red: un U-Net++ 2.5D con codificador ResNet-34 de 26,1 millones de parámetros que toma cinco cortes axiales consecutivos como entrada y devuelve el TC sintético del corte central. Cada aplicación incluye cinco checkpoints de validación cruzada (`CV_0` a `CV_4`) que pueden combinarse en inferencia, junto con test-time augmentation (TTA) de factor 2 y mapas de incertidumbre derivados del conjunto de inferencia.

Los datos de entrenamiento son pares CT-planificación/MRI o CT-planificación/CBCT de los retos públicos SynthRAD2023 (encéfalo y pelvis) y SynthRAD2025 (cabeza y cuello, tórax y abdomen), más tres cohortes de próstata en el caso de MR. El CT de planificación se registró a cada MRI o CBCT con IMPACT-Reg, se revisó cada deformación y se conservaron 1450 de los 1800 pares públicos. Las variantes se definen así: `MR` con 805 pares, `CBCT` con 929 pares, `MR_CBCT` con 1734 pares (un único modelo para ambas modalidades) y `Finetune`, que parte del modelo `MR` y se ajusta con 45 casos de cuerpo completo BIC-MAC (Dixon). No se reporta en la información disponible el uso de RLHF, DPO ni número total de tokens, al no tratarse de un modelo de lenguaje.

## Capacidades

- Traducción imagen-a-imagen: genera un TC sintético desde MRI o CBCT en unidades Hounsfield, desde la cabeza hasta la pelvis.
- Cobertura anatómica regional: encéfalo, pelvis, cabeza y cuello, tórax, abdomen y cuerpo completo en la variante ajustada.
- Predicción de máscara de cuerpo con IMPACT-Seg como paso previo del pipeline.
- Ensemble de cinco checkpoints de validación cruzada y TTA configurable en inferencia.
- Evaluación integrada: MAE, PSNR, SSIM, Dice de estructuras de TotalSegmentator, distancia perceptual en el espacio de características de SAM 2.1 y, para MR, un término basado en IMPACT entre sCT y CT de referencia.
- Estimación de incertidumbre sin imagen de referencia, a partir del conjunto de inferencia.
- Ajuste fino local sobre pares propios mediante la configuración de entrenamiento incluida en cada aplicación.
- Ejecución en 3D Slicer mediante las extensiones ImpactSynth y KonfAI, por línea de comandos y desde Python.
- Modo servidor mediante `konfai-apps-server` con opciones `--host` y `--port`.
- No soporta texto, visión general, tool calling ni razonamiento multi-paso: es un modelo exclusivamente de imagen médica.

## Casos de uso

- Planificación de radioterapia basada en MRI: sustituir el CT de planificación por un sCT generado del MRI en encéfalo, pelvis o cabeza y cuello, manteniendo la imagen de referencia para la definición de contornos y el cálculo de dosis.
- Radioterapia adaptativa guiada por CBCT: generar un sCT diario a partir del CBCT del acelerador para recalcular la dosis acumulada, mitigando los artefactos y la deriva de Hounsfield del CBCT.
- Pipeline único para dos modalidades: la variante `MR_CBCT` permite tratar estudios de MRI y de CBCT con un solo modelo, simplificando el despliegue cuando un centro recibe ambas modalidades.
- Evaluación de calidad en un centro concreto: usar la sección de evaluación de la extensión (MAE, PSNR, SSIM, Dice de TotalSegmentator) sobre pares propios antes de adoptar el modelo en producción.
- Cuantificación de la incertidumbre para control de calidad: los mapas de incertidumbre sin referencia permiten marcar automáticamente cortes o volúmenes anómalos y derivarlos a revisión humana.
- Adaptación a datos locales: ajustar fino el modelo `MR` con pares propios (como muestra el caso BIC-MAC, que reduce la MAE de 100,91 a 62,21 HU con 45 casos) cuando la modalidad o la anatomía difieren del dominio de entrenamiento.
- Investigación en segmentación y dosimetría: generar cohortes sintéticas de TC etiquetadas por CT de referencia para entrenar o validar modelos de segmentación y de cálculo de dosis.
- Interfaz clínica en 3D Slicer: el personal médico puede cargar el MRI o el CBCT, seleccionar los checkpoints a promediar y ejecutar la síntesis desde la interfaz, sin escribir código.

## Benchmarks y rendimiento

Métricas sobre casos retenidos, calculadas dentro de la máscara de cuerpo frente al CT registrado (media ± desviación estándar):

| Modelo | Dominio de evaluacion | MAE (HU) | SSIM | PSNR (dB) |
|---|---|:--:|:--:|:--:|
| `MR` | MRI/CT, 140 casos | 67,49 ± 15,97 | 0,920 ± 0,025 | 29,28 ± 2,10 |
| `CBCT` | CBCT/CT, 150 casos | 53,55 ± 17,79 | 0,939 ± 0,026 | 32,09 ± 2,93 |
| `MR_CBCT` | entradas MRI | 67,68 ± 16,42 | 0,920 ± 0,025 | 29,22 ± 2,18 |
| `MR_CBCT` | entradas CBCT | 54,22 ± 17,54 | 0,938 ± 0,025 | 31,89 ± 2,87 |
| `MR`, directo | BIC-MAC externo, 15 sujetos | 100,91 ± 18,67 | 0,968 ± 0,007 | 26,69 ± 1,40 |
| `Finetune` | BIC-MAC externo, 15 sujetos | 62,21 ± 6,19 | 0,982 ± 0,002 | 30,45 ± 0,92 |

MAE por región, en HU:

| Modelo | Encefalo | Pelvis | Cabeza y cuello | Torax | Abdomen | CSIRO (MRI) |
|---|:--:|:--:|:--:|:--:|:--:|:--:|
| `MR` | 79,7 | 48,2 | 80,9 | 58,5 | 60,1 | 76,0 |
| `CBCT` | 39,4 | 34,8 | 67,5 | 57,3 | 57,2 | |

No se han publicado resultados de benchmarks en la información disponible más allá de los propios de síntesis de imagen (MAE, SSIM, PSNR, Dice de TotalSegmentator y distancia perceptual en SAM 2.1) ni comparaciones explícitas contra otros métodos en la información proporcionada.

## Requisitos de hardware

- Parámetros del modelo: 26,1 M por checkpoint; con 5 checkpoints en ensemble y tamaño de repo de 15,8 GB, el consumo de VRAM en inferencia es moderado, aunque la memoria realizada durante el proceso de volúmenes 3D completos depende del tamaño de la imagen y del planificador del CLI, no especificado en la información disponible.
- GPU recomendadas: no indicadas en la información disponible; cualquier GPU con soporte CUDA puede ejecutar los modelos (`--gpu 0` en los comandos), incluida una GPU de consumo.
- Cabe en GPU de consumo: los pesos por checkpoint son pequeños (26,1 M de parámetros), por lo que la restricción real es la memoria necesaria para procesar volúmenes 3D completos, no cubierta por los datos aportados.
- Opciones de despliegue: CLI `impact-synth-konfai` (paquete `impact_synth_konfai`), runner genérico `konfai-apps`, servidor `konfai-apps-server`, extensión de 3D Slicer (ImpactSynth y KonfAI) y exportación ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia y throughput: no disponibles; solo se indica el uso de ensemble de 5 checkpoints y TTA de factor 2, que multiplican el coste computacional de la inferencia.
- Funcionamiento offline: tras `konfai-apps download`, la síntesis no requiere red; la evaluación, la incertidumbre y el ajuste fino descargan modelos propios (SAM 2.1, `TS/M291` y TotalSegmentator `total-3mm`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IMPACT-Synth (TotalSynth) | 26,1 M | Entrada de 5 cortes axiales | MAE 53–68 HU en dominio; 62,21 HU tras ajuste en BIC-MAC | Apache 2.0 | Hugging Face, CLI, Python y 3D Slicer |
| Modelos ganadores de SynthRAD2023/2025 | No disponible | No disponible | Métricas publicadas en los retos | No disponible | No disponible |
| Otros métodos de sCT basados en U-Net o GAN | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de parámetros, ventana de contexto ni rendimiento de alternativas comparables, por lo que la comparativa se limita a los datos publicados de este modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento procede de los retos SynthRAD2023 y SynthRAD2025, con la distribución demográfica, de escáneres y de protocolos de esos conjuntos.
- Riesgo de alucinación: no aplica como en modelos de lenguaje, pero sí existe riesgo de artefactos anatómicos o valores de Hounsfield incorrectos, especialmente fuera del dominio de entrenamiento; el propio modelo indica que hay que validar en datos propios antes de cualquier uso clínico.
- Cambio de dominio: el modelo `MR` sobre BIC-MAC (body Dixon) obtiene una MAE de 100,91 HU, muy superior a la de dominio, y requiere ajuste fino para volver al rango observado (62,21 HU).
- Limitación de modalidad y anatomía: las variantes `MR` y `CBCT` cubren de cabeza a pelvis; no se documenta cobertura de extremidades ni de otros protocolos de adquisición.
- Idiomas: no aplica; el modelo no procesa texto.
- Licencia: Apache 2.0, lo que permite uso comercial; no obstante, la licencia no cubre la certificación sanitaria ni el cumplimiento normativo del centro.
- Caveats de producción: la evaluación, la incertidumbre y el ajuste fino dependen de modelos adicionales (SAM 2.1, `TS/M291`, TotalSegmentator `total-3mm`) con sus propias condiciones; el ensemble de 5 checkpoints y el TTA de 2 incrementan el coste de inferencia; no se documentan requisitos de cuantización ni de entorno de ejecución más allá de CUDA y del paquete `impact_synth_konfai`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VBoussot/ImpactSynth
- Artículo TotalSynth (arXiv): https://arxiv.org/abs/2609.13838
- Artículos citados en los tags: https://arxiv.org/abs/2510.21358 y https://arxiv.org/abs/2508.09823
- Extensión de 3D Slicer ImpactSynth: https://github.com/vboussot/SlicerImpactSynth
- Extensión de 3D Slicer KonfAI: https://github.com/vboussot/SlicerKonfAI
- Framework KonfAI: https://github.com/fideus-labs/KonfAI
- Dataset de registro SynthRAD2023: https://huggingface.co/datasets/VBoussot/synthrad2023-impact-registration
- Dataset de registro SynthRAD2025: https://huggingface.co/datasets/VBoussot/synthrad2025-impact-registration
- IMPACT-Seg (enlace truncado en la model card): https://huggingface.co/HCedri
