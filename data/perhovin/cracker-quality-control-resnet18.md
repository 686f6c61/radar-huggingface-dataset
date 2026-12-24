# Perhovin/cracker-quality-control-resnet18

## Resumen

El modelo `Perhovin/cracker-quality-control-resnet18` es un clasificador binario de imagenes basado en ResNet18, desarrollado por el usuario Perhovin, que determina si una galleta (cracker) fotografiada esta en buen estado (OK) o presenta algun defecto (NG). Se trata de un proyecto personal de vision por computador orientado al control de calidad industrial a pequena escala, entrenado mediante fine-tuning de un ResNet18 preentrenado en ImageNet sobre 126 fotografias propias tomadas con telefono movil.

El modelo resuelve un problema acotado: la inspeccion visual automatizada de un tipo concreto de galleta, fotografiada desde arriba sobre una superficie oscura. Con 11,19 millones de parametros y un peso de repositorio de aproximadamente 0,1 GB, es un modelo ligero pensado para inferencia en dispositivos modestos, incluso en tiempo real a traves de la camara de un telefono.

Su relevancia es limitada pero ilustrativa: demuestra un flujo completo de transferencia de aprendizaje para inspeccion de calidad con muy pocos datos etiquetados, publicando codigo, dataset y una aplicacion de escritorio para Windows. No es un modelo de proposito general ni compite con modelos fundacionales de vision-lenguaje; es una herramienta vertical y especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (red neuronal convolucional residual) |
| Parametros totales | 11.186.625 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente FP32) |
| Idiomas soportados | No aplica (modelo de vision; sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (cargable con PyTorch y torchvision) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet18 estandar de torchvision, con la capa fully connected final sustituida por una unica salida lineal (`torch.nn.Linear(model.fc.in_features, 1)`) que produce un logit interpretado como probabilidad de defecto tras aplicar sigmoide. El preentrenamiento parte de los pesos de ImageNet y el ajuste fino se realiza sobre un dataset propio de 126 fotografias de galletas etiquetadas como OK o NG.

El autor indica que comparo seis configuraciones de entrenamiento distintas, documentadas en el repositorio de GitHub, y que selecciono la aumentacion de color mas fuerte tras observar los resultados del conjunto de test. Este detalle es relevante porque implica una ligera fuga de informacion en la seleccion de hiperparametros. No se especifica en la informacion disponible el numero de tokens (no aplica), el optimizador, la tasa de aprendizaje ni si se empleo regularizacion adicional. El preprocesado de inferencia es el estandar de ImageNet: redimensionado a 256x256, conversion a tensor y normalizacion con media `[0.485, 0.456, 0.406]` y desviacion `[0.229, 0.224, 0.225]`.

## Capacidades

- Clasificacion binaria de imagenes: distingue galletas en buen estado (OK) de galletas defectuosas (NG).
- Inspeccion visual de defectos sobre un tipo concreto de galleta y una disposicion de camara determinada (vista cenital sobre superficie oscura).
- Inferencia en tiempo real mediante camara de telefono, segun la demo publicada (comprobacion en directo de 66 segundos).
- Salida con probabilidad continua de defecto (sigmoide), lo que permite ajustar el umbral de decision segun la tolerancia a falsos positivos o falsos negativos.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Inspeccion de calidad en linea de produccion artesanal: el modelo puede colocarse tras una camara fija sobre la cinta transportadora para descartar galletas defectuosas, aprovechando su bajo coste computacional y su capacidad de ejecucion en CPU o GPU de gama baja.
- Control de calidad en pequenos obradores o cocinas: con una aplicacion de escritorio en Windows (publicada por el autor) y una webcam, un operario puede verificar lotes sin infraestructura cloud.
- Prototipado rapido de sistemas de vision industrial: sirve como punto de partida para validar la viabilidad de un pipeline de deteccion de defectos antes de invertir en datasets mayores o modelos mas complejos.
- Docencia y aprendizaje de transfer learning: el repositorio incluye dataset, codigo de entrenamiento con seis configuraciones comparadas y demo, lo que lo convierte en un ejemplo didactico completo de fine-tuning de ResNet18 con datos escasos.
- Integracion en aplicaciones moviles o embebidas: con 11,19 millones de parametros y un peso de 0,1 GB, es viable exportarlo a TorchScript o ONNX y ejecutarlo en dispositivos con recursos limitados.
- Auditoria de lotes mediante captura por telefono: la demo del autor muestra una comprobacion en directo con camara de movil, util para inspecciones puntuales en campo sin equipamiento dedicado.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son sobre un conjunto de test propio de 49 fotografias no utilizadas en entrenamiento ni en la seleccion de la mejor epoca:

| Metrica | Resultado |
|---|---|
| Precision global | 44 de 49 (90 %) |
| Defectos detectados (recall de NG) | 22 de 25 |
| Galletas buenas marcadas como defectuosas (falsos positivos) | 2 de 24 |

El propio autor advierte que el conjunto de test es pequeno y que los resultados se consultaron al elegir la aumentacion de color mas fuerte, por lo que el 90 % es "algo optimista". No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y ninguno de ellos aplicaria a un clasificador binario de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una imagen de 256x256; el modelo pesa aproximadamente 0,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Funciona correctamente en GTX 1050, RTX 3050 o integradas modernas.
- Cabe en GPU de consumo y tambien en CPU: al ser ResNet18, la inferencia en CPU es viable en tiempo real para una unica imagen.
- Opciones de despliegue: PyTorch nativo (codigo de ejemplo en la model card), exportacion a TorchScript u ONNX, y ejecucion en aplicaciones de escritorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La demo del autor muestra una comprobacion en directo de 66 segundos a traves de camara de telefono, pero no se desglosa latencia por inferencia.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, cualquier ResNet18 de torchvision con fine-tuning sobre un dataset binario de defectos seria funcionalmente equivalente; la diferencia reside en el dataset de entrenamiento y en el dominio especifico de aplicacion. No se han encontrado en la informacion disponible modelos comparables concretos con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo reconoce un tipo concreto de galleta fotografiada desde arriba sobre una superficie oscura. Otros objetos, fondos o condiciones de iluminacion producen respuestas poco fiables, segun el propio autor.
- Dataset de entrenamiento muy pequeno (126 fotografias) y conjunto de test reducido (49 imagenes), lo que implica alta varianza en las metricas y riesgo de sobreajuste.
- Sesgo de seleccion: el autor consulto los resultados del test al elegir la aumentacion de color, por lo que la precision del 90 % esta probablemente sobreestimada.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas: al ser un clasificador binario, puede marcar galletas buenas como defectuosas (2 de 24 en test) o dejar pasar defectos (3 de 25 en test).
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje y no debe usarse para tareas fuera de la clasificacion de imagenes.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no obstante, la ausencia de garantia y el reducido alcance del entrenamiento desaconsejan su uso en produccion critica sin validacion adicional.
- Caveat para produccion: antes de desplegarlo en un entorno real es necesario ampliar el dataset, validar con datos de la linea de produccion concreta y calibrar el umbral de decision segun la tolerancia a falsos positivos y falsos negativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Perhovin/cracker-quality-control-resnet18
- Dataset: https://huggingface.co/datasets/Perhovin/cracker-quality-control
- Repositorio GitHub (codigo, aplicacion Windows y video demo): https://github.com/Perhovin/cracker-quality-control
- Video demo: https://huggingface.co/Perhovin/cracker-quality-control-resnet18/resolve/main/demo.mp4
