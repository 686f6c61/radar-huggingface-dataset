# souuzaa/pinguins-gdg-blumenau

## Resumen

Pinguins · GDG Blumenau 2026 es un clasificador tabular binario-multiclase (tres clases) publicado en Hugging Face por el usuario souuzaa. No es un modelo de lenguaje ni una red neuronal: es un pipeline de scikit-learn compuesto por un `StandardScaler` seguido de una `LogisticRegression`, serializado con joblib y empaquetado como artefacto reproducible para una charla tecnica sobre despliegue de machine learning en Google Cloud.

El modelo resuelve un problema de clasificacion supervisada muy acotado: dada la medicion morfologica de un pinguin (longitud y profundidad del pico, longitud de la aleta y masa corporal), predice la especie entre Adelie, Chinstrap y Gentoo. Se entrena sobre el dataset publico Palmer Penguins (333 ejemplares sin valores nulos), un clasico docente de estadistica y aprendizaje automatico.

Su relevancia no es la capacidad predictiva —el problema es trivial y el propio autor reporta 100 % de exactitud en test— sino su valor como ejemplo end-to-end de empaquetado, versionado y publicacion de un modelo scikit-learn junto a una demo en Spaces. Es un artefacto educativo, no un modelo de produccion para tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: `StandardScaler` + `LogisticRegression` (regresion logistica multinomial) |
| Parametros totales | No disponible (los coeficientes dependen de 4 features y 3 clases; el autor no publica el numero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | No disponible (no aplica a modelos scikit-learn) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (`model.joblib`), serializacion pickle |
| Version de scikit-learn | 1.9.1 (fijada por el autor) |
| Entradas | `bill_length_mm`, `bill_depth_mm`, `flipper_length_mm`, `body_mass_g` |
| Salidas | Clase predicha (Adelie, Chinstrap, Gentoo) y probabilidades por clase |
| Dataset de entrenamiento | Palmer Penguins (333 ejemplares sin valores nulos) |

## Arquitectura y entrenamiento

El pipeline es un clasificador lineal multinomial clasico. `StandardScaler` normaliza las cuatro variables numericas para que la regresion logistica no se vea dominada por la magnitud de `body_mass_g` (gramos) frente a las medidas en milimetros. Sobre esa representacion estandarizada se ajusta una `LogisticRegression`, que aprende un hiperplano por clase y aplica softmax para obtener probabilidades. No hay capas ocultas, atencion, embeddings ni mecanismo de contexto: es un modelo parametrico de pocos coeficientes.

El entrenamiento se realizo sobre el dataset Palmer Penguins (Gorman, Williams y Fraser, 2014; Palmer Station LTER, licencia CC0), restringido a las 333 filas sin valores vacios. El autor reporta una evaluacion con un 20 % de datos separados (67 pinguins) que arrojo 100 % de exactitud, y una validacion cruzada de 5 particiones con media del 99,1 % y peor particion del 97,0 %. El artefacto publicado se reentreno con las 333 filas tras la evaluacion. No se menciona regularizacion, busqueda de hiperparametros ni aumentacion de datos.

## Capacidades

- Clasificacion tabular multiclase de especies de pinguin a partir de cuatro medidas morfologicas.
- Salida de probabilidades por clase mediante `predict_proba`, util para umbrales de confianza.
- Inferencia determinista y de coste minimo (una multiplicacion matricial por muestra).
- Integracion directa en Python via `joblib.load` y `huggingface_hub`.
- Despliegue como demo interactiva en Hugging Face Spaces (enlace publicado por el autor).
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.

## Casos de uso

- Docencia y talleres de MLOps: sirve como ejemplo minimo y reproducible de como empaquetar un pipeline scikit-learn, versionarlo en Hugging Face y desplegarlo en Google Cloud, que es exactamente el proposito de la charla del GDG Blumenau.
- Prototipo de API de inferencia tabular: permite montar un endpoint FastAPI o Cloud Run que reciba las cuatro medidas y devuelva especie y probabilidades, validando el flujo de despliegue antes de invertir en un modelo mayor.
- Pruebas de integracion de CI/CD: al ser un artefacto joblib pequeno y con version de scikit-learn fijada, es util para testear pipelines de empaquetado, registro de modelos y comprobaciones de compatibilidad de dependencias.
- Ejemplo de control de versiones de modelos: permite demostrar como fijar la version de la libreria (1.9.1) para evitar avisos de incompatibilidad al cargar el pickle en produccion.
- Demo educativa en Spaces: la demo publicada permite a asistentes a la charla probar predicciones en vivo sin instalar nada, lo que sirve para explicar la diferencia entre entrenamiento y serving.
- Referencia para auditoria de sesgo en datasets: el dataset Palmer Penguins es conocido por el desbalance entre especies y por la separabilidad casi perfecta de Gentoo, lo que lo hace util para discutir por que una exactitud del 100 % puede ser enganosa.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Exactitud en test (20 % separado, 67 pinguins) | 100,0 % |
| Validacion cruzada, 5 particiones (media) | 99,1 % |
| Validacion cruzada, peor particion | 97,0 % |

No se han publicado resultados comparativos con otros modelos sobre el mismo split en la informacion disponible. No se reportan latencia ni throughput.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU. Consumo de memoria del orden de kilobytes.
- CPU: cualquier procesador moderno sirve; la inferencia es una operacion matricial trivial.
- GPU recomendadas: ninguna. No se necesita A100, H100 ni RTX 4090.
- Cabe en cualquier entorno consumer, incluidos Raspberry Pi y funciones serverless.
- Opciones de despliegue: script Python con `joblib` y `scikit-learn==1.9.1`, API FastAPI, Google Cloud Run, Cloud Functions, Hugging Face Spaces o cualquier contenedor con Python.
- Latencia y throughput: no publicados; por la naturaleza del modelo se espera latencia de microsegundos a milisegundos por muestra en CPU, sin que el autor aporte cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinguins · GDG Blumenau 2026 | Regresion logistica scikit-learn | No disponible | No aplica | MIT | Hugging Face (joblib) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos equivalentes publicados para la misma tarea (clasificacion de Palmer Penguins) en la busqueda realizada, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Ambito extremadamente restringido: solo clasifica pinguins de Palmer Station con cuatro medidas; no generaliza a otras especies, regiones ni dominios.
- Exactitud del 100 % en test sobre 67 muestras no es evidencia de robustez; el dataset es altamente separable y el tamano de test es minimo.
- Riesgo de sobreajuste al dataset de entrenamiento al haberse reentrenado con las 333 filas tras la evaluacion, sin un conjunto de test independiente posterior.
- `joblib.load` ejecuta pickle: cargar el artefacto implica ejecutar codigo arbitrario. Solo debe cargarse desde fuentes de confianza, como advierte el propio autor.
- Dependencia estricta de scikit-learn 1.9.1; otras versiones pueden producir avisos de incompatibilidad o comportamiento distinto.
- Sin informacion sobre sesgos del dataset ni analisis de equidad; el desbalance entre especies puede sesgar las probabilidades.
- Licencia MIT permite uso comercial, pero el modelo no es adecuado para decisiones reales en produccion mas alla de demos o docencia.
- No hay idiomas, contexto, tool calling ni capacidades generativas: cualquier caso de uso que requiera texto, razonamiento o agentes queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/souuzaa/pinguins-gdg-blumenau
- Demo en Spaces: https://huggingface.co/spaces/souuzaa/pinguins-gdg-blumenau-demo
- Codigo en GitHub: https://github.com/souuzaa/gdg-blumenau-ml-gcp
- Dataset Palmer Penguins: https://allisonhorst.github.io/palmerpenguins/
- Referencia del dataset: Gorman KB, Williams TD, Fraser WR (2014), Palmer Station LTER (licencia CC0)
