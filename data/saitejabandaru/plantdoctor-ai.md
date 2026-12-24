# saitejabandaru/plantdoctor-ai

## Resumen

PlantDoctor-AI es un modelo de clasificacion de imagenes desarrollado por Sai Teja Bandaru, publicado originalmente en Kaggle y replicado en Hugging Face. Su tarea es la deteccion de enfermedades en hojas de plantas: clasifica una imagen de hoja en una de 38 clases que cubren 14 especies de cultivo, incluyendo tanto hojas sanas como afectadas por distintas patologias. Esta orientado a aplicaciones de tecnologia agricola (AgTech), donde permite obtener diagnosticos a partir de fotografias de hojas.

El repositorio incluye dos arquitecturas distintas: un Vision Transformer ViT-Base/16 de aproximadamente 86 millones de parametros, pensado para pipelines de diagnostico de alta precision e inferencia en la nube, y un EfficientNet-B0 de aproximadamente 5,3 millones de parametros, orientado a dispositivos moviles, edge y tiempo real. El segundo esta disponible solo en PyTorch, mientras que el primero se distribuye tambien en TorchScript y ONNX, lo que permite desplegarlo en C++, ONNXRuntime, WebAssembly y aplicaciones moviles sin dependencia de PyTorch.

El modelo se entrena sobre PlantVillage, un conjunto con mas de 54.000 imagenes de hojas sanas y enfermas, y se publica bajo licencia Apache 2.0 con DOI de Kaggle. Su relevancia actual reside en que ofrece un clasificador listo para produccion con exportaciones ONNX y TorchScript, una licencia permisiva y un tamano de repo de 0,7 GB que facilita su integracion en herramientas agricolas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-Base/16 y EfficientNet-B0 (dos variantes) |
| Parametros totales | ~86 millones (ViT-Base/16); ~5,3 millones (EfficientNet-B0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en precision estandar, ONNX y TorchScript) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state_dict (.pt), TorchScript (.ptc), ONNX (.onnx) |

## Arquitectura y entrenamiento

La variante principal es un Vision Transformer ViT-Base/16 con 86 millones de parametros, al que se sustituye la cabeza de clasificacion por una capa lineal de 768 a 38 clases. La variante ligera es un EfficientNet-B0 de 5,3 millones de parametros, con la cabeza sustituida por una capa lineal de 1280 a 38 clases. Ambas reciben imagenes redimensionadas a 224x224 con normalizacion de ImageNet y devuelven logits para las 38 clases.

El entrenamiento se realizo sobre el conjunto PlantVillage, con mas de 54.000 imagenes de hojas sanas y enfermas de 14 especies de cultivo. La model card no detalla el numero de epocas, el esquema de aumento de datos, la funcion de perdida ni si hubo tecnicas de regularizacion o ajuste fino en dos fases. Tampoco se indica si se aplico alguna estrategia de balanceo de clases.

## Capacidades

- Clasificacion de imagenes de hojas en 38 clases de enfermedad y estado sanitario, cubriendo 14 especies de cultivo.
- Salida de logits (38 valores) que permiten calcular probabilidades y umbrales de confianza.
- Inferencia en precision estandar con PyTorch, TorchScript y ONNX.
- Despliegue sin PyTorch mediante ONNXRuntime, C++ y WebAssembly.
- Variante ligera (EfficientNet-B0) para dispositivos moviles y edge en tiempo real.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni capacidades de audio o video.

## Casos de uso

- Aplicacion movil de diagnostico en campo: el EfficientNet-B0 de 5,3 millones de parametros puede ejecutarse en un telefono o dispositivo edge para clasificar una foto de hoja y devolver la enfermedad detectada con su confianza.
- Plataforma web de diagnostico agricola: el ViT-Base/16 exportado a ONNX o WebAssembly permite ejecutar la inferencia en el navegador sin servidor, procesando la imagen en el cliente y mostrando el resultado.
- Sistema de alertas tempranas en invernaderos: integrando el modelo en un pipeline de captura periodica de imagenes, se pueden detectar brotes de enfermedad y activar notificaciones antes de que se extiendan.
- Priorizacion de inspeccion en explotaciones: el modelo clasifica hojas capturadas por drones o camaras fijas y genera una lista de parcelas con alta probabilidad de enfermedad para que un tecnico las revise.
- Investigacion agronomica y etiquetado asistido: los logits del modelo pueden usarse para preetiquetar grandes lotes de imagenes de hojas y acelerar la construccion de nuevos conjuntos de datos.
- Integracion en aplicaciones de gestion de cultivos: mediante ONNX, el modelo se incorpora a servicios backend escritos en C++ o a APIs de ONNXRuntime que consultan datos de sensores e imagenes.
- Educacion y demostraciones de IA aplicada: el repo incluye ejemplos de carga de pesos y ejecucion con datos sinteticos que sirven para validar rapidamente un entorno de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el ViT-Base/16 en precision FP32: aproximadamente 350 MB de pesos, mas memoria de activaciones; con un lote pequeno (1-8 imagenes de 224x224) el consumo total suele situarse por debajo de 2 GB.
- VRAM estimada para el EfficientNet-B0: aproximadamente 22 MB de pesos; la inferencia con lotes pequenos se ejecuta en menos de 1 GB.
- GPU recomendadas para el ViT-Base/16 en produccion: NVIDIA A100, H100 o L40S para lotes grandes; RTX 4090 o A10 para lotes moderados.
- GPU recomendadas para el EfficientNet-B0: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; tambien es adecuado para edge y moviles.
- Cabe en GPU consumer: ambas variantes caben sin problema en tarjetas consumer; el EfficientNet-B0 puede ejecutarse en CPU en tiempo cuasi real.
- Opciones de despliegue: PyTorch, TorchScript (C++ API), ONNXRuntime, WebAssembly (browser) y aplicaciones moviles; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles; la model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantDoctor-AI ViT-Base/16 | ~86M | imagen 224x224 | 38 clases de enfermedad en 14 cultivos | Apache 2.0 | Hugging Face y Kaggle |
| PlantDoctor-AI EfficientNet-B0 | ~5,3M | imagen 224x224 | 38 clases de enfermedad en 14 cultivos | Apache 2.0 | Hugging Face y Kaggle |
| Clasificadores fine-tuned sobre PlantVillage (modelos genericos) | variable | imagen 224x224 | clasificacion de hojas | variable segun autor | repositorios comunitarios |

No se dispone de datos de rendimiento publicados en la informacion proporcionada para comparar numericamente frente a alternativas como ResNet-50 o ViT-Base/16 preentrenados en ImageNet y ajustados sobre PlantVillage. La comparativa disponible se limita a las dos variantes del propio modelo.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente sobre PlantVillage, un conjunto con imagenes de laboratorio y fondo controlado; el rendimiento en fotos de campo con fondos complejos, iluminacion variable y oclusiones no esta documentado.
- Al tratarse de un clasificador de 38 clases cerradas, cualquier imagen que no corresponda a una de las 14 especies o a las patologias del conjunto se asignara igualmente a una clase, con alto riesgo de falsos positivos.
- No se publican metricas de precision, recall, F1 ni matrices de confusion, ni por clase ni globales; no se puede evaluar el rendimiento diferencial entre enfermedades.
- El desbalance de clases tipico de PlantVillage puede introducir sesgos hacia las enfermedades mas representadas; no se documenta ningun tratamiento de este problema.
- No hay informacion sobre sesgos derivados de la procedencia geografica de las imagenes ni sobre su cobertura de condiciones agricolas reales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; para uso en produccion agricola conviene validar el modelo con datos propios antes de desplegarlo.
- La variable EfficientNet-B0 solo se distribuye en PyTorch; las exportaciones TorchScript y ONNX corresponden unicamente al ViT-Base/16.
- No se especifica la preprocesicion exacta mas alla del redimensionado a 224x224 y la normalizacion de ImageNet; cualquier desviacion puede degradar la precision.

## Enlaces

- Hugging Face: https://huggingface.co/saitejabandaru/plantdoctor-ai
- Kaggle: https://www.kaggle.com/models/saitejabandaruin/plantdoctor-ai
- DOI: https://doi.org/10.34740/kaggle/m/743865
- ORCID del autor: https://orcid.org/0009-0006-7797-2635
