# rishii100/galaxeye-tile-classifier

## Resumen

GalaxEye Tile Classifier es un modelo de clasificación de imágenes basado en ResNet-18, con pesos preentrenados en ImageNet y afinado para clasificar teselas satelitales RGB de 64×64 píxeles en siete categorías de uso del suelo (cultivo anual, bosque, autopista, industrial, residencial, río y mar/lago). Lo desarrolla rishii100 en el contexto de una prueba técnica de ingeniería backend de sistemas de machine learning para GalaxEye, una empresa de observación de la Tierra.

El modelo resuelve un problema acotado y muy concreto: la inferencia offline en CPU sobre hardware de borde o segmentos de tierra aislados, sin acceso a internet. Con 11,19 millones de parámetros en FP32 y pesos en formato safetensors, está pensado para cargarse por mapeo de memoria y ejecutarse en entornos con recursos limitados, como estaciones de campo o módulos de cómputo de segmento terreno.

Su relevancia actual es la de un ejemplo reproducible y ligero de clasificación de uso del suelo con el conjunto EuroSAT, útil como línea base para pipelines de teledetección y como componente de servicios FastAPI de inferencia. No es un modelo de propósito general: su alcance queda limitado a las siete clases y a la resolución de entrada con las que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (preentrenada en ImageNet, afinada) |
| Parametros totales | 11.189.703 (11,19 M) en FP32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 64×64 RGB) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP32) |
| Idiomas soportados | no aplica (clasificación de imágenes); la model card declara `en` para la documentación |
| Licencia | MIT |
| Formato de pesos | safetensors (más `config.json` con el mapeo `id2label`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN residual ResNet-18 estándar de torchvision, con la capa fully connected final sustituida por una `nn.Linear` de 512 entradas y 7 salidas, una por clase. La entrada es una imagen RGB de 64×64 píxeles normalizada con las medias y desviaciones de ImageNet. El modelo se entrenó partiendo de pesos preentrenados en ImageNet, lo que aporta representaciones visuales genéricas pese al reducido volumen de datos de afinado.

El conjunto de entrenamiento es un subconjunto de siete clases de EuroSAT con 1.050 teselas (150 por clase), divididas en 840 para entrenamiento y 210 para validación con estratificación 80-20. Se usó el optimizador Adam con tasa de aprendizaje 1e-4, pérdida de entropía cruzada, 10 épocas y aumentación de datos consistente en volteo horizontal aleatorio, rotación de 15 grados y variación de color (ColorJitter). El entrenamiento se realizó en una GPU NVIDIA T4 en Google Colab y duró aproximadamente dos minutos. No se documenta uso de RLHF, DPO ni técnicas de decodificación, por tratarse de un clasificador.

## Capacidades

- Clasificación de teselas satelitales RGB de 64×64 píxeles en siete clases de uso del suelo: AnnualCrop, Forest, Highway, Industrial, Residential, River y SeaLake.
- Salida de una distribución de probabilidad de siete clases, lo que permite umbralizar por confianza y descartar predicciones dudosas.
- Inferencia offline en CPU, sin dependencia de red, gracias a la carga por mapeo de memoria de safetensors.
- Integración con PyTorch 2.2 o superior y con el ecosistema torchvision para preprocesado.
- Despliegue ligero en hardware de borde y en módulos de segmento terreno.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión general, audio ni modo de pensamiento; es exclusivamente un clasificador de imágenes.

## Casos de uso

- Monitorización agrícola en campo: clasificar teselas de cultivo anual frente a bosque para estimar superficies sembradas en estaciones de campo sin conexión, usando la inferencia en CPU del modelo.
- Cartografía rápida de infraestructura: detectar autopistas y zonas industriales en ortoimágenes de 64×64 para generar capas preliminares de ocupación del suelo antes de una revisión manual.
- Respuesta a desastres: identificar cuerpos de agua (River, SeaLake) y zonas residenciales en imágenes de emergencia dentro de unidades de respuesta aisladas, donde no hay acceso a servicios en la nube.
- Segmentación de cobertura urbana: clasificar teselas residenciales con alta precisión (100 % en el conjunto de validación declarado) para estudios de expansión urbana.
- Filtrado previo en pipelines de teledetección: actuar como clasificador de primera etapa que descarta o etiqueta teselas antes de modelos más costosos, aprovechando su bajo coste computacional.
- Docencia y prototipado: servir de línea base reproducible para experimentos con EuroSAT y para comparar técnicas de aumentación o de ajuste fino en entornos con pocos recursos.
- Servicio de inferencia embebido: integrarse en un backend FastAPI que exponga el clasificador como endpoint, tal y como plantea el repositorio del autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente) sobre un conjunto de validación de 210 teselas, 30 por clase:

| Clase | Aciertos | Precision |
|---|---|---|
| AnnualCrop | 29/30 | 96,7 % |
| Forest | 28/30 | 93,3 % |
| Highway | 28/30 | 93,3 % |
| Industrial | 29/30 | 96,7 % |
| Residential | 30/30 | 100,0 % |
| River | 29/30 | 96,7 % |
| SeaLake | 28/30 | 93,3 % |
| Global (holdout) | 201/210 | 95,71 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 45 MB para los pesos en FP32 (11,19 M de parámetros × 4 bytes), más el espacio de activaciones, muy reducido para entradas de 64×64.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el autor entrenó en una NVIDIA T4. Una RTX 4090, A100 o H100 funcionan sobradamente, aunque el modelo no las aprovecha por su tamaño.
- Cabe en cualquier GPU de consumo moderna e incluso en CPU; está diseñado explícitamente para inferencia en CPU en hardware de borde.
- Opciones de despliegue: PyTorch con safetensors como vía recomendada; también es viable exportar a ONNX o TorchScript para servir con FastAPI, tal y como propone el autor. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un coste por imagen muy bajo en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Precision declarada | Licencia |
|---|---|---|---|---|---|
| GalaxEye Tile Classifier (ResNet-18) | 11,19 M | 64×64 RGB | 7 | 95,71 % (holdout propio) | MIT |
| ResNet-18 ImageNet (torchvision) | 11,69 M | 224×224 RGB | 1.000 | no aplica a EuroSAT | BSD-3 |
| Otros clasificadores EuroSAT | no disponible | no disponible | 10 en EuroSAT completo | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de otros clasificadores sobre este mismo subconjunto de siete clases, por lo que la comparación directa de precisión no es posible. La alternativa más cercana es el ResNet-18 original de torchvision, del que este modelo deriva y que sirve como punto de partida del ajuste fino.

## Limitaciones y advertencias

- Resolución fija: entrenado exclusivamente con teselas de 64×64 píxeles; el rendimiento a otras resoluciones no está garantizado.
- Cobertura de clases limitada: solo siete categorías de EuroSAT; terrenos no representados (desierto, glaciar, humedal) se clasificarán erróneamente en alguna de las siete clases.
- Sesgo geográfico: las teselas de EuroSAT provienen de imágenes Sentinel-2 europeas; la precisión puede degradarse en otras regiones con características espectrales distintas.
- Conjunto de entrenamiento pequeño: solo 840 teselas (120 por clase); para producción se recomienda ajustar fino con datos más amplios y específicos del dominio.
- Riesgo de sobreajuste y de confianza mal calibrada: con 10 épocas y un conjunto tan reducido, las probabilidades de salida pueden no reflejar bien la incertidumbre real.
- La métrica del 95,71 % está declarada por el autor y no ha sido verificada de forma independiente.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos de EuroSAT y de los pesos preentrenados de ImageNet empleados en el ajuste.
- No es un modelo generativo ni conversacional: no admite instrucciones en lenguaje natural ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishii100/galaxeye-tile-classifier
- Repositorio GitHub del autor: https://github.com/rishii100/galaxeye-tile-classifier
- GalaxEye (empresa): https://www.galaxeye.space/
- Documentación de safetensors: https://huggingface.co/docs/safetensors/
