# Rohinijrd/dlp-26t3-w11-depth-anything

## Resumen

El modelo `Rohinijrd/dlp-26t3-w11-depth-anything` es un ajuste fino de Depth Anything V2 Base, una red de estimacion de profundidad monoculo, realizada por el autor Rohinijrd para la competicion academica Kaggle "DLP 26T3 Week 11 Assignment". El problema que aborda es la prediccion de mapas de profundidad relativa a partir de imagenes RGB nocturnas de conduccion (256x256 en origen, redimensionadas a 364x364 para el modelo), con la convencion de que los pixeles cercanos aparecen mas brillantes.

Se trata de un modelo de vision de aproximadamente 97,47 millones de parametros, construido sobre la arquitectura Depth Anything V2 Base (codificador DINOv2 ViT-B con cabeza DPT) y publicado bajo licencia Apache 2.0 en formato safetensors para la libreria `transformers`. Su relevancia radica en que demuestra que un ajuste completo con un dataset pequeno (6.686 imagenes de entrenamiento) reduce el RMSE de 33,96 en cero-shot a 13,239 en la tabla publica de Kaggle, lo que lo convierte en un ejemplo practico de adaptacion de un modelo fundacional de profundidad a un dominio especifico y de escena nocturna.

La ficha describe un artefacto de naturaleza academica: no es un modelo generalista, sino un checkpoint especializado en el reescalado 128x128 y la normalizacion min-max empleados por la metrica de la competicion, lo que conviene tener en cuenta antes de reutilizarlo en otros contextos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 Base: codificador DINOv2 ViT-B + cabeza DPT |
| Parametros totales | 97.470.785 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; la resolucion de entrada usada en entrenamiento es 364x364, multiplo de 14) |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors de precision completa; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponibles (tarea de vision, sin interfaz de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Depth Anything V2 Base combina un codificador de vision basado en DINOv2 ViT-B con una cabeza de prediccion densa DPT que produce un mapa de profundidad relativa por pixel. El modelo original fue preentrenado y publicado por el equipo de Depth Anything; el autor realizo un ajuste completo (full fine-tuning) de todos los pesos sobre imagenes de conduccion nocturna.

El entrenamiento se llevo a cabo con 6.686 imagenes, reservando 836 para validacion en la seleccion de modelo y 836 para test. Las imagenes se redimensionaron a 364x364, multiplo de 14, con normalizacion de ImageNet. La diana de profundidad se redimensiono a 128x128 y se normalizo min-max replicando exactamente el script `imgs2csv.py` de la competicion, de modo que el espacio de entrenamiento coincide con el de puntuacion. La funcion de perdida combina L1 y 2 veces MSE sobre la prediccion normalizada min-max por imagen, mas 0,5 veces L1 y 0,5 veces perdida de gradiente sobre la prediccion alineada en escala y desplazamiento. Se aplicaron como aumentos de datos flip horizontal y variaciones de brillo y contraste.

La optimizacion empleo AdamW con tasa de aprendizaje de 5e-6 para el backbone y 5e-5 para la cabeza, decaimiento de peso 1e-2, calentamiento de 200 pasos seguido de decaimiento coseno, tamano de lote 8, precision mixta y recorte de gradiente de 1,0, ejecutada en una GPU T4 de Kaggle. En inferencia se aplica test-time augmentation con flip horizontal y la salida se reescala a 128x128 y se normaliza min-max a uint8.

## Capacidades

- Estimacion de profundidad monoculo a partir de una unica imagen RGB (salida de profundidad relativa, donde valores mayores indican mayor cercania a la camara).
- Especializacion en escenas nocturnas de conduccion, dominio objetivo del ajuste fino.
- Inferencia con test-time augmentation por flip horizontal integrada en el flujo documentado.
- Compatible con `transformers` mediante `AutoImageProcessor` y `AutoModelForDepthEstimation`.
- No dispone de capacidad de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes ni procesamiento conversacional: es exclusivamente un modelo de vision.
- No hay soporte documentado de vision-lenguaje, audio ni thinking mode.

## Casos de uso

- Estimacion de distancia relativa en asistencia a la conduccion nocturna: el modelo predice un mapa de profundidad denso a partir del fotograma RGB frontal, suficiente para inferir orden de cercania de peatones, vehiculos y bordillos en condiciones de baja luminosidad.
- Deteccion de obstaculos en vehiculos autonomos de bajo coste: al no requerir LiDAR ni estereovision, puede integrarse como estimador de profundidad en cascadas de percepcion academica o prototipos de robotica.
- Generacion de ground truth sintetico para entrenar otros modelos: sus mapas de profundidad pueden usarse para preentrenar redes de segmentacion o deteccion que aprovechen la profundidad como senal auxiliar.
- Reconstruccion 3D aproximada de escenas viales: combinando la salida con la calibracion intrinseca de la camara se obtienen nubes de puntos parciales utiles en documentacion de accidentes o analisis de trafico.
- Control de calidad de datasets de conduccion: el modelo sirve para filtrar imagenes mal adquiridas comparando su prediccion con la anotacion de profundidad existente.
- Realce de efectos por profundidad en video nocturno: la salida permite aplicar desenfoque selectivo, niebla simulada o coloreado por distancia en postproduccion y en simuladores de conduccion.
- Evaluacion comparativa de arquitecturas de profundidad: sirve como linea base de dominio especifico al medir el RMSE obtenido frente a modelos generalistas en escenas nocturnas.

## Benchmarks y rendimiento

| Configuracion | RMSE de validacion (espacio 0-255) | Kaggle public LB |
|---|---|---|
| Depth Anything V2 Base en cero-shot | 33,96 | No disponible |
| Ajuste fino, 8 epocas | 13,50 | 13,239 |
| Ajuste fino, 5 epocas (checkpoint de este repositorio) | 14,33 | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar de lenguaje, porque el modelo no aborda tareas textuales. Los datos disponibles se limitan al RMSE en el espacio 0-255 de la competicion, donde menor valor es mejor.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): en torno a 400 MB de pesos, mas activaciones; cabe holgadamente en cualquier GPU con 2 GB o mas.
- VRAM estimada en FP16/BF16: del orden de 200 MB de pesos, apto para GPU de consumo de gama baja.
- GPU recomendadas: el autor entreno en una Tesla T4 de Kaggle; para inferencia son suficientes tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100, si bien las de gama alta no aportan ventaja significativa por el reducido tamano del modelo.
- GPU de consumo: si cabe en RTX 30, RTX 40, GTX 1660 y similares; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoModelForDepthEstimation`, exportacion a ONNX o TorchScript para produccion; no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rohinijrd/dlp-26t3-w11-depth-anything | 97,47 M | Profundidad monoculo (escena nocturna) | 364x364 | Apache 2.0 | Hugging Face |
| depth-anything/Depth-Anything-V2-Base-hf | 97,47 M | Profundidad monoculo (generalista) | 364x364 | Apache 2.0 | Hugging Face |
| Depth Anything V2 Large | No disponible en la informacion proporcionada | Profundidad monoculo | No disponible | Apache 2.0 | Hugging Face |
| Depth Anything V2 Small | No disponible en la informacion proporcionada | Profundidad monoculo | No disponible | Apache 2.0 | Hugging Face |

Frente a su modelo base, este checkpoint mejora el RMSE en el dominio nocturno de 33,96 a 14,33 en validacion, a costa de especializarse en la resolucion 128x128 y en la normalizacion de la competicion. Las variantes Small y Large de Depth Anything V2 no se describen aqui con numeros porque la informacion proporcionada no incluye sus resultados.

## Limitaciones y advertencias

- El checkpoint corresponde a 5 epocas de ajuste; el propio autor indica que tras 8 epocas alcanzo 13,239 en la tabla publica, por lo que este artefacto no es la mejor version de su experimento.
- La salida es profundidad relativa normalizada min-max por imagen a 128x128; no proporciona profundidad metrica absoluta y es sensible a la distribucion de profundidades de la escena.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no fue entrenado para aplicaciones de seguridad critica; no debe usarse como unico sistema de deteccion de obstaculos.
- Al ser un ajuste fino sobre imagenes de conduccion nocturna, el rendimiento fuera de ese dominio (interiores, escenas diurnas, objetos cercanos) puede degradarse notablemente.
- Riesgo de alucinacion estructural: la red puede inventar bordes o suavizar regiones con poca textura, un fenomeno conocido en estimacion de profundidad monoculo.
- Sesgos derivados del dataset de la competicion: posible sobrerrepresentacion de ciertos tipos de carretera, camaras, paises o condiciones meteorologicas.
- La model card no documenta los idiomas ni la composicion original del dataset de Depth Anything V2, por lo que no se puede auditar la diversidad de escenas de entrenamiento.
- La validacion se realizo sobre solo 836 imagenes, un numero reducido para garantizar generalizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rohinijrd/dlp-26t3-w11-depth-anything
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Base-hf
- Paper de Depth Anything V2: no disponible en la informacion proporcionada
- Repositorio oficial de Depth Anything: no disponible en la informacion proporcionada
- Script de entrenamiento `train.py`: referenciado en la model card como parte del zip de la competicion, no disponible publicamente por separado
- Competicion Kaggle "DLP 26T3 Week 11 Assignment": no disponible en la informacion proporcionada
