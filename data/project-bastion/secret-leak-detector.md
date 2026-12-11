# Project-Bastion/secret-leak-detector

## Resumen

Secret-leak-detector es un modelo de token-classification basado en distilroberta-base (81,5 millones de parametros) desarrollado por Project-Bastion. Su funcion es detectar y marcar los tramos de caracteres que corresponden a credenciales (claves de API, tokens, contrasenas) en lineas de log, ficheros de configuracion, comandos de shell y fragmentos de codigo, de modo que puedan enmascararse antes de almacenar o compartir esos datos. El modelo esta pensado exclusivamente para uso defensivo.

El modelo se ha entrenado con datos 100% sinteticos: cadenas aleatorias con los formatos de clave de proveedores publicos, envueltas en lineas ficticias de log, configuracion y codigo generadas por un script propio. No se utilizaron credenciales reales ni corpus de terceros, lo que evita problemas de licencia pero limita la representatividad del entrenamiento respecto al codigo real.

Es relevante porque cubre una necesidad concreta en pipelines de observabilidad y seguridad: la redaccion automatica de secretos antes de que los logs salgan del perimetro. El autor lo posiciona explicitamente como un redactor de primera pasada, no como una garantia, y recomienda combinarlo con escaneres de regex y entropia como gitleaks. Se distribuye en safetensors y ONNX (fp32 e int8) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa destilado, base distilroberta-base) para token-classification |
| Parametros totales | 81.529.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card indica lineas de hasta ~190 tokens |
| Tipos de cuantizacion | fp32 (PyTorch y ONNX) e int8 (ONNX cuantizado) |
| Idiomas soportados | solo ingles/ASCII (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo RoBERTa destilado (distilroberta-base) adaptado a token-classification, es decir, etiqueta cada token con la probabilidad de formar parte de una credencial. El objetivo es la deteccion de spans a nivel de caracter, no la clasificacion de la linea completa. El repositorio ocupa 0,7 GB e incluye pesos en safetensors y exportaciones ONNX en fp32 e int8.

El entrenamiento se realizo integramente sobre datos sinteticos generados por un script (`gen.py`): cadenas aleatorias que imitan los formatos de clave de proveedores publicos, insertadas en lineas ficticias de log, configuracion y codigo. No se emplearon credenciales reales ni corpus de terceros, y la model card no detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplicables en un modelo de etiquetado). La innovacion principal es el enfoque de generacion controlada de datos para evitar dependencias de licencias de corpus de credenciales, a costa de una menor cobertura de formatos y contextos no vistos.

## Capacidades

- Deteccion y marcado de spans de credenciales (claves de API, tokens, contrasenas) en texto plano.
- Funciona sobre lineas de log, ficheros de configuracion, comandos de shell y fragmentos de codigo.
- Salida a nivel de token con agregacion de spans (`aggregation_strategy="simple"` en el pipeline de transformers).
- Exportacion ONNX fp32 e int8 para inferencia en navegador mediante transformers.js (`dtype: "q8"`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo de etiquetado puro.
- Capacidad multilingue limitada a ingles/ASCII.

## Casos de uso

- Redaccion de logs antes de su almacenamiento: el modelo marca los tramos de credenciales en cada linea para que un paso posterior los sustituya por placeholders, reduciendo la exposicion de secretos en sistemas de observabilidad.
- Saneado de ficheros de configuracion en repositorios: se puede ejecutar sobre `.env`, YAML o JSON antes de adjuntarlos a tickets o compartirlos con soporte, enmascarando contrasenas y claves.
- Preprocesado en pipelines de CI/CD: integrado como paso previo al envio de artefactos de build o logs de test a servicios externos, con un escaneo de regex/entropia como segunda capa.
- Revision de comandos de shell en herramientas de auditoria: detecta credenciales embebidas en lineas de historial o scripts antes de que se registren en sistemas de trazabilidad.
- Filtro en plataformas de soporte tecnico: enmascara secretos que los usuarios pegan accidentalmente en descripciones de incidencias o conversaciones.
- Demo interactiva en navegador: la version ONNX int8 (~83 MB) permite probar la deteccion en cliente sin enviar datos a un servidor, util para validacion rapida y formacion.
- Capa auxiliar en herramientas tipo gitleaks: complementa los patrones de regex con deteccion de contexto en campos con nombres de secreto, aunque el autor insiste en no usarlo como unico mecanismo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de test sinteticos generados por `gen.py` (micro P/R/F1 a nivel de caracter):

| Modelo | Proveedores y contextos vistos (P / R / F1) | Proveedores y contextos NO vistos (P / R / F1) |
|---|---|---|
| Este modelo | 1.000 / 1.000 / 1.000 | 0.995 / 0.990 / 0.992 |
| Baseline de regex simple (6 patrones de proveedor + "key-name = value") | 0.988 / 0.826 / 0.900 | 1.000 / 0.292 / 0.453 |

El conjunto no visto incluye GitLab, SendGrid, npm, Twilio, claves estilo OpenAI, Azure storage y contrasenas estilo palabra. El autor advierte que ambos conjuntos se generan con el mismo codigo y saturan, por lo que no miden la calidad en datos reales. En pruebas manuales (no benchmark) detecto correctamente `password=hunter2`, `db_password: Tr0ub4dor&3xyz`, una clave de acceso de AWS, una clave secreta de AWS (devuelta en 3 fragmentos por el caracter `/`) y un token de Slack; no marco correctamente (falso positivo evitado) un SHA de git, un UUID, `YOUR_API_KEY_HERE` ni IPs y puertos en lineas de fallo SSH. Fallo en un token `ghp_` dentro de una cabecera `Authorization: Bearer`. En la exportacion ONNX, los spans fp32 coincidieron con PyTorch en 126/126 lineas de test y los int8 en 123/126 (diferencias de unos caracteres en el final del span en 3 casos).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (~0,33 GB de pesos mas activaciones) y alrededor de 0,1 GB en int8; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de milisegundos por linea. Cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en todas las gamas, e incluso en entornos sin GPU.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime, transformers.js en navegador, endpoints de Hugging Face y servidores de inferencia compatibles con modelos de token-classification (por ejemplo, Text Embeddings Inference no aplica; se puede servir con un wrapper propio o con vLLM si se adapta, aunque no es el caso de uso habitual).
- Latencia y throughput: no se publican cifras concretas; por el tamano (82M) y la longitud de entrada (~190 tokens) se espera un throughput alto en CPU y muy alto en GPU, pero no hay datos medidos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Project-Bastion/secret-leak-detector | 81,5 M | ~190 tokens por linea | Token-classification sobre datos sinteticos | Apache 2.0 | Hugging Face, ONNX, demo |
| gitleaks (herramienta, no modelo) | no aplica | no aplica | Regex y entropia sobre repositorios | MIT | GitHub, CLI |
| Detectores de PII genericos (por ejemplo, modelos de token-classification para PII) | variable | variable | Etiquetado supervisado sobre corpus etiquetados | variable | Hugging Face |

No se dispone de datos publicados que permitan comparar directamente este modelo con alternativas neuronales de la misma tarea; la comparacion disponible en la model card es contra un baseline de regex simple, no contra gitleaks real.

## Limitaciones y advertencias

- Entrenamiento 100% sintetico: se esperan falsos negativos en formatos y contextos no vistos y falsos positivos en cadenas de alta entropia dentro de campos con nombre de secreto.
- Solo ingles/ASCII y lineas de hasta ~190 tokens; no cubre credenciales en otros idiomas ni lineas mas largas.
- No es una garantia de redaccion: el autor recomienda combinarlo con un escaner de regex y entropia como gitleaks.
- Fallo documentado: no detecta un token `ghp_` dentro de una cabecera `Authorization: Bearer`.
- Las credenciales que comparten linea con otra PII se delegan a otros modelos de PII de la misma cuenta, no a este.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de spans incorrectos que enmascaren texto legitimo o dejen pasar secretos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se declara de uso defensivo; no se debe emplear para extraer credenciales de terceros.
- No se han publicado resultados sobre datos reales; las metricas de la model card son optimistas por construccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/secret-leak-detector
- Demo en navegador: https://huggingface.co/spaces/Project-Bastion/secret-leak-detector-demo
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- gitleaks (herramienta recomendada como complemento): https://github.com/gitleaks/gitleaks
