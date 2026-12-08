# ufakai/ufakzeka-karar

## Resumen

ufakzeka-karar es un modelo de clasificación de texto en turco desarrollado por ufak AI, disenado no para generar texto sino para responder preguntas tipadas sobre un documento: eleccion entre opciones, nivel en una escala ordenada o respuesta si/no. Para cada opcion devuelve una probabilidad calibrada mediante temperature scaling sobre datos de validacion, junto con un error esperado que el llamante puede usar como senal de "no estoy seguro". Cada pregunta de hasta diez opciones se resuelve en un unico forward pass en CPU, sin generacion autoregresiva.

El modelo tiene 182.494.466 parametros totales (151.037.186 sin la matriz de embeddings de 31.457.280 parametros) y se construye sobre el backbone propio del laboratorio, ufakzeka-1-base, afinado para la tarea. Su relevancia actual reside en el enfoque: prediccion selectiva y calibracion explicita en lugar de generacion, lo que permite integrarlo como componente de enrutamiento y triaje en pipelines donde la latencia y el coste por consulta importan.

En HakemBench v1.0, el benchmark de decisiones en turco del propio laboratorio, ocupa la septima posicion de 16 filas del tablero publico con un compuesto de 0.660 (IC del 95 %: 0.642 a 0.677). El autor advierte explicitamente de que las cifras no son ciegas y de que varias pistas del benchmark estan moldeadas por la lectura de resultados de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder sobre backbone ufakzeka-1-base (clasificacion con cabeza de decision tipada) |
| Parametros totales | 182.494.466 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ufakzeka-1-base, el backbone propio del laboratorio, y se afina como clasificador de decisiones tipadas. La entrada es un texto en turco junto con una pregunta que admite hasta diez opciones; la salida es una distribucion de probabilidad sobre las opciones, una por forward pass en CPU, sin decodificacion generativa. Las probabilidades se escalan por temperatura ajustada sobre datos de validacion, y se anade una estimacion de error esperado por respuesta como senal de abstención.

El entrenamiento combina multiples datasets en turco: deteccion de noticias falsas (ogozcelik/turkish-fake-news-detection), preguntas de opcion multiple (clips/mqa), decisiones del Tribunal Constitucional turco (icgcihan/Turkish_Constutional_Court_Decisions), varios conjuntos de inyeccion de prompt y guardrails (3nesdeniz/turkish-prompt-injection-1k, 3nesdeniz/turkish-conversation-prompt-injection, 3nesdeniz/guardrail-hard-negatives, beratcmn/turkish-prompt-injections), FAQ y recuperacion (PaDaS-Lab/webfaq, PaDaS-Lab/webfaq-retrieval), el corpus multilingue MASSIVE (AmazonScience/massive) y OffensEval 2020 en turco (coltekin/offenseval2020_tr). El numero de tokens de entrenamiento no se detalla en la informacion disponible.

El autor documenta un protocolo de tres ejecuciones sobre HakemBench: la segunda run incorporo datos dirigidos a los errores de la primera en guardrails, moderacion y atencion al cliente, y la run publicada se entreno despues de leer los resultados de guardrail de la segunda sobre el test completo, bajo un protocolo fijado por escrito antes de disponer de datos, codigo o ejecuciones. Esta es una innovacion metodologica relevante pero tambien una fuente de sesgo optimista en las cifras publicadas.

## Capacidades

- Clasificacion de texto en turco con salida de probabilidad calibrada por opcion.
- Decision tipada: eleccion entre opciones, nivel en escala ordenada y respuesta si/no.
- Prediccion selectiva: error esperado por respuesta como senal de "no estoy seguro".
- Triaje de verificacion de hechos (fact-check) sobre afirmaciones en turco.
- Enrutamiento legal hacia categorias de decision.
- Deteccion de inyeccion de prompt y clasificacion de guardrails.
- Moderacion de contenido y deteccion de spam y phishing.
- Clasificacion en atencion al cliente (intenciones y categorias de soporte).
- Inferencia en CPU sin generacion, con hasta diez opciones por forward pass.
- No soporta tool calling, agentes, vision ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Triaje de verificacion de hechos: dado un titular o afirmacion en turco, el modelo devuelve la probabilidad de cada categoria de verificacion; su eje selectivo (0.848) permite derivar a revision humana los casos con error esperado alto. En el benchmark obtiene 0.640 de accuracy y 0.437 de macro F1 en esta pista, por lo que conviene usarlo como primera etapa y no como decision final.
- Enrutamiento legal: clasificar consultas o documentos hacia areas del derecho o tipos de decision, usando la pista hukuk (0.782 de accuracy, 0.754 de macro F1) como referencia de rendimiento en produccion.
- Guardrails de entrada: detectar intentos de inyeccion de prompt y peticiones maliciosas en aplicaciones conversacionales en turco. La pista guvenlik reporta 0.770 de accuracy y 0.764 de macro F1, pero el autor advierte que un 12 % de las respuestas con confianza igual o superior a 0.99 en guardrails son erroneas, de modo que no debe ser el unico filtro.
- Moderacion de contenido en comunidades turcoparlantes: la pista moderasyon alcanza 0.952 de accuracy y 0.951 de macro F1, aunque la cifra esta marcada como moldeada por la lectura de resultados de test; util para prefiltrar comentarios antes de revision humana.
- Deteccion de spam y phishing en correo o mensajeria: con 0.806 de accuracy y 0.746 de macro F1, adecuado para clasificar mensajes entrantes en categorias de riesgo y escalar los dudosos.
- Enrutamiento de tickets de atencion al cliente: asignar cada consulta a un departamento o intencion; la pista sss solo alcanza 0.569 de accuracy y 0.479 de macro F1, y casi ninguna respuesta llega a 0.90 de confianza, por lo que debe combinarse con reglas o un modelo mayor.
- Clasificacion de preguntas de opcion multiple en turco para evaluacion educativa: la pista egitim reporta 0.787 de accuracy y 0.802 de macro F1, util para preetiquetar bancos de preguntas.
- Filtro de baja latencia en CPU dentro de un pipeline mayor: al resolver cada pregunta en un unico forward pass sin generacion, sirve como primera etapa barata que descarta casos claros antes de invocar un modelo generativo.

## Benchmarks y rendimiento

Resultados declarados por el autor en HakemBench v1.0, conjunto abierto, split test. Ninguna metrica esta verificada de forma independiente.

| Pista | Accuracy | Macro F1 |
|---|---|---|
| dogrulama (verificacion de hechos) | 0.640 | 0.437 |
| egitim (educacion) | 0.787 | 0.802 |
| guvenlik (guardrails) | 0.770 | 0.764 |
| hukuk (enrutamiento legal) | 0.782 | 0.754 |
| moderasyon (moderacion) | 0.952 | 0.951 |
| spam (spam y phishing) | 0.806 | 0.746 |
| sss (atencion al cliente) | 0.569 | 0.479 |

| Metrica agregada | Valor |
|---|---|
| Compuesto (media geometrica de calidad de decision, calibracion y selectivo) | 0.660 (IC 95 %: 0.642-0.677) |
| Eje de calidad de decision (macro F1 medio entre pistas) | 0.705 |
| Eje de calibracion (1 menos Brier normalizado) | 0.482 |
| Eje selectivo (1 menos AUGRC normalizado) | 0.848 |
| Compuesto restringido a las otras cuatro pistas | 0.678 |

Posicion en el tablero publico: 7 de 16 filas con el compuesto completo y 6 de 16 con el compuesto restringido. Por encima quedan tres modelos de chat alojados (Gemini 3.8 Flash, GPT-5.6 Sol, GLM 5.3), la API de decision Jev 1.13 y ambos modelos Kev.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 182,5 M de parametros en fp32 el peso ronda los 0,73 GB, y en fp16 unos 0,37 GB, mas activaciones.
- GPU recomendadas: el modelo esta pensado para CPU; cualquier GPU consumer reciente (RTX 3060 en adelante) lo ejecuta con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; tambien en CPU sin GPU.
- Opciones de despliegue: al ser un modelo de transformers con pesos safetensors, es desplegable con la libreria transformers, con Text Embeddings Inference o con un servidor HTTP propio; no se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el autor solo indica que cada pregunta se resuelve en un unico forward pass en CPU.

## Comparativa con modelos similares

No se dispone de datos tecnicos de los modelos comparables citados en el tablero (Gemini 3.8 Flash, GPT-5.6 Sol, GLM 5.3, Jev 1.13 y los modelos Kev) mas alla de su posicion relativa en HakemBench, por lo que la comparacion se limita a esa clasificacion.

| Modelo | Tipo | Posicion en HakemBench | Licencia | Disponibilidad |
|---|---|---|---|---|
| ufakzeka-karar | Clasificador turco de decisiones tipadas | 7 de 16 (compuesto 0.660) | Apache-2.0 | Pesos abiertos en Hugging Face |
| Gemini 3.8 Flash | Modelo de chat alojado | Por encima de ufakzeka-karar | Propietaria | Solo API |
| GPT-5.6 Sol | Modelo de chat alojado | Por encima de ufakzeka-karar | Propietaria | Solo API |
| GLM 5.3 | Modelo de chat alojado | Por encima de ufakzeka-karar | No disponible | No disponible |
| Jev 1.13 | API de decision | Por encima de ufakzeka-karar | Propietaria | Solo API |
| Kev (ambos modelos) | No disponible | Por encima de ufakzeka-karar | No disponible | No disponible |

## Limitaciones y advertencias

- Las cifras de HakemBench no son ciegas: la run publicada se entreno tras leer los resultados de guardrail de la run anterior sobre el test completo, y las pistas guvenlik, moderasyon y sss llevan la marca de "moldeadas por la lectura de resultados de test".
- En 209 preguntas (181 de tribunales y 28 de guardrails de origen) el modelo no es zero-shot: entreno con los splits de train de sus datasets de origen, mientras que los modelos comparados responden zero-shot.
- La calibracion empeora con temperature scaling en preguntas de soporte no vistas (de 0.036 a 0.064), y en HakemBench el modelo es algo sobreconfiado.
- La senal de "no estoy seguro" falla en guardrails: de las respuestas con confianza igual o superior a 0.99, un 12 % son erroneas; en atencion al cliente casi ninguna respuesta alcanza 0.90 de confianza.
- Rendimiento bajo en verificacion de hechos (macro F1 de 0.437) y en atencion al cliente (macro F1 de 0.479): no apto como decision final en esas pistas.
- Solo soporta turco; cualquier uso en otro idioma queda fuera de su ambito declarado.
- No es un modelo generativo: no hace tool calling, razonamiento multi-paso ni generacion de texto.
- Licencia Apache-2.0, permisiva para uso comercial, pero el autor recomienda leer resultados y limitaciones antes de usarlo en produccion.
- Riesgo de alucinacion no aplica en sentido estricto al no generar texto, pero si el riesgo de clasificaciones erroneas con alta confianza, especialmente en guardrails.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufakai/ufakzeka-karar
- Modelo base: https://huggingface.co/ufakai/ufakzeka-1-base
- Benchmark HakemBench: https://huggingface.co/datasets/ufakai/HakemBench
- Demo: https://karar.ufakzeka.com/en
- Codigo: https://github.com/ufakai/ufakzeka-karar
- Paper: https://arxiv.org/abs/2610.06744
- Write-up: https://ufakai.com/research/ufakzeka-karar
