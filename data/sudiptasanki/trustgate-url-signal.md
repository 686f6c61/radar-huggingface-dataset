# SudiptaSanki/trustgate-url-signal

## Resumen

TrustGate URL signal es un clasificador binario de texto que estima la probabilidad de que una URL presente patrones propios de phishing. Lo desarrolla Sudipta Sanki como una de las señales integradas en TrustGate, una herramienta de comprobación de confianza orientada a usuarios y agentes de IA. No se trata de un modelo generativo ni de una red neuronal profunda: es un pipeline clásico de scikit-learn que combina TF-IDF de n-gramas de caracteres (3-5) con regresión logística.

El modelo resuelve un subproblema acotado dentro de la detección de phishing: analizar únicamente el texto de la URL, sin visitar el sitio, sin inspeccionar HTML ni certificados. Su salida es una probabilidad para las clases "phishing-like" y "legitimate-like". En el flujo de TrustGate alimenta la herramienta `check_link_or_message` junto con patrones de texto de mensajes y comprobaciones estructurales de URL, y su contribución está limitada: por sí solo puede elevar un veredicto a "review", nunca a "block".

Es relevante por su enfoque explícito de transparencia y contención: el autor documenta los sesgos de los dos datasets empleados, publica matrices de confusión con falsos positivos y advierte de que las métricas son de particiones de dataset, no de tráfico real. El artefacto pesa unos 2,5 MB y se ejecuta solo en CPU, lo que lo hace desplegable en entornos con recursos mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF de n-gramas de caracteres (3-5) + regresion logistica (C=1.0), pipeline de scikit-learn |
| Parametros totales | no disponible (modelo lineal; 60.000 caracteristicas TF-IDF como maximo y coeficientes de regresion logistica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: una URL como texto; no es un modelo de contexto) |
| Tipos de cuantizacion | no aplica (artefacto joblib de aproximadamente 2,5 MB, ejecucion en CPU) |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto clásico. El preprocesado normaliza la URL a minúsculas y elimina el esquema (`http://`, `https://`) y el prefijo `www.`. A continuación se extraen n-gramas de caracteres de longitud 3 a 5 con TF-IDF, con un máximo de 60.000 características, que alimentan una regresión logística con `C=1.0`. La salida son dos probabilidades: clase 1 (phishing-like) y clase 0 (legitimate-like). No hay GPU, ni ajuste fino, ni etapa de RLHF o DPO.

El entrenamiento combina dos datasets porque, según el autor, cada uno por separado está sesgado. PhiUSIIL Phishing URL (UCI, CC BY 4.0), donde las URLs legítimas son mayoritariamente portadas sin ruta que empiezan por `https://www.`, lo que provoca que el modelo marque como sospechosas URLs legítimas con path. Y PhreshPhish (Hugging Face, CC BY 4.0, arXiv:2507.10854), donde las URLs benignas son páginas reales con rutas, de modo que los dominios cortos y desnudos puntúan demasiado alto. Entrenar con ambos cancela parte de cada sesgo, aunque el autor advierte de que no lo elimina.

El muestreo se hizo con semilla 42: de PhreshPhish se tomaron 40 shards de entrenamiento y 12 de test equiespaciados (solo columnas de URL y etiqueta, sin descargar HTML), con submuestreo equilibrado de 80.000 para entrenamiento y 40.000 para test. De PhiUSIIL se eliminaron 425 duplicados exactos sin etiquetas conflictivas, se hizo una partición estratificada 80/20, submuestreo equilibrado de 80.000 para entrenamiento y se usó la partición completa reservada para test. Se eliminó cualquier URL de test presente en entrenamiento. El conjunto final de entrenamiento tiene 159.984 URLs (80.000 legítimas y 79.984 de phishing). El proceso es reproducible con `train.py`.

## Capacidades

- Clasificación binaria de texto de URL en "phishing-like" frente a "legitimate-like", con probabilidad asociada.
- Detección de patrones léxicos de phishing en el texto de la URL (n-gramas de caracteres de 3 a 5).
- Integración como señal dentro de la herramienta `check_link_or_message` de TrustGate, junto a patrones de mensaje y comprobaciones estructurales de URL.
- Contribución acotada al veredicto: puede elevar a "review", nunca a "block" por sí solo.
- Salida acompañada de razones en lenguaje natural y un siguiente paso seguro, en lugar de una puntuación aislada.
- Ejecución solo en CPU, sin dependencia de GPU ni de servicios externos.
- No visita el sitio, no inspecciona HTML y no usa certificados.
- Solo inglés (`en`) en los datos y en los patrones documentados.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento extendido (etiquetas think u otras).

## Casos de uso

- Filtrado previo de enlaces en formularios y chats: el clasificador evalúa el texto de cada URL antes de que el usuario o un agente la abra, y eleva a revisión las que presentan patrones sospechosos, con coste de cómputo mínimo por ser un modelo lineal en CPU.
- Protección de agentes de IA que ejecutan enlaces: integrado como señal en `check_link_or_message`, el modelo aporta evidencia adicional antes de que un agente visite una URL recibida de un tercero, con la garantía de que esta señal aislada no bloquea por sí sola.
- Triaje en bandejas de correo o mensajería: al analizar las URLs extraídas de mensajes sospechosos, el modelo prioriza qué enlaces revisar manualmente, combinado con los patrones de texto de mensaje que ya documenta TrustGate.
- Sistemas de alerta en tiempo real con presupuesto de latencia muy bajo: al pesar unos 2,5 MB y ejecutarse solo en CPU, puede incorporarse a pipelines de ingesta de eventos sin añadir latencia apreciable ni requisitos de GPU.
- Investigación y educación en seguridad: el pipeline, los scripts de entrenamiento y la documentación de sesgos de los datasets lo convierten en un caso reproducible de clasificación de URLs con dos fuentes de datos y evaluación separada por dataset.
- Comprobación complementaria en herramientas de navegación segura: como capa adicional junto a listas de bloqueo y análisis de dominio, aporta una señal de patrón de URL con explicaciones en lenguaje natural y un paso siguiente sugerido, en lugar de una puntuación opaca.
- Auditoría de falsos positivos en despliegues existentes: las matrices de confusión publicadas permiten calibrar umbrales y estimar el volumen de revisiones que generaría el modelo en un flujo concreto antes de integrarlo.

## Benchmarks y rendimiento

Muestras de test reservadas, por dataset.

PhreshPhish, 40.000 URLs:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9147 |
| Precision (phishing) | 0,9477 |
| Recall (phishing) | 0,8778 |
| F1 (phishing) | 0,9114 |

Matriz de confusión: 19.032 verdaderos negativos, 968 falsos positivos, 2.445 falsos negativos y 17.555 verdaderos positivos. El autor advierte de que aproximadamente el 24 % de las filas de test comparten host con alguna fila de entrenamiento, por lo que la métrica es optimista para dominios no vistos.

PhiUSIIL, partición reservada de 47.066 URLs:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8791 |
| Precision (phishing) | 0,9129 |
| Recall (phishing) | 0,7924 |
| F1 (phishing) | 0,8484 |

Matriz de confusión: 25.450 verdaderos negativos, 1.520 falsos positivos, 4.171 falsos negativos y 15.925 verdaderos positivos.

Comprobación con negativos duros sobre TrustGate `check_link_or_message` (este modelo más patrones de mensaje, 28 casos escritos a mano: 20 mensajes legítimos de aspecto arriesgado y 8 casos con forma de estafa):

| Version | Falsos positivos | Sobrebloqueos | Omisiones |
|---|---|---|---|
| Primera ejecución, tal cual | 0 de 15 | 0 de 20 | 6 de 8 |
| Tras ampliar los patrones de mensaje | 0 de 15 | 0 de 20 | 0 de 8 (6 block, 2 review) |

Comprobación adicional anti-sobreajuste: 12 casos con redacción diferente (6 legítimos, 6 con forma de estafa), escritos antes del cambio de patrones; resultados de 0 de 6 falsos positivos, 0 de 6 sobrebloqueos y 0 de 6 omisiones (4 block, 2 review).

Dos casos concretos documentados: un enlace de reunión en un dominio conocido devolvió "allow" con riesgo 26 y probabilidad de URL 0,4762; una comprobación de facturación de vuelo devolvió "allow" con riesgo 0 por no haber enlace en el texto. El autor señala que una probabilidad cercana a 0,48 para un dominio conocido de reuniones es más alta de lo deseable, razón por la cual esta señal permanece acotada.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible: al no ser un modelo generativo, la evaluación se limita a clasificación y a los conjuntos descritos.

## Requisitos de hardware

- Inferencia solo en CPU; no requiere GPU.
- Huella en disco: aproximadamente 2,5 MB para el modelo joblib; el repositorio figura con 0,0 GB de tamaño.
- Cabe en cualquier máquina, incluidos entornos embebidos y contenedores mínimos, gracias a su tamaño y a no necesitar aceleración.
- Opciones de despliegue: directamente con scikit-learn y joblib en Python; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.
- Dependencias de entorno: biblioteca scikit-learn (tag `library_name: scikit-learn`) y el resto del stack habitual de Python para procesar texto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TrustGate URL signal | TF-IDF (n-gramas de caracteres 3-5, hasta 60.000 caracteristicas) + regresion logistica | No disponible (modelo lineal, ~2,5 MB) | No aplica (URL como texto) | Accuracy 0,9147 en PhreshPhish; 0,8791 en PhiUSIIL | CC BY 4.0 | Hugging Face: SudiptaSanki/trustgate-url-signal |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la información proporcionada modelos comparables de la misma categoría (clasificadores de URL para phishing basados en TF-IDF y regresión logística) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo analiza patrones de texto de la URL: no visita la página, no inspecciona HTML ni certificados, por lo que un dominio o una ruta bien construidos pueden pasar desapercibidos.
- Una puntuación baja no significa que el enlace sea seguro, y una puntuación alta no prueba que el sitio sea malicioso; el autor lo indica de forma explícita.
- Sesgo residual de los datasets: PhiUSIIL favorece portadas sin ruta que empiezan por `https://www.`, y PhreshPhish penaliza dominios cortos y desnudos. Entrenar con ambos reduce pero no elimina estos sesgos.
- El 24 % aproximado de las filas de test de PhreshPhish comparten host con filas de entrenamiento, de modo que la accuracy publicada es optimista para dominios nuevos.
- En tráfico real el phishing es raro, por lo que incluso una tasa reducida de falsos positivos genera muchas alertas falsas; esto justifica que la señal esté acotada y no emita veredictos por sí sola.
- Los patrones de mensaje de TrustGate documentados son palabras clave en inglés; las estafas reformuladas o en otros idiomas pueden escapar al filtro.
- Una estafa compuesta solo por mensaje con una única señal débil todavía puede devolver "allow".
- Las comprobaciones con negativos duros se basan en conjuntos pequeños escritos a mano (28 y 12 casos), no en tasas del mundo real.
- Licencia CC BY 4.0: permite uso comercial con atribución; debe citarse al autor y respetarse la atribución de los datasets de origen.
- Uso responsable: el propio autor lo presenta como una señal más dentro de TrustGate, no como una garantía de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/SudiptaSanki/trustgate-url-signal
- Perfil del autor: https://huggingface.co/SudiptaSanki
- Dataset PhiUSIIL Phishing URL (UCI Machine Learning Repository): https://archive.ics.uci.edu/dataset/967/phiusiil
- Licencia CC BY 4.0 del dataset PhiUSIIL: https://creativecommons.org/licenses/by/4.0/
- Artículo asociado a PhiUSIIL (Prasad y Chandra, 2024): https://doi.org/10.1016/j.cose.2023.103545
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
- Artículo de PhreshPhish (Dalton et al., 2025): https://arxiv.org/abs/2507.10854
