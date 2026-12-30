# StatsGary/sam2.1-hiera-small-nuclei

## Resumen

`StatsGary/sam2.1-hiera-small-nuclei` es un ajuste fino de SAM 2.1 Small (Meta) especializado en segmentación de núcleos celulares en imágenes de microscopía, orientado a la generación de máscaras a partir de indicaciones de caja (*box-prompted segmentation*). Lo publica StatsGary dentro de la serie tutorial «hug-and-tune» (cuaderno 25), con fines didácticos e investigadores, no diagnósticos.

El modelo emplea la arquitectura SAM 2 con un codificador de imagen Hiera-Small congelado (38,5 millones de parámetros en total según los metadatos del Hub) y solo reajusta el codificador de indicaciones y el decodificador de máscaras sobre DSB 2018 / BBBC038. La ventaja clave reside en su eficiencia: con 38,5 M de parámetros, el repositorio ocupa 0,2 GB y se entrenó en 15 minutos sobre una Tesla T4, superando en IoU a SAM 2.1 Base+, Large y Huge en esta tarea.

En los 134 imágenes de prueba y 6.271 núcleos evaluados, el modelo obtiene un IoU medio de 0,844 (Dice 0,910), frente a 0,755 del SAM 2.1 Small base y 0,756 del SAM 2.1 Base+. Resulta especialmente relevante para quien necesite segmentación celular reproducible con hardware modesto (GPU de consumo) y quiera extender el método a otros tipos de objetos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SAM 2 (segmentación de imagen con indicaciones de caja), codificador de imagen Hiera-Small congelado, codificador de indicaciones y decodificador de máscaras reajustados |
| Parámetros totales | 38.539.089 |
| Parámetros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible (es un modelo de visión; no maneja texto) |
| Tipos de cuantización | Pesos safetensors en fp32/fp16 (cuantización no especificada en la ficha) |
| Idiomas soportados | No disponible (modelo de imagen; no acepta texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/sam2.1-hiera-small` y conserva congelado el codificador de imagen Hiera-Small. Las características de cada imagen se precalculan una vez; el codificador de indicaciones (que transforma las cajas en *embeddings* de indicación) y el decodificador de máscaras se reajustan para producir la máscara del núcleo delimitado por la caja. La pérdida combina entropía cruzada binaria y *Dice loss*. Durante el entrenamiento se procesan 32 núcleos por paso procedentes de una misma imagen, con las aristas de la caja perturbadas hasta un 10 % del tamaño de la caja (aumento de datos). Se usa AdamW con tasa de aprendizaje 1e-4, planificador coseno y 3.000 pasos. El mejor punto de control (paso 3.000, frente al modelo de partida en el paso 0) se elige por IoU sobre 67 imágenes de validación. El entrenamiento completo duró 15 minutos en una Tesla T4. Una auditoría de *perceptual hash* identificó 1 imagen de prueba con una imagen de entrenamiento casi idéntica.

Los datos proceden de DSB 2018 / BBBC038 (Caicedo et al., *Nature Methods* 2019; licencia CC0), descargados vía `DataTorchio/nuclei-segmentation-dsb2018`. La partición fue 70/10/20 separando por imagen y manteniendo la proporción de tipos de imagen; los intervalos de confianza al 95 % se obtuvieron con *bootstrap* sobre imágenes.

## Capacidades

- Segmentación de instancias de núcleos celulares a partir de una caja delimitadora (*box prompt*).
- Generación de máscara por objeto con salida de mapa de bits y puntuación asociada.
- Modo multimáscara opcional (`multimask_output=True`); el autor usa `multimask_output=False` en el ejemplo.
- Procesamiento compatible con `Sam2Processor` de Hugging Face (`input_boxes` en formato píxel).
- Funciona sobre tres tipos de imagen de microscopía: campo brillante (brightfield), fluorescencia (fluorescence) y tejido teñido (stained tissue).
- No soporta texto, visión general, *tool calling*, agentes ni diálogo; es un modelo de visión pura.

## Casos de uso

- Cuantificación de densidad nuclear en placas de fluorescencia: el modelo segmenta cada núcleo con máscaras de IoU medio 0,851 en fluorescencia (4.984 núcleos evaluados), lo que permite contar y medir área por célula a partir de cajas automáticas generadas por un detector previo.
- Análisis de tejido teñido (histología): con IoU 0,819 y un tamaño de repositorio de 0,2 GB, se puede desplegar en un servidor modesto para segmentar centenares de regiones de interés y extraer métricas morfológicas reproducibles.
- Bioimagen de campo brillante: con IoU 0,809, permite segmentar núcleos en imágenes de bajo contraste donde métodos clásicos (umbralización, Watershed) pierden bordes.
- Investigación metodológica y docencia: la ficha documenta el proceso completo (congelar el codificador, ajustar decodificador, jitter de cajas), lo que sirve como plantilla reproducible para reajustar SAM 2.1 a otros objetos (células, organoides, cristales o incluso objetos no biológicos).
- Preprocesado para pipelines de análisis: la salida de máscaras se consume fácilmente desde `scikit-image` o `napari` para clasificación posterior.
- Validación de segmentadores en laboratorio: sirve como *baseline* con el que comparar un segmentador propio ya que el autor publica IoU, Dice y porcentaje de IoU ≥ 0,75 con IC al 95 %.

## Benchmarks y rendimiento

Los datos provienen de la evaluación del autor: 134 imágenes de prueba, 6.271 núcleos, cajas reales como indicación en todos los modelos. Los intervalos son IC al 95 % por *bootstrap* sobre imágenes.

| Modelo | IoU medio | IC 95 % | Dice | IoU ≥ 0,75 |
|---|---|---|---|---|
| MedSAM | 0,606 | 0,529–0,677 | 0,715 | 34,6 % |
| Caja sin modelo | 0,723 | 0,714–0,730 | 0,836 | 42,9 % |
| SAM Base | 0,744 | 0,711–0,772 | 0,845 | 55,4 % |
| SAM 2.1 Large | 0,747 | 0,710–0,776 | 0,847 | 58,1 % |
| SAM Huge | 0,747 | 0,713–0,777 | 0,847 | 56,4 % |
| SAM 2.1 Tiny | 0,753 | 0,720–0,782 | 0,852 | 59,0 % |
| SAM 2.1 Small (punto de partida) | 0,755 | 0,721–0,783 | 0,853 | 60,1 % |
| SAM 2.1 Base+ | 0,756 | 0,723–0,784 | 0,853 | 59,2 % |
| Elipse en la caja (sin modelo) | 0,786 | 0,776–0,795 | 0,875 | 68,9 % |
| **SAM 2.1 Small ajustado a núcleos (este)** | **0,844** | **0,813–0,870** | **0,910** | **84,3 %** |

Diferencias clave reportadas por el autor: +0,089 de IoU frente a su modelo de partida (IC 95 % +0,082 a +0,096) y +0,088 frente a SAM 2.1 Base+ (IC 95 % +0,081 a +0,096).

Resultados por tipo de imagen:

| Tipo | Núcleos | Punto de partida | Este modelo | SAM 2.1 Base+ |
|---|---|---|---|---|
| brightfield | 325 | 0,730 | 0,809 | 0,730 |
| fluorescence | 4.984 | 0,756 | 0,851 | 0,758 |
| stained tissue | 962 | 0,756 | 0,819 | 0,753 |

## Requisitos de hardware

- Inferencia en CPU: viable; el modelo (38,5 M parámetros, 0,2 GB) cabe holgadamente en memoria RAM, con latencia mayor por imagen (no se han publicado mediciones concretas).
- GPU de consumo: cabe en cualquier GPU con ≥ 2 GB de VRAM (RTX 3050, RTX 4060, GTX 1660, etc.). El propio autor entrenó en una Tesla T4, lo que confirma que este rango de GPU es suficiente para ajuste fino.
- GPU de datacenter: no requiere A100/H100; funcionaría, pero con coste innecesario.
- Memoria estimada de pesos: ~0,15 GB en fp32, ~0,08 GB en fp16 (sin contar activaciones del codificador de imagen Hiera-Small).
- Despliegue: transformer con `transformers` (`Sam2Model`, `Sam2Processor`), compatible con *endpoints* del Hub (`endpoints_compatible` en las etiquetas). No hay confirmación de soporte directo de `vLLM`, `TGI`, `llama.cpp` ni `Ollama`, que están orientados a modelos de lenguaje.
- Latencia y *throughput*: no hay cifras publicadas. El entrenamiento completo con 3.000 pasos y 32 objetos por paso requirió 15 minutos en Tesla T4, lo que da una idea del orden de magnitud del cómputo por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IoU (núcleos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 2.1 Small ajustado (este) | 38,5 M | no aplica | 0,844 | Apache 2.0 | Hugging Face |
| SAM 2.1 Small base | 38,5 M (aprox.) | no aplica | 0,755 | Apache 2.0 | Hugging Face |
| SAM 2.1 Base+ | no disponible | no aplica | 0,756 | Apache 2.0 | Hugging Face |
| SAM 2.1 Large | no disponible | no aplica | 0,747 | Apache 2.0 | Hugging Face |
| SAM Huge | no disponible | no aplica | 0,747 | Apache 2.0 | Hugging Face |
| MedSAM | no disponible | no aplica | 0,606 | no disponible | Hugging Face |
| Elipse en la caja (heurística sin modelo) | — | — | 0,786 | — | — |

En este conjunto de prueba el modelo ajustado supera a todas las variantes de SAM 2.1 evaluadas (Small, Base+, Large y Huge) y a MedSAM en IoU sobre boxes reales, manteniendo el tamaño más pequeño de la familia.

## Limitaciones y advertencias

- Es un modelo docente para mediciones de investigación: el autor advierte explícitamente que no es una herramienta diagnóstica. No debe usarse en contextos clínicos.
- Solo segmenta núcleos celulares; el rendimiento sobre otros objetos o modalidades de imagen no está garantizado.
- Depende de cajas delimitadoras fiables: el rendimiento se ha medido con cajas reales, no con cajas generadas automáticamente. En producción, la calidad de la detección previa condiciona el IoU.
- Sesgo de dominio: entrenado sobre DSB 2018 (campo brillante, fluorescencia, tejido teñido). Distribuciones muy distintas (microscopía electrónica, huellas brillantes, saturación o desenfoque elevado) pueden degradar el rendimiento.
- Fuga potencial: la auditoría de *perceptual hash* encontró 1 imagen de prueba casi idéntica a una de entrenamiento; el efecto sobre las métricas es pequeño pero existe.
- Datos no disponibles: no se ha publicado información sobre cuantización oficial, latencia, *throughput* ni requisitos de idioma (no aplica).
- Licencia Apache 2.0: permite uso comercial y modificación, con las condiciones estándar de atribución y aviso de cambios.
- Tamaño de validación pequeño (67 imágenes) y test de 134 imágenes: los IC al 95 % son amplios (por ejemplo, IoU 0,844 con IC 0,813–0,870).
- Repositorio sin descargas ni *likes* en el momento de la consulta; es un proyecto tutorial reciente (publicado el 30 de diciembre de 2026).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/StatsGary/sam2.1-hiera-small-nuclei
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-small
- Serie y tutorial «hug-and-tune» (cuaderno 25): https://github.com/StatsGary/hug-and-tune
- Conjunto de datos DSB 2018 / BBBC038: https://huggingface.co/datasets/DataTorchio/nuclei-segmentation-dsb2018
- Referencia de la fuente: Caicedo et al., *Nucleus segmentation across imaging experiments: the 2018 Data Science Bowl*, Nature Methods (2019)
