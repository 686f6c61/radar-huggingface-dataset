# pritom-banik/vggt-1b-light-metric-head-lora

## Resumen

vggt-1b-light-metric-head-lora es un artefacto de investigación derivado de facebook/VGGT-1B, el modelo de estimación de profundidad y reconstrucción 3D de Meta. Consiste en una cabeza ligera de profundidad métrica (128 canales, capas [11, 17, 23]) junto con adaptadores LoRA (rango 16, alpha 32.0) insertados en los últimos 8 bloques de frame y globales, todo ello sobre el backbone VGGT-1B congelado. El modelo toma dos imágenes sin calibrar y devuelve profundidad en metros.

Su relevancia es acotada: se trata de un artefacto de tesis orientado a la investigación, no de un modelo general de profundidad métrica. El repositorio solo contiene los tensores entrenados (la cabeza y los adaptadores LoRA); el backbone se descarga por separado desde facebook/VGGT-1B. El entrenamiento se realizó sobre Microsoft 7-Scenes con un split por escena, y la evaluación se limita a un conjunto reducido de escenas de test.

La propuesta técnica es interesante porque demuestra que es posible convertir un modelo de profundidad relativa en métrica mediante un ajuste ligero (cabeza nueva + LoRA) sin reentrenar el backbone, reduciendo el error AbsRel del 49,976 % al 8,274 % en el dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone VGGT-1B congelado + cabeza de profundidad ligera (128 canales, capas [11, 17, 23]) + adaptadores LoRA (rango 16, alpha 32.0) en los últimos 8 bloques de frame y globales |
| Parametros totales | No disponible (solo se publican los tensores entrenados de la cabeza y los LoRA; el backbone VGGT-1B se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de dos imágenes a ancho 392) |
| Tipos de cuantizacion | No disponible (inferencia en float16 con AMP) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | vggt-1b-original-checkpoint-license (hereda la restricción no comercial de facebook/VGGT-1B) |
| Formato de pesos | Tensores PyTorch / safetensors (repo de 0.0 GB, solo tensores entrenados) |

## Arquitectura y entrenamiento

El modelo parte del backbone VGGT-1B de Meta, congelado, y añade una cabeza de profundidad métrica de 128 canales que agrega características de las capas [11, 17, 23]. Además, se insertan adaptadores LoRA de rango 16 y alpha 32.0 en los últimos 8 bloques de frame y globales. La cabeza DPT original de VGGT permanece intacta y congelada, de modo que el modelo conserva la ruta original y añade una ruta métrica paralela.

El entrenamiento se realizó sobre Microsoft 7-Scenes (profundidad aproximadamente registrada con RGB), con un split por escena y secuencia: entrenamiento en ['chess/seq-01', 'chess/seq-02', 'fire/seq-01', 'fire/seq-02'], validación en ['heads/seq-01'] y test en ['office/seq-01']. El ancho de entrada fue de 392 píxeles. La función de pérdida combina L1 enmascarada en metros, log-RMSE (sensible a la escala) y gradiente de log-profundidad (invariante a la escala). Se usó semilla 0, hash de pares `7277700564` y el commit `a288dd0f14786c93483e45524328726ab7b1b4ce` de VGGT.

## Capacidades

- Estimación de profundidad métrica en metros a partir de dos imágenes sin calibrar.
- Aprovechamiento de la representación multi-vista del backbone VGGT-1B (atención entre frames).
- Inferencia en float16 con AMP sobre GPU CUDA.
- Carga modular: el backbone se descarga desde facebook/VGGT-1B y los tensores ligeros desde este repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Reconstrucción métrica en interiores controlados: el modelo está entrenado en escenas Kinect de 7-Scenes (0,2-6,0 m), por lo que puede usarse para medir distancias en entornos indoor similares con dos cámaras sin calibrar.
- Investigación en adaptación ligera de modelos de profundidad: sirve como referencia para estudiar cómo una cabeza pequeña más LoRA convierte un modelo de profundidad relativa en métrica sin reentrenar el backbone.
- Prototipado de pipelines de percepción 3D: integrable en scripts de PyTorch que cargan dos imágenes y obtienen un mapa de profundidad en metros para tareas de navegación o manipulación en laboratorio.
- Evaluación comparativa de métodos de ajuste: el repositorio documenta métricas RAW y median-aligned, útil para reproducir experimentos de calibración de escala.
- Docencia y tesis: artefacto reproducible (semilla, hash de pares, commit del backbone) para ilustrar fine-tuning con LoRA en modelos de visión.
- Generación de datos sintéticos de profundidad en dominios acotados: puede emplearse para etiquetar pares de imágenes de escenas indoor similares a 7-Scenes, siempre que se valide la escala.

## Benchmarks y rendimiento

Resultados en test (profundidad RAW, sin alineación de escala; media sobre escenas de test):

| Metrica | Este modelo | VGGT RAW (DPT congelado) | Este modelo, median-aligned (diagnostico) |
|---|---|---|---|
| AbsRel (%) | 8.274 | 49.976 | 5.812 |
| SqRel | 0.021 | 0.515 | 0.012 |
| RMSE (m) | 0.200 | 1.032 | 0.149 |
| RMSE-log | 0.104 | 0.708 | 0.077 |
| δ<1.25 (%) | 95.864 | 0.200 | 98.547 |
| δ<1.25² (%) | 99.905 | 3.512 | 99.932 |
| δ<1.25³ (%) | 99.993 | 39.476 | 99.995 |
| median pred/GT | 0.987 | 0.502 | n/a |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone VGGT-1B se ejecuta en float16 con AMP, lo que sitúa el requisito en el rango de varias GPU con memoria suficiente para un modelo de ~1B parámetros más activaciones de dos imágenes a ancho 392.
- GPU recomendadas: no disponible en la documentación; el ejemplo de inferencia usa `device="cuda"` y `torch.float16`.
- Cabe en GPU de consumo: no confirmado; el backbone de ~1B parámetros en float16 requiere aproximadamente 2 GB solo en pesos, más activaciones, por lo que es plausible en GPUs de 8-12 GB, pero no está verificado en la información disponible.
- Opciones de despliegue: inferencia directa con PyTorch (`vggt_metric_head.load_metric_vggt`), dependencias `einops`, `safetensors` y `huggingface_hub`, más el repositorio `facebookresearch/vggt`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (AbsRel test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vggt-1b-light-metric-head-lora | Backbone VGGT-1B + cabeza ligera + LoRA | Dos imágenes a ancho 392 | 8.274 % (RAW), 5.812 % (median-aligned) | vggt-1b-original-checkpoint-license (no comercial) | Hugging Face (pritom-banik) |
| facebook/VGGT-1B (DPT original) | ~1B | Dos imágenes | 49.976 % (RAW en el mismo test) | Restricción no comercial según README de VGGT | Hugging Face (facebook) |
| Otros modelos de profundidad métrica | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa solo es posible frente al backbone base, ya que no se han proporcionado datos de otros modelos de profundidad métrica en la información disponible.

## Limitaciones y advertencias

- La escala absoluta no es observable a partir de imágenes solas; el modelo usa un prior aprendido del dominio de entrenamiento (Kinect, escenas indoor de 7-Scenes, 0,2-6,0 m). No debe esperarse precisión métrica en otros sensores, escenas o distancias.
- Evaluado en muy pocas escenas de test (una escena de test: 'office/seq-01'), por lo que la generalización no está demostrada.
- Es un artefacto de investigación/tesis, no un modelo general de profundidad métrica.
- Licencia heredada de facebook/VGGT-1B con restricción no comercial; no apto para uso comercial sin revisar los términos del modelo base.
- Riesgo de alucinación de escala en dominios fuera de distribución (outdoor, distancias largas, sensores distintos de Kinect).
- El repositorio solo contiene los tensores entrenados; requiere descargar el backbone facebook/VGGT-1B y clonar el repositorio de VGGT para la inferencia.
- El ancho de entrenamiento es 392 píxeles; usar otras resoluciones puede degradar los resultados.
- No dispone de soporte multilingüe ni de capacidades de texto, agentes o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/pritom-banik/vggt-1b-light-metric-head-lora
- Modelo base: https://huggingface.co/facebook/VGGT-1B
- Repositorio VGGT: https://github.com/facebookresearch/vggt
- Commit de VGGT referenciado: `a288dd0f14786c93483e45524328726ab7b1b4ce`
