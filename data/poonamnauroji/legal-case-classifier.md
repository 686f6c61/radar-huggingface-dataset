# PoonamNauroji/legal-case-classifier

## Resumen

Legal Case Classifier es un clasificador de texto de dominio juridico desarrollado por Poonam Nauroji y publicado en Hugging Face bajo licencia MIT. No es un modelo de lenguaje neuronal: se trata de un pipeline clasico de scikit-learn que combina vectorizacion TF-IDF (unigramas y bigramas de palabras con escalado TF sublineal) con una regresion logistica (`max_iter=1000`, `C=10`). Su funcion es recibir un resumen breve de un caso legal (2-4 frases) y asignarlo a una de seis categorias predefinidas: asesinato y crimen violento, fraude y delito financiero, disputa de propiedad, familia y matrimonio, ciberdelito, y drogas y estupefacientes.

El modelo se entreno con un conjunto de datos completamente sintetico de 288 resumenes (48 por categoria), generados de forma ficticia con nombres, lugares y cantidades variados, sin casos reales ni datos personales. La evaluacion reportada por el autor sobre una particion estratificada 80/20 arroja una precision del 100 % en 58 resumenes de test, si bien el propio autor advierte que esa cifra refleja la alta separabilidad del vocabulario sintetico y no es representativa del rendimiento sobre texto juridico real.

Su relevancia es fundamentalmente educativa y demostrativa: ilustra un flujo de trabajo basico de clasificacion NLP (generacion de datos, entrenamiento, evaluacion y demo con Gradio) en un ambito, el juridico, donde la trazabilidad y la advertencia de no uso como asesoramiento legal son criticas. No debe confundirse con un modelo fundacional ni usarse en produccion juridica real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TF-IDF (unigramas y bigramas, TF sublineal) + regresion logistica |
| Parametros totales | No disponible (modelo lineal; el numero de coeficientes depende del vocabulario TF-IDF, no cuantificado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TF-IDF sobre el texto completo del resumen; sin ventana definida) |
| Tipos de cuantizacion | No disponible / no aplica (pesos serializados con joblib) |
| Idiomas soportados | No disponible (los datos sinteticos estan en ingles) |
| Licencia | MIT |
| Formato de pesos | `model.pkl` (joblib) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal clasico en dos etapas. Primero, un vectorizador TF-IDF convierte el texto en un vector disperso de caracteristicas basadas en unigramas y bigramas de palabras, aplicando escalado TF sublineal para amortiguar la frecuencia de terminos muy repetidos. Despues, una regresion logistica multinomial con `max_iter=1000` y regularizacion `C=10` produce la probabilidad de cada una de las seis categorias. No hay capas neuronales, atencion ni embeddings contextuales.

El entrenamiento se realizo sobre 288 resumenes sinteticos (48 por categoria) generados por el script `generate_dataset.py`. La evaluacion se hizo con una particion estratificada 80/20 (`random_state=42`), obteniendo una precision del 100 % en 58 resumenes de test; el `model.pkl` distribuido se reentreno posteriormente sobre las 288 filas completas. No se documenta uso de RLHF, DPO ni tecnicas de aumento de datos. La innovacion tecnica es minima por diseno: el objetivo es demostrar un flujo de clasificacion supervisada sencillo y reproducible.

## Capacidades

- Clasificacion de texto en seis categorias juridicas cerradas: asesinato y crimen violento, fraude y delito financiero, disputa de propiedad, familia y matrimonio, ciberdelito, y drogas y estupefacientes.
- Salida de puntuaciones de confianza para las seis etiquetas mediante la demo Gradio (`app.py`).
- Procesamiento de resumenes cortos (2-4 frases) en ingles.
- Entrenamiento y evaluacion reproducibles a partir de `dataset.csv`, `train.py` y `generate_dataset.py`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- Capacidad multilingue no documentada; el vocabulario TF-IDF se limita a los terminos vistos en entrenamiento.

## Casos de uso

- Demostracion educativa de un pipeline NLP: util en cursos y talleres para mostrar el ciclo completo de generacion de datos, vectorizacion TF-IDF, entrenamiento de regresion logistica y evaluacion con particion estratificada, sin depender de GPU ni de frameworks pesados.
- Prototipado de triaje documental interno: en un bufete o departamento juridico se podria usar como prueba de concepto para etiquetar resumenes entrantes por materia antes de derivarlos a un especialista, siempre con revision humana.
- Etiquetado asistido de datasets juridicos: el modelo puede servir para preanotar resumenes sinteticos o de baja sensibilidad y acelerar la construccion de un corpus etiquetado de mayor calidad.
- Filtrado rapido en pipelines de ingestion: al ser un modelo lineal ligero, puede ejecutarse en CPU para descartar o enrutar documentos por categoria en un flujo previo a modelos mas costosos.
- Base para comparativas de modelos: sirve como linea base clasica frente a clasificadores neuronales (BERT juridico, etc.) en experimentos academicos sobre separabilidad de categorias.
- Demo interactiva con Gradio: el `app.py` incluido permite desplegar una interfaz local en minutos para que usuarios no tecnicos prueben la clasificacion con ejemplos controlados.
- Ensenanza de limitaciones de evaluacion: el caso de la precision del 100 % sobre datos sinteticos es un ejemplo practico de por que la separabilidad artificial infla las metricas y de la necesidad de validacion en dominio real.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precision (accuracy) | 1.0000 (100 %) | Test estratificado 80/20, 58 resumenes sinteticos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros modelos. La unica metrica reportada es la precision sobre datos sinteticos, que el propio autor califica de no representativa del rendimiento en texto juridico real.

## Requisitos de hardware

- Inferencia en CPU: el pipeline TF-IDF + regresion logistica se ejecuta en CPU sin necesidad de GPU.
- VRAM estimada: 0 GB (no requiere GPU).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer; el repositorio ocupa 0.0 GB y el `model.pkl` es de tamano reducido.
- Opciones de despliegue: ejecucion directa con Python y joblib, demo local con Gradio (`python app.py`) y servicio ligero detras de cualquier framework web.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (vectorizacion dispersa y producto matricial) se espera baja latencia en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas. Como referencia cualitativa, un clasificador lineal de este tipo se situaria frente a clasificadores neuronales basados en transformers (por ejemplo, variantes de BERT ajustadas a dominio juridico), pero no se dispone de cifras para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Entrenado exclusivamente con 288 resumenes sinteticos; el vocabulario y la distribucion de clases no reflejan texto juridico real.
- La precision del 100 % en test es enganosa: las categorias sinteticas son altamente separables y el rendimiento en casos reales seria previsiblemente mucho menor.
- Riesgo elevado de mala clasificacion y de falsos positivos ante resumenes con vocabulario fuera de dominio, jerga juridica real o textos multilingues.
- No es un modelo de lenguaje: no genera explicaciones, no razona y no puede responder preguntas; solo asigna etiquetas.
- No debe usarse como asesoramiento legal ni para tomar decisiones juridicas reales; el autor lo declara explicitamente como modelo de demostracion y educativo.
- Sesgos potenciales derivados de los datos sinteticos (nombres, lugares y formulaciones generadas por el autor), no analizados ni documentados.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero la licencia no exime de las advertencias de uso ni de la necesidad de validacion en dominio real.
- Sin garantias de mantenimiento: el repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PoonamNauroji/legal-case-classifier
- Resultado de busqueda web relacionado (no especifico del modelo): https://blockchainusecases.com/gaming-entertainment/smart-contracts-in-blockchain-based-music-streaming-and-royalty-distribution/
