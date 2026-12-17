# VBoussot/ImpactSynth

## Resumen

IMPACT-Synth (publicado en el repositorio como TotalSynth) es un conjunto de modelos preentrenados de síntesis de TC (sCT, *synthetic CT*) a partir de imágenes de resonancia magnética (MRI) y de tomografía computarizada de haz cónico (CBCT). Lo desarrolla VBoussot, con la librería KonfAI, y está orientado a planificación de radioterapia: permite trabajar con imágenes sin TC real, reduciendo la dosis de radiación y el coste asociado a la adquisición de un TC de planificación.

El modelo cubre desde la cabeza hasta la pelvis y se distribuye en cuatro variantes (MR, CBCT, MR_CBCT y Finetune) que comparten una red 2.5D U-Net++ con encoder ResNet-34 de 26,1 millones de parámetros. Cada variante incluye cinco checkpoints de validación cruzada que pueden combinarse en inferencia mediante *ensemble*, junto con estimación de incertidumbre y herramientas de evaluación integradas.

Es relevante ahora porque llega acompañado de un artículo específico (*TotalSynth: Robust Whole-Body Synthetic CT from MRI and CBCT*), de los campos de deformación de registro publicados para auditar la supervisión, y de extensiones para 3D Slicer, lo que facilita tanto la reproducibilidad científica como la adopción clínica experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net++ 2.5D con encoder ResNet-34 |
| Parametros totales | 26,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponible (modelo de imagen médica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (CV_0.safetensors a CV_4.safetensors) |
| Entrada | MRI o CBCT (volumen 3D, 5 cortes axiales adyacentes) |
| Salida | sCT (corte axial central en HU) |
| Resolucion de procesamiento | Remuestreo a 1 × 1 × 3 mm; parches axiales de 512 × 512 |
| Tamano del repositorio | 15,6 GB |
| Libreria | konfai |

## Arquitectura y entrenamiento

La red es una U-Net++ 2.5D con encoder ResNet-34. Recibe cinco cortes axiales adyacentes y predice el TC sintético del corte central, lo que aporta contexto volumétrico sin necesidad de un modelo 3D completo. Todas las variantes comparten esta misma red y difieren únicamente en los datos de entrenamiento y en los checkpoints.

Los pares de entrenamiento provienen de los retos públicos SynthRAD. El TC de planificación se registró a cada MRI o CBCT con IMPACT-Reg, se revisó manualmente cada deformación y se conservaron 1450 de los 1800 pares públicos. Los campos de deformación están publicados para permitir auditar la supervisión. Los volúmenes de entrenamiento son: 805 pares MRI/CT para la variante MR (SynthRAD2023 de cerebro y pelvis, SynthRAD2025 de cabeza y cuello, tórax y abdomen, y cuatro cohortes de próstata), 929 pares CBCT/CT para la variante CBCT, 1734 pares combinados para MR_CBCT y 45 casos BIC-MAC de cuerpo completo con Dixon para la variante Finetune. Cada variante incluye cinco checkpoints de validación cruzada con sus ficheros de partición (`CrossValidation_0..4.txt`, `Validation.txt`) y métricas por fold en `MR_MODEL_INFO.md` y `CBCT_MODEL_INFO.md`.

El flujo de inferencia de cada app aplica un pipeline definido: predicción de máscara corporal con ImpactSeg dilatada cinco vóxeles, remuestreo a 1 × 1 × 3 mm, recorte entre el mínimo y el percentil 99,5, escalado a [-1, 1], síntesis por parches con *test-time augmentation* (volteo, `--tta 2` por defecto), promediado de checkpoints y reescalado a HU con enmascarado final.

## Capacidades

- Síntesis de TC a partir de MRI (variantes MR y MR_CBCT).
- Síntesis de TC a partir de CBCT (variantes CBCT y MR_CBCT).
- Cobertura anatómica de cuerpo completo: cerebro, cabeza y cuello, tórax, abdomen y pelvis.
- Combinación en *ensemble* de hasta cinco checkpoints de validación cruzada para reducir varianza.
- *Test-time augmentation* con volteo configurable (`--tta`).
- Estimación de incertidumbre a partir de la pila de inferencia, sin necesidad de TC de referencia.
- Evaluación integrada frente a TC de referencia: mapas de MAE, PSNR, SSIM y Dice de estructuras de TotalSegmentator segmentadas sobre el sCT y sobre el TC.
- Distancia perceptual en el espacio de características de SAM 2.1.
- Término de registro basado en IMPACT entre el sCT y su propia entrada.
- Ajuste fino (*fine-tune*) local con los pares propios del usuario usando la configuración de entrenamiento incluida (`Config.yml`).
- Ejecución desde línea de comandos (`impact-synth-konfai`, `konfai-apps`), desde Python y como extensión de 3D Slicer (ImpactSynth y KonfAI).
- Despliegue en servidor mediante `konfai-apps-server` con opciones `--host` y `--port`.

## Casos de uso

- Planificación de radioterapia basada en MRI: la variante MR genera el sCT necesario para calcular la distribución de dosis en equipos de RM-linac, evitando el TC de planificación y la dosis adicional asociada. La cobertura de cabeza a pelvis y los 805 pares de entrenamiento la hacen adecuada para protocolos multi-región.
- Corrección de CBCT en imagen guiada: la variante CBCT convierte la CBCT diaria del acelerador en un sCT con valores en HU utilizables para verificación de posicionamiento y recálculo de dosis, aprovechando sus 929 pares de entrenamiento y el MAE de 53,55 HU en dominio interno.
- Flujo unificado para centros con ambas modalidades: la variante MR_CBCT emplea un único modelo para MRI y CBCT (1734 pares), lo que simplifica el despliegue y el mantenimiento en entornos con equipos heterogéneos.
- Adaptación a datos locales: la variante Finetune y el comando `konfai-apps fine-tune` permiten reentrenar sobre pares propios; el caso BIC-MAC muestra que 45 casos locales reducen el MAE de 100,91 a 62,21 HU bajo cambio de dominio, lo que resulta útil para centros con protocolos de adquisición distintos a SynthRAD.
- Control de calidad sin TC de referencia: la estimación de incertidumbre incluida en el flujo de evaluación permite detectar sCT poco fiables antes de usarlos en planificación, sin disponer de un TC real del paciente.
- Investigación y reproducibilidad: los campos de deformación publicados (synthrad2023-impact-registration y synthrad2025-impact-registration) y las particiones de validación cruzada permiten reproducir el entrenamiento y auditar la supervisión en estudios comparativos de métodos de sCT.
- Integración en 3D Slicer para revisión clínica: la extensión ImpactSynth carga el sCT superpuesto a la entrada y ofrece evaluación con mapa de MAE, PSNR, SSIM y Dice, lo que facilita la inspección visual y cuantitativa por parte de físicos médicos.
- Segmentación automática sobre sCT: las estructuras de TotalSegmentator segmentadas sobre el sCT y comparadas con las del TC mediante Dice permiten validar la aptitud del sCT como entrada de pipelines de contorneado automático.

## Benchmarks y rendimiento

Casos retenidos (*held-out*), métricas calculadas dentro de la máscara corporal frente al TC registrado (media ± desviación estándar):

| Modelo | Dominio de evaluacion | MAE (HU) | SSIM | PSNR (dB) |
|---|---|---|---|---|
| MR | MRI/CT, 140 casos | 67,49 ± 15,97 | 0,920 ± 0,025 | 29,28 ± 2,10 |
| CBCT | CBCT/CT, 150 casos | 53,55 ± 17,79 | 0,939 ± 0,026 | 32,09 ± 2,93 |
| MR_CBCT | Entradas MRI | 67,68 ± 16,42 | 0,920 ± 0,025 | 29,22 ± 2,18 |
| MR_CBCT | Entradas CBCT | 54,22 ± 17,54 | 0,938 ± 0,025 | 31,89 ± 2,87 |
| MR, directo | BIC-MAC, externo, 15 sujetos | 100,91 ± 18,67 | 0,968 ± 0,007 | 26,69 ± 1,40 |
| Finetune | BIC-MAC, externo, 15 sujetos | 62,21 ± 6,19 | 0,982 ± 0,002 | 30,45 ± 0,92 |

MAE por región anatómica, en HU:

| Modelo | Cerebro | Pelvis | Cabeza y cuello | Torax | Abdomen | CSIRO (MRI) |
|---|---|---|---|---|---|---|
| MR | 79,7 | 48,2 | 80,9 | 58,5 | 60,1 | 76,0 |
| CBCT | 39,4 | 34,8 | 67,5 | 57,3 | 57,2 | No disponible |

Las filas de BIC-MAC ilustran el comportamiento bajo cambio de dominio: la MRI Dixon de cuerpo completo se aleja de los datos de entrenamiento de radioterapia, y el ajuste fino con 45 casos locales devuelve el error al rango de dominio interno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo tiene 26,1 M de parámetros, pero el procesamiento por parches de 512 × 512 sobre volúmenes 3D con *ensemble* de cinco checkpoints y TTA condiciona el consumo real, que no se detalla.
- GPU recomendadas: no disponible. El despliegue se documenta con el flag `--gpu 0` en la CLI, sin lista de GPU validadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: línea de comandos `impact-synth-konfai` (paquete `impact_synth_konfai`), runner genérico `konfai-apps infer VBoussot/ImpactSynth:<APP>`, servidor `konfai-apps-server` con `--host` y `--port`, extensión de 3D Slicer (ImpactSynth o KonfAI) y API de Python.
- Latencia y throughput estimados: no disponibles. El coste de inferencia escala con el número de checkpoints del *ensemble* (hasta 5) y con `--tta` (2 por defecto).
- Almacenamiento: el repositorio ocupa 15,6 GB, repartido entre las cuatro apps y sus cinco checkpoints cada una.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas cuantitativas frente a otros modelos de síntesis de TC. Los únicos puntos de referencia del propio autor son las variantes internas y el artículo asociado:

| Modelo | Parametros | Entrada | Pares de entrenamiento | MAE interno (HU) | Licencia |
|---|---|---|---|---|---|
| IMPACT-Synth MR | 26,1 M | MRI | 805 | 67,49 | Apache 2.0 |
| IMPACT-Synth CBCT | 26,1 M | CBCT | 929 | 53,55 | Apache 2.0 |
| IMPACT-Synth MR_CBCT | 26,1 M | MRI o CBCT | 1734 | 67,68 (MRI) / 54,22 (CBCT) | Apache 2.0 |
| IMPACT-Synth Finetune | 26,1 M | MRI Dixon cuerpo completo | 805 + 45 BIC-MAC | 62,21 (BIC-MAC externo) | Apache 2.0 |

Comparativa con alternativas externas (SynthRAD como referencia de datos, otros métodos de sCT): no disponible.

## Limitaciones y advertencias

- El propio autor advierte de que hay que validar sobre los datos propios antes de cualquier uso clínico; los pesos no están aprobados como dispositivo médico.
- Riesgo de degradación bajo cambio de dominio: con MRI Dixon de cuerpo completo el MAE sube a 100,91 HU frente a 67,49 HU en dominio interno; se recomienda ajuste fino cuando las imágenes difieren del dominio de entrenamiento.
- El modelo está entrenado exclusivamente con pares de los retos SynthRAD y cuatro cohortes de próstata; la generalización a protocolos, fabricantes o secuencias no representadas no está garantizada.
- La supervisión depende del registro previo con IMPACT-Reg; los errores de registro residuales se propagan al sCT, aunque los campos de deformación se publican para su inspección.
- La evaluación se realiza dentro de la máscara corporal dilatada cinco vóxeles; el comportamiento fuera de esa región no está caracterizado.
- El procesamiento se hace a 1 × 1 × 3 mm, por lo que la resolución nativa más fina de la entrada no se preserva en la salida.
- La variante MR_CBCT tiene un rendimiento ligeramente inferior a las variantes especializadas (67,68 frente a 67,49 HU en MRI; 54,22 frente a 53,55 HU en CBCT), un compromiso a considerar al elegir el despliegue.
- No hay información sobre sesgos poblacionales, demográficos ni de equipamiento en los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no exime de la responsabilidad regulatoria y de validación clínica correspondiente.
- El repositorio no declara idiomas ni cuantizaciones; no está pensado para despliegue en formatos GGUF ni en entornos de solo CPU documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VBoussot/ImpactSynth
- Artículo TotalSynth: https://arxiv.org/abs/2609.13838
- Artículos adicionales referenciados en los tags: https://arxiv.org/abs/2510.21358 y https://arxiv.org/abs/2508.09823
- Librería KonfAI: https://github.com/fideus-labs/KonfAI
- Extensión ImpactSynth para 3D Slicer: https://github.com/vboussot/SlicerImpactSynth
- Extensión KonfAI para 3D Slicer: https://github.com/vboussot/SlicerKonfAI
- Dataset de registro SynthRAD2023: https://huggingface.co/datasets/VBoussot/synthrad2023-impact-registration
- Dataset de registro SynthRAD2025: https://huggingface.co/datasets/VBoussot/synthrad2025-impact-registration
- Modelo ImpactSeg (máscara corporal): https://huggingface.co/VBoussot/ImpactSeg
