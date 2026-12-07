# thomasdekerf/hemit-finland-he

## Resumen

hemit-finland-he es una adaptación compacta y ejecutable del modelo publicado en el artículo arXiv:2403.18501, orientada a la tinción virtual (virtual staining) de imágenes de microscopía de campo claro sin teñir a imágenes equivalentes de hematoxilina y eosina (H&E). Lo desarrolla thomasdekerf como parte de un benchmark reproducible de tinción virtual, y se distribuye como pesos entrenados con un cargador y una CLI propios, no como un modelo fundacional de propósito general.

El modelo resuelve una tarea de image-to-image: recibe una imagen RGB de tejido sin teñir en formato brightfield (uint8 normalizado a /255, recorte central de 256×256 sin reescalado) y devuelve una imagen RGB en H&E con orden de canales R, G, B. La arquitectura subyacente es la del repositorio original Pix2pix_DualBranch de BianChang, un modelo generativo de dos ramas derivado del paradigma pix2pix; los pesos publicados suman 88.277.488 parámetros y el repositorio ocupa 0,4 GB.

Su relevancia es acotada y de carácter investigador: se trata de una adaptación de benchmark con evidencia de validación completa (n=5979, LPIPS 0,201584, SSIM 0,690568, PSNR 24,0876 dB), publicada con licencia BSD-3-Clause sobre los tensores nuevos y con las condiciones originales de la arquitectura preservadas en `model_code/`. No establece validez clínica ni precisión de grado diagnóstico, y no incluye imágenes fuente, identificadores de caso o diapositiva, manifiestos, optimizador ni scheduler.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pix2pix de doble rama (Pix2pix_DualBranch), image-to-image generativo |
| Parametros totales | 88.277.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada 256×256 center crop) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors, presumiblemente FP32/FP16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause para los tensores nuevos y el cargador/CLI; condiciones originales en `model_code/`; dataset CC BY 4.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Pix2pix_DualBranch, un generador image-to-image con dos ramas descrito en el artículo arXiv:2403.18501 y publicado en el repositorio github.com/BianChang/Pix2pix_DualBranch. El modelo opera sobre recortes centrales de 256×256 píxeles en formato RGB sin reescalado de los píxeles nativos, y produce una salida RGB en orden R, G, B. La CLI guarda un `.npy` float32 en formato HWC recortado a [0,1], un `.raw.npy` sin modificar, metadatos de geometría y una previsualización RGB de escala fija.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset más allá de su origen (ETSIN Fairdata, CC BY 4.0), ni sobre si se aplicaron técnicas de RLHF, DPO o ajuste fino adicional. La model card indica que los tensores seleccionados y el preprocesamiento nativo congelado se verificaron sobre píxeles reales, y que la comprobación final de la CLI usa la misma referencia FP32. Los pesos de distintos marcadores no son intercambiables entre sí.

## Capacidades

- Traducción image-to-image de imágenes de microscopía de campo claro sin teñir a imágenes H&E.
- Procesamiento de recortes de 256×256 píxeles con preprocesamiento nativo congelado (uint8 /255, sin reescalado).
- Salida en float32 con orden de canales R, G, B, más artefactos auxiliares (`.raw.npy`, metadatos de geometría, previsualización).
- Ejecución en CPU por defecto y en GPU CUDA compatible mediante `--device cuda`.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera de la tinción virtual.

## Casos de uso

- Investigación en tinción virtual: evaluación reproducible de la traducción de imágenes sin teñir a H&E sobre recortes de 256×256, usando la CLI incluida y los artefactos de salida para comparar métricas.
- Reproducción de benchmarks: integración en pipelines de comparación de modelos de virtual staining gracias a la salida determinista en `.npy` y a los metadatos de geometría.
- Prototipado de preprocesamiento: validación del pipeline de recorte central y normalización uint8 /255 antes de escalar a otros modelos o marcadores.
- Docencia y formación: ejecución en CPU sin GPU dedicada para demostrar el flujo image-to-image de un generador pix2pix de doble rama.
- Auditoría de artefactos: uso del `.raw.npy` sin modificar y de la previsualización de escala fija para inspeccionar la salida antes del recorte a [0,1].
- Pruebas de integración en CI: verificación de que el cargador y la CLI producen la referencia FP32 esperada sobre píxeles de entrada reales.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| LPIPS | 0,201584 | Validación completa, n=5979 |
| SSIM | 0,690568 | Validación completa, n=5979 |
| PSNR | 24,0876 dB | Validación completa, n=5979 |

Los resultados de TEST son solo informativos y no se usaron para seleccionar el checkpoint. No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 88,3 M de parámetros, los pesos en FP32 ocupan aproximadamente 0,35 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU compatible con PyTorch CUDA; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, por el tamaño del modelo (0,4 GB de repositorio) y la resolución de entrada de 256×256.
- Opciones de despliegue: CLI propia (`predict.py`) con PyTorch; CPU por defecto y `--device cuda` para GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de tinción virtual con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- No se establece validez clínica ni precisión de grado diagnóstico; el modelo es de investigación.
- No se afirma adecuación para horizontes nativos posteriores; la evidencia es histórica de validación y test.
- Los pesos de distintos marcadores no son intercambiables.
- No se distribuyen imágenes fuente, identificadores de caso o diapositiva, manifiestos, optimizador ni scheduler, lo que limita la reproducibilidad completa del entrenamiento.
- La licencia BSD-3-Clause se aplica a los tensores nuevos y al cargador/CLI; el código de arquitectura conserva sus términos originales en `model_code/`, que no anulan las condiciones de pesos ni de dataset.
- El dataset original está bajo CC BY 4.0, con obligaciones de atribución.
- El modelo no procesa lenguaje natural ni admite instrucciones textuales; cualquier uso fuera de image-to-image no está soportado.
- Riesgo de alucinación en el sentido de generar estructuras histológicas plausibles pero no reales; no debe usarse para decisión clínica.

## Enlaces

- Hugging Face: https://huggingface.co/thomasdekerf/hemit-finland-he
- Artículo de arquitectura: https://arxiv.org/abs/2403.18501
- Repositorio original: https://github.com/BianChang/Pix2pix_DualBranch
- Dataset: https://etsin.fairdata.fi/dataset/4be10dd9-b0f8-401a-a74b-7dfe154d0b38
- Benchmark: https://thomasdekerf.github.io/virtual-staining-benchmark/
