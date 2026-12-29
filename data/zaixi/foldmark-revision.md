# Zaixi/FoldMark-revision

## Resumen
FoldMark-revision es un modelo publicado en Hugging Face por el usuario Zaixi el 26 de diciembre de 2026, orientado a predicción de estructura de proteínas y marcado de agua (*watermarking*). Está etiquetado bajo las categorías `esmfold2`, `biology`, `protein-structure-prediction` y `watermarking`, lo que sugiere un modelo derivado o inspirado en ESMFold2 con mecanismos de marcado incorporados. El repositorio presenta pesos en formato safetensors con 6.580.109.429 parámetros totales y un tamaño de 55,9 GB.

El modelo aborda un problema concreto en bioinformática: la identificación de modelos generados y la atribución de estructuras proteicas sintetizadas, algo relevante a medida que los modelos de plegamiento proteico proliferan y su uso en producción aumenta. La inclusión de la etiqueta `watermarking` indica que su objetivo es verificar la procedencia de las predicciones. El acceso está restringido (gated), por lo que el uso requiere aceptar condiciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ESMFold2 (familia de predicción de estructura proteica) |
| Parámetros totales | 6.580.109.429 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (según metadatos del Hub) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Los metadatos identifican el modelo con la etiqueta `esmfold2`, lo que apunta a una arquitectura de la familia ESMFold (predicción end-to-end de estructura proteica a partir de secuencia). La función declarada de `watermarking` sugiere que el modelo ha sido adaptado para incrustar o detectar señales de procedencia en las predicciones. No hay información detallada sobre datos de entrenamiento, número de tokens, composición del dataset, procesos de RLHF/DPO ni innovaciones técnicas específicas más allá de las etiquetas del Hub. El pipeline de inferencia no está especificado.

## Capacidades
- Predicción de estructura de proteínas (etiqueta `protein-structure-prediction`).
- Mecanismos de marcado de agua (*watermarking*) sobre las predicciones o representaciones.
- Procesamiento en inglés según los metadatos.
- Capacidades de modelado biológico basadas en ESMFold2.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Investigación en bioinformática: uso del modelo para predecir estructuras proteicas a partir de secuencias en entornos académicos, aprovechando su base ESMFold2.
- Verificación de procedencia de estructuras generadas sintéticamente: el marcado de agua permite distinguir predicciones producidas por FoldMark de otras fuentes.
- Auditoría en pipelines de biología computacional: integrar el marcado en el flujo de generación para cumplir requisitos de trazabilidad de datasets.
- Detección de uso indebido: identificación de predicciones generadas por el modelo cuando aparezcan en bases de datos públicas o publicaciones.
- Estudio de robustez de watermarking en modelos biológicos: análisis de cómo señales de marcado sobreviven a transformaciones de las estructuras predichas.
- Evaluación comparativa frente a ESMFold2: base para investigar el impacto del marcado en la precisión de la predicción estructural.
- Docencia y formación: ejemplo práctico de aplicación de marcas de agua en modelos científicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Peso del repositorio: 55,9 GB en formato safetensors; inferencia completa requiere ~13 GB por copia de pesos en fp16 (por 6,58 B de parámetros), aunque el tamaño del repo indica posiblemente pesos en fp32 y ficheros adicionales.
- VRAM estimada para fp16: ~13 GB de pesos más memoria de activaciones; no determinada con precisión.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer exige RTX 4090 (24 GB) o superior para fp16; en cuantización de 8 bits podría ajustarse a GPUs de 16 GB, aunque no se documentan cuantizaciones disponibles.
- Opciones de despliegue: no documentadas; en la práctica sería viable con PyTorch/transformers, vLLM o llama.cpp solo si se generan cuantizaciones compatibles, lo cual no está confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FoldMark-revision | 6,58 B | no disponible | no disponible | Gated en Hugging Face |
| ESMFold2 (base) | no disponible | no disponible | no disponible | Referencia en la etiqueta `esmfold2` |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia no disponible: no se puede confirmar el uso comercial; el acceso gated exige aceptar condiciones adicionales.
- Modelo con muy poca tracción (3 descargas, 1 like al momento del registro), sin documentación pública sobre rendimiento ni precisión.
- Información incompleta: no se especifica arquitectura detallada, datos de entrenamiento, cuantizaciones ni benchmarks.
- El marcado de agua puede introducir sesgos o alterar las predicciones; no hay evidencia publicada de su impacto.
- Riesgo de alucinación estructural: cualquier modelo de predicción proteica puede generar conformaciones plausibles pero incorrectas; no se documentan métricas como TM-score o lDDT.
- Idiomas limitados al inglés según los metadatos.
- Requisitos de hardware elevados (repositorio de ~56 GB) que dificultan el uso en entornos modestos.

## Enlaces
- Hugging Face: https://huggingface.co/Zaixi/FoldMark-revision
