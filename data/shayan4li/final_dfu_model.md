# shayan4li/final_dfu_model

## Resumen

`shayan4li/final_dfu_model` es un modelo de segmentacion de imagenes desarrollado por el usuario de Hugging Face shayan4li, orientado a la segmentacion binaria de ulceras del pie diabetico (diabetic foot ulcers, DFU) sobre el conjunto de datos DFUC2022. Se trata de un modelo de vision por computador de proposito especifico, no de un modelo de lenguaje, por lo que su evaluacion debe hacerse en terminos de metrica de segmentacion y no de capacidades generativas.

Arquitectura: U-Net con encoder EfficientNet-B3 (`tu-efficientnet_b3`) implementado con la libreria `segmentation_models_pytorch`. La entrada es una imagen RGB redimensionada con padding a 256x256 y normalizada con media y desviacion tipica de ImageNet; la salida es un unico canal de logits al que se aplica sigmoide y un umbral de 0.5 para obtener la mascara binaria.

El modelo reporta en validacion un Dice de 0.8674, IoU de 0.7658, precision de 0.8866 y recall de 0.8489 en la epoca 31. El repositorio ocupa 0.4 GB y no cuenta con descargas ni likes en el momento de la consulta, lo que indica un proyecto personal o de investigacion sin adopcion publica documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder EfficientNet-B3 (`tu-efficientnet_b3`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`dfu_unet_effb3_final.pth`, `state_dict`) |
| Tarea | Segmentacion binaria de imagenes (image-segmentation) |
| Resolucion de entrada | 256x256 RGB con padding y normalizacion ImageNet |
| Salida | 1 canal de logits; sigmoide y umbral 0.5 |
| Libreria | PyTorch + `segmentation_models_pytorch` |
| Tamano del repositorio | 0.4 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema clasico de segmentacion semantica encoder-decoder: un U-Net cuya rama codificadora emplea un EfficientNet-B3 preentrenado en ImageNet como backbone (`tu-efficientnet_b3`), y un decodificador U-Net que reconstruye la resolucion espacial mediante conexiones de salto. La salida es un mapa de logits de un solo canal, lo que configura el problema como segmentacion binaria (ulcera frente a fondo).

El preprocesado documentado consiste en redimensionar la imagen RGB con padding hasta 256x256 y normalizarla con la media y desviacion tipica de ImageNet. No se especifica en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset mas alla de la referencia a DFUC2022, ni si se aplicaron tecnicas de aumento de datos, funciones de perdida concretas (Dice, BCE combinada, etc.) o estrategias de validacion cruzada. Tampoco se documenta el esquema de optimizacion ni la tasa de aprendizaje. La unica referencia al entrenamiento es la epoca seleccionada como mejor (epoca 31) y las metricas de validacion asociadas.

## Capacidades

- Segmentacion binaria de imagenes RGB de 256x256, orientada a la deteccion de regiones de ulcera del pie diabetico.
- Salida de mapa de logits de un canal, convertible a mascara binaria mediante sigmoide y umbral 0.5.
- Integracion directa en Python mediante `segmentation_models_pytorch` y carga de `state_dict` con `torch.load`.
- Inferencia en CPU o GPU (el ejemplo de carga usa `map_location='cpu'`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision general, audio ni modo de pensamiento.
- No es un modelo multilingue ni multimodal en sentido amplio: trabaja exclusivamente sobre imagenes.

## Casos de uso

- Triaje automatizado de heridas en consulta de podologia: el modelo segmenta la region de ulcera en fotografias estandarizadas del pie y permite medir area y perimetro de forma objetiva, sustituyendo la estimacion visual manual. Es adecuado porque su Dice de 0.8674 en validacion indica una localizacion razonable de la region afectada.
- Seguimiento longitudinal de la cicatrizacion: comparar mascaras segmentadas en visitas sucesivas del mismo paciente para cuantificar la reduccion del area de la ulcera a lo largo del tiempo, siempre que las condiciones de captura sean homogeneas.
- Apoyo a la anotacion en estudios epidemiologicos: pre-segmentar automaticamente imagenes de DFUC2022 o de cohortes propias para que un clinico revise y corrija, reduciendo el tiempo de etiquetado manual.
- Investigacion en vision medica: servir como linea base (baseline) U-Net + EfficientNet-B3 reproducible para comparar tecnicas de segmentacion en el dominio de ulceras del pie diabetico.
- Integracion en pipelines de procesamiento por lotes: ejecutar la inferencia sobre directorios de imagenes en CPU o GPU con `torch.no_grad()` para generar mascaras y estadisticas agregadas de area.
- Prototipado de aplicaciones de telemedicina: incorporar el modelo en una aplicacion que reciba fotografias del paciente y devuelva la mascara de la ulcera como apoyo visual al profesional, con la advertencia de que no es un dispositivo medico certificado.
- Filtrado y control de calidad de imagenes: usar la mascara generada para descartar imagenes sin region detectable o con segmentaciones anomalas antes de pasarlas a revision humana.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son las metricas de validacion en la mejor epoca (epoca 31) sobre DFUC2022:

| Metrica | Valor |
|---|---|
| Dice | 0.8674 |
| IoU | 0.7658 |
| Precision | 0.8866 |
| Recall | 0.8489 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible. Tampoco se documenta el tamano del conjunto de validacion ni el desglose por paciente o por centro, por lo que estas cifras deben interpretarse como un resultado interno del autor y no como una evaluacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un backbone EfficientNet-B3 y entrada de 256x256, la huella en memoria es reducida (del orden de cientos de MB a ~1 GB en FP32, estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible. El modelo es lo suficientemente pequeno para ejecutarse en GPU de consumo; el ejemplo oficial de carga usa CPU (`map_location='cpu'`).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos ~1-2 GB de VRAM (estimacion orientativa).
- Opciones de despliegue: PyTorch nativo con `segmentation_models_pytorch`; exportacion a ONNX o TorchScript no documentada. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentacion de imagenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (por ejemplo, otras variantes U-Net + EfficientNet, DeepLabV3+ o segmentadores medicos como los de la libreria `segmentation_models_pytorch`), ni de resultados de benchmarks que permitan una comparacion cuantitativa. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, por lo que no puede asumirse su uso comercial sin consultar al autor.
- Dataset de dominio muy restringido: entrenado sobre DFUC2022 (ulceras del pie diabetico), por lo que su rendimiento fuera de ese dominio (otras heridas, otras condiciones de iluminacion, otros dispositivos de captura) no esta documentado y previsiblemente se degradara.
- Preprocesado rigido: la entrada debe redimensionarse con padding a 256x256 y normalizarse con media y desviacion tipica de ImageNet; no respetar este pipeline invalida los resultados reportados.
- Umbral fijo de 0.5: la model card no documenta calibracion del umbral ni analisis de sensibilidad, lo que puede no ser optimo para aplicaciones clinicas con costes asimetricos de falsos positivos y falsos negativos.
- Sesgos conocidos: no documentados. Al ser un dataset clinico, son posibles sesgos por tipo de piel, iluminacion y centro de captura, pero no hay informacion que los cuantifique.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de segmentaciones espurias (falsos positivos) en imagenes sin ulcera o con artefactos.
- Uso clinico: el modelo no esta presentado como dispositivo medico ni se documenta validacion regulatoria; no debe usarse como unica fuente para decisiones de diagnostico o tratamiento.
- Adopcion y mantenimiento: el repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin evidencia de mantenimiento activo.
- No se documenta el numero de parametros ni el tamano exacto de los pesos, solo el tamano del repositorio (0.4 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shayan4li/final_dfu_model
- Libreria `segmentation_models_pytorch`: https://github.com/qubvel-org/segmentation_models_pytorch
- Dataset DFUC2022 (referencia citada en la model card): no se proporciona enlace en la informacion disponible.
