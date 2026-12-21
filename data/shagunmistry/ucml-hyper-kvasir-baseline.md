# shagunmistry/ucml-hyper-kvasir-baseline

## Resumen

`ucml-hyper-kvasir-baseline` es un clasificador binario de imagenes de endoscopia gastrointestinal desarrollado por el usuario de Hugging Face `shagunmistry`. No es una red neuronal profunda ni un modelo de lenguaje: se trata de una regresion logistica de `scikit-learn` entrenada sobre 1.088 caracteristicas simples por imagen (pixeles en escala de grises de 32x32 mas la media y la desviacion tipica por fila) para distinguir hallazgos patologicos de hallazgos normales en el tracto gastrointestinal inferior.

El modelo se publica como ejemplo educativo de un pipeline de aprendizaje automatico con procedencia limpia y licencia permisiva (CC BY 4.0), entrenado sobre el subconjunto etiquetado de imagenes del dataset HyperKvasir (5.219 imagenes del tracto inferior, repartidas en 4.175 de entrenamiento y 1.044 de test estratificado 80/20 con semilla 42). Su relevancia es metodologica, no clinica: sirve como linea base reproducible y como demostracion de buenas practicas de trazabilidad de datos y evaluacion en hold-out.

El autor advierte explicitamente de que el modelo no es un dispositivo medico y no debe emplearse para informar decisiones clinicas, diagnosticos ni triaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn, `max_iter=1000`) sobre 1.088 caracteristicas por imagen |
| Parametros totales | No disponible (modelo lineal; el numero de coeficientes depende de las 1.088 caracteristicas de entrada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision clasico, no secuencial) |
| Tipos de cuantizacion | No disponible (no se documenta cuantizacion; el modelo es de tamano reducido) |
| Idiomas soportados | No aplica (modelo de clasificacion de imagenes; la model card esta en ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | No disponible (libreria `sklearn`; no se especifica el formato de serializacion en la informacion proporcionada) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica clasica implementada con `scikit-learn`. Cada imagen de endoscopia se convierte en un vector de 1.088 caracteristicas: los 1.024 pixeles de una version en escala de grises de 32x32, mas 64 estadisticos (media y desviacion tipica por cada una de las 32 filas). El entrenamiento se realizo con `max_iter=1000` y semilla 42 mediante el script `ml/src/ucml/train.py`.

Los datos provienen del subconjunto `labeled-images` del dataset HyperKvasir, descargado directamente del archivo ZIP oficial de Simula (no se uso el espejo de Kaggle, que incluye unos 54 GB con datos sin etiquetar). Se entrenó sobre 5.219 imagenes reales del tracto gastrointestinal inferior, con una division estratificada 80/20 (4.175 de entrenamiento y 1.044 de test). La tarea es binaria: hallazgos patologicos (etiqueta 1, 1.885 imagenes: polipos, hemorroides y grados 0-3 de colitis ulcerosa) frente a hallazgos normales (etiqueta 0, 3.334 imagenes: puntos anatomicos de referencia como ciego, ileon y retroflex-rectum, y categorias de calidad de visualizacion de la mucosa). Se excluyeron las categorias del tracto gastrointestinal superior y las intervenciones terapeuticas.

No se documenta el uso de tecnicas como aumento de datos, regularizacion adicional, RLHF/DPO ni decodificacion especulativa; se trata de un pipeline deliberadamente simple.

## Capacidades

- Clasificacion binaria de imagenes de endoscopia gastrointestinal inferior en dos clases: hallazgo patologico (etiqueta 1) y hallazgo normal (etiqueta 0).
- Extraccion de caracteristicas visuales de baja resolucion (32x32 en escala de grises) combinada con estadisticos por fila.
- Evaluacion reproducible con division estratificada 80/20 y semilla fija (42).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking), vision de alta resolucion, audio ni otras modalidades.
- No realiza clasificacion de gravedad de colitis ulcerosa; solo distingue patologico frente a normal.

## Casos de uso

- Docencia en aprendizaje automatico: usar el modelo como ejemplo de linea base deliberadamente simple para ensenar extraccion de caracteristicas, evaluacion en hold-out y calibracion (Brier score de 0,0818). Es adecuado porque el pipeline es pequeno, reproducible y esta documentado de principio a fin.
- Demostracion de trazabilidad y licencias: ilustrar como documentar procedencia de datos (Simula frente a espejo de Kaggle), aplicar control de licencias (CC BY 4.0) y reportar metricas de forma transparente en una model card.
- Comparacion metodologica: servir como suelo de rendimiento frente a modelos basados en CNN o transformers de vision en el mismo dataset HyperKvasir, permitiendo medir la ganancia de arquitecturas mas complejas.
- Prototipado de pipelines de datos medicos: validar el flujo de descarga en streaming desde el archivo ZIP oficial sin extraerlo, util en entornos con limitaciones de almacenamiento.
- Evaluacion de calibracion probabilistica: emplear el Brier score y las probabilidades de salida para practicar tecnicas de analisis de calibracion en clasificadores binarios.
- Ejercicios de analisis de sesgos de cohorte: estudiar como un modelo entrenado en un unico centro (hospital Baerum, Noruega) y con caracteristicas de baja resolucion puede generalizar mal fuera de su distribucion de entrenamiento.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre el conjunto de test retenido (20 %, n=1.044), con datos reales:

| Metrica | Valor |
|---|---|
| ROC-AUC | 0,9535 |
| Accuracy | 0,8898 |
| Brier score | 0,0818 |
| n_train | 4.175 |
| n_test | 1.044 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible. Las metricas son agregadas a nivel de cohorte y no constituyen una prediccion sobre ningun individuo.

## Requisitos de hardware

- VRAM estimada para inferencia: minimo, del orden de megabytes; el modelo es una regresion logistica sobre 1.088 caracteristicas y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Si se desea acelerar el procesamiento por lotes, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en cualquier GPU consumer y tambien en entornos sin GPU (portatiles, contenedores ligeros).
- Opciones de despliegue: serializacion nativa de `scikit-learn` (por ejemplo, `joblib` o `pickle`) y servicio mediante FastAPI, Flask o un endpoint de inferencia propio; no aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo lineal sobre vectores de 1.088 dimensiones, se espera una latencia muy baja por imagen en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia conceptual, el propio autor senala que una CNN o un transformer de vision podrian capturar mas detalle visual que las caracteristicas de 32x32 en escala de grises, pero no se aportan metricas de esos modelos sobre el mismo split.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ucml-hyper-kvasir-baseline | No disponible (lineal, 1.088 caracteristicas) | No aplica | ROC-AUC 0,9535; Accuracy 0,8898 | CC BY 4.0 | Hugging Face |
| Alternativas CNN/ViT sobre HyperKvasir | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las metricas son agregadas a nivel de cohorte y no deben interpretarse como una prediccion sobre ningun paciente individual.
- Entrenado unicamente con HyperKvasir; no existe validacion externa de ningun tipo.
- No es especifico de colitis ulcerosa: HyperKvasir es imagenes generales de endoscopia gastrointestinal y las clases de gravedad de colitis ulcerosa son solo un subconjunto; la tarea es patologico frente a normal, no gravedad de colitis ulcerosa.
- Solo utiliza imagenes de endoscopia; no incorpora senal clinica, tabular ni de microbioma.
- Las caracteristicas son muy simples (pixeles de 32x32 en escala de grises), por lo que no representan el detalle visual que ve un clinico o una CNN; el rendimiento es un suelo de linea base, no un techo.
- Uso exclusivamente educativo: el modelo no es un dispositivo medico y no debe informar diagnosticos, triaje, apoyo a decisiones clinicas ni ningun uso a nivel individual.
- La cohorte procede de un unico centro (hospital Baerum, Noruega) con pacientes adultos, lo que limita la generalizacion a otras poblaciones y equipos de endoscopia.
- No se documentan sesgos especificos, pero la combinacion de un unico centro y caracteristicas de baja resolucion implica riesgo de sesgo de dominio.
- Riesgo de alucinacion no aplica en sentido estricto (no es un modelo generativo), pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero las advertencias del autor sobre uso no clinico deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/shagunmistry/ucml-hyper-kvasir-baseline
- Dataset HyperKvasir (Simula): https://datasets.simula.no/downloads/hyper-kvasir/hyper-kvasir-labeled-images.zip
- Paper de HyperKvasir: https://doi.org/10.1038/s41597-020-00622-y
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Espejo de Kaggle (no utilizado): https://www.kaggle.com/datasets/kelkalot/the-hyper-kvasir-dataset
