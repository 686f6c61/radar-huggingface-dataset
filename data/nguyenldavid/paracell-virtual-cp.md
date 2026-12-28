# nguyenldavid/paracell-virtual-cp

## Resumen

Paracell Virtual Cell Painting es un modelo de traducción de imagen a imagen (image-to-image) especializado en microscopia que predice cinco canales de fluorescencia de Cell Painting (`Mito`, `AGP`, `RNA`, `ER`, `DNA`) a partir de una pila Z de campo claro de tres planos (`HighZBF`, `Brightfield`, `LowZBF`). Lo han desarrollado David Nguyen y el Chao Lab (Sunnybrook Research Institute, Toronto, Canadá) y se distribuye empaquetado para la librería Paracell.

El modelo reconstruye el equivalente digital de una tinción fluorescente (virtual staining) sin necesidad de aplicar colorantes, lo que permite perfilar morfológicamente células U2OS a partir de imágenes de campo claro. La entrada se amplía a cinco planos añadiendo dos componentes de contraste de fase por transporte de intensidad (Transport-of-Intensity, DPC): `DPC_phase` y `DPC_curv`, derivadas de la pila Z de campo claro.

La arquitectura es una U-Net con codificador ResNet34 de cinco etapas (5 canales de entrada, 5 de salida) y pesos guardados en safetensors. Se entrenó sobre placas U2OS públicas de JUMP-CP (cpg0016, licencia CC0) sin etiquetas de tareas posteriores. Es relevante porque permite reducir el coste y el sesgo de las tinciones biológicas y abre la puerta a cribado fenotípico de alto contenido solo con microscopia de campo claro.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (`VirtualCPUNet`) con codificador ResNet34 (timm) de cinco etapas, tallo residual a resolución completa (32 canales, GroupNorm y SiLU), bloques de decodificación residual bilineales y cabeza de salida sigmoide |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | pesos en safetensors; no se documentan cuantizaciones (probablemente FP32/FP16 por defecto) |
| Idiomas soportados | no aplica (modelo de imagen; la model card no declara idiomas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`virtual_cp_resnet34.safetensors`, así como cinco checkpoints EMA `folds/fold_0..4_best_ema.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una U-Net (`VirtualCPUNet`) que toma como entrada cinco canales: los tres planos de campo claro (`LowZBF`, `Brightfield`, `HighZBF`) más dos mapas derivados mediante transporte de intensidad (`DPC_phase`, `DPC_curv`). El codificador es una ResNet34 de cinco etapas de la librería timm, con un tallo residual a resolución completa de 32 canales (GroupNorm + SiLU), bloques de decodificación residual bilineales y una cabeza de salida sigmoide que produce cinco canales escalados de 0 a 1 (`Mito`, `AGP`, `RNA`, `ER`, `DNA`).

El entrenamiento utilizó placas U2OS públicas de JUMP-CP (cpg0016) capturadas en microscopios confocales y de campo ancho, sin etiquetas de tareas posteriores. La función de pérdida combina L1, MS-SSIM a tres escalas y pérdida de gradiente Sobel (`VirtualCPLoss`). Se usó AdamW (lr 3e-4, weight decay 1e-4) con decaimiento coseno, recortes de 256 px, batch size 32, 12.000 pasos por fold, media móvil exponencial con decaimiento 0,998 y aumentación diédrica D4. Se publican cinco checkpoints EMA correspondientes a otros tantos folds, aptos para inferencia en ensamblado, además de un checkpoint por defecto que coincide con `fold_2`.

## Capacidades

- Traducción de imagen a imagen de microscopia de campo claro (3 planos Z) a cinco canales de fluorescencia de Cell Painting.
- Predicción de canales fluorescentes (`Mito`, `AGP`, `RNA`, `ER`, `DNA`) escalados de 0 a 1.
- Cálculo de los canales DPC internos (`DPC_phase`, `DPC_curv`) a partir de la pila Z (activado con `use_tie_dpc=True`).
- Procesamiento por mosaico con mezcla en los bordes (`tile_mode="tiled_blend"`) para campos de visión grandes.
- Inferencia con un único checkpoint o con un ensamblado de cinco folds.
- Integración con la librería Paracell (`pip install "paracell[v3]"`), API Python (`VirtualCPTranslator`, `translate_fov`) y CLI (`paracell virtual-stain predict`).
- Entrenamiento y ajuste fino en nuevos dominios mediante `paracell virtual-stain train`.
- Aplicabilidad a enmascarado nuclear y descriptores de compartimentos clásicos a partir del canal DNA predicho.

## Casos de uso

- Cribado fenotípico de alto contenido sin tinción: sustituir la tinción fluorescente de Cell Painting por imagen de campo claro en placas U2OS, generando los cinco canales virtuales para análisis morfológico posterior.
- Análisis de morfología nuclear: usar el canal DNA predicho para segmentación y enmascarado nuclear con un campo claro de tres planos Z y sin reactivos fluorescentes.
- Reducción de costes de laboratorio: eliminar el coste de reactivos de tinción en experimentos de cribado donde ya se adquiere campo claro de tres planos.
- Integración en pipelines de imagen biomédica: invocar `VirtualCPTranslator` o la CLI sobre los campos de visión (FOV) exportados a partir de adquisiciones de campo claro para producir un conjunto sintético de fluorescencia.
- Comparación de réplicas o lotes: aplicar el modelo a placas de calibración emparejadas para verificar consistencia y detectar desviaciones ópticas entre microscopios.
- Investigación académica en perfiles morfológicos: obtener embeddings a partir de los cinco canales predichos en conjunto para estudios de perfilado con menos dependencia del etiquetado fluorescente.
- Prototipado de nuevos ensayos: usar el ensamblado de cinco folds para producir estimaciones más estables antes de invertir en tinciones reales en un ensayo piloto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,5 GB; los pesos individuales en safetensors son ligeros, pero no se detalla el número exacto de parámetros.
- Inferencia: no se especifican requisitos de VRAM. Por la arquitectura (ResNet34 + decoder con tallo a resolución completa) y el procesado por mosaicos de 256 px, es esperable que quepa en GPUs de consumo (por ejemplo, RTX 3060/4070/4090) en FP16 o FP32, aunque no hay datos publicados.
- GPUs recomendadas: no disponibles de forma oficial; para volúmenes grandes (mosaicos de placas U2OS) se recomienda GPU de gama alta (A100/H100 o RTX 4090) por throughput, sin confirmación del autor.
- Cabe en GPU de consumo: probablemente sí (planes de 256 px y tile modo `tiled_blend`), sin confirmación numérica.
- Despliegue: vía Paracell (`pip install "paracell[v3]"`), API Python `VirtualCPTranslator`, CLI `paracell virtual-stain predict`, o descarga directa de safetensors con `huggingface_hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks que permitan comparar cuantitativamente. A modo de referencia cualitativa de la categoría (predicción de fluorescencia a partir de luz transmitida):

| Modelo / referencia | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Paracell Virtual CP (`nguyenldavid/paracell-virtual-cp`) | 3 planos Z de campo claro + DPC | 5 canales Cell Painting (`Mito`, `AGP`, `RNA`, `ER`, `DNA`) | BSD-3-Clause | Hugging Face (repo propio) |
| Cross-Zamirski et al. (2022), Proceedings/paper | Campo claro | Cell Painting (5 canales) | no disponible | Artículo y código del autor (no verificado aquí) |
| Christiansen et al. (2018) In silico labeling | Luz transmitida | Fluorescencia (varias etiquetas) | no disponible | Paper; implementaciones externas no verificadas |
| Ounkomol et al. (2018) | Luz transmitida | Fluorescencia 3D | no disponible | Paper; no se distribuye como pesos en este repositorio |

No se disponen de métricas comparativas de MMLU, HumanEval, GSM8K ni equivalentes en imagen para establecer un ranking numérico.

## Limitaciones y advertencias

- Entrenado específicamente en placas U2OS y adquisiciones de tres planos Z que coinciden con la configuración de JUMP-CP; el rendimiento puede degradarse en otras líneas celulares u otros microscopios con distinta óptica. Para transferir a un nuevo dominio, se recomienda ajuste fino con una placa de calibración emparejada mediante `paracell virtual-stain train`.
- El canal DNA predicho funciona bien para enmascarado nuclear y descriptores de compartimentos clásicos, pero los embeddings profundos obtenidos solo con DNA predicho tienen menor rango que los del DNA fluorescente real. Para análisis de embeddings posteriores, usar los cinco canales predichos en conjunto.
- Diseñado solo para uso en investigación; no apto para diagnóstico clínico ni uso en producción clínica.
- Riesgo de alucinación y artefactos propios de modelos generativos de imagen: las predicciones pueden producir estructuras plausibles pero no reales en regiones de baja señal o fuera de la distribución de entrenamiento. No se han publicado evaluaciones de calibración.
- Licencia BSD-3-Clause: permite uso comercial con atribución y redistribución de la licencia, pero sin garantías; verificar los términos exactos antes de integrar en producto.
- No se documentan sesgos conocidos ni evaluaciones multilingües (no aplica en modelo de imagen).
- Dependencia de la implementación de Paracell y del paquete `paracell[v3]`; compatibilidad con versiones futuras no garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/nguyenldavid/paracell-virtual-cp
- Repositorio Paracell: https://github.com/chaolabcanada/paracell
- Chao Lab: https://chaolabcanada.github.io/chaolab/
- JUMP-CP (cpg0016): https://cellpainting-gallery.s3.amazonaws.com/index.html
- Referencia: Cross-Zamirski et al. (2022), Scientific Reports 12:10001. https://doi.org/10.1038/s41598-022-12914-x
- Referencia: Christiansen et al. (2018), Cell 173(3):792-803.e19. https://doi.org/10.1016/j.cell.2018.03.040
- Referencia: Ounkomol et al. (2018), Nature Methods 15(11):917-920. https://doi.org/10.1038/s41592-018-0111-2
- Referencia: Bray et al. (2016), Nature Protocols 11(9):1757-1774. https://doi.org/10.1038/nprot.2016.105
