# niels-c/hybrid_r50vits_supervised_linhead

## Resumen

`hybrid_r50vits_supervised_linhead` es un clasificador de imágenes supervisado que combina las tres primeras etapas de una ResNet-50 con 8 bloques de tipo ViT-S (hidden size 384, 6 cabezas de atención) y una cabeza lineal de 1000 clases sobre la media de los tokens finales. Lo desarrolla Niels Thiemann dentro del proyecto neuro-jepas, y se empaqueta como plugin para Brain-Score, un banco de pruebas que compara modelos de visión artificial con datos neuronales y conductuales del sistema visual de primates.

Su relevancia es metodológica más que de producto: sirve como referencia supervisada de una arquitectura híbrida CNN-transformer con atención sesgada por distancia, entrenada desde cero en ImageNet-1k durante 300 épocas con la receta DeiT-S pero sin aumentación repetida. La cabeza lineal se entrena después sobre el backbone congelado (linear probe), de modo que todos los modelos híbridos del proyecto comparten la misma sonda y las comparaciones entre ellos son homogéneas.

No es un modelo de propósito general: no genera texto, no hace tool calling y su uso previsto es la clasificación en las 1000 clases de ImageNet-1k y la extracción de activaciones por capa para análisis neurocientífico. El repo ocupa 0,1 GB y los pesos se distribuyen en formato safetensors con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida CNN-transformer: etapas `conv1`, `layer1`, `layer2` y `layer3` de ResNet-50, proyección 1x1 a 384 dimensiones y 8 bloques ViT-S (384 de dimensión oculta, 6 cabezas), sin token de clase |
| Parametros totales | No disponible (el repo pesa 0,1 GB; no se publica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: entrada de imagen fija de 224 x 224 RGB, que produce una rejilla de 14 x 14 = 196 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documenta cuantización) |
| Idiomas soportados | No aplica (modelo de visión; etiquetas en inglés correspondientes a las 1000 clases de ImageNet-1k) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El stem convolucional de ResNet-50 calcula características locales hasta un stride de 16; una proyección 1 x 1 las lleva a 384 dimensiones y los 8 bloques transformer las integran globalmente sobre una rejilla de 14 x 14 tokens, sin token de clase. Cada cabeza de atención añade a sus logits una penalización gaussiana sobre la distancia entre dos tokens: la anchura crece de bloque en bloque (mediana de 1,5 tokens en el primer bloque y 8 en el sexto), las 6 cabezas de un bloque abarcan un factor 2 en anchura y los dos últimos bloques atienden de forma global. Los sesgos dependientes de distancia son fijos, no aprendidos. Para Brain-Score, la salida de cada bloque transformer se expone como una rejilla de 384 x 14 x 14, de forma que las activaciones de token se pueden tratar como un mapa de características convolucional.

El backbone se entrenó de forma supervisada desde cero en ImageNet-1k durante 300 épocas (experimento `hybrid_r50vits_supervised_in1k`), con la receta DeiT-S de Touvron et al. (2021) pero sin aumentación repetida. No se usan pesos preentrenados de ResNet-50: el stem se entrena junto con los bloques transformer, por lo que sus capas difieren de las de `resnet50_supervised_linhead`. Después se congeló el backbone, se descartó la cabeza del entrenamiento supervisado y se sustituyó por una cabeza lineal sobre la media de los tokens finales (384 dimensiones), entrenada como linear probe en ImageNet-1k. El backbone corresponde a una única ejecución de entrenamiento (semilla 0).

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k a partir de entradas de 224 x 224 RGB.
- Extracción de activaciones por capa: la salida de cada bloque transformer se expone como rejilla 384 x 14 x 14, utilizable como mapa de características.
- Referencia supervisada para comparación con datos neuronales (V1, V2, V4, IT) y conductuales en Brain-Score.
- Integración como plugin de Brain-Score bajo el identificador `hybrid_r50vits_supervised_linhead`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes.
- No dispone de modo de razonamiento ni de procesamiento de audio o vídeo.

## Casos de uso

- Evaluación neurocientífica comparativa en Brain-Score: se usa como referencia supervisada para medir la similitud entre las activaciones de sus bloques y las respuestas neuronales en V1, V2, V4 e IT, aprovechando que cada bloque expone una rejilla 384 x 14 x 14 tratable como mapa de características.
- Estudio de atención con sesgo de distancia: la anchura gaussiana crece de 1,5 a 8 tokens entre bloques y los dos últimos atienden globalmente, lo que permite analizar cómo el campo receptivo efectivo modula la representación en un híbrido CNN-transformer.
- Baseline de linear probe homogéneo: al compartir la misma sonda lineal que el resto de modelos híbridos del proyecto, permite comparar backbones con la cabeza congelada y aislar el efecto de la arquitectura.
- Ablación frente al modelo sin entrenar: la comparación con `hybrid_r50vits_untrained_linhead` sirve para cuantificar cuánto de la puntuación en Brain-Score proviene del entrenamiento supervisado y cuánto de la arquitectura.
- Extracción de características para tareas de visión de bajo nivel: las rejillas de 384 x 14 x 14 por bloque pueden alimentar clasificadores lineales o sondas en conjuntos propios, siempre que las imágenes estén cerca de la distribución de ImageNet-1k.
- Docencia y reproducción de recetas DeiT: el código del proyecto neuro-jepas permite reproducir el entrenamiento supervisado de 300 épocas sin aumentación repetida y estudiar el efecto del stem convolucional en un ViT-S.
- Validación de pipelines de Brain-Score: el plugin sirve para comprobar la integración de modelos híbridos en el banco de pruebas antes de someter variantes nuevas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye exactitud en ImageNet-1k ni puntuaciones numéricas de Brain-Score.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un backbone de tipo ResNet-50 más 8 bloques ViT-S (384 de dimensión) y entradas de 224 x 224, el modelo es pequeño y cabe con holgura en GPU de consumo; el repo completo ocupa 0,1 GB.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se documentan requisitos para A100, H100 ni RTX 4090.
- GPU de consumo: previsiblemente cabe en cualquier RTX reciente y en GPUs integradas con soporte de PyTorch, aunque no hay mediciones publicadas.
- Opciones de despliegue: el código de ejemplo usa PyTorch, torchvision, timm (>= 1.0.16), huggingface_hub y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hybrid_r50vits_supervised_linhead` | ResNet-50 (etapas 1-3) + 8 bloques ViT-S, atención con sesgo gaussiano por distancia | No disponible | Imagen 224 x 224, rejilla 14 x 14 | MIT | Hugging Face (niels-c) |
| `hybrid_r50vits_untrained_linhead` | Misma arquitectura, sin entrenar | No disponible | Imagen 224 x 224 | No disponible en la información | Hugging Face (niels-c) |
| `resnet50_supervised_linhead` | ResNet-50 supervisada con cabeza lineal | No disponible | Imagen 224 x 224 | No disponible en la información | Hugging Face (niels-c) |
| DeiT-S (Touvron et al., 2021) | ViT-S con destilación, receta de referencia | No disponible en la información | Imagen 224 x 224 | No disponible en la información | Publicado por los autores de DeiT |

La comparación más directa es con `resnet50_supervised_linhead`: comparten protocolo de sonda lineal, pero el stem del híbrido se entrena desde cero y no reutiliza los pesos de una ResNet-50 preentrenada, por lo que sus capas no son equivalentes. Frente a DeiT-S, el híbrido sustituye el parcheo inicial por un stem convolucional y añade sesgos de atención dependientes de distancia.

## Limitaciones y advertencias

- Hereda los sesgos de ImageNet-1k: selección de clases, sesgo geográfico y demográfico de las fotos y ruido en las etiquetas.
- La arquitectura es un diseño propio del proyecto, no un modelo publicado, y los sesgos de atención dependientes de distancia son fijos, no aprendidos.
- El backbone proviene de una única ejecución de entrenamiento (semilla 0), sin réplicas que permitan estimar varianza.
- El stem de ResNet-50 se entrena desde cero, así que sus capas no coinciden con las de una ResNet-50 preentrenada ni con las de `resnet50_supervised_linhead`.
- La cabeza del entrenamiento supervisado se descartó y se reemplazó por un linear probe sobre el backbone congelado; no se ajustó para robustez ni calibración.
- Uso fuera de alcance: clasificación en producción o en sistemas críticos de seguridad, imágenes alejadas de la distribución de ImageNet-1k (médicas, satelitales, sintéticas), etiquetas fuera de las 1000 clases y cualquier decisión sobre personas, ya que las clases de ImageNet-1k no están diseñadas para describirlas.
- Riesgo de alucinación en el sentido de asignar una de las 1000 clases a una imagen que no pertenece a ninguna de ellas; no hay mecanismo de rechazo documentado.
- Preprocesado: el modelo espera 224 x 224 RGB. La sonda se evaluó con redimensionado a 256 píxeles y recorte central de 224, mientras que Brain-Score redimensiona la imagen completa a 224 x 224, lo que cambia la relación de aspecto.
- Al comparar en Brain-Score conviene contrastar también con el baseline sin entrenar de la misma arquitectura (`hybrid_r50vits_untrained_linhead`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niels-c/hybrid_r50vits_supervised_linhead
- Repositorio del plugin de Brain-Score: https://github.com/niels-c/neuro-jepas-submissions
- Código de entrenamiento: https://github.com/niels-c/neuro-jepas
- Paper de la receta DeiT: https://arxiv.org/abs/2012.12877
- Paper de ResNet: https://arxiv.org/abs/1512.03385
- Brain-Score (visión): https://www.brain-score.org/vision/
- Modelo sin entrenar de la misma arquitectura: https://huggingface.co/niels-c/hybrid_r50vits_untrained_linhead
- Modelo ResNet-50 supervisado con sonda lineal: https://huggingface.co/niels-c/resnet50_supervised_linhead
