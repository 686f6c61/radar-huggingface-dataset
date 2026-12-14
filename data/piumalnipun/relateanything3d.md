# piumalnipun/RelateAnything3D

## Resumen

RelateAnything3D es un modelo especializado en la predicción de relaciones espaciales entre objetos para la construcción de grafos de escena 3D a partir de flujos RGB-D. Lo desarrolla piumalnipun (usuario individual) y se construye sobre el trabajo previo RelateAnything, reutilizando su cabeza de relaciones y sustituyendo el codificador de imagen por DINOv3 ViT-S+/16 de Meta, congelado. El modelo resuelve el problema de inferir relaciones como "la lámpara está sobre la mesa auxiliar" o "el espejo está montado en la pared" en entornos interiores, una tarea clave para robótica móvil y percepción 3D.

La arquitectura combina un codificador visual DINOv3 congelado (29 M de parámetros) con una cabeza de relaciones entrenada (23,6 M de parámetros) que incorpora una rama geométrica 3D con 18 indicadores métricos por par de objetos. El modelo opera sobre máscaras de objetos y profundidad métrica, y agrega puntuaciones a lo largo del tiempo para producir un grafo de escena con cuatro tipos de relación: on, in, near y mounted_on.

Es relevante porque demuestra que añadir señales geométricas 3D explícitas a un modelo de relaciones 2D mejora de forma medible la precisión en relaciones espaciales (por ejemplo, +8,5 puntos en "near" frente al control 2D), y porque reutiliza el mapa de características de DINOv3 que muchos seguidores 3D ya calculan, evitando una segunda pasada por el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (DINOv3 ViT-S+/16 congelado) + cabeza de relaciones con rama geométrica 3D |
| Parametros totales | 52,6 M (29 M encoder + 23,6 M cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo por frame, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo visual, no lingüístico) |
| Licencia | DINOv3 License (other) |
| Formato de pesos | PyTorch checkpoint (.pt), safetensors en el repo |

## Arquitectura y entrenamiento

El modelo parte de DINOv3 ViT-S+/16 de Meta, congelado, que procesa imágenes a 672 px y produce un mapa de parches de 42 × 42. Un adaptador ligero (LayerNorm + capa lineal, inicializado como identidad) conecta este encoder con la cabeza de relaciones heredada de RelateAnything. La cabeza se afina sobre 3RScan / 3DSSG, escaneos interiores con relaciones de objetos etiquetadas. La rama 3D (Geo3D) calcula 18 indicadores métricos por par de objetos a partir de sus nubes de puntos: separación vertical, solapamiento de huella, contención, contacto y orientación de superficie. Estos indicadores se suman al embedding geométrico de la cabeza mediante una capa inicializada a cero. La estructura de habitación (suelo, techo, paredes) se deriva de la profundidad, lo que permite predecir "de pie sobre el suelo" o "unido a la pared" incluso cuando el detector no los detecta. Las 16 frases de predicado de 3DSSG se agrupan en cuatro relaciones de grafo de escena: on, in, mounted_on y near. Las puntuaciones por frame se agregan temporalmente para producir el grafo final.

## Capacidades

- Predicción de relaciones espaciales entre objetos en interiores: on, in, near y mounted_on.
- Generación de grafos de escena 3D a partir de flujos RGB-D con identificadores de objeto estables entre frames.
- Detección de relaciones abiertas (open-vocabulary) heredada de RelateAnything.
- Uso de profundidad métrica, intrínsecos de cámara y pose cámara-mundo con eje z hacia arriba.
- Reutilización del mapa de características de DINOv3 y de nubes de puntos por objeto si el tracker ya los calcula.
- Predicción de relaciones estructurales (suelo, pared, techo) derivadas de la profundidad.
- No soporta tool calling, agentes ni generación de texto: es un modelo puramente visual-espacial.

## Casos de uso

- Robótica móvil de interior: el modelo permite a un robot construir un grafo de escena actualizado frame a frame para planificar la manipulación de objetos ("coge la taza que está sobre la mesa") usando profundidad y pose de cámara.
- Navegación asistida: integrado en un pipeline de percepción RGB-D, genera relaciones como "la silla está cerca de la mesa" para que un agente evite colisiones o identifique puntos de apoyo.
- Digitalización de interiores: a partir de un escaneo con cámara RGB-D, produce un grafo de escena con relaciones de contención y soporte para inventariar mobiliario y su disposición.
- Anotación automática de datasets 3D: el modelo puede preetiquetar relaciones en escaneos interiores para acelerar la creación de datasets de grafos de escena, reduciendo el coste de anotación manual.
- Realidad aumentada: en una aplicación de AR, el modelo identifica que un objeto virtual está "montado en la pared" o "sobre la mesa" para anclar contenido virtual de forma coherente con la escena física.
- Inspección de entornos industriales o domésticos: detecta relaciones de soporte y contención para verificar que los objetos están correctamente colocados (por ejemplo, extintores montados en pared).
- Investigación en percepción 3D: sirve como componente de referencia para evaluar trackers y detectores open-vocabulary en la tarea de grafos de escena, ya que reutiliza el mapa DINOv3 del tracker sin coste adicional de backbone.

## Benchmarks y rendimiento

Resultados en 3RScan / 3DSSG (59 escaneos de test, 20 habitaciones, objetos ground-truth, métrica R-precision):

| Modelo | on | near | mounted_on | support parent |
|---|---:|---:|---:|---:|
| RelateAnything (released) | 59,8 | 20,7 | 24,2 | 76,6 |
| stage 1: head on DINOv3, 2D | 78,6 | 55,1 | 73,6 | 95,3 |
| stage 2 control, 2D | 78,1 | 56,4 | 72,3 | 95,9 |
| stage 2 with 3D cues | 79,9 | 64,9 | 76,3 | 97,4 |

La rama 3D aporta +8,5 puntos en "near" (IC 95 %: +5,0 a +12,4) y +4,0 en "mounted_on" (+1,7 a +6,2) frente al control entrenado con el mismo número de épocas.

Resultados en episodios de Infinigen house (3 episodios, detector open-vocabulary real y tracker 3D, métrica edge F1):

| Método | on | near | mounted_on | relation step |
|---|---:|---:|---:|---:|
| Reglas geométricas sobre objetos fusionados | 50,0 | 28,9 | 52,6 | 215 ms |
| Tracker + RelateAnything (released) | 55,4 | 12,1 | 62,1 | 101 ms |
| Tracker + RelateAnything3D (stage 2, 3D) | No disponible (tabla truncada en la información) | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repo es de 0,7 GB, lo que sugiere que la inferencia cabe en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible. El encoder DINOv3 ViT-S+/16 es pequeño (29 M de parámetros), por lo que previsiblemente funciona en GPUs de gama media, pero no hay datos oficiales.
- Cabe en GPU de consumo: no confirmado, aunque el tamaño del modelo lo hace plausible.
- Opciones de despliegue: PyTorch con el paquete `ra3d` del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia: el paso de relación se reporta en 101 ms para RelateAnything y 215 ms para reglas geométricas en la comparativa de Infinigen; el dato de RelateAnything3D no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (3RScan, near) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RelateAnything3D | 52,6 M | No disponible | 64,9 | DINOv3 License | Hugging Face |
| RelateAnything (released) | No disponible | No disponible | 20,7 | No disponible | Hugging Face (maelic/relsgg-vits16plus) |
| Reglas geométricas sobre objetos fusionados | No aplica | No aplica | 28,9 | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo depende de máscaras de objeto e identificadores estables entre frames; errores del tracker o del detector se propagan al grafo de escena.
- Requiere profundidad métrica, intrínsecos de cámara y pose cámara-mundo con eje z hacia arriba; sin estos datos, solo funciona la cabeza 2D de etapa 1, con menor precisión en "near" y "mounted_on".
- La métrica R-precision es una cota inferior: 3DSSG solo etiqueta algunos pares verdaderos y el resto se cuentan como error, por lo que las cifras reales podrían ser mayores, pero también dificulta la comparación con otros trabajos.
- Entrenado exclusivamente en 3RScan / 3DSSG (interiores); no se ha validado en exteriores ni en dominios muy distintos.
- Licencia DINOv3 License: puede imponer restricciones al uso comercial; es necesario revisar los términos antes de desplegar en producción.
- Riesgo de alucinación de relaciones en escenas con oclusiones o con objetos no vistos durante el entrenamiento.
- No se han publicado datos de sesgos, robustez ante cambios de iluminación ni evaluación multilingüe (no aplica).
- La información sobre benchmarks en Infinigen está truncada en la model card disponible; no se pueden extraer conclusiones completas de esa comparativa.

## Enlaces

- Hugging Face: https://huggingface.co/piumalnipun/RelateAnything3D
- Repositorio de código y receta de entrenamiento: https://github.com/piumalnipun9/RelateAnything3D
- RelateAnything (trabajo base): https://github.com/Maelic/RelateAnything
- Modelo base RelateAnything: https://huggingface.co/maelic/relsgg-vits16plus
- DINOv3 ViT-S+/16: https://huggingface.co/facebook/dinov3-vits16plus-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Paper referenciado (arXiv:2609.12552): no disponible como enlace directo en la información proporcionada.
