# tysirai/DINOv2-ViT-L-IDRiD-DR

## Resumen

DINOv2-ViT-L-IDRiD-DR es un clasificador multiclase de retinopatía diabética construido sobre el encoder de visión DINOv2 ViT-Large (timm/vit_large_patch14_dinov2.lvd142m) y una cabeza lineal de regresión logística. Lo publica el usuario tysirai dentro de su framework TysirAI, con la tarea `medical/classification/multiclass` y licencia Apache-2.0.

El modelo resuelve la clasificación del grado de retinopatía diabética (0 a 4) del dataset IDRiD a partir de imágenes de fondo de ojo. El encoder DINOv2 se mantiene congelado y no se aloja en el repositorio: el grafo lo carga desde la fuente original de timm verificando el SHA-256, mientras que el repositorio solo contiene la cabeza lineal entrenada sobre las 413 imágenes del split oficial de entrenamiento de IDRiD.

Es relevante como ejemplo de reutilización eficiente de un backbone de visión auto-supervisado (preentrenado con LVD-142M) para una tarea médica de nicho con muy pocos datos etiquetados, aunque su rendimiento es modesto (quadratic kappa 0,592) y está restringido a uso de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Large (DINOv2, patch 14) congelado + cabeza lineal de regresión logística |
| Parametros totales | no disponible (el repo solo contiene la cabeza lineal; el encoder se carga externamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: no públicos, CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (cabeza lineal); encoder externo en safetensors desde timm |

## Arquitectura y entrenamiento

El modelo combina un Vision Transformer ViT-Large con patch size 14, preentrenado de forma auto-supervisada por Meta con DINOv2 sobre LVD-142M (142 millones de imágenes naturales), y una cabeza de clasificación lineal. El encoder se mantiene congelado y se carga desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1ca`, verificando el SHA-256 de sus pesos; el repositorio únicamente aloja la cabeza.

La cabeza es una regresión logística de scikit-learn sobre características estandarizadas (la estandarización está plegada dentro de la cabeza), con `C = 0.01`, ajustada sobre las 413 imágenes del split oficial de entrenamiento de IDRiD. El valor de `C` se eligió maximizando quadratic kappa sobre 41 de esas imágenes (semilla 0), ya que el split oficial no dispone de partición de validación. No se ha realizado fine-tuning del encoder ni entrenamiento con RLHF/DPO; se trata de una sonda lineal (recipe `probe/1`) sobre características congeladas.

## Capacidades

- Clasificación multiclase de imágenes de fondo de ojo en 5 grados de retinopatía diabética (0 a 4).
- Salida de logits (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta opcional (`cls:label`).
- Entrada por lote: tensor `images` de tipo imagen, salida `Tensor(B, C)`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad limitada a la tarea de clasificación visual para la que fue entrenado.

## Casos de uso

- Triaje de retinopatía diabética en investigación: el modelo clasifica imágenes de fondo de ojo en grados 0-4, útil como línea base en estudios comparativos de cribado automatizado.
- Prototipado de pipelines de visión médica: al ser una sonda lineal sobre DINOv2 congelado, sirve para validar rápidamente la viabilidad de un clasificador antes de invertir en fine-tuning completo.
- Evaluación de características auto-supervisadas: permite medir cuánta información de una tarea médica concreta está ya contenida en las representaciones DINOv2 sin reentrenar el encoder.
- Benchmark de referencia en datasets de retina: el quadratic kappa de 0,592 sobre el split de test de IDRiD (protocolo `retina/idrid-dr@v1`) sirve como punto de comparación frente a modelos especializados.
- Integración en entornos de investigación con el framework TysirAI: la API `tysirai.load("hf://tysirai/DINOv2-ViT-L-IDRiD-DR@v1")` facilita la carga y la ejecución por lotes en notebooks y scripts.
- Análisis exploratorio de grados de severidad: las probabilidades por clase (`cls:probs`) permiten estudiar la incertidumbre del modelo en casos límite entre grados adyacentes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de IDRiD (protocolo `retina/idrid-dr@v1`):

| Metrica | Valor |
|---|---|
| Quadratic kappa | 0,592 (IC 95 %: 0,436 a 0,725) |
| Accuracy | 0,534 |
| Balanced accuracy | 0,397 |
| Macro F1 | 0,397 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el encoder ViT-Large (DINOv2) es el componente dominante y su tamaño de pesos no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante el framework TysirAI (`tysirai.load`); el encoder se descarga desde `timm/vit_large_patch14_dinov2.lvd142m`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia arquitectónica, el backbone empleado es `timm/vit_large_patch14_dinov2.lvd142m` (DINOv2 ViT-L, Apache-2.0), pero no se han aportado métricas de otras sondas o clasificadores de retinopatía diabética para comparar.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; el propio autor indica que no es apto para diagnóstico.
- Rendimiento moderado: quadratic kappa 0,592, accuracy 0,534 y balanced accuracy 0,397 sobre IDRiD test; el desequilibrio entre clases penaliza notablemente las métricas balanceadas.
- Entrenado con solo 413 imágenes del split oficial de IDRiD, sin partición de validación propia (la selección de `C` se hizo sobre 41 imágenes), lo que aumenta el riesgo de sobreajuste y de estimaciones optimistas.
- El encoder está congelado: no se ha adaptado a las particularidades de las imágenes de fondo de ojo, lo que limita el techo de rendimiento.
- Riesgo de alucinación/clasificación errónea en grados intermedios o imágenes de baja calidad, dado el bajo balanced accuracy.
- Restricciones de licencia: pesos y código bajo Apache-2.0, pero los datos de entrenamiento (IDRiD) son CC-BY-4.0 y no públicos; cualquier uso debe respetar las condiciones de IDRiD.
- Dependencia de pesos externos: el repositorio no aloja el encoder; la inferencia requiere descargar `model.safetensors` desde timm en el commit `4741e1ca` y verificar su SHA-256.
- Sin información sobre sesgos demográficos, variabilidad entre equipos de captura ni robustez frente a dominios distintos al de IDRiD.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-IDRiD-DR
- Encoder original (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Paper DINOv2 (Oquab et al., TMLR 2024): no disponible como URL directa en la información proporcionada
- Código original DINOv2: https://github.com/facebookresearch/dinov2
- Pesos del encoder (commit fijado): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
