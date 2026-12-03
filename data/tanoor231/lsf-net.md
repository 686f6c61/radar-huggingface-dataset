# tanoor231/lsf-net

## Resumen

LSF-Net (label-stream federation network) es un modelo de aprendizaje federado para el analisis de retinografias orientado a la retinopatia diabetica. Lo desarrolla el usuario tanoor231 y se publica como los pesos entrenados que acompanan a un articulo cientifico, no como un modelo de lenguaje. El modelo resuelve un problema concreto: entrenar una red capaz de segmentar lesiones, vasos, disco optico y copa, y de clasificar el grado de retinopatia, cuando cada hospital participante solo dispone de etiquetas para una parte de esas tareas. Para ello federa flujos de etiquetas distintos en lugar de asumir un unico conjunto de anotaciones completo.

La arquitectura parte de un encoder ResNet34 inicializado con pesos de ImageNet, y los pesos publicados incluyen el estado de normalizacion por lotes de cada uno de los cinco hospitales simulados, la regla de despliegue y las semillas de entrenamiento. El paquete ocupa 0,6 GB e incluye cinco semillas (7, 42, 123, 2026 y 2027) cuyas predicciones se promedian.

Es relevante en el contexto de la investigacion en IA medica federada y en la reproducibilidad: los datos de entrenamiento son publicos (IDRiD, DDR, FIVES y Chaksu) y el autor facilita checksums y cuadernos de reproduccion. No es un modelo de proposito general ni un producto clinico; su licencia CC BY-NC-SA 4.0 restringe el uso a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional con encoder ResNet34; red de federacion de flujos de etiquetas (segmentacion multi-tarea y clasificacion de grado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, formato PyTorch) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC BY-NC-SA 4.0, solo uso en investigacion |
| Formato de pesos | `.pt` (PyTorch); ficheros de configuracion JSON |

## Arquitectura y entrenamiento

LSF-Net es una red convolucional de vision construida sobre un encoder ResNet34 preentrenado en ImageNet. Sobre ese encoder se resuelven varias tareas de salida: segmentacion de lesiones, segmentacion de vasos, segmentacion de disco optico y copa, y clasificacion del grado de retinopatia diabetica. La innovacion central es la federacion por flujos de etiquetas: los datos se reparten entre cinco hospitales simulados y cada uno entrena unicamente las partes de la red para las que tiene anotaciones, en lugar de requerir un esquema de etiquetado homogeneo.

El entrenamiento usa cuatro conjuntos publicos (IDRiD, DDR, FIVES y Chaksu) distribuidos entre esos cinco hospitales. Cada salida se calcula con el estado de normalizacion por lotes de los hospitales que la entrenaron (lesiones: A y B; grado: A y C; disco y copa: E; vasos: D) y las predicciones se promedian sobre cinco semillas. El paquete incluye los estados de normalizacion por hospital, la regla de despliegue y los checksums de los estados de origen. No se especifican en la informacion disponible el numero de imagenes, el numero de parametros ni detalles de aumentado de datos.

## Capacidades

- Segmentacion de lesiones retinianas asociadas a retinopatia diabetica.
- Segmentacion de vasos sanguineos.
- Segmentacion de disco optico y copa optica.
- Clasificacion del grado de retinopatia diabetica segun la escala clinica internacional.
- Agregacion federada de anotaciones parciales por hospital mediante estados de normalizacion por lotes.
- Promediado de predicciones sobre cinco semillas para mayor estabilidad.
- No soporta tool calling, agentes, generacion de texto, vision general ni capacidades multilingues.

## Casos de uso

- Investigacion en aprendizaje federado medico: sirve como referencia reproducible para estudiar como combinar hospitales con esquemas de etiquetado parciales sin compartir datos entre centros.
- Reproduccion de resultados cientificos: los cuadernos `reproduce.ipynb` y `13_final_system_v2.ipynb` permiten regenerar las cifras del articulo a partir de los pesos y los checksums publicados.
- Evaluacion de segmentacion multi-tarea en retinografia: util para comparar tecnicas de segmentacion de lesiones, vasos y disco/copa sobre IDRiD, DDR, FIVES y Chaksu.
- Estudio de clasificacion de grado de retinopatia: permite analizar el comportamiento de un clasificador entrenado de forma federada frente a entrenamientos centralizados.
- Docencia y formacion en IA medica: el paquete completo con reglas de despliegue y estados por hospital sirve para ilustrar pipelines federados de extremo a extremo.
- Analisis de robustez entre centros: los estados de normalizacion por hospital permiten estudiar el efecto del dominio de cada centro en las predicciones.
- No debe emplearse para diagnostico ni para decisiones sobre pacientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del paquete (561 MB para los pesos con cinco semillas y estados por hospital) cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia bastar para inferencia; para reentrenamiento se recomienda una GPU tipo RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060 en adelante.
- Opciones de despliegue: PyTorch con los cuadernos del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos | Licencia | Notas |
|---|---|---|---|---|
| LSF-Net | CNN ResNet34, federado multi-tarea | IDRiD, DDR, FIVES, Chaksu | CC BY-NC-SA 4.0 | Pesos y regla de despliegue publicados; solo investigacion |
| Alternativas de segmentacion de retina | no disponible | no disponible | no disponible | No se dispone de comparaciones en la informacion proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- No es un dispositivo medico: es un prototipo de investigacion evaluado de forma retrospectiva sobre datos publicos.
- Prohibido su uso para tomar decisiones sobre pacientes.
- Licencia CC BY-NC-SA 4.0: restringe el uso comercial, derivado de la licencia de DDR y de los terminos no comerciales de los pesos de ImageNet.
- La clasificacion de grado sigue la escala clinica internacional; un hospital que gradue con otra regla necesita el paso de incorporacion (onboarding) antes de usar sus grados.
- El rendimiento depende de los estados de normalizacion por lotes de cada hospital, lo que puede limitar la generalizacion a centros no representados.
- Posible sesgo derivado de la composicion de los conjuntos publicos y de la simulacion de hospitales.
- Riesgo de errores en imagenes de baja calidad o con condiciones de captura distintas a las de entrenamiento.
- No se documentan metricas de calibracion ni de incertidumbre en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tanoor231/lsf-net
- Repositorio de codigo: pendiente de publicacion segun la model card ("GitHub link to be added")
- Articulo asociado: no disponible en la informacion proporcionada
- Conjuntos de datos: IDRiD, DDR, FIVES y Chaksu (referencias no incluidas en la informacion disponible)
