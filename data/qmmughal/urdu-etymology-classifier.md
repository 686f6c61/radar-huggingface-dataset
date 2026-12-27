# qmmughal/urdu-etymology-classifier

## Resumen

`urdu-etymology-classifier` es un clasificador de texto ligero desarrollado por el usuario `qmmughal` que predice el estrato etimologico de palabras en urdu entre cuatro origenes linguisticos: arabe, persa, indoario (sanscrito, prakrit, hindi-urdu) y europeo (ingles, portugues, frances, griego, latin). Forma parte de la coleccion Urdu Open NLP Suite y se distribuye como un pipeline de `scikit-learn` basado en un clasificador `LinearSVC` con tokenizacion sublexica y sin ficheros pickle.

El modelo resuelve un problema concreto de linguistica computacional: determinar el origen historico de los prestamos lexicos que conforman el vocabulario del urdu, una lengua con una estratificacion etimologica muy marcada. Se entrena sobre el corpus `qmmughal/urdu-open-lexicon` (configuracion `etymology`) y publica sus pesos tanto en formato NumPy+JSON (`weights.npz` y `vocab.json`) como en una version cuantizada en int8 de 160 KB pensable para inferencia en navegador.

Su relevancia actual es acotada pero clara: no es un modelo generativo ni un LLM, sino una herramienta especializada, reproducible y de muy bajo coste computacional, con licencia abierta (CC BY-SA 4.0) y con la peculiaridad de eliminar la dependencia de `pickle`, lo que mejora la portabilidad y la auditabilidad del pipeline en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal `LinearSVC` (scikit-learn) sobre representacion de subpalabras morfologicas |
| Parametros totales | No disponible (peso int8 de 160 KB en la version para navegador; peso completo en `weights.npz` sin cifra publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion a nivel de palabra) |
| Tipos de cuantizacion | int8 (version `web_etymology_model.json`, 160 KB); pesos completos sin cuantizar en `weights.npz` |
| Idiomas soportados | Urdu (`ur`) |
| Licencia | CC BY-SA 4.0 (pesos); codigo adicionalmente bajo MIT |
| Formato de pesos | NumPy + JSON (`weights.npz`, `vocab.json`) y JSON cuantizado int8 (`web_etymology_model.json`); sin pickle |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal multi-clase (`LinearSVC`) entrenado sobre una representacion de subpalabras morfologicas del urdu. El pipeline se ha disenado como "zero-pickle": los pesos se serializan en `weights.npz` y `vocab.json`, evitando los riesgos de seguridad y portabilidad asociados a `pickle` en scikit-learn. El resultado es un artefacto autocontenido y auditable, con una version int8 de 160 KB que se ejecuta en el navegador dentro del Space `qmmughal/urdu-open-suite`.

El entrenamiento utiliza `qmmughal/urdu-open-lexicon` (configuracion `etymology`) con particiones deterministas por hash SHA-256 para evitar fugas entre conjuntos: 4.087 palabras en entrenamiento, 563 en validacion y 529 en test. El conjunto de test se congelo y no se empleo para seleccionar el modelo; solo se ajusto la temperatura del softmax sobre validacion. No consta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, que no aplican a un clasificador supervisado de este tipo.

## Capacidades

- Clasificacion de palabras en urdu en cuatro estratos etimologicos: arabe, persa, indoario y europeo.
- Salida con puntuaciones por clase (ejemplo en la model card: `{'origin': 'Arabic', 'score': 0.873}`).
- Inferencia ligera en CPU y en navegador gracias al formato JSON int8 de 160 KB.
- Carga directa mediante `huggingface_hub.snapshot_download` y la clase `UrduEtymologyClassifier` incluida en el repositorio.
- Sin soporte de generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue limitada exclusivamente al urdu; no procesa otras lenguas.

## Casos de uso

- Enriquecimiento lexicografico: etiquetar automaticamente diccionarios y corpus de urdu con el origen etimologico de cada lema, aprovechando el entrenamiento sobre el lexico abierto de referencia.
- Analisis diasistematico: estudiar la proporcion de prestamos arabes, persas, indoarios y europeos en un texto o corpus para caracterizar registros (por ejemplo, lenguaje literario frente a prosa periodistica).
- Investigacion linguistica y pedagogia: identificar patrones de prestamo por campo semantico o por periodo historico en estudios cuantitativos de lexico.
- Sistemas de normalizacion y analisis morfologico: asignar un rasgo etimologico adicional a cada palabra para pipelines de analisis linguistico en urdu, gracias al coste minimo de inferencia.
- Demostraciones interactivas en navegador: integrar `web_etymology_model.json` en una pagina web para consultas etimologicas de palabras sueltas sin backend.
- Filtrado de lexico y curiosidades editoriales: clasificar listas de palabras (por ejemplo, de un articulo o de una aplicacion educativa) por origen como capa de anotacion auxiliar.
- Componente en un sistema de anotacion linguistica mayor: servir de feature adicional a un clasificador o analizador sintactico de urdu dado su bajo coste computacional y su formato sin pickle.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados de forma independiente):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,7183 |
| Macro F1 | 0,6886 |
| Weighted F1 | 0,7172 |

Desglose por estrato en el split de test (529 palabras):

| Estrato | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| Arabe | 0,7469 | 0,8067 | 0,7756 | 150 |
| Indoario | 0,7303 | 0,7386 | 0,7345 | 176 |
| Persa | 0,7192 | 0,6562 | 0,6863 | 160 |
| Europeo | 0,5581 | 0,5581 | 0,5581 | 43 |
| Global (test) | 0,7177 (weighted) | 0,7183 (acc) | 0,6886 macro / 0,7172 weighted | 529 |

## Requisitos de hardware

- Inferencia en CPU pura: suficiente para el formato int8 de 160 KB y para el modelo completo en NumPy; no requiere GPU.
- GPU recomendadas: ninguna. Cualquier CPU moderna es suficiente; caben en terminales de bajo consumo y en navegador.
- Memoria: en el orden de unos pocos cientos de kilobytes para el modelo int8 en JSON; el fichero `weights.npz` completo es ligeramente mayor, sin cifra publicada.
- Opciones de despliegue: script Python del propio repositorio con `huggingface_hub`, `scikit-learn` y NumPy, y ejecucion en cliente via JSON int8 en el Space `qmmughal/urdu-open-suite`.
- Latencia y throughput: no publicados por el autor; por tratarse de un clasificador lineal sobre una sola palabra, se espera una latencia de milisegundos por consulta en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qmmughal/urdu-etymology-classifier` | Clasificador lineal (LinearSVC) | No disponible (int8 de 160 KB) | No aplica (por palabra) | 71,83 % accuracy en test de 529 palabras | CC BY-SA 4.0 (pesos), MIT (codigo) | Hugging Face |
| Modelos morfologicos y etimologicos de urdu basados en BERT/transformers | Transformers encoder | No disponible en la informacion | No disponible | No disponible | Variable | No disponible |
| Herramientas lexicograficas y diccionarios etimologicos de urdu | Basados en reglas o listas | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone en la informacion proporcionada de modelos comparables concretos con metricas publicadas. La comparativa se limita a la categoria funcional.

## Limitaciones y advertencias

- Rendimiento notablemente inferior en el estrato europeo (F1 de 0,5581) frente al arabe (0,7756); las palabras de origen europeo tienen menos soporte en test (43 muestras) y se distinguen peor.
- El modelo opera a nivel de palabra aislada: no usa contexto oracional, por lo que palabras polisemicas o con etimologia ambigua pueden clasificarse segun su forma y no segun su uso.
- Solo soporta urdu. No esta entrenado para otros idiomas ni para variantes dialectales fuera del lexico original.
- Riesgo de sesgo derivado del corpus fuente: si el lexico de entrenamiento esta sesgado hacia vocabulario literario o formas estandarizadas, las variantes populares o coloquiales pueden estar mal representadas.
- Riesgo de errores en prestamos recientes o de transicion (neologismos, calcos, prestamos europeos recientes), por la escasa representacion de la clase europea.
- Licencia CC BY-SA 4.0 con clausula share-alike: cualquier uso derivado de los pesos debe distribuirse bajo la misma licencia, lo cual puede ser restrictivo para determinados productos comerciales.
- La metrica de exactitud (71,83 %) procede de un test pequeno y no ha sido verificada de forma independiente; el autor indica que las cifras son declaradas y el campo `verified` del model-index es falso.
- No existe documentacion sobre calibracion de puntuaciones probabilísticas mas alla del ajuste de temperatura, ni sobre comportamiento en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/qmmughal/urdu-etymology-classifier
- Dataset `qmmughal/urdu-open-lexicon`: https://huggingface.co/datasets/qmmughal/urdu-open-lexicon
- Coleccion Urdu Open NLP Suite: https://huggingface.co/collections/qmmughal/urdu-open-nlp-suite-6b29fd1ddb19b86952673e0f
- Space de demostracion: https://huggingface.co/spaces/qmmughal/urdu-open-suite
