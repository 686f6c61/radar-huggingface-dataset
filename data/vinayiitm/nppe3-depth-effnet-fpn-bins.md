# vinayiitm/nppe3-depth-effnet-fpn-bins

## Resumen

NPPE-3 depth model (variant B) es un modelo de estimacion de profundidad monocular desarrollado por el usuario vinayiitm y publicado en Hugging Face. El modelo combina un backbone EfficientNet-B5 preentrenado en ImageNet-12k con una cabeza FPN (Feature Pyramid Network) y una representacion de profundidad mediante 96 bins adaptativos, con un rango de profundidad de 0,5 a 10,5 metros y salida a resolucion 416x544.

El entrenamiento se realizo sin pesos preentrenados de profundidad, partiendo unicamente del backbone clasificado en ImageNet, y empleando una funcion de perdida combinada de BerHu y gradiente. La metrica de validacion reportada es un RMSE de 0,5908 en el split de validacion.

El modelo tiene 29.794.992 parametros en sus pesos completos y el repositorio ocupa 0,1 GB en formato safetensors. Es relevante por su enfoque de discretizacion adaptativa de profundidad con backbone EfficientNet-B5, aunque la informacion publicada sobre el modelo es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B5 (efficientnet_b5.sw_in12k_ft_in1k) con FPN y 96 bins de profundidad adaptativos |
| Parametros totales | 29.794.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 416x544) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (salida numerica de profundidad) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un backbone EfficientNet-B5 preentrenado con el esquema de entrenamiento `sw_in12k_ft_in1k` (pesos de ImageNet-12k afinados en ImageNet-1k). Sobre este backbone se anade una FPN (Feature Pyramid Network) que combina características multiescala. La salida de profundidad se modela mediante bins adaptativos: se discretiza el rango de profundidad [0,5, 10,5] metros en 96 bins, y la prediccion final es profundidad en metros a resolucion de salida 416x544.

No se utilizaron pesos preentrenados de profundidad. El entrenamiento se realizo sobre el split "train" con una perdida combinada de BerHu y perdida de gradiente. La metrica reportada es un RMSE de 0,5908 en validacion. No se dispone de informacion sobre el numero de tokens, composicion del dataset, ni si hubo tecnicas de RLHF/DPO (no aplica en un modelo de vision de profundidad).

## Capacidades

- Estimacion de profundidad monocular por píxel en metros sobre imagenes de entrada a resolucion 416x544.
- Prediccion de profundidad en un rango de 0,5 a 10,5 metros.
- Representacion de profundidad mediante 96 bins adaptativos (discretizacion no uniforme del rango).
- Uso de backbone EfficientNet-B5 preentrenado en ImageNet-12k para extracion de características.
- No se dispone de informacion sobre soporte de tool calling, agentes, capacidades multilingues ni modos especiales de razonamiento.

## Casos de uso

- Estimacion de profundidad en robótica de interiores: el modelo predice profundidad en el rango 0,5-10,5 m, adecuado para navegacion en habitaciones con salida a 416x544.
- Percepcion para drones o robots de servicio en espacios cerrados: la prediccion en metros y el rango acotado permiten convertir directamente a coordenadas metricas.
- Reconstruccion 3D de escenas a partir de imagenes monocular: la profundidad por píxel sirve de entrada para pipelines de nubes de puntos.
- Deteccion de obstaculos en movilidad autonoma: el rango metrico de 0,5 a 10,5 m cubre distancias tipicas de entorno inmediato.
- Generacion de mapas de profundidad para efectos y composicion en video: la salida a resolucion 416x544 puede reescalarse para segmentacion o blur de fondo.
- Investigacion academica en estimacion de profundidad: el enfoque de bins adaptativos con perdida BerHu y gradiente es un punto de partida reproducible y de tamano moderado (29,8 M de parametros).
- Fine-tuning sobre datasets de profundidad especificos: al partir de peso ImageNet sin preentrenamiento de profundidad, es una base para experimentar con nuevas funciones de perdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Valor reportado |
|---|---|
| RMSE en validacion | 0,5908 |

No se dispone de comparaciones con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,12 GB en fp32 para 29,8 M de parametros, mas activaciones para entrada 416x544; con activaciones, del orden de 1-2 GB.
- GPU recomendadas: cualquier GPU consumer reciente con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien A100/H100 sin problemas.
- Cabe en consumer GPU: si, incluidas GPUs con 4 GB de VRAM o incluso inferencia en CPU por el tamano reducido.
- Opciones de despliegue: inferencia en PyTorch directamente por el formato safetensors; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica típicamente a modelos de vision sin confirmacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Los modelos tipicos de profundidad monocular (por ejemplo, MiDaS, ZoeDepth, Depth Anything) no se han podido contrastar con datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: en modelos de profundidad monocular, la prediccion puede fallar en texturas lisas, reflejos, superficies transparentes o escenas fuera del rango 0,5-10,5 m.
- Limitaciones de contexto o idioma: la salida es numerica de profundidad; la entrada esta limitada a 416x544 de resolucion.
- Restricciones de licencia: no disponible; no se puede asumir uso comercial sin datos.
- Caveats para produccion: RMSE de 0,5908 m en validacion puede ser alto para aplicaciones de seguridad critica; el modelo se entreno sin pesos preentrenados de profundidad, lo que puede implicar menor precision que modelos de proposito general; no se tiene informacion sobre la composicion del dataset de entrenamiento.
- El repo fue creado y actualizado el mismo dia (2027-01-01), con 0 descargas y 0 likes, por lo que no existe evidencia de uso comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/vinayiitm/nppe3-depth-effnet-fpn-bins
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
