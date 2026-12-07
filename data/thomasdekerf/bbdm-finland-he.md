# thomasdekerf/bbdm-finland-he

## Resumen

bbdm-finland-he es una adaptación de pesos entrenados sobre la arquitectura BBDM (Brownian Bridge Diffusion Models), publicada originalmente en CVPR 2023, orientada a la tarea de virtual staining: la traducción de imágenes de tejido sin teñir en campo claro a imágenes sintéticas de hematoxilina-eosina (H&E). El modelo lo publica el usuario thomasdekerf como parte de un benchmark reproducible de virtual staining, y no como un producto listo para uso clínico.

La relevancia es acotada pero concreta: se trata de un checkpoint pequeño (138.291.923 parámetros, repo de 0,6 GB) que preserva el sampler completo de 200 pasos con semilla 1042 y eta 1, junto con el estado EMA exacto evaluado, sin atajos de muestreo, modelos latentes ni cuantización. Esto lo convierte en una referencia útil para reproducir resultados y comparar metodologías dentro del benchmark del autor.

No es un modelo de lenguaje: no procesa texto ni tiene capacidades de razonamiento, tool calling o agentes. Es un modelo de imagen a imagen (pipeline image-to-image) que opera sobre recortes de 256×256 píxeles y devuelve una predicción RGB float32. La evidencia publicada corresponde a validación completa con n=5979 (LPIPS 0.228650, SSIM 0.707331, PSNR 23.7747 dB), sin que se afirme validez clínica ni precisión de grado diagnóstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BBDM (Brownian Bridge Diffusion Model), difusión image-to-image |
| Parámetros totales | 138.291.923 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | no disponible; el autor indica que no se usa cuantización |
| Idiomas soportados | no aplica (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause (pesos) y BSD-3-Clause para el loader/CLI (`LOADER_LICENSE.txt`); el código de arquitectura conserva sus términos originales en `model_code/` |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BBDM, un modelo de difusión basado en puente browniano para traducción imagen a imagen, presentado en CVPR 2023 por Li et al. A diferencia de los modelos de difusión convencionales que parten de ruido gaussiano, BBDM define un puente estocástico entre la distribución de la imagen de origen y la de destino, lo que permite una traducción más directa entre dominios emparejados. El checkpoint publicado preserva el sampler completo de 200 pasos con semilla 1042 y eta 1, y el estado EMA exacto que fue evaluado, sin ningún atajo de muestreo.

Los detalles de entrenamiento (número de tokens o pasos, composición exacta del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El autor indica que no se distribuyen imágenes de origen, identificadores de caso o portaobjetos, manifiestos, optimizador ni scheduler. El dataset de referencia enlazado es el de Finlandia alojado en Etsin (CC BY 4.0), y el preprocesamiento nativo congelado se verificó sobre píxeles reales de entrada. No se establece validez clínica ni precisión de grado diagnóstico.

## Capacidades

- Traducción imagen a imagen: convierte imágenes RGB de tejido sin teñir en campo claro (brightfield) a imágenes sintéticas de H&E.
- Entrada: RGB sin teñir, almacenada como uint8 /255, recorte central de 256×256; los píxeles nativos no se redimensionan.
- Salida: RGB H&E en orden de canales R, G, B; el CLI guarda un `.npy` float32 HWC recortado a [0,1], un `.raw.npy` sin modificar, metadatos de geometría y una vista previa RGB a escala fija.
- Ejecución en CPU por defecto; soporte de GPU PyTorch compatible mediante `--device cuda`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la traducción de imágenes.

## Casos de uso

- Reproducción de benchmarks de virtual staining: el checkpoint preserva el sampler completo y el estado EMA exacto, lo que permite reproducir las métricas publicadas (LPIPS 0.228650, SSIM 0.707331, PSNR 23.7747 dB) sobre el conjunto de validación de n=5979 y comparar metodologías de forma controlada.
- Investigación en traducción imagen a imagen: sirve como referencia implementada de BBDM para estudiar el comportamiento de los puentes brownianos frente a otros esquemas de difusión en dominios emparejados.
- Desarrollo de pipelines de preprocesamiento histológico: el CLI entrega `.npy` float32 y metadatos de geometría, lo que facilita integrar la predicción en flujos de análisis posteriores sin depender de una API alojada.
- Validación de herramientas de evaluación: al incluir `evaluation.json` con evidencia de validación y test, puede usarse para comprobar la coherencia de métricas como LPIPS, SSIM y PSNR en un entorno reproducible.
- Docencia y formación técnica: modelo compacto (0,6 GB) que cabe en CPU y permite explicar de forma práctica el funcionamiento de un modelo de difusión para traducción de imágenes sin requerir hardware especializado.
- Pruebas de integración en GPU: con `--device cuda` se puede medir el coste de un sampler de 200 pasos en hardware compatible y comparar el rendimiento frente a la ejecución en CPU.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| LPIPS | 0.228650 | Validación completa, n=5979 |
| SSIM | 0.707331 | Validación completa, n=5979 |
| PSNR | 23.7747 dB | Validación completa, n=5979 |

Los resultados de TEST son solo informativos y no se usaron para seleccionar el checkpoint. El autor no afirma adecuación en horizonte nativo posterior ni validez clínica. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 138,3 M de parámetros en FP32, el peso de los tensores ronda los 0,55 GB, por lo que la inferencia requiere poca memoria adicional.
- GPU recomendadas: cualquier GPU compatible con PyTorch; el autor no especifica modelos concretos (A100, H100, RTX 4090 u otros).
- CPU: es el dispositivo por defecto y el modelo está pensado para ejecutarse en CPU.
- Despliegue: CLI propio (`predict.py`) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen de este tipo.
- Latencia y throughput: no disponibles. El sampler consta de 200 pasos, sin atajos de muestreo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de virtual staining comparables en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No se establece validez clínica ni precisión de grado diagnóstico; el modelo es una adaptación de benchmark con fines de investigación.
- Los pesos de distintos marcadores no son intercambiables entre sí.
- El autor no afirma adecuación en horizonte nativo posterior; la evidencia corresponde a validación y test históricos.
- No se distribuyen imágenes de origen, identificadores de caso o portaobjetos, manifiestos, optimizador ni scheduler, lo que limita la reproducibilidad completa del entrenamiento.
- No hay datos sobre sesgos; al operar sobre imágenes histológicas, cualquier sesgo del dataset de origen (Finlandia, CC BY 4.0) podría trasladarse a las predicciones.
- Riesgo de alucinación en el sentido de generar estructuras tisulares sintéticas no presentes en la entrada; no debe usarse como sustituto de tinción real en contextos clínicos.
- Restricciones de licencia: los pesos nuevos se rigen por BSD-3-Clause, el loader/CLI por BSD-3-Clause en `LOADER_LICENSE.txt`, y el código de arquitectura conserva sus términos originales en `model_code/`; estas condiciones no anulan las del peso ni las del dataset.
- Entrada limitada a recortes de 256×256 sin redimensionado de píxeles nativos; no apta para imágenes de mayor resolución sin preprocesamiento adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomasdekerf/bbdm-finland-he
- Paper BBDM (CVPR 2023): https://openaccess.thecvf.com/content/CVPR2023/html/Li_BBDM_Image-to-Image_Translation_With_Brownian_Bridge_Diffusion_Models_CVPR_2023_paper.html
- Repositorio original: https://github.com/xuekt98/BBDM
- Dataset (Etsin, CC BY 4.0): https://etsin.fairdata.fi/dataset/4be10dd9-b0f8-401a-a74b-7dfe154d0b38
- Benchmark de virtual staining: https://thomasdekerf.github.io/virtual-staining-benchmark/
