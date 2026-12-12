# VBoussot/ImpactSynth

## Resumen

ImpactSynth (publicado como TotalSynth) es una familia de modelos de síntesis de TC sintético (sCT) a partir de resonancia magnética (MRI) y tomografía computarizada de haz cónico (CBCT), desarrollada por VBoussot y construida sobre el framework KonfAI. Resuelve un problema clásico en radioterapia guiada por imagen: la necesidad de disponer de una TC de planificación con unidades Hounsfield fiables cuando la modalidad adquirida es MRI o CBCT, que no proporcionan información de densidad electrónica directamente utilizable para el cálculo de dosis.

El modelo cubre la región anatómica desde la cabeza hasta la pelvis ("whole-body" en el rango cubierto) y se distribuye como cuatro aplicaciones preentrenadas: `MR` (MRI a sCT), `CBCT` (CBCT a sCT), `MR_CBCT` (un modelo único para ambas modalidades) y `Finetune` (ajuste sobre MRI Dixon de cuerpo completo). Todas comparten una red 2.5D U-Net++ con encoder ResNet-34 de 26,1 M de parámetros, con cinco checkpoints de validación cruzada que pueden combinarse en inferencia mediante ensembling.

Su relevancia actual radica en que se publica con pesos, configuración de entrenamiento, campos de deformación de registro y utilidades de evaluación e incertidumbre, lo que permite reproducir y adaptar el modelo a datos locales mediante fine-tuning. Está descrito en el artículo *TotalSynth: Robust Whole-Body Synthetic CT from MRI and CBCT* (arXiv:2609.13838).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net++ 2.5D con encoder ResNet-34 |
| Parametros totales | 26,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada de 5 cortes axiales adyacentes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints `CV_0.safetensors` a `CV_4.safetensors`) |
| Entrada | MRI o CBCT volumétrico (NIfTI, MHA) |
| Salida | TC sintético en unidades Hounsfield |
| Resolución de procesado | remuestreo a 1 × 1 × 3 mm; parches axiales de 512 × 512 |
| Tamaño del repositorio | 15,6 GB |

## Arquitectura y entrenamiento

La red es una U-Net++ en configuración 2.5D: recibe cinco cortes axiales adyacentes y predice el corte central en TC. El encoder es una ResNet-34, lo que da un total de 26,1 M de parámetros. Cada aplicación incluye cinco checkpoints de validación cruzada (`CV_0` a `CV_4`) que se promedian en inferencia, y se aplica test-time augmentation con volteo (`--tta 2` por defecto). Antes de la red, un modelo auxiliar ImpactSeg predice una máscara corporal que se dilata cinco vóxeles; la entrada se remuestrea a 1 × 1 × 3 mm, se recorta entre el mínimo y el percentil 99,5 y se escala a [-1, 1]. Tras la predicción, las salidas se promedian, se reescalan a HU y se enmascaran.

Los datos de entrenamiento proceden de los retos públicos SynthRAD2023 (cerebro, pelvis) y SynthRAD2025 (cabeza y cuello, tórax, abdomen), más cuatro cohortes de próstata para la aplicación `MR`. El TC de planificación se registró a cada MRI o CBCT con IMPACT-Reg, se revisaron todas las deformaciones y se conservaron 1450 de los 1800 pares públicos. El conjunto `MR` usa 805 pares MRI/TC, el `CBCT` 929 pares CBCT/TC y el `MR_CBCT` 1734 pares combinados. La aplicación `Finetune` parte del modelo `MR` y se ajusta sobre 45 casos BIC-MAC de MRI Dixon de cuerpo completo. Los campos de deformación y los ficheros de partición están publicados para permitir la inspección de la supervisión.

## Capacidades

- Síntesis de TC a partir de MRI en regiones de cerebro, pelvis, cabeza y cuello, tórax y abdomen.
- Síntesis de TC a partir de CBCT en las mismas regiones anatómicas.
- Modelo unificado `MR_CBCT` que acepta indistintamente MRI o CBCT como entrada.
- Ensembling de hasta cinco checkpoints de validación cruzada en inferencia.
- Test-time augmentation con volteo para reducir varianza.
- Estimación de incertidumbre a partir del stack de inferencia, sin necesidad de TC de referencia.
- Evaluación integrada: mapas de MAE, PSNR, SSIM y Dice de estructuras de TotalSegmentator segmentadas sobre el sCT y sobre el TC de referencia.
- Distancia perceptual en el espacio de características de SAM 2.1.
- Término de registro basado en IMPACT entre el sCT y su propia entrada.
- Fine-tuning sobre pares locales mediante la configuración de entrenamiento incluida en cada aplicación.
- Ejecución desde línea de comandos, desde Python, en servidor (`konfai-apps-server`) y en 3D Slicer mediante las extensiones ImpactSynth y KonfAI.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es un modelo de imagen médica.

## Casos de uso

- Planificación de radioterapia basada en MRI: el modelo genera un sCT con valores en HU a partir de la MRI de planificación, lo que permite calcular dosis sin una TC adicional y reducir la dosis de radiación al paciente. Es adecuado por su cobertura de cabeza a pelvis y su MAE de 67,49 HU en el conjunto de evaluación.
- Corrección de CBCT para verificación de posicionamiento: a partir de la CBCT diaria se sintetiza un TC con calidad suficiente para recalcular dosis y comprobar la geometría del tratamiento, con MAE de 53,55 HU en dominio de evaluación.
- Adaptación a datos locales mediante fine-tuning: cuando las imágenes del centro difieren del dominio de entrenamiento (por ejemplo, MRI Dixon de cuerpo completo), el ajuste sobre 45 casos locales reduce el MAE de 100,91 a 62,21 HU, lo que lo hace viable para protocolos institucionales.
- Control de calidad con estimación de incertidumbre: el flujo de evaluación permite generar mapas de incertidumbre del ensembling sin TC de referencia, útil para decidir qué casos requieren revisión manual antes de su uso clínico.
- Investigación en síntesis de imagen médica: la publicación de campos de deformación, particiones de validación cruzada y métricas por fold permite reproducir experimentos y comparar variantes de arquitectura sobre la misma supervisión.
- Integración en 3D Slicer para flujos clínicos: la extensión ImpactSynth permite cargar la MRI o CBCT, seleccionar checkpoints, ejecutar la síntesis y superponer el sCT sobre la entrada, con evaluación frente a un TC de referencia en la misma interfaz.
- Docencia y formación en física médica: la comparación entre sCT y CT con métricas cuantitativas (MAE, SSIM, PSNR, Dice) sirve para ilustrar el impacto de la modalidad de adquisición en la calidad de imagen para planificación.

## Benchmarks y rendimiento

Resultados en casos retenidos, calculados dentro de la máscara corporal frente al TC registrado (media ± desviación estándar):

| Modelo | Dominio de evaluación | MAE (HU) | SSIM | PSNR (dB) |
|---|---|---|---|---|
| `MR` | MRI/CT, 140 casos | 67,49 ± 15,97 | 0,920 ± 0,025 | 29,28 ± 2,10 |
| `CBCT` | CBCT/CT, 150 casos | 53,55 ± 17,79 | 0,939 ± 0,026 | 32,09 ± 2,93 |
| `MR_CBCT` | entradas MRI | 67,68 ± 16,42 | 0,920 ± 0,025 | 29,22 ± 2,18 |
| `MR_CBCT` | entradas CBCT | 54,22 ± 17,54 | 0,938 ± 0,025 | 31,89 ± 2,87 |
| `MR`, directo | BIC-MAC, externo, 15 sujetos | 100,91 ± 18,67 | 0,968 ± 0,007 | 26,69 ± 1,40 |
| `Finetune` | BIC-MAC, externo, 15 sujetos | 62,21 ± 6,19 | 0,982 ± 0,002 | 30,45 ± 0,92 |

MAE por región anatómica, en HU:

| Modelo | Cerebro | Pelvis | Cabeza y cuello | Tórax | Abdomen | CSIRO (MRI) |
|---|---|---|---|---|---|---|
| `MR` | 79,7 | 48,2 | 80,9 | 58,5 | 60,1 | 76,0 |
| `CBCT` | 39,4 | 34,8 | 67,5 | 57,3 | 57,2 | |

El flujo de evaluación de cada aplicación informa además del Dice de estructuras de TotalSegmentator, una distancia perceptual en el espacio de SAM 2.1, un término de registro basado en IMPACT entre el sCT y su entrada, y la incertidumbre del ensembling. Las filas BIC-MAC ilustran el comportamiento bajo cambio de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 26,1 M de parámetros y parches de 512 × 512 × 5 cortes, el consumo es moderado para una GPU moderna, pero el dato exacto no se publica.
- GPU recomendadas: no disponible en la información proporcionada. El CLI acepta selección de GPU con `--gpu`, sin especificar modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible. El tamaño del modelo (26,1 M de parámetros) sugiere que sí, pero no se indica hardware mínimo ni probado.
- Opciones de despliegue: CLI `impact-synth-konfai`, runner genérico `konfai-apps`, servidor `konfai-apps-server` con `--host` y `--port`, y extensión de 3D Slicer (ImpactSynth o KonfAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio ocupa 15,6 GB, lo que debe tenerse en cuenta para el despliegue local.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos de síntesis de TC (por ejemplo, variantes de SynthRAD o modelos específicos de corrección de CBCT) en términos de parámetros, contexto o licencia. Los únicos puntos de referencia cuantitativos son los propios resultados del modelo en distintos dominios (SynthRAD y BIC-MAC) y las métricas por región anatómica. Cualquier comparación con alternativas requeriría datos externos no incluidos en la documentación disponible.

## Limitaciones y advertencias

- No debe usarse clínicamente sin validación local: la propia model card indica validar sobre los datos propios antes de cualquier uso clínico.
- Cambio de dominio: en MRI Dixon de cuerpo completo (BIC-MAC) el MAE sube a 100,91 HU sin fine-tuning, frente a 67,49 HU en dominio de evaluación; se recomienda ajustar cuando las imágenes difieran del dominio de entrenamiento.
- El entrenamiento se basa en 1450 de los 1800 pares públicos de SynthRAD tras registro y revisión de deformaciones; la calidad del registro condiciona la supervisión.
- Cobertura anatómica limitada a cabeza, cuello, tórax, abdomen y pelvis; no se documenta comportamiento fuera de ese rango.
- No es un modelo lingüístico: no soporta texto, tool calling, agentes ni razonamiento multi-paso; los campos de idioma y contexto no aplican.
- La estimación de incertidumbre procede del ensembling y del TTA, no de un mecanismo calibrado de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad regulatoria (marcado CE, FDA) recae en quien despliegue el modelo en un producto sanitario.
- El repositorio pesa 15,6 GB y requiere el ecosistema KonfAI; la integración en otros frameworks no está documentada.
- No se publican datos de sesgos, latencia ni requisitos mínimos de hardware, lo que dificulta una planificación de producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VBoussot/ImpactSynth
- Artículo TotalSynth: https://arxiv.org/abs/2609.13838
- Artículo adicional citado (arXiv:2510.21358): https://arxiv.org/abs/2510.21358
- Artículo adicional citado (arXiv:2508.09823): https://arxiv.org/abs/2508.09823
- Framework KonfAI: https://github.com/fideus-labs/KonfAI
- Extensión 3D Slicer ImpactSynth: https://github.com/vboussot/SlicerImpactSynth
- Extensión 3D Slicer KonfAI: https://github.com/vboussot/SlicerKonfAI
- Modelo ImpactSeg: https://huggingface.co/VBoussot/ImpactSeg
- Dataset de registro SynthRAD2023: https://huggingface.co/datasets/VBoussot/synthrad2023-impact-registration
- Dataset de registro SynthRAD2025: https://huggingface.co/datasets/VBoussot/synthrad2025-impact-registration
