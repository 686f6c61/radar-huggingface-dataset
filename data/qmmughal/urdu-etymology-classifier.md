# qmmughal/urdu-etymology-classifier

## Resumen

`urdu-etymology-classifier` es un clasificador lineal de etimologia para palabras en urdu desarrollado por el usuario qmmughal. Predice la capa linguistica de origen de cualquier palabra urdu entre cuatro estratos: arabe, persa, indoario y europeo. No es un modelo generativo ni un transformer: se trata de un clasificador de subword morfologico basado en scikit-learn (LinearSVC) que opera sobre representaciones de subpalabras y se distribuye en formato "zero-pickle" (pesos NumPy en `.npz` y vocabulario en JSON), lo que elimina el riesgo de ejecucion de codigo arbitrario asociado a los ficheros pickle.

El modelo se entrena sobre el dataset `qmmughal/urdu-open-lexicon` (configuracion `etymology`) con particiones deterministas por hash SHA-256 de la palabra (4.087 entrenamiento, 563 validacion, 529 test), lo que evita fuga de datos entre splits. Su relevancia radica en que cubre una tarea linguistica muy especifica y poco atendida, con un modelo de tamano minimo (la variante cuantizada int8 para navegador ocupa 160 KB) que puede ejecutarse en cliente sin GPU.

Incluye una variante compacta en int8 (`web_etymology_model.json`) para inferencia en el navegador dentro del Space `qmmughal/urdu-open-suite`, y una implementacion completa en NumPy+JSON para uso en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal (LinearSVC) sobre rasgos de subpalabras morfologicas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificacion por palabra, no secuencial) |
| Tipos de cuantizacion | Pesos completos en NumPy (`.npz`) e int8 cuantizado (160 KB, `web_etymology_model.json`) |
| Idiomas soportados | urdu (ur) |
| Licencia | CC BY-SA 4.0 (pesos); MIT adicionalmente para el codigo |
| Formato de pesos | `.npz` + `vocab.json` (zero-pickle) y JSON int8 para navegador |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto de tipo LinearSVC implementado con scikit-learn, que trabaja sobre rasgos de subpalabras morfologicas extraidos de la palabra urdu. No emplea una red neuronal ni un transformer: la representacion se construye a partir de componentes morfologicos y subword, y la clasificacion final la realiza un hiperplano lineal multiclase. El formato de distribucion es "zero-pickle": los pesos se almacenan en un fichero NumPy (`weights.npz`) y el vocabulario en `vocab.json`, de modo que la carga no requiere deserializar objetos Python arbitrarios.

El entrenamiento se realiza sobre el dataset `qmmughal/urdu-open-lexicon` (configuracion `etymology`), con particiones deterministas por SHA-256 de la palabra: 4.087 ejemplos de entrenamiento, 563 de validacion y 529 de test. Las cuatro clases objetivo son arabe, persa, indoario (sanskrit, prakrit, hindustani) y europeo (ingles, portugues, frances, griego, latin). No se documenta en la informacion disponible el numero de tokens de entrenamiento ni si se aplico tecnicas de regularizacion o ajuste de hiperparametros especificas mas alla del LinearSVC.

## Capacidades

- Clasificacion de palabras urdu en cuatro estratos etimologicos: arabe, persa, indoario y europeo.
- Prediccion con puntuacion de confianza por clase (la salida de ejemplo muestra `{'origin': 'Arabic', 'score': 0.873}`).
- Inferencia en Python mediante `UrduEtymologyClassifier` (carga de pesos `.npz` + `vocab.json`).
- Inferencia en navegador con la variante int8 de 160 KB a traves del Space `qmmughal/urdu-open-suite`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni agentes multi-paso.
- Capacidad multilingue limitada al urdu (unico idioma declarado).
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Analisis linguistico de corpus urdu: clasificar automaticamente el origen etimologico de cada palabra de un corpus para estudios diacronicos, lexicografia o investigacion sobre prestamos. El modelo es adecuado porque la tarea es exactamente la clasificacion por palabra y el coste computacional es minimo.
- Construccion de diccionarios etimologicos: enriquecer entradas lexicas con la capa de origen (arabe, persa, indoario, europeo) de forma masiva y reproducible, usando los pesos NumPy en un pipeline de procesamiento por lotes.
- Filtrado y normalizacion de vocabulario en sistemas de PLN para urdu: separar prestamos arabes y persas de vocabulario indoario nativo para aplicar reglas de normalizacion o tokenizacion especificas por estrato.
- Clasificacion en cliente sin servidor: la variante int8 de 160 KB permite integrar la prediccion en una aplicacion web o extension de navegador para consulta interactiva de palabras, sin enviar datos a un backend.
- Investigacion sobre morfologia y prestamos: analizar la distribucion de estratos en conjuntos de palabras (por ejemplo, terminologia tecnica frente a vocabulario cotidiano) con metricas por clase.
- Docencia y divulgacion linguistica: herramienta ligera para que estudiantes de urdu o linguistica comprueben el origen de palabras en tiempo real en el navegador.
- Validacion de datasets lexicos: usar el clasificador como linea base para auditar etiquetas etimologicas en nuevos lexicos y detectar posibles errores de anotacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el split de test de 529 palabras:

| Estrato | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| Arabe | 0,7469 | 0,8067 | 0,7756 | 150 |
| Indoario | 0,7303 | 0,7386 | 0,7345 | 176 |
| Persa | 0,7192 | 0,6562 | 0,6863 | 160 |
| Europeo | 0,5581 | 0,5581 | 0,5581 | 43 |
| Global (test) | 0,7177 (weighted) | 0,7183 (accuracy) | 0,6886 (macro) / 0,7172 (weighted) | 529 |

Metricas globales declaradas en el model-index: Accuracy 0,7183; Macro F1 0,6886; Weighted F1 0,7172. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo es CPU-only y no requiere GPU.
- GPU recomendadas: ninguna; funciona en cualquier CPU.
- Cabe en GPU consumer: si, aunque no es necesario; tambien se ejecuta en navegador con la variante int8 de 160 KB.
- Opciones de despliegue: Python con scikit-learn y `huggingface_hub` (`snapshot_download` + `UrduEtymologyClassifier`); inferencia en navegador via el Space `qmmughal/urdu-open-suite`. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza lineal del clasificador y el tamano minimo de los pesos, se espera baja latencia por palabra, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada para esta tarea concreta (clasificacion de etimologia en urdu). Como referencia estructural, se podria comparar con clasificadores lineales genericos de scikit-learn o con modelos multilingues tipo fastText, pero no hay datos de rendimiento de esos modelos sobre el mismo dataset en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| urdu-etymology-classifier | no disponible | no aplica (por palabra) | Accuracy 0,7183 en test | CC BY-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento en la clase europea es notablemente inferior (F1 0,5581 con solo 43 ejemplos de soporte), por lo que las predicciones de prestamos europeos son poco fiables.
- El modelo clasifica palabras aisladas, no frases ni contextos; no puede resolver ambiguedad etimologica que dependa del uso o del contexto.
- Sesgos conocidos: no se documentan en la informacion disponible, pero el desequilibrio de clases (43 ejemplos europeos frente a 150-176 en las otras) implica un sesgo hacia las clases mayoritarias.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con puntuaciones de confianza posiblemente sobreestimadas; el autor no documenta calibracion.
- Limitacion de idioma: solo urdu; no se garantiza comportamiento en otras lenguas o en transliteraciones.
- Restricciones de licencia: los pesos estan bajo CC BY-SA 4.0, lo que obliga a atribucion y a compartir bajo la misma licencia las obras derivadas; el codigo es MIT. Para uso comercial es necesario revisar el cumplimiento de ShareAlike.
- Caveat para produccion: los resultados de benchmark estan marcados como no verificados (`verified: false`) y proceden del propio autor; la evaluacion se realizo sobre 529 palabras, un conjunto de test pequeno que puede no reflejar el rendimiento en dominios especializados.
- El modelo se distribuye en formato zero-pickle; aunque reduce el riesgo de ejecucion de codigo, la carga de `vocab.json` y `.npz` debe hacerse desde fuentes confiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qmmughal/urdu-etymology-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/qmmughal/urdu-open-lexicon
- Space de demostracion: https://huggingface.co/spaces/qmmughal/urdu-open-suite
