# SakinaSaif/Kitchen-Prep-Time-Ridge

## Resumen

Kitchen-Prep-Time-Ridge es un modelo de regresión tabular construido con scikit-learn que predice en minutos el tiempo de preparación de un pedido en cocina utilizando únicamente la información disponible en el momento de realizar el pedido. Lo desarrolla SakinaSaif y se apoya en un conjunto de datos propio, SakinaSaif/Food-Delivery-KPT-Cleaned, derivado del dataset público de historial de pedidos de reparto de Sujal Suthar (licencia MIT).

El modelo combina un pipeline de preprocesamiento (StandardScaler para variables numéricas, OneHotEncoder para variables categóricas y TfidfVectorizer para los campos de texto de artículos e instrucciones) con una regresión Ridge con alpha=10, elegido mediante validación cruzada de 5 particiones. Sobre el 20 % de datos reservados obtiene un MAE de 3,611 minutos, frente a 4,48 minutos de una línea base que predice siempre la media, y un R² de 0,302.

Su relevancia es acotada pero clara: demuestra un flujo completo y reproducible de modelado tabular en un dominio logístico concreto (cocinas de reparto en la región de Delhi), con un artefacto de apenas 15 KB que se carga con joblib y se integra en cualquier servicio Python sin infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal regularizada (Ridge) sobre pipeline de scikit-learn con StandardScaler, OneHotEncoder y TfidfVectorizer |
| Parametros totales | No disponible (el artefacto ocupa 15 KB; el numero de coeficientes depende del vocabulario TF-IDF y de las categorias codificadas) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular; no procesa secuencias) |
| Tipos de cuantizacion | No disponible (no se publican versiones cuantizadas; el formato joblib ya es de baja huella) |
| Idiomas soportados | Ingles (etiqueta `en`); los campos de texto deben escribirse en minusculas, salvo el nombre del dia |
| Licencia | No disponible |
| Formato de pesos | Joblib (`kpt_ridge_model.joblib`, 15 KB), con el pipeline de preprocesamiento incluido en el mismo archivo |

## Arquitectura y entrenamiento

El modelo es una regresión Ridge (regresión lineal con penalización L2) encapsulada en un pipeline de scikit-learn versión 1.10.0. Las variables numéricas (número de artículos, subtotal de la factura y hora) se estandarizan con `StandardScaler`; las categóricas (nombre del restaurante, subzona, día y mes) se codifican con `OneHotEncoder`; y los campos de texto libre (artículos del pedido e instrucciones) se vectorizan con `TfidfVectorizer`. El hiperparámetro `alpha=10` se seleccionó entre cinco valores mediante validación cruzada de 5 particiones, con un MAE medio de 3,61 minutos en validación.

El entrenamiento se realizó sobre 20.873 pedidos, divididos en 16.698 para entrenamiento y 4.175 para prueba con `random_state=42`. Los datos provienen de seis restaurantes de la región de Delhi a lo largo de cinco meses, y se excluyeron los pedidos con duración igual o inferior a 5 minutos. El límite superior del subtotal de factura (1568) se calculó sobre el conjunto completo antes de la partición, algo que el autor reconoce como una fuga leve con impacto esperado pequeño. El MAE en entrenamiento (3,58 minutos) es muy cercano al de prueba (3,61), sin indicios de sobreajuste.

## Capacidades

- Predicción de tiempo de preparación en cocina, en minutos, a partir de atributos tabulares y de texto del pedido.
- Procesamiento integrado de texto libre en inglés mediante TF-IDF para los campos de artículos e instrucciones.
- Manejo de variables categóricas de alta cardinalidad mediante codificación one-hot (restaurante, subzona, día, mes).
- Inferencia determinista y de muy baja latencia, sin necesidad de GPU.
- Persistencia en un único archivo joblib que incluye el pipeline completo, lo que simplifica el despliegue.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni modo de pensamiento.

## Casos de uso

- Estimación del tiempo de preparación mostrada al cliente en plataformas de reparto: el modelo predice los minutos de cocina con la información disponible al crear el pedido (restaurante, artículos, hora, día, importe), lo que permite informar una estimación antes de confirmar.
- Priorización de la cola de cocina: al disponer de una predicción por pedido, un sistema de gestión puede ordenar las comandas para reducir el tiempo medio de entrega en horas punta.
- Planificación de capacidad en franjas horarias: el campo `Hour` y `Day` permiten anticipar la carga de trabajo por franja y dimensionar personal o estaciones de preparación.
- Detección de pedidos anómalos: desviaciones grandes entre la duración real y la predicha pueden señalar incidencias operativas (falta de ingredientes, pedidos mal registrados) que merezcan revisión.
- Simulación de tarifas o compromisos de servicio: permite estimar el impacto de promesas de entrega agresivas sobre la proporción de pedidos que superarán el umbral acordado, usando el MAE de 3,6 minutos como referencia.
- Integración como baseline en pipelines de datos: al ser un modelo de 15 KB con pipeline incluido, sirve como punto de partida en cuadernos o servicios de análisis para comparar modelos más complejos sobre el mismo dataset.
- Enrutado de pedidos a un modelo mayor: puede funcionar como filtro barato que decida cuándo un pedido es lo bastante incierto como para consultar a un sistema más costoso (por ejemplo, con variables de presión de cocina).

## Benchmarks y rendimiento

Datos declarados por el autor sobre el 20 % reservado (4.175 pedidos). Las métricas del model-index no están verificadas (`verified: false`).

| Modelo | MAE (min) | RMSE (min) | R² |
|---|---:|---:|---:|
| Predicción de la media | 4,48 | no disponible | no disponible |
| Linear Regression | 3,73 | 5,42 | 0,238 |
| Random Forest | 3,67 | 5,27 | 0,278 |
| Ridge (alpha=1) | 3,62 | 5,19 | 0,299 |
| Ridge (alpha=10) | 3,61 | 5,19 | 0,302 |

El modelo seleccionado acierta con un error de 5 minutos o menos en el 78,6 % de los pedidos. El MAE en entrenamiento es de 3,58 minutos.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU.
- GPU recomendadas: ninguna; el modelo se ejecuta en CPU con pandas y joblib.
- Cabe en cualquier máquina: el artefacto pesa 15 KB y el pipeline completo reside en memoria.
- Opciones de despliegue: Python con `scikit-learn==1.10.0`, `joblib`, `pandas` y `huggingface_hub`; no está soportado por vLLM, TGI, llama.cpp ni Ollama, que no aplican a este formato.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del modelo (una transformación TF-IDF y una operación lineal) se espera inferencia en el orden de milisegundos por petición en CPU, sin datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Tipo | MAE (min) | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Kitchen-Prep-Time-Ridge | Ridge sobre pipeline sklearn | 3,61 | no disponible (15 KB) | no aplica | no disponible | Hugging Face |
| Kitchen-Prep-Time (Linear Regression) | Regresión lineal sklearn | 3,73 | no disponible | no aplica | no disponible | comparativa del autor |
| Kitchen-Prep-Time (Random Forest) | Bosque aleatorio sklearn | 3,67 | no disponible | no aplica | no disponible | comparativa del autor |
| Predicción de la media | Baseline trivial | 4,48 | cero | no aplica | no aplica | referencia del autor |

No se conocen modelos publicados comparables de terceros en esta tarea concreta; la comparativa se limita a las alternativas evaluadas por el propio autor sobre el mismo conjunto de prueba.

## Limitaciones y advertencias

- Subestima sistemáticamente los pedidos largos: los que superan 25 minutos (387 en el conjunto de prueba) se predicen de media 10,4 minutos por debajo de su duración real.
- Solo explica aproximadamente el 30 % de la varianza (R² de 0,302); el dataset no incluye variables clave como la presión de la cocina o el número de empleados.
- Dominio muy limitado: entrenado con seis restaurantes de la región de Delhi a lo largo de cinco meses; no es extrapolable a otros restaurantes o meses sin reentrenamiento.
- Los pedidos con duración igual o inferior a 5 minutos se excluyeron del entrenamiento, por lo que el modelo no representa ese rango.
- Requiere respetar convenciones de formato: texto en minúsculas salvo el nombre del día, instrucciones que empiecen por `order:` o el literal `no instructions`, y subtotal de factura que no supere 1568.
- Posible fuga leve de datos: el límite superior de la factura se calculó sobre el conjunto completo antes de la partición train/test; el autor considera el efecto pequeño.
- Riesgo de seguridad en la carga: los archivos joblib pueden ejecutar código al deserializarse, por lo que solo deben cargarse desde fuentes de confianza.
- Licencia no disponible: no se especifican términos de uso comercial, por lo que debe contactarse con el autor antes de un despliegue productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/Kitchen-Prep-Time-Ridge
- Dataset: https://huggingface.co/datasets/SakinaSaif/Food-Delivery-KPT-Cleaned
- Demo (Space): https://huggingface.co/spaces/SakinaSaif/Kitchen-Prep-Time-Predictor
- Cuaderno de entrenamiento: https://huggingface.co/SakinaSaif/Kitchen-Prep-Time-Ridge/blob/main/Kitchen-Prep-Time-Prediction.ipynb
- Dataset original en Kaggle: https://www.kaggle.com/datasets/sujalsuthar/food-delivery-order-history-data
