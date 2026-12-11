# Shawnyxb/hsbc-uk-sms-triage-risk

## Resumen

hsbc-uk-sms-triage-risk es un checkpoint de clasificacion de texto desarrollado por el usuario Shawnyxb como parte de un trabajo academico (coursework) que simula un caso de uso de triaje de fraude por SMS para HSBC UK. El modelo se presenta como una herramienta de apoyo a la revision humana: no toma decisiones autonomas, sino que asigna puntuaciones de prioridad para ordenar la cola de revision de analistas de fraude. Se trata de un fine-tune del checkpoint MoritzLaurer/xtremedistil-l6-h256-mnli-fever-anli-ling-binary, un MiniLM destilado de tipo BERT orientado a inferencia de lenguaje natural (NLI) y clasificacion zero-shot.

El modelo tiene 12.750.594 parametros y un tamano de repositorio de 0,1 GB, lo que lo situa en la categoria de modelos encoder muy ligeros, aptos para inferencia en CPU o GPU de gama baja con latencia minima. Su pipeline declarado es zero-shot-classification, aunque el entrenamiento se realizo sobre pares de SMS en ingles y plantillas de hipotesis de etiqueta, con una unica capa encoder final y la cabeza NLI ajustadas.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y con advertencias explicitas del autor sobre la falta de validacion por parte del banco o de clientes. Es util como referencia de como se aborda un problema de triaje de phishing SMS con modelos encoder pequenos y clasificacion zero-shot, pero no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (MiniLM destilado, xtremedistil-l6-h256) con cabeza NLI |
| Parametros totales | 12.750.594 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base xtremedistil-l6-h256 usa 256 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | MoritzLaurer/xtremedistil-l6-h256-mnli-fever-anli-ling-binary |
| Pipeline declarado | zero-shot-classification |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte del checkpoint xtremedistil-l6-h256 de MoritzLaurer, un encoder BERT destilado de 6 capas y dimension oculta 256, preentrenado para NLI sobre los datasets MNLI, FEVER, ANLI y LingNLI en modo binario. Sobre esa base, el autor ajusto la ultima capa del encoder y la cabeza NLI utilizando pares de SMS en ingles y plantillas de hipotesis de etiqueta. El pipeline declarado es zero-shot-classification, aunque el ajuste se realizo con un orden de etiquetas y una plantilla concretos definidos en el fichero `triage.py`, junto con un umbral de decision guardado.

Los datos de entrenamiento provienen del dataset publico de SMS de Mishra y Soni (2022), con DOI 10.17632/f45bkkt8pr.1, que emplea tres etiquetas de origen. El autor no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un encoder de clasificacion). La innovacion tecnica destacable es el uso de clasificacion zero-shot mediante hipotesis NLI para un problema de triaje de fraude, con un umbral de decision calibrado sobre una particion repetida de 849 mensajes. El autor advierte que la aplicacion requiere una segunda etapa adicional no descrita en la model card.

## Capacidades

- Clasificacion de texto en ingles mediante zero-shot-classification con plantillas de hipotesis de etiqueta.
- Asignacion de puntuaciones de prioridad para triaje de phishing en SMS, orientada a ordenar colas de revision humana.
- Deteccion de mensajes fraudulentos: en la particion repetida de 849 mensajes, el umbral revisado detecta 55 de 61 mensajes de phishing y marca 9 de 723 mensajes normales.
- Capacidad de routage por prioridad: en una cohorte separada de 91 informes etiquetados como HSBC UK, genero 55 rutas prioritarias.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (tag `en`).
- Capacidades especiales: no dispone de modo thinking, vision ni audio.

## Casos de uso

- Triaje de colas de fraude en banca: el modelo puntua SMS entrantes y ordena la cola de revision de analistas, de modo que los mensajes con mayor probabilidad de phishing se revisan primero. Es adecuado por su bajo coste computacional y su naturaleza de apoyo a la decision humana.
- Filtrado previo en pipelines de atencion al cliente: como primera etapa de un sistema de dos fases, el modelo descarta o prioriza mensajes antes de pasarlos a un clasificador o analista mas costoso.
- Investigacion academica sobre clasificacion zero-shot: sirve como referencia reproducible para experimentos con encoders destilados y plantillas NLI en dominios de seguridad.
- Prototipado rapido de deteccion de phishing SMS: al ocupar 0,1 GB y requerir pocos recursos, permite desplegar un prototipo en CPU para validar la viabilidad de un enfoque antes de invertir en un modelo mayor.
- Etiquetado asistido de datasets: el modelo puede pre-etiquetar mensajes SMS con puntuaciones de riesgo para que anotadores humanos revisen y corrijan, acelerando la construccion de corpus.
- Educacion y formacion en ciberseguridad: permite demostrar en entornos controlados como un encoder pequeno puede separar mensajes fraudulentos de mensajes normales con un umbral calibrado.
- Auditoria de umbrales en sistemas de triaje: el checkpoint y el umbral guardado permiten estudiar el compromiso entre sensibilidad y falsos positivos en la deteccion de phishing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas sobre sus propias particiones:

| Metrica | Valor |
|---|---|
| Mensajes de phishing detectados (particion repetida de 849) | 55 de 61 |
| Mensajes normales marcados (particion repetida de 849) | 9 de 723 |
| Rutas prioritarias en cohorte HSBC UK (91 informes) | 55 |

No se dispone de comparacion con modelos similares en terminos de benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (12,75 M de parametros); aproximadamente 0,1-0,3 GB en FP16 o cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3050, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (pipeline zero-shot-classification), endpoints compatibles (tag `endpoints_compatible`); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos en CPU y sub-milisegundo en GPU, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shawnyxb/hsbc-uk-sms-triage-risk | 12,75 M | no disponible | no disponible | Hugging Face (0 descargas) |
| MoritzLaurer/xtremedistil-l6-h256-mnli-fever-anli-ling-binary | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |
| Modelos BERT-base de clasificacion zero-shot | ~110 M | 512 tokens tipicamente | variable | Hugging Face |

La comparativa se limita al modelo base y a la categoria generica de encoders BERT; no se dispone de datos de rendimiento comparables para establecer una comparacion cuantitativa con alternativas de la misma tarea.

## Limitaciones y advertencias

- El autor advierte explicitamente que ni el banco ni los clientes han validado las salidas del modelo; es un artefacto de coursework, no un sistema certificado.
- Los datos de entrenamiento son ejemplos de investigacion publicos; no representan necesariamente la distribucion real de SMS fraudulentos en produccion.
- El modelo solo soporta ingles; no se ha validado para otros idiomas.
- Riesgo de alucinacion y de falsos positivos: en la particion reportada, 9 de 723 mensajes normales se marcaron como prioritarios, lo que en produccion podria generar carga innecesaria de revision.
- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier uso productivo.
- El modelo requiere una segunda etapa de la aplicacion no descrita en la model card, por lo que su uso aislado no reproduce el sistema completo.
- Depende de un orden de etiquetas y una plantilla concretos definidos en `triage.py` y de un umbral de decision guardado; alterar estos elementos invalida las metricas reportadas.
- No se dispone de informacion sobre sesgos demograficos, geograficos o de otro tipo; dado el dominio bancario, cualquier despliegue requeriria una evaluacion de equidad.
- No debe usarse para decisiones automatizadas de fraude sin supervision de analistas; el propio autor lo plantea como herramienta de ordenacion de colas con oversight humano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shawnyxb/hsbc-uk-sms-triage-risk
- Modelo base: https://huggingface.co/MoritzLaurer/xtremedistil-l6-h256-mnli-fever-anli-ling-binary
- Dataset de SMS de Mishra y Soni (2022): https://data.mendeley.com/datasets/f45bkkt8pr/1
- DOI del dataset: 10.17632/f45bkkt8pr.1
