# turhancan97/visbench-occlusion_edge-dinov2_vits14

## Resumen

`turhancan97/visbench-occlusion_edge-dinov2_vits14` no es un modelo generativo ni un backbone de vision: es una cabeza de sondeo (probe head) lineal entrenada por el usuario turhancan97 dentro del marco VisBench para medir que informacion sobre la tarea `occlusion_edge` (nivel medio) transportan las caracteristicas congeladas del backbone `dinov2_vits14`. El modulo se ajusta sobre features extraidas con `pooling=mean` y `feature_mode=dense_only`, y su unico proposito es servir como sonda de evaluacion reproducible.

Su relevancia es metodologica: permite cuantificar de forma estandarizada la calidad de las representaciones de DINOv2 ViT-S/14 en una tarea de percepcion de bordes de oclusion, con metricas de regresion (MAE, RMSE y correlacion) y un techo de referencia (`ceiling_*`) que acota cuanto se puede extraer de esas features. El repositorio ocupa 0.0 GB y no publica pipeline, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (probe head) sobre features congeladas de DINOv2 ViT-S/14 |
| Parametros totales | No disponible (cabeza lineal con `hidden_dim=512`; el backbone no se distribuye en este repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen a 224 px segun la clave del backbone) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0.0 GB; carga via `visbench.hub.load_probe_from_hub`) |

## Arquitectura y entrenamiento

El modulo es una cabeza lineal (`head: linear`) con `hidden_dim=512` y activacion `identity`, entrenada por regresion sobre la tarea `occlusion_edge` con protocolo `visbench_occlusion_edge_regression+std`, estandarizacion activada (`standardize: True`) y perdida L1. El ajuste uso `optimizer: adamw`, `lr: 0.0005`, `weight_decay: 0.0001`, `batch_size: 8`, `epochs: 10` y `warmup_epochs: 1.5`.

Las features de entrada provienen de `dinov2_vits14` con `pooling=mean`, `feature_mode=dense_only` y `layers: None` (clave de backbone `dinov2/dinov2_vits14/224/7764ea0f912e`). La carga esta restringida a ese backbone: el propio autor advierte de que una cabeza ajustada con un pooling y alimentada con otro produce formas correctas y un numero plausible pero incorrecto, por lo que la libreria rechaza combinaciones distintas. No se documenta el conjunto de datos de entrenamiento ni el numero de muestras.

## Capacidades

- Regresion de una unica magnitud escalar asociada a la tarea `occlusion_edge` (nivel medio) a partir de features de imagen.
- Evaluacion de representaciones: mide que informacion contiene el backbone congelado, no genera texto, codigo ni imagenes.
- Inferencia reproducible mediante `visbench` y `load_probe_from_hub`, con verificacion de compatibilidad de backbone.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de pensamiento, vision generativa, audio ni decodificacion especulativa.

## Casos de uso

- Auditoria de backbones de vision: cargar la sonda sobre `dinov2_vits14` con `pooling=mean` y comparar el MAE obtenido (0.1860) con el techo (`ceiling_mae` 0.1497) para decidir si esas features son suficientes para la tarea antes de entrenar un modelo completo.
- Seleccion de representaciones en un pipeline de percepcion: usar la correlacion reportada (0.3487 frente a un techo de 0.5313) como criterio cuantitativo para descartar o priorizar DINOv2 ViT-S/14 en tareas de deteccion de bordes de oclusion.
- Reproduccion de experimentos: reentrenar la cabeza con los hiperparametros documentados (L1, AdamW, lr 0.0005, 10 epocas, batch 8) para validar resultados de VisBench en un entorno propio.
- Analisis de sensibilidad al pooling: comparar esta sonda (`mean`) con cabezas ajustadas sobre otros pooling para detectar degradaciones silenciosas, aprovechando la comprobacion de compatibilidad de la libreria.
- Docencia e investigacion en probing: ejemplo minimo y reproducible de sonda lineal para explicar el concepto de techo de representacion (`ceiling_*`) en un curso o articulo.
- Control de regresiones en modelos de vision: fijar el valor de referencia de `occlusion_edge_correlation` (0.3487) como linea base interna frente a la que medir cambios de backbone o de preprocesado.

## Benchmarks y rendimiento

Metricas reportadas por el autor en la model card:

| Metrica | Valor |
|---|---|
| `mae` | 0.1860 |
| `rmse` | 0.4243 |
| `occlusion_edge_correlation` | 0.3487 |
| `ceiling_mae` | 0.1497 |
| `ceiling_rmse` | 0.3753 |
| `ceiling_occlusion_edge_correlation` | 0.5313 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de una cabeza lineal sobre features de un ViT-S/14 a 224 px, el consumo dominante es el del backbone, no el de la sonda.
- GPU recomendadas: no disponibles; cualquier GPU capaz de ejecutar `dinov2_vits14` a 224 px es suficiente.
- GPU de consumo: el backbone ViT-S/14 es de tamano pequeno y cabe en GPU de consumo, aunque no se aportan medidas concretas de memoria.
- Opciones de despliegue: carga mediante la libreria `visbench` (`visbench.get_backbone("dinov2_vits14")` y `load_probe_from_hub`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otras sondas de VisBench ni resultados de modelos comparables para la tarea `occlusion_edge`.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere exactamente el backbone `dinov2_vits14` con `pooling=mean` y `feature_mode=dense_only`; cualquier otra combinacion se rechaza o produce resultados incorrectos.
- Licencia no especificada: no hay autorizacion explicita para uso comercial.
- No se documentan datos de entrenamiento, tamano del conjunto ni procedencia, por lo que no se puede evaluar el sesgo de la sonda.
- La correlacion obtenida (0.3487) es notablemente inferior al techo (0.5313), lo que indica que las features evaluadas capturan solo parte de la senal de la tarea.
- El repositorio no publica pipeline, idiomas ni formatos de pesos estandar; la interoperabilidad depende de la libreria `visbench`.
- Sin descargas ni likes registrados en el momento de la consulta, lo que limita la validacion externa del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turhancan97/visbench-occlusion_edge-dinov2_vits14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
