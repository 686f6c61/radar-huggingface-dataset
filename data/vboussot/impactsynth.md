# VBoussot/ImpactSynth

## Resumen

ImpactSynth (publicado como TotalSynth) es una familia de modelos de síntesis de TC (sCT, synthetic CT) a partir de imágenes de resonancia magnética (MRI) y tomografía computarizada de haz cónico (CBCT), desarrollada por VBoussot y construida sobre el framework KonfAI. Resuelve un problema clínico concreto en radioterapia: la planificación de dosis requiere TC, pero muchos flujos de trabajo adquieren MRI o CBCT, por lo que generar un TC sintético fiable evita exploraciones adicionales y reduce la dosis de radiación al paciente.

El modelo cubre el cuerpo completo, desde la cabeza hasta la pelvis, y se distribuye en cuatro aplicaciones (MR, CBCT, MR_CBCT y Finetune) que comparten una misma red: una U-Net++ 2.5D con encoder ResNet-34 de 26,1 M de parámetros. Cada aplicación incluye cinco checkpoints de validación cruzada que pueden combinarse en inferencia (ensemble), además de estimación de incertidumbre y herramientas de evaluación.

Es relevante ahora porque parte de los conjuntos públicos de los retos SynthRAD (2023 y 2025), publica los campos de deformación del registro para que la supervisión sea auditable y ofrece integración directa con 3D Slicer, línea de comandos y Python, lo que facilita su validación en entornos hospitalarios antes de cualquier uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net++ 2.5D con encoder ResNet-34 |
| Parametros totales | 26,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada de 5 cortes axiales consecutivos, parches de 512 x 512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (CV_0.safetensors a CV_4.safetensors) |

## Arquitectura y entrenamiento

La red es una U-Net++ 2.5D: la entrada son cinco cortes axiales adyacentes y la salida es el TC del corte central. El encoder es un ResNet-34 y el conjunto suma 26,1 M de parámetros. Cada una de las cuatro aplicaciones comparte esta misma red y se diferencia en los datos de entrenamiento y en el dominio de entrada.

Los pares de entrenamiento provienen de los retos públicos SynthRAD. El TC de planificación se registró a cada MRI o CBCT con IMPACT-Reg, se revisó cada deformación y se conservaron 1450 de los 1800 pares públicos. Los campos de deformación están publicados para inspeccionar la supervisión. Los volúmenes de datos son: 805 pares MRI/CT para la app MR (SynthRAD2023 cerebro y pelvis, SynthRAD2025 cabeza y cuello, tórax y abdomen, y cuatro cohortes de próstata), 929 pares CBCT/CT para la app CBCT (SynthRAD2023 y SynthRAD2025) y 1734 pares combinados para MR_CBCT. La app Finetune parte del modelo MR ajustado sobre 45 casos de cuerpo completo BIC-MAC (Dixon). El pipeline de inferencia predice una máscara corporal con ImpactSeg y la dilata cinco vóxeles, remuestrea la entrada a 1 x 1 x 3 mm, la recorta entre el mínimo y el percentil 99,5 y la escala a [-1, 1], sintetiza parches axiales de 512 x 512 con test-time augmentation con volteo (por defecto `--tta 2`), promedia las predicciones, las devuelve a unidades Hounsfield, enmascara el aire exterior al cuerpo y escribe el resultado en la geometría de la entrada.

## Capacidades

- Síntesis de TC a partir de MRI en cuerpo completo (cabeza a pelvis).
- Síntesis de TC a partir de CBCT en cuerpo completo.
- Modelo unificado MR_CBCT que acepta cualquiera de las dos modalidades de entrada.
- Ensemble de cinco checkpoints de validación cruzada en inferencia.
- Test-time augmentation con volteo (`--tta 2`).
- Estimación de incertidumbre a partir del stack de inferencia, sin necesidad de TC de referencia.
- Evaluación integrada contra un TC de referencia: mapa de MAE, PSNR, SSIM y Dice de estructuras de TotalSegmentator segmentadas sobre el sCT y sobre el TC.
- Distancia perceptual en el espacio de características de SAM 2.1.
- Término de registro basado en IMPACT entre el sCT y su propia entrada.
- Ajuste fino sobre pares propios del usuario a partir de los pesos publicados.
- Ejecución desde línea de comandos, desde Python y dentro de 3D Slicer mediante las extensiones ImpactSynth y KonfAI.
- No dispone de tool calling, agentes ni capacidades de texto; es un modelo de imagen a imagen.

## Casos de uso

- Planificación de radioterapia basada en MRI: generar un sCT con geometría de TC a partir de la MRI de planificación permite calcular dosis sin adquirir un TC adicional, reduciendo la dosis de radiación y simplificando el flujo de trabajo en cerebro, pelvis, cabeza y cuello, tórax y abdomen.
- Corrección de CBCT en tratamiento guiado por imagen: la app CBCT convierte la CBCT diaria en un sCT con valores en unidades Hounsfield utilizables para verificación de dosis y recalculo en línea.
- Control de calidad con estimación de incertidumbre: el modo `-uncertainty` conserva cada predicción muestreada, lo que permite identificar regiones de baja confianza antes de usar el sCT en decisiones clínicas.
- Adaptación local mediante ajuste fino: con 45 casos locales la app Finetune recupera el error en rango de distribución (MAE de 62,21 HU frente a 100,91 HU del modelo MR directo en BIC-MAC), de modo que un centro puede adaptar el modelo a su propio escáner y protocolo.
- Investigación en imagen médica: los pesos, los splits de validación cruzada y los campos de deformación publicados permiten reproducir experimentos y comparar métodos de síntesis de forma controlada.
- Integración en 3D Slicer para revisión clínica: la extensión ImpactSynth permite cargar una MRI o CBCT, elegir los checkpoints del ensemble y ejecutar la síntesis, con evaluación integrada contra un TC de referencia.
- Segmentación automática de estructuras sobre sCT: el flujo de evaluación ejecuta TotalSegmentator sobre el sCT y sobre el TC y compara el Dice, lo que sirve para validar la calidad geométrica antes de usar el sCT en contorneo.

## Benchmarks y rendimiento

Casos reservados, métricas calculadas dentro de la máscara corporal contra el TC registrado (media ± desviación típica).

| Modelo | Dominio de evaluacion | MAE (HU) | SSIM | PSNR (dB) |
|---|---|---|---|---|
| MR | MRI/CT, 140 casos | 67,49 ± 15,97 | 0,920 ± 0,025 | 29,28 ± 2,10 |
| CBCT | CBCT/CT, 150 casos | 53,55 ± 17,79 | 0,939 ± 0,026 | 32,09 ± 2,93 |
| MR_CBCT | entradas MRI | 67,68 ± 16,42 | 0,920 ± 0,025 | 29,22 ± 2,18 |
| MR_CBCT | entradas CBCT | 54,22 ± 17,54 | 0,938 ± 0,025 | 31,89 ± 2,87 |
| MR, directo | BIC-MAC, externo, 15 sujetos | 100,91 ± 18,67 | 0,968 ± 0,007 | 26,69 ± 1,40 |
| Finetune | BIC-MAC, externo, 15 sujetos | 62,21 ± 6,19 | 0,982 ± 0,002 | 30,45 ± 0,92 |

MAE por región, en HU:

| Modelo | Cerebro | Pelvis | Cabeza y cuello | Torax | Abdomen | CSIRO (MRI) |
|---|---|---|---|---|---|---|
| MR | 79,7 | 48,2 | 80,9 | 58,5 | 60,1 | 76,0 |
| CBCT | 39,4 | 34,8 | 67,5 | 57,3 | 57,2 | no disponible |

## Requisitos de hardware

- VRAM estimada: con 26,1 M de parámetros el modelo es muy ligero en pesos; el grueso del consumo lo determina el tamaño de los volúmenes y los parches de 512 x 512. No se publican cifras oficiales de VRAM.
- GPU recomendadas: el autor documenta ejecución con `--gpu 0`; no se especifican modelos concretos de GPU. Por tamaño, cualquier GPU con suficiente memoria para parches de 512 x 512 y volúmenes 3D debería ser suficiente.
- GPU de consumo: previsiblemente cabe en GPU de consumo, aunque no se publica una lista de modelos verificados.
- Opciones de despliegue: línea de comandos `impact-synth-konfai` (paquete `impact_synth_konfai`), runner genérico `konfai-apps infer`, servidor `konfai-apps-server` con `--host` y `--port`, y extensión de 3D Slicer. No se documenta soporte de vLLM, llama.cpp ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ImpactSynth / TotalSynth (este) | 26,1 M | 5 cortes axiales, parches 512 x 512 | MAE 67,49 HU (MR), 53,55 HU (CBCT) | Apache 2.0 | Hugging Face, CLI, Python, 3D Slicer |
| Alternativas de síntesis de TC | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos de síntesis de TC en la información proporcionada que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Cambio de dominio: en datos externos de cuerpo completo (BIC-MAC, MRI Dixon) el modelo MR directo empeora hasta 100,91 HU de MAE; es necesario validar sobre los datos propios y, si difieren del dominio de entrenamiento, ajustar fino.
- Uso clínico: el autor indica explícitamente que hay que validar sobre datos propios antes de cualquier uso clínico; no es un dispositivo médico.
- Sesgos de datos: el entrenamiento se apoya en los retos SynthRAD y en cohortes de próstata, con posible infrarrepresentación de anatomías, equipos y protocolos distintos a los de esos conjuntos.
- Riesgo de error anatómico: al ser un modelo de imagen, puede generar estructuras o valores de HU incorrectos en regiones fuera de distribución; la estimación de incertidumbre y la comparación con TC de referencia son mecanismos de control, no garantías.
- Idiomas: no aplica; el modelo no procesa texto.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datos de entrenamiento (SynthRAD y cohortes asociadas) para el uso previsto.
- Dependencia de herramientas externas: el pipeline requiere ImpactSeg para la máscara corporal y, en evaluación, TotalSegmentator y SAM 2.1; su disponibilidad y versiones condicionan la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VBoussot/ImpactSynth
- Paper TotalSynth: https://arxiv.org/abs/2609.13838
- Referencias adicionales citadas en los tags: https://arxiv.org/abs/2510.21358 y https://arxiv.org/abs/2508.09823
- Framework KonfAI: https://github.com/fideus-labs/KonfAI
- Extensión 3D Slicer ImpactSynth: https://github.com/vboussot/SlicerImpactSynth
- Extensión 3D Slicer KonfAI: https://github.com/vboussot/SlicerKonfAI
- Dataset de registro SynthRAD2023: https://huggingface.co/datasets/VBoussot/synthrad2023-impact-registration
- Dataset de registro SynthRAD2025: https://huggingface.co/datasets/VBoussot/synthrad2025-impact-registration
- Modelo ImpactSeg: https://huggingface.co/VBoussot/ImpactSeg
