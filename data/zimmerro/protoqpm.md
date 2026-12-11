# zimmerro/ProtoQPM

## Resumen

ProtoQPM es un clasificador de imágenes interpretable a nivel global, desarrollado por Robert Zimmermann, Thomas Norrenbrock y Bodo Rosenhahn (Universidad de Hannover) y presentado en el paper *ProtoQPM: General, Backbone-Aligned Prototypes for Globally Interpretable Image Classification* (AAAI-27). El modelo se construye sobre un backbone DINOv2 ViT-B/14 con registros estrictamente congelado y añade una cabeza ligera basada en prototipos que permite explicar cada predicción en términos de parches de entrenamiento reales.

La innovación principal es que los prototipos son generales y compartidos entre clases: un programa cuadrático selecciona un conjunto reducido de prototipos y asigna el mismo número pequeño a cada clase, de modo que una predicción se lee como "esto es la clase A porque estas partes se parecen a estos parches de entrenamiento". Esto permite además comparar dos clases a través de los prototipos que comparten, algo poco habitual en clasificadores de caja negra.

El repositorio publica 46 checkpoints (5 datasets × 2 presupuestos de prototipos × 5 semillas, 3 en ImageNet-1k) que reproducen las filas de ProtoQPM de la Tabla 1 del paper. El modelo está orientado a clasificación fine-grained con requisitos de explicabilidad, no a generación de texto ni a tareas multimodales generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-B/14 con registros (backbone congelado) + adaptador MLP + cabeza de prototipos con asignación dispersa por clase |
| Parametros totales | no disponible (la cabeza publicada ocupa unos 12 MB; el backbone ViT-B/14 se descarga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes; las etiquetas de clase están en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (cabeza) + config.yaml; el backbone DINOv2 se descarga por separado |

## Arquitectura y entrenamiento

ProtoQPM parte de un backbone DINOv2 ViT-B/14 con registers completamente congelado. Sobre los tokens de parche se aplica un adaptador MLP que los proyecta a un espacio de características donde se aprenden los prototipos. Un programa cuadrático selecciona un conjunto pequeño de prototipos generales y asigna el mismo número de ellos a cada clase (5 prototipos por clase con presupuesto de 100, 6 con presupuesto de 200). Cada prototipo se proyecta sobre un parche real de entrenamiento, lo que ancla la interpretabilidad a píxeles concretos del dataset.

El entrenamiento se realiza por semilla y dataset de forma independiente; no se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica en este contexto de visión). Los checkpoints publicados son los modelos finales proyectados, convertidos desde el código interno de entrenamiento al formato del repositorio público, y reevaluados con el código público sobre las mismas imágenes del paper con accuracy idéntica a la registrada en entrenamiento. En CUB-200-2011 el paper entrena y evalúa sobre imágenes recortadas a las bounding boxes; el código público recorta él mismo las imágenes oficiales, lo que produce píxeles ligeramente distintos y métricas algo diferentes (88,7 ± 0,3 con 100 prototipos y 89,5 ± 0,2 con 200 prototipos usando el recorte del código público).

## Capacidades

- Clasificación de imágenes fine-grained en cinco dominios: aves (CUB-200-2011, 200 clases), coches (Stanford Cars, 196 clases), perros (Stanford Dogs, 120 clases), aeronaves (FGVC-Aircraft, 100 clases) e ImageNet-1k (1000 clases).
- Explicabilidad global: cada predicción se justifica mediante prototipos proyectados sobre parches de entrenamiento reales ("esto es la clase A porque estas partes se parecen a estos parches").
- Comparación entre clases a través de los prototipos compartidos, gracias a la asignación del mismo número de prototipos a cada clase.
- Configuración de presupuesto de prototipos seleccionable (100 con 5 por clase, o 200 con 6 por clase).
- Múltiples semillas publicadas por dataset para evaluar la estabilidad del modelo.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni otras modalidades.

## Casos de uso

- Clasificación fine-grained de especies en ornitología: el modelo distingue entre 200 clases de aves en CUB-200-2011 y, además, muestra qué parches de entrenamiento sustentan la predicción, lo que permite a un experto validar la decisión.
- Catalogación de vehículos en entornos de tasación o seguros: con 196 clases de Stanford Cars y una accuracy top-1 en torno al 91 %, el modelo puede asistir en la identificación de modelo y año, aportando los prototipos visuales que justifican la etiqueta.
- Identificación de razas caninas en aplicaciones veterinarias o de adopción: 120 clases de Stanford Dogs con prototipos compartidos entre razas facilita explicar por qué dos razas se confunden.
- Reconocimiento de aeronaves en contextos de observación o documentación: FGVC-Aircraft con 100 clases y explicabilidad por parches es adecuado cuando el operador necesita auditar la clasificación.
- Investigación en interpretabilidad y XAI: los checkpoints y el código público permiten reproducir experimentos, comparar presupuestos de prototipos y analizar la estabilidad entre semillas.
- Clasificación general de imágenes con requisito de auditoría: sobre ImageNet-1k (1000 clases, ~81,5 % top-1) el modelo sirve como base interpretable en pipelines donde la caja negra no es aceptable.
- Docencia y divulgación: la proyección de prototipos sobre parches reales convierte cada predicción en un ejemplo visual comprensible para explicar cómo funciona un clasificador basado en prototipos.

## Benchmarks y rendimiento

Top-1 accuracy (%) declarada por el autor, media ± desviación estándar sobre 5 semillas (3 en ImageNet-1k), backbone DINOv2 ViT-B/14 con registros. Resultados no verificados de forma independiente (`verified: false`).

| Presupuesto de prototipos | CUB-200-2011 | Stanford Cars | Stanford Dogs | FGVC-Aircraft | ImageNet-1k |
|---|---|---|---|---|---|
| 100 (5 por clase) | 88,7 ± 0,5 | 90,3 ± 0,6 | 86,9 ± 0,1 | 81,0 ± 1,4 | 82,4 ± 0,1 |
| 200 (6 por clase) | 89,1 ± 0,2 | 91,1 ± 0,3 | 86,9 ± 0,4 | 81,5 ± 0,9 | 81,5 ± 0,3 |

Resultados por semilla (extracto representativo):

| Semilla | CUB 100/5 | CUB 200/6 | Cars 100/5 | Cars 200/6 | Dogs 100/5 | Dogs 200/6 | Aircraft 100/5 | Aircraft 200/6 | ImageNet 100/5 | ImageNet 200/6 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2847391 | 87,7 | 89,1 | 89,4 | 91,1 | 86,8 | 87,4 | 80,7 | 81,4 | 82,5 | 81,8 |
| 3748291 | 89,1 | 89,4 | 90,8 | 91,5 | 86,7 | 86,8 | 81,6 | 82,9 | 82,2 | 81,1 |
| 5647382 | 88,7 | 88,9 | 90,1 | 90,6 | 86,9 | 86,9 | 78,4 | 80,9 | – | – |
| 6190452 | 89,0 | 89,0 | 90,2 | 91,2 | 86,9 | 87,2 | 82,4 | 81,9 | 82,4 | 81,7 |
| 9182736 | 89,1 | 89,3 | 91,1 | 91,2 | 87,1 | 86,2 | 81,7 | 80,3 | – | – |

Con el recorte propio del código público en CUB-200-2011, los mismos checkpoints alcanzan 88,7 ± 0,3 (100 prototipos) y 89,5 ± 0,2 (200 prototipos). El resto de datasets no se recortan y no se ven afectados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. La cabeza pesa unos 12 MB; el backbone DINOv2 ViT-B/14 con registros (≈86 M de parámetros) se descarga aparte y es el componente dominante en memoria.
- GPU recomendadas: cualquier GPU con soporte para ViT-B/14 en PyTorch; una RTX 3090/4090 (24 GB) o A100/H100 son holgadas para inferencia por lotes.
- Cabe en GPU de consumo: sí, con toda probabilidad en GPUs de 8-12 GB para inferencia en float16 o float32, dado el tamaño del backbone; no se documenta un requisito mínimo oficial.
- Opciones de despliegue: el paquete `protoqpm` (instalable con `pip install -e '.[hub]'`) expone `protoqpm.load_pretrained(...)` y `protoqpm.Predictor(...)`, además de la CLI `protoqpm evaluate` y `protoqpm predict`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Backbone | Accuracy CUB-200-2011 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtoQPM (este) | Prototipos generales, backbone congelado | DINOv2 ViT-B/14 + registers | 89,1 % (200 prot.) | MIT | Hugging Face + GitHub |
| DINOv2 ViT-B/14 lineal (referencia) | Clasificador lineal sobre features congeladas | DINOv2 ViT-B/14 | no disponible en la información | Apache 2.0 (DINOv2) | Hugging Face |
| ProtoPNet (familia) | Prototipos por clase, backbone entrenado | ResNet/ViT variable | no disponible en la información | variable | Repos académicos |
| Modelos fine-grained SOTA no interpretables | Caja negra | ViT/ConvNeXt a gran escala | típicamente >90 % | variable | variable |

No se dispone en la información proporcionada de resultados numéricos de los modelos comparables, por lo que la comparación cuantitativa queda limitada a los valores de ProtoQPM.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no soporta tool calling ni agentes, y no debe presentarse como un LLM.
- Los checkpoints están especializados por dataset (CUB, Cars, Dogs, Aircraft, ImageNet); no hay un checkpoint único multitarea.
- La accuracy declarada está marcada como no verificada (`verified: false`) y procede del propio autor; conviene reproducirla con el código público antes de usarla en producción.
- En CUB-200-2011 los resultados dependen del método de recorte (bounding boxes del paper frente al recorte del código público), con diferencias de hasta ~0,4 puntos.
- El backbone DINOv2 se descarga por separado y no está incluido en el repositorio; el despliegue requiere acceso a los pesos originales de Facebook.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas específicas; al ser un clasificador visual, los sesgos relevantes serían los del dataset de entrenamiento (composición, etiquetado, dominio).
- Licencia MIT: permite uso comercial, pero se recomienda revisar también la licencia del backbone DINOv2 subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es un artefacto de investigación reciente sin validación comunitaria amplia.
- No se publican requisitos mínimos de hardware ni métricas de latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/zimmerro/ProtoQPM
- Código: https://github.com/RobertZimm/ProtoQPM
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-base
- Paper: *ProtoQPM: General, Backbone-Aligned Prototypes for Globally Interpretable Image Classification* (AAAI-27), Zimmermann, Norrenbrock y Rosenhahn (no se proporciona URL directa en la información disponible).
