# seinsui/twilight-3

## Resumen

Twilight 3 es un clasificador de imagenes de resonancia magnetica cerebral (MRI) desarrollado por el usuario seinsui bajo el sello MintDell. Se trata de un ConvNeXt-Tiny preentrenado en ImageNet y ajustado para clasificar una unica rodaja T1-weighted en cuatro categorias: glioma, meningioma, sin tumor y pituitary (adenoma hipofisario). El modelo incorpora una temperatura de calibracion ajustada y un umbral de abandono (abstain) que le permite rechazar casos en lugar de forzar una prediccion.

El checkpoint resuelve un problema de triaje automatizado en neuroimagen: ordenar rapidamente estudios y priorizar aquellos que requieren revision radiologica. Con 27,8 millones de parametros y un peso de 111 MB en float32, es un modelo compacto que puede ejecutarse en CPU o en GPUs de consumo, lo que lo hace accesible para prototipos y pipelines de investigacion.

Es relevante ahora porque acompana sus metricas con una declaracion explicita de limitaciones: el autor advierte que la transferencia a cohortes externas es debil y que no existe validacion clinica. Se posiciona como un checkpoint de investigacion, no como dispositivo medico, con una licencia de pesos aun no resuelta que obliga a tratarlos como research-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN pura, familia ConvNeXt) |
| Parametros totales | 27.823.204 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de una sola imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en float32; no se documentan variantes GGUF, INT8 ni otras) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | other (pesos sin licencia resuelta, tratados como research-only; codigo del repo MIT) |
| Formato de pesos | safetensors (111.310.576 bytes, 182 tensores, todos float32) |

## Arquitectura y entrenamiento

El backbone es ConvNeXt-Tiny, una red convolucional que moderniza el diseno de ResNet incorporando elementos propios de los transformers (convoluciones depthwise de 7x7, normalizacion LayerNorm, activacion GELU y diseno de bloques invertidos). Sobre el backbone preentrenado en ImageNet se sustituyo la cabeza por una capa lineal de cuatro clases. La entrada es una imagen en escala de grises o RGB redimensionada a 224x224, convertida a tres canales y normalizada con las estadisticas de ImageNet (media 0.485, 0.456, 0.406; desviacion 0.229, 0.224, 0.225).

El ajuste fino se ejecuto hasta 20 epocas en CPU, con batch size 32, optimizador AdamW (learning rate 2.0e-5, weight decay 1.0e-2), schedule coseno y autocast fp16 (que en CPU es un no-op). Se conservo el mejor checkpoint por validacion y se fijo semilla 42. Tras el entrenamiento se ajusto una temperatura de 2.3973 sobre el split de validacion de BRISC, que reduce el ECE en test de 0.0167 a 0.0046. El dataset de entrenamiento es BRISC 2025 v3 (CC BY 4.0, DOI 10.17632/c7dj4pwhcv.3). No se documenta uso de RLHF ni DPO, algo esperable en un clasificador de vision.

## Capacidades

- Clasificacion de imagenes MRI cerebrales en cuatro clases: glioma, meningioma, no_tumor y pituitary.
- Calibracion de probabilidades mediante temperature scaling (T=2.3973), lo que permite leer scores de confianza de forma fiable.
- Mecanismo de abandono: si la probabilidad maxima tras calibracion es inferior a 0.60, el modelo declina predecir en lugar de forzar una clase.
- Procesamiento de una unica rodaja (slice) por inferencia; no maneja estudios completos, series ni historial de paciente.
- Entrada flexible en escala de grises o RGB, con preprocesado estandarizado a 224x224.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion.

## Casos de uso

- Triaje previo a lectura radiologica: el modelo ordena rodajas en las cuatro categorias y usa el umbral de abandono para marcar casos dudosos, permitiendo priorizar la revision humana de las imagenes con mayor probabilidad de tumor.
- Filtrado de datasets de investigacion: en proyectos que recopilan grandes volumenes de MRI, el clasificador puede etiquetar preliminarmente las rodajas y reducir el trabajo manual de anotacion, siempre con revision posterior.
- Sistemas de alerta en pipelines de imagen medica: integrado como paso previo en un DICOM router, puede generar avisos cuando detecta glioma o pituitary con alta confianza, derivando el estudio a un especialista.
- Docencia y formacion: sirve como ejemplo practico de calibracion, temperature scaling y umbrales de abandono en cursos de machine learning aplicado a imagen medica.
- Benchmarking de modelos de clasificacion medica: su tamano compacto (27,8 M de parametros) y su licencia research-only lo hacen util como linea base para comparar arquitecturas CNN frente a transformers en tareas de neuroimagen.
- Prototipado rapido en entornos sin GPU: al caber en CPU y en GPUs de consumo, permite validar ideas de triaje en estaciones de trabajo modestas antes de invertir en infraestructura.
- Investigacion sobre generalizacion entre dominios: el autor documenta el salto de 0.3221 a 0.9270 en accuracy zero-shot tras entrenamiento conjunto con el set Cheng 2020, lo que lo convierte en un caso de estudio sobre transferencia entre escaneres y protocolos de contraste.

## Benchmarks y rendimiento

Resultados sobre el split de test oficial de 1.000 imagenes de BRISC 2025 v3 (in-sample respecto al dataset de entrenamiento):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9830 (IC 95%: 0.9740-0.9900) |
| Macro F1 | 0.9821 (IC 95%: 0.9729-0.9899) |
| AUROC macro one-vs-rest | 0.9992 |
| ECE tras temperature scaling | 0.0046 |
| Tasa de abandono (umbral 0.60) | 0.60% |
| Accuracy sobre imagenes no abandonadas | 0.9849 |
| Baseline clase mayoritaria | 0.3060 |

Rendimiento por clase (sensibilidad / especificidad):

| Clase | Sensibilidad | Especificidad |
|---|---|---|
| glioma | 0.9921 | 1.0000 |
| meningioma | 0.9575 | 0.9957 |
| no_tumor | 1.0000 | 0.9907 |
| pituitary | 0.9933 | 0.9914 |

Matriz de confusion (filas: etiqueta real; columnas: prediccion; orden glioma, meningioma, no_tumor, pituitary):

```
[[252,   1,   0,   1],
 [  0, 293,   8,   5],
 [  0,   0, 140,   0],
 [  0,   2,   0, 298]]
```

Dieciseis de los diecisiete errores se concentran en la fila de meningioma, principalmente como meningioma predicho como no_tumor o pituitary. El autor advierte que el macro F1 de validacion durante el entrenamiento fue muy superior al de test y que ambos splits provienen del mismo pool de origen, por lo que deben citarse las cifras de test y no las de validacion. En el set externo Cheng 2020 (tres clases, 3.064 rodajas T1-CE) la accuracy zero-shot fue de 0.3221; tras entrenamiento conjunto alcanzo 0.9270 sobre 534 rodajas de 45 pacientes no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para una sola imagen (27,8 M de parametros, ~111 MB de pesos); el pico real depende del framework y del batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Ejecucion en CPU: viable; el propio autor entreno el modelo en CPU, lo que da una idea de su ligereza.
- Opciones de despliegue: timm + PyTorch como via principal; exportacion a ONNX o TorchScript para servir con ONNX Runtime o Triton; no se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplican a un modelo de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twilight 3 (seinsui) | 27,8 M | 1 imagen 224x224 | Accuracy 0.9830 en BRISC test | other (research-only) | Hugging Face |
| ResNet-50 clasico en BRISC | ~25,6 M | 1 imagen 224x224 | no disponible en la informacion | varía (ImageNet pretrain) | amplia |
| ConvNeXt-Tiny base (ImageNet) | 28,6 M | 1 imagen 224x224 | no aplica a esta tarea sin fine-tuning | MIT (codigo) / CC BY-NC para pesos originales | Hugging Face, timm |
| ViT-B/16 ajustado a imagen medica | ~86 M | 1 imagen 224x224 | no disponible en la informacion | varía | amplia |

No se dispone de resultados publicados de los modelos alternativos sobre el mismo split de BRISC en la informacion proporcionada, por lo que la comparacion cuantitativa directa no es posible. La comparativa se limita a tamano, formato de entrada y licencia.

## Limitaciones y advertencias

- No es un dispositivo medico y no diagnostica; el autor lo declara explicitamente como checkpoint de investigacion.
- Transferencia limitada: la accuracy zero-shot en el set externo Cheng 2020 fue de 0.3221, muy por debajo de la reportada en BRISC; el salto a 0.9270 solo se logra tras entrenamiento conjunto, y mide una unica cohorte externa con otro escaner y protocolo de contraste.
- Split no consciente del paciente: la division es por imagen, no por paciente, por lo que no se descarta optimismo residual por duplicacion de origen pese a eliminar casi-duplicados.
- Una sola rodaja por inferencia: el modelo no tiene nocion de estudio, serie ni historial clinico.
- Clases cerradas: solo las cuatro etiquetas de BRISC; metastasis, abscesos, edema sin tumor y cavidades postquirurgicas se fuerzan a una de las cuatro clases o se manifiestan como baja confianza.
- Sin validacion clinica: no hay estudio de lectores, cohorte prospectiva ni recalibracion por sitio.
- Licencia de pesos sin resolver: tratarlos como research-only hasta que aparezca una licencia; el codigo del repositorio es MIT, pero los pesos no.
- Atribucion obligatoria a BRISC (Fateh et al., Scientific Data, 2026) si se construye sobre el checkpoint.
- Riesgo de alucinacion: en un clasificador se traduce en falsos positivos y falsos negativos; el umbral de abandono de 0.60 mitiga parcialmente el problema pero no lo elimina.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenar sobre un unico dataset, es probable que herede los sesgos de poblacion y adquisicion de BRISC.
- El propio autor advierte que las cifras de validacion no deben citarse como rendimiento, solo las de test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seinsui/twilight-3
- Repositorio del proyecto (evaluacion, calibracion, notebooks): https://github.com/davinmaritza/twilight-3
- Dataset BRISC 2025 v3: https://doi.org/10.17632/c7dj4pwhcv.3
- Paper de BRISC (Fateh et al., Scientific Data, 2026): https://doi.org/10.1038/s41597-026-06753-y
- Libreria timm: https://github.com/huggingface/pytorch-image-models
- Set externo Cheng 2020 (figshare): no disponible enlace directo en la informacion proporcionada
