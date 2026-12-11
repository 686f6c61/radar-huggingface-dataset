# xxhama/roberta-base-phishing

## Resumen

roberta-base-phishing es un modelo de clasificación de texto derivado de FacebookAI/roberta-base, ajustado por el usuario xxhama para etiquetar correos electrónicos en tres categorías: `legitimate`, `spam` y `phishing`. Su propósito es servir como herramienta de triaje que ordene el correo entrante para revisión humana, no como mecanismo de bloqueo automático. El modelo aborda un problema clásico de seguridad del correo electrónico: la detección de mensajes fraudulentos que intentan robar credenciales, suplantar identidades o inducir pagos.

Con 124,6 millones de parámetros y una ventana de 512 tokens, se trata de un modelo encoder compacto, adecuado para despliegues de bajo coste y alto volumen. Su relevancia actual radica en que combina datos públicos clásicos de phishing (Enron, SpamAssassin, CEAS 2008, corpus Nazario) con correo generado sintéticamente mediante Qwen2.5-7B-Instruct, lo que busca mejorar la detección de phishing moderno, un dominio donde los modelos entrenados solo con corpus antiguos pierden eficacia.

El autor reporta una tasa de detección global del 89,1% sobre 716 correos de phishing reales y sintéticos, con una tasa de falsos positivos del 3,6% sobre correo legítimo de estilo empresarial. La licencia MIT facilita su integración en productos comerciales, aunque el propio autor advierte que no sustituye controles de autenticación como SPF, DKIM o DMARC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) |
| Parametros totales | 124.647.939 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (solo se leen los primeros 512) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (principal); otros idiomas probados solo con 24 correos |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un RoBERTa base fine-tuneado para clasificación de secuencias. RoBERTa es un transformer encoder con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, preentrenado con objetivos de masked language modeling sobre grandes corpus en inglés. En este ajuste se añade una cabeza de clasificación sobre el token `[CLS]` para producir tres etiquetas. El input esperado es el asunto del correo, una línea en blanco y el cuerpo en texto plano, sin cabeceras y sin HTML.

El entrenamiento utilizó aproximadamente 62.000 filas durante 3 épocas, con learning rate 2e-5, batch size 32 y longitud máxima de 512 tokens. La composición del dataset incluye Enron, SpamAssassin, CEAS 2008, correo de fraude nigeriano del repositorio Phishing Email Curated Datasets (Champa, Rabbi y Zibran, CC-BY-4.0), el corpus Nazario hasta 2024, el archivo de spam de untroubled.org (mayo a octubre de 2026, etiquetado automáticamente por rondas anteriores del modelo), listas de correo públicas de Apache y unos 31.000 correos generados por Qwen2.5-7B-Instruct. No se documenta uso de RLHF ni DPO; es un ajuste supervisado convencional. Se eliminaron copias cercanas del conjunto de entrenamiento y se reservó el correo Nazario de 2025 para prueba.

## Capacidades

- Clasificación de texto en tres clases: `legitimate`, `spam` y `phishing`.
- Detección de robo de credenciales, facturas y pagos falsos, suplantación de jefes y fraude de anticipo.
- Distinción entre spam genérico (correo masivo no deseado) y phishing (intento de engaño con credenciales o dinero).
- Procesamiento de asunto y cuerpo de correo en texto plano, hasta 512 tokens.
- Integración con la librería transformers mediante `pipeline("text-classification")`.
- Compatibilidad con Elasticsearch mediante Eland (importación como modelo de clasificación de texto).
- Soporte de text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de correo entrante en pasarelas de correo: el modelo puntúa cada mensaje y los que superan un umbral configurable se enrutan a una cola de revisión humana o a cuarentena, reduciendo la carga del equipo de seguridad.
- Filtro de segunda opinión tras los controles de autenticación: se aplica a mensajes que ya pasaron SPF, DKIM y DMARC, para detectar engaños de contenido (cambio de nómina, solicitud de formularios W-2) que la autenticación no cubre.
- Enriquecimiento en Elasticsearch: usando la importación con Eland, se puede indexar la puntuación de phishing junto a cada correo y construir paneles de búsqueda y alertas sobre correos sospechosos.
- Detección de fraude de pago y facturas falsas: el modelo identifica correos que simulan facturas o instrucciones de pago, útiles en departamentos de cuentas a pagar para marcar mensajes que requieren verificación por canal alternativo.
- Análisis forense y de incidentes: al clasificar lotes de correos históricos, permite reconstruir campañas de phishing y priorizar la investigación de mensajes con alta puntuación.
- Moderación de listas de correo y boletines: separa correo legítimo de listas de distribución del spam masivo, ayudando a mantener la deliverability y a detectar suscripciones fraudulentas.
- Prototipado rápido en investigación de seguridad: su tamaño compacto y licencia MIT permiten desplegarlo en entornos de laboratorio para experimentar con umbrales y comparar con otros clasificadores sin coste de licencia.

## Benchmarks y rendimiento

Resultados reportados por el autor usando la etiqueta de mayor puntuación:

| Prueba | Correos | Etiquetados como phishing |
|---|---|---|
| Phishing real de phishing_pot | 150 | 129 (86%) |
| Phishing real de 2025 (Nazario) | 422 | 398 (94%) |
| Phishing moderno escrito a mano | 100 | 78 (78%) |
| Fraude de nómina, impuestos, inicio de sesión y otros, escrito a mano | 44 | 33 (75%) |
| Todos los phishing | 716 | 638 (89,1%) |
| Correo legítimo de estilo empresarial escrito a mano (menos es mejor) | 252 | 9 (3,6%) |
| Todo el correo legítimo, incluido correo público antiguo y listas (menos es mejor) | 1.027 | 9 (0,9%) |

Con un umbral ajustado para marcar el 5% de 200 correos legítimos (puntuación de phishing superior a 0,007), el modelo capturó el 93% de phishing_pot, el 96% del conjunto de 2025 y el 85% del conjunto moderno. Dos modelos públicos de phishing, evaluados en las mismas pruebas y con el mismo 5%, capturaron el 61% y el 38% de phishing_pot. El autor advierte que el umbral se fijó sobre los mismos correos con los que se midió, por lo que debe recalibrarse con correo propio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (124,6 M de parámetros), menos de 0,3 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El modelo cabe holgadamente en GPUs de 4 GB o incluso en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (pipeline), text-embeddings-inference, Elasticsearch con Eland, y exportación a ONNX si se desea. No se documenta soporte explícito de vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xxhama/roberta-base-phishing | 124,6 M | 512 tokens | Clasificación phishing/spam/legítimo | MIT | Hugging Face |
| Modelos públicos de phishing comparados por el autor (sin identificar) | No disponible | No disponible | Clasificación de phishing | No disponible | No disponible |
| FacebookAI/roberta-base (base) | 124,6 M | 512 tokens | Masked LM / base para fine-tuning | MIT | Hugging Face |

El autor menciona dos modelos públicos de phishing que, con el mismo umbral del 5%, capturaron el 61% y el 38% de phishing_pot, frente al 93% de este modelo, pero no proporciona sus identificadores ni sus especificaciones, por lo que la comparación detallada no está disponible.

## Limitaciones y advertencias

- El modelo falla con solicitudes educadas que parecen trabajo normal, como un cambio de depósito directo o una petición de formularios W-2, y con actualizaciones falsas de software o carteras de criptomonedas.
- No analiza la dirección del remitente ni los adjuntos, ni comprueba el destino de los enlaces; debe combinarse con SPF, DKIM, DMARC y detección de dominios similares.
- El spam tiene poca validación independiente: la prueba de spam proviene del mismo archivo que parte del correo de entrenamiento, aunque de meses posteriores.
- Está orientado principalmente al inglés; otros idiomas solo se probaron con 24 correos.
- Los conjuntos de prueba escritos a mano comparten autor con los prompts que generaron el correo de entrenamiento escrito por IA, y se usaron para comparar tres rondas del modelo, por lo que se esperan puntuaciones inferiores en correo real propio.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea: el autor estima que se pierde aproximadamente 1 de cada 5 correos de phishing modernos y se marcan erróneamente alrededor del 4% del correo empresarial.
- El umbral recomendado (0,007 para un 5% de falsos positivos) se calibró sobre los mismos datos de evaluación, por lo que debe ajustarse con correo propio antes de producción.
- No debe usarse para bloquear o eliminar correo automáticamente; el autor lo define explícitamente como ayuda de triaje.
- La importación en Elasticsearch con Eland se verificó en modo offline, pero el modelo no se ha ejecutado aún en un clúster real.
- El repositorio no incluye correos; los derechos de autor de los mensajes originales siguen siendo de sus remitentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxhama/roberta-base-phishing
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Corpus phishing_pot: https://github.com/rf-peixoto/phishing_pot
- Corpus Nazario: https://monkey.org/~jose/phishing/
- Phishing Email Curated Datasets (Zenodo): https://zenodo.org/records/8339691
- Archivo de spam de untroubled.org: https://untroubled.org/spam/
- Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
