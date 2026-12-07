# Project-Bastion/secret-leak-detector

## Resumen

secret-leak-detector es un modelo de clasificación de tokens (token classification) desarrollado por Project-Bastion, un proyecto orientado a herramientas defensivas de seguridad. Su función es marcar los tramos de caracteres correspondientes a credenciales —claves de API, tokens y contraseñas— dentro de líneas de log, ficheros de configuración, comandos de shell y fragmentos de código, de modo que puedan enmascararse antes de compartir o almacenar esos textos. Se distribuye con licencia Apache 2.0 y un tamaño de repositorio de 0,3 GB.

Técnicamente es un fine-tuning de distilroberta-base, un transformer encoder de tipo RoBERTa destilado con 81.529.346 parámetros totales. Al ser un modelo exclusivamente de codificación y etiquetado de secuencias, no genera texto ni razona: recibe una línea y devuelve etiquetas BIO sobre sus tokens. Está pensado como primer paso de redacción automática (redactor de primera pasada), no como garantía.

Su relevancia práctica radica en el enfoque de entrenamiento: se ha entrenado con datos 100 % sintéticos generados por el propio autor (`gen.py`), sin credenciales reales ni corpus de terceros, lo que evita problemas de licencia de los corpus públicos de credenciales. El autor advierte explícitamente que debe combinarse con un escáner de regex/entropía como gitleaks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa destilado, fine-tuning de distilroberta-base) |
| Parametros totales | 81.529.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta ~190 tokens por línea (límite operativo indicado por el autor) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según el repo) |
| Idiomas soportados | inglés/ASCII únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de distilroberta-base para token classification, con cabecera de etiquetado a nivel de token (esquema BIO) y pipeline `token-classification`. La tarea es la detección de spans de caracteres correspondientes a credenciales, por lo que la salida son etiquetas por token que deben agregarse (`aggregation_strategy="simple"`) y fusionarse entre spans adyacentes antes de aplicar el enmascarado, ya que un mismo secreto puede quedar fragmentado en subpalabras.

El entrenamiento se realizó íntegramente sobre datos sintéticos: cadenas aleatorias con formatos de claves de proveedores públicos, envueltas en líneas ficticias de log, configuración y código generadas por `gen.py`. No se usaron credenciales reales ni corpus de terceros. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo encoder de etiquetado). Tampoco se detalla ninguna innovación arquitectónica más allá del fine-tuning estándar.

## Capacidades

- Detección y marcado de spans de credenciales (claves de API, tokens, contraseñas) en texto plano.
- Funciona sobre líneas de log, ficheros de configuración, comandos de shell y fragmentos de código.
- Reconoce formatos de proveedores públicos vistos en entrenamiento y generaliza parcialmente a proveedores no vistos (GitLab, SendGrid, npm, Twilio, OpenAI-style, Azure storage, contraseñas tipo palabra).
- Salida compatible con el pipeline `token-classification` de transformers y con `aggregation_strategy="simple"`.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni generación de texto.
- No soporta visión ni audio.
- Capacidad multilingüe: no; solo inglés/ASCII.

## Casos de uso

- Redacción de logs antes de compartirlos: el modelo marca los tramos de credenciales en líneas de log para enmascararlos antes de enviar trazas a soporte, a un ticket o a un servicio externo. Adecuado por su entrenamiento específico en líneas de log sintéticas.
- Pre-commit hook o CI/CD: integrado como paso previo a un escáner de entropía, detecta credenciales en diffs de configuración y código antes de que se confirmen en el repositorio.
- Sanitización de ficheros de configuración: procesa `.env`, YAML y similares para localizar valores sensibles en campos con nombres como `password`, `db_password` o `api_key`.
- Análisis de comandos de shell en telemetría: detecta tokens embebidos en líneas de comandos capturadas por herramientas de auditoría o EDR antes de almacenarlas.
- Capa complementaria a gitleaks: al devolver spans a nivel de carácter, permite enmascarar solo la parte sensible de una línea en lugar de descartar la línea completa, reduciendo la pérdida de contexto en la revisión.
- Filtrado previo en pipelines de ingesta de datos: marca credenciales en corpus de texto recopilados antes de usarlos para análisis o entrenamiento, como primera barrera junto a un escáner de regex/entropía.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos de test sintéticos generados por `gen.py` (micro P/R/F1 a nivel de carácter):

| Modelo | Proveedores y contextos vistos (P / R / F1) | Proveedores y contextos NO vistos (P / R / F1) |
|---|---|---|
| este modelo | 1.000 / 1.000 / 1.000 | .995 / .990 / .992 |
| baseline regex simple (6 patrones de proveedor + "key-name = value") | .988 / .826 / .900 | 1.000 / .292 / .453 |

El autor advierte que el baseline regex es deliberadamente pequeño (no es gitleaks) y que el conjunto no visto se genera con el mismo código, por lo que las cifras son optimistas respecto a datos reales; ambos conjuntos saturan y no miden la calidad en producción. En pruebas manuales (no benchmark) el modelo detectó `password=hunter2`, `db_password: Tr0ub4dor&3xyz`, `s3cr3t!` entrecomillado, líneas de access key y secret key de AWS (esta última devuelta en 3 fragmentos por el `/`) y un token de Slack; no marcó correctamente (falso negativo) un token `ghp_` dentro de una cabecera `Authorization: Bearer`. No hay benchmarks sobre código real.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 81,5 M de parámetros; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí (RTX 3060, RTX 4090, GTX 1660 y similares), e incluso en CPU.
- Opciones de despliegue: pipeline `token-classification` de transformers, Hugging Face Inference Endpoints (tag `endpoints_compatible`), TGI y ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplicables a un encoder de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| secret-leak-detector | 81,5 M | ~190 tokens/línea | Token classification de credenciales | Apache 2.0 | Hugging Face |
| gitleaks (reglas regex/entropía) | no aplica | no aplica | Detección de secretos por patrones | MIT (herramienta) | Repositorio público |
| detect-secrets (Yelp) | no aplica | no aplica | Detección de secretos por plugins | Apache 2.0 (herramienta) | Repositorio público |
| distilroberta-base (modelo base) | 82 M | 512 tokens | Masked LM genérico | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de otros modelos neuronales comparables de detección de credenciales; la comparación natural es contra escáneres basados en regex/entropía, que el propio autor recomienda usar en combinación.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: se esperan falsos negativos en formatos y contextos no familiares y falsos positivos en cadenas de alta entropía dentro de campos con nombres de secreto.
- No existe benchmark sobre código real: los corpus públicos de credenciales tienen licencias por fichero y no se usaron, por lo que la calidad en producción no está medida.
- Solo inglés/ASCII y líneas de hasta ~190 tokens; textos más largos deben dividirse.
- Las credenciales en la misma línea que otros datos personales (PII) no las cubre este modelo, sino los modelos de PII de la misma cuenta.
- Un secreto puede fragmentarse en varias subpalabras: es necesario fusionar spans adyacentes antes de enmascarar.
- Falso negativo documentado: token `ghp_` dentro de una cabecera `Authorization: Bearer`.
- Debe usarse como redactor de primera pasada y combinarse siempre con un escáner de regex/entropía como gitleaks; no es una garantía.
- Uso defensivo únicamente, según indica el autor.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/secret-leak-detector
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- gitleaks (escáner recomendado por el autor): https://github.com/gitleaks/gitleaks
- detect-secrets (alternativa basada en plugins): https://github.com/Yelp/detect-secrets
