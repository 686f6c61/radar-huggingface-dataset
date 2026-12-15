# RachelYANG/isom5160-group03-elc-phishing-detector

## Resumen

ELC Email Risk Analyzer es un clasificador binario de correo electrónico en inglés especializado en la detección de phishing. Se trata de un ajuste fino (fine-tuning) del modelo base Project-Bastion/phishing-email-classifier, desarrollado por el grupo académico ISOM5160 Group 03 de la Universidad (el autor del repositorio es RachelYANG). El modelo clasifica cada mensaje en dos clases: 0 para correo legítimo y 1 para phishing, devolviendo una puntuación de riesgo que un analista puede usar para priorizar la revisión manual.

El modelo se basa en una arquitectura RoBERTa con 82,1 millones de parámetros y está entrenado sobre el conjunto de datos público jhonrayo99/phishing-email-balanced-6000. El flujo de preprocesado normaliza espacios en blanco, enmascara patrones sensibles y trunca a 256 tokens por la derecha. El umbral operativo recomendado es una puntuación de phishing de 0,50 o superior.

Su relevancia radica en que demuestra un caso de uso realista de triaje automatizado de correo con métricas publicadas en un conjunto de test retenido (99,04 % de precisión y 98,26 % de recall de phishing) y en una verificación externa con datos de Phishing Pot y CSDMC2010 (95,42 % de precisión). Es un modelo pequeño, desplegable en CPU, con licencia Apache 2.0, pensado como componente de un prototipo académico de análisis de riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) |
| Parametros totales | 82.119.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado por la derecha) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Tarea | text-classification (binaria: 0 legitimo, 1 phishing) |
| Modelo base | Project-Bastion/phishing-email-classifier |
| Dataset de entrenamiento | jhonrayo99/phishing-email-balanced-6000 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa de 82,1 millones de parámetros ajustado para clasificación binaria de texto. Hereda los pesos preentrenados de Project-Bastion/phishing-email-classifier y se reentrena sobre la partición de entrenamiento de un conjunto de correos filtrado y equilibrado (jhonrayo99/phishing-email-balanced-6000). La partición del proyecto comprende 3.886 mensajes de entrenamiento, 833 de validación y 833 de test.

La selección de la época se guió por el macro-F1 de validación, eligiendo los pesos de la época 2. El pipeline de inferencia normaliza espacios en blanco, enmascara patrones sensibles antes de la tokenización y trunca a 256 tokens por la derecha. No se reporta el uso de RLHF, DPO ni técnicas de decodificación especulativa; es un ajuste supervisado estándar de clasificación. El repositorio incluye model.safetensors, config.json, tokenizer.json y tokenizer_config.json.

## Capacidades

- Clasificación binaria de correo electrónico en inglés: legítimo (clase 0) frente a phishing (clase 1).
- Devuelve una puntuación de riesgo continua que permite priorizar la revisión de mensajes por parte de un analista.
- Preprocesado integrado en el flujo de uso: normalización de espacios y enmascarado de patrones sensibles antes de la tokenización.
- Truncado controlado a 256 tokens por la derecha, adecuado para cuerpos de correo de longitud moderada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No tiene capacidades multimodales (visión, audio) ni de generación de texto libre.
- Capacidad multilingüe limitada al inglés; no se reporta soporte para otros idiomas.

## Casos de uso

- Triaje de bandeja de entrada en un SOC o equipo de seguridad: el modelo puntúa cada correo entrante y los mensajes con puntuación igual o superior a 0,50 se derivan a revisión humana, reduciendo el volumen de correos que un analista debe inspeccionar manualmente.
- Filtrado previo en pasarelas de correo: integrado como etapa de clasificación antes de la entrega, permite marcar mensajes sospechosos con una tasa de falsos positivos baja (0,23 % en test retenido), lo que minimiza la interrupción de correo legítimo.
- Priorización de alertas en colas de revisión: al devolver una puntuación continua, el modelo ordena los mensajes por riesgo y permite que los analistas atiendan primero los casos con mayor probabilidad de phishing.
- Prototipos académicos y de investigación en detección de phishing: el modelo y sus métricas publicadas sirven como línea base reproducible para comparar enfoques de clasificación de correo.
- Enriquecimiento de pipelines de análisis de correo: como componente de un sistema mayor que combine la puntuación de phishing con un modelo separado (por ejemplo, DeBERTa) para sugerir el tema de los mensajes marcados.
- Monitorización de campañas de concienciación: en ejercicios simulados internos, el modelo puede usarse para evaluar si los correos de prueba se detectan como amenazas, aunque con las cautelas de rendimiento descritas en limitaciones.
- Clasificación por lotes de corpus históricos: para auditar archivos de correo y localizar mensajes sospechosos que pudieron pasar desapercibidos, aprovechando el bajo coste de inferencia de un modelo de 82 M de parámetros.

## Benchmarks y rendimiento

Resultados offline reportados por el grupo ISOM5160 Group 03:

| Evaluación | Modelo | Accuracy | Recall de phishing | Tasa de falsos positivos |
|---|---|---:|---:|---:|
| Test retenido (833) | Modelo base (parent) | 97,72 % | 97,27 % | 1,86 % |
| Test retenido (833) | Época 2 (este modelo) | 99,04 % | 98,26 % | 0,23 % |
| Verificación externa (153) | Modelo base (parent) | 87,58 % | 92,45 % | 15,00 % |
| Verificación externa (153) | Época 2 (este modelo) | 95,42 % | 90,57 % | 2,00 % |

La verificación externa utilizó cuerpos enmascarados de Phishing Pot y CSDMC2010. El cribado asistido por IA retuvo 53 mensajes de phishing y 100 rutinarios sin confirmación humana. El detector falló en cinco mensajes de phishing y marcó dos mensajes rutinarios. Las diferencias de fuente y antigüedad de los datos pueden influir en las puntuaciones, y no se puede descartar exposición durante el entrenamiento upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (82 M de parámetros, unos 0,33 GB de pesos) y aproximadamente 0,2 GB en fp16; el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, y también en CPU con latencia aceptable para clasificación por lotes.
- Opciones de despliegue: transformers (biblioteca nativa), text-embeddings-inference (el repositorio está marcado como compatible con endpoints), y en general cualquier servidor de inferencia que soporte modelos de clasificación de texto de transformers. No se reporta soporte específico de vLLM, llama.cpp u Ollama, aunque al ser un encoder pequeño podría convertirse a formatos GGUF para despliegue en CPU.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ELC Email Risk Analyzer (este) | 82,1 M | 256 tokens | Clasificación phishing (en) | Apache 2.0 | Hugging Face |
| Project-Bastion/phishing-email-classifier | 82,1 M (base) | 256 tokens | Clasificación phishing (en) | Apache 2.0 | Hugging Face |
| Modelos DeBERTa para clasificación de texto | no disponible | no disponible | Clasificación de texto general | variable | Hugging Face |

El modelo base Project-Bastion/phishing-email-classifier es el antecesor directo y la comparación más relevante: este ajuste mejora la precisión en test retenido (99,04 % frente a 97,72 %) y reduce la tasa de falsos positivos en la verificación externa (2,00 % frente a 15,00 %), a costa de un ligero descenso en el recall de phishing en esa verificación externa (90,57 % frente a 92,45 %). No se dispone de datos de otros clasificadores de phishing comparables en la información proporcionada.

## Limitaciones y advertencias

- En un ejercicio empresarial sintético separado, el detector solo identificó 18 de 30 amenazas simuladas, lo que indica que el rendimiento puede degradarse en escenarios distintos a los datos de entrenamiento.
- Los resúmenes generados por empleados pueden comportarse de forma distinta a los mensajes originales; el modelo está entrenado sobre correos originales.
- Ninguna evaluación establece el rendimiento en el mundo real en la empresa caso de estudio (Estée Lauder Companies); los resultados son de un prototipo académico.
- Una puntuación baja no garantiza que un mensaje sea seguro: el modelo no puede autenticar remitentes ni inspeccionar adjuntos.
- Riesgo de alucinación no aplicable directamente por ser un clasificador, pero sí existe riesgo de clasificación errónea (falsos negativos y falsos positivos) con impacto operativo.
- No se puede descartar exposición de los datos de evaluación durante el entrenamiento upstream del modelo base.
- Limitación de idioma: solo inglés; no se reporta rendimiento en otros idiomas.
- Limitación de contexto: truncado a 256 tokens por la derecha, por lo que correos largos pueden perder información relevante al final del mensaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la atribución y licencia del modelo padre siguen siendo aplicables.
- Se recomienda mantener datos sensibles fuera de demos públicas y exigir revisión humana antes de tomar acciones basadas en la puntuación del modelo.
- El modelo es un derivado académico con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RachelYANG/isom5160-group03-elc-phishing-detector
- Modelo base: https://huggingface.co/Project-Bastion/phishing-email-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/jhonrayo99/phishing-email-balanced-6000
- Repositorio del modelo base (referencia de la model card): https://huggingface.co/Project-Bastion/phishing-email-classifier/tree/ebcdb86fe748841e7adf65e800acf36c8430ecb1
