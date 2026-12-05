# Project-Bastion/log-pii-redactor

## Resumen

log-pii-redactor es un modelo de clasificación de tokens (token classification) especializado en detectar y enmascarar datos personales y secretos dentro de líneas de log. Lo desarrolla Project-Bastion y se construye sobre distilroberta-base, con 81.542.419 parámetros totales (aproximadamente 82 millones). El problema que resuelve es concreto: compartir o almacenar logs (tickets de soporte, exportaciones de SIEM, análisis de logs con LLM) sin filtrar IPs, usuarios, correos, hostnames, teléfonos, claves de API, tokens, JWTs, tarjetas, MACs o SSN. A diferencia de una expresión regular, el modelo lee usuarios y hostnames en contexto a través de layouts syslog, Apache, Java y JSON de eventos de Windows.

La relevancia actual viene de dos frentes: la presión regulatoria sobre datos personales en logs y el uso creciente de logs como entrada de pipelines de análisis con LLM. El modelo está pensado para ejecutarse en CPU o incluso en el navegador mediante transformers.js y ONNX con WebAssembly, sin servidor y sin que el texto salga del dispositivo.

La versión actual es v0.2 (con pesos v0.1.1 disponibles como revisión), entrenada exclusivamente con líneas de log sintéticas publicadas como Project-Bastion/log-pii-synthetic. La ventana de contexto es de 512 tokens y el idioma soportado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, base distilroberta-base) para token classification |
| Parámetros totales | 81.542.419 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | int8 (ONNX cuantizado, ~82 MB) y fp32 (ONNX, ~326 MB); pesos safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32 y model_quantized.onnx int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo RoBERTa destilado (distilroberta-base) con una cabeza de clasificación de tokens. Detecta nueve tipos de entidad: IP, USER, EMAIL, HOST, PHONE, SECRET (claves de API, tokens, JWTs), CARD, MAC y SSN. El pipeline de inferencia no es solo el modelo: `redact.py` ejecuta el clasificador y después aplica una limpieza basada en reglas (`postproc.py`) que ajusta los spans a límites de token, elimina puertos y valida cada tipo (las IPs deben parsear, las tarjetas requieren entre 13 y 19 dígitos, y se comprueban patrones de SSN y MAC). Existe además un fallback opcional de regex para IPv4 (`ip_regex=True`, activado por defecto), que recupera IPs que el modelo pierde en algunos formatos syslog y añade IPs extra en JSON de eventos de Windows.

El entrenamiento se realizó únicamente con líneas de log sintéticas del dataset Project-Bastion/log-pii-synthetic (directorio `v0.2/`). No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO; al tratarse de un clasificador de tokens, estos procesos no son habituales. La innovación destacable no está en la arquitectura sino en el empaquetado: port a ONNX y a transformers.js con una réplica en JavaScript de las reglas de limpieza, que reproduce span a span el pipeline de Python con fp32 en 310 líneas de test; la versión int8 difiere en aproximadamente el 2 % de las líneas, por lo que se recomienda fp32 cuando se necesita coincidencia exacta.

## Capacidades

- Detección y enmascaramiento de IP (IPv4 e IPv6), USER, EMAIL, HOST, PHONE, SECRET (claves de API, tokens, JWTs), CARD, MAC y SSN en líneas de log.
- Lectura de usuarios y hostnames en contexto en formatos syslog, Apache, estilo Java y JSON de eventos de Windows (Security, Sysmon, PowerShell).
- Salida de spans con posición, etiqueta y valor mediante `detect()`, y texto enmascarado con etiquetas tipo `[IP]`, `[USER]`, `[HOST]` mediante `redact()`.
- Limpieza post-inferencia basada en reglas: ajuste a límites de token, eliminación de puertos y validación por tipo de entidad.
- Fallback opcional de regex para IPv4, activable o desactivable.
- Ejecución en CPU y en navegador (transformers.js, ONNX, WebAssembly) sin servidor y sin envío de datos.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de tokens.

## Casos de uso

- Anonimización de tickets de soporte: antes de adjuntar un log a un ticket o a un sistema de terceros, se pasa cada línea por `redact()` para enmascarar IPs, usuarios y hostnames, evitando exponer datos personales o de infraestructura.
- Exportaciones de SIEM y SOC: en el envío de extractos de logs a herramientas de análisis o a proveedores externos, el modelo enmascara usuarios y hosts que un regex no detectaría por contexto, reduciendo el riesgo de fuga en la cadena de custodia.
- Análisis de logs con LLM: como paso previo a enviar logs a un modelo generativo, se redactan datos personales y secretos para cumplir con políticas de privacidad y minimizar la exposición de credenciales.
- Detección de secretos en logs de aplicación: el modelo marca claves de API, tokens y JWTs que aparecen en trazas, útil en pipelines de CI/CD o en revisiones periódicas de logs para rotar credenciales filtradas.
- Cumplimiento y auditoría de privacidad: procesamiento por lotes de logs históricos para localizar y enmascarar datos personales antes de archivarlos o compartirlos con auditores, con validación de IPs, tarjetas y SSN incluida en el postprocesado.
- Despliegue en el navegador para equipos de soporte: mediante la demo estática con transformers.js, un analista puede redactar un log pegado en una página web sin que el texto salga de su dispositivo, útil en entornos con restricciones de red.
- Enmascaramiento en pipelines de observabilidad: integración en un colector de logs (por ejemplo, antes de la ingesta en un almacén centralizado) para filtrar datos sensibles en tiempo de recolección, con la ventaja de que el modelo corre en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre OTRF Security-Datasets: 540 eventos JSON de una línea de Windows Security, Sysmon y PowerShell procedentes de 12 datasets de ataque emulados en laboratorio. El gold se extrae de campos explícitos del evento (IP: 84 spans; USER: 86 spans; HOST: 543 spans). Métrica: coincidencia exacta de span, F1.

| Sistema | IP F1 | USER F1 | HOST F1 |
|---|---|---|---|
| log-pii-redactor v0.2, solo modelo (`ip_regex=False`) | 0.952 | 0.734 | 0.963 |
| log-pii-redactor v0.2, por defecto (`ip_regex=True`) | 0.884 | 0.734 | 0.963 |
| log-pii-redactor v0.1 (`revision="v0.1.1"`) | 0.934 | 0.144 | 0.566 |
| Regex (solo IPv4) | 0.705 | no disponible | no disponible |

El autor advierte que los logs de Windows empleados provienen de la misma familia de laboratorio que los usados al escribir las plantillas de entrenamiento, por lo que otros entornos Windows no están medidos. En comprobaciones con logs reales de los pesos v0.1, la detección de IP en logs estilo syslog fue sólida con el paso de limpieza, y USER y HOST en logs no Windows resultaron razonables pero no probados en sistemas no inspeccionados. SECRET, PHONE, CARD y SSN solo se comprobaron con datos sintéticos.

## Requisitos de hardware

- VRAM estimada: el modelo es pequeño (82 M de parámetros); en fp32 ocupa aproximadamente 326 MB en ONNX y en int8 unos 82 MB. Cabe holgadamente en cualquier GPU consumer y funciona en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU con suficiente memoria para el lote (por ejemplo, RTX 3060 en adelante) acelera el procesamiento por lotes; A100 o H100 solo tienen sentido para volúmenes muy altos.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: transformers con PyTorch (vía `redact.py`), ONNX Runtime (fp32 o int8), transformers.js en navegador con WebAssembly. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de tokens de este tamaño.
- Latencia y throughput: no disponible en la información proporcionada. La model card solo indica que corre en CPU y en navegador; no se publican cifras de latencia ni de líneas por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| log-pii-redactor (Project-Bastion) | 81,5 M | 512 tokens | Token classification PII/secretos en logs | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| distilroberta-base (base) | 82 M | 512 tokens | Modelo base de lenguaje enmascarado | Apache-2.0 | Hugging Face |
| Regex IPv4 (línea base del autor) | no aplica | no aplica | Detección de IPv4 | no aplica | Cualquier lenguaje |

No se dispone en la información proporcionada de otros modelos especializados en redacción de PII en logs con los que comparar parámetros, contexto o rendimiento; esa comparativa queda como no disponible.

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos; el rendimiento en logs reales de entornos no inspeccionados está sin medir, y los resultados de Windows provienen de la misma familia de laboratorio que las plantillas de entrenamiento.
- La precisión de USER en eventos de Windows es de aproximadamente 0,65 según el autor; recomienda revisar las etiquetas USER antes de compartir logs externamente.
- Conviene combinarlo con regex para IPv4 y direcciones de correo, ya que el modelo por sí solo no cubre todos los casos.
- SECRET, PHONE, CARD y SSN solo se han validado con datos sintéticos.
- Solo inglés y líneas de log de hasta 512 tokens; no procesa documentos largos ni multilínea.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en los spans; el postprocesado valida formatos, pero no garantiza la ausencia de fugas.
- La versión int8 difiere del pipeline fp32 en aproximadamente el 2 % de las líneas; usar fp32 cuando se requiera coincidencia exacta.
- Licencia Apache-2.0, que permite uso comercial; el modelo base distilroberta-base también es Apache-2.0. Los datos de OTRF son MIT y las muestras de LogHub son solo para uso académico y no se redistribuyen.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso; cualquier expectativa en ese sentido es un error de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/log-pii-redactor
- Demo en navegador (Space): https://huggingface.co/spaces/Project-Bastion/log-pii-redactor-demo
- Dataset sintético de entrenamiento: https://huggingface.co/datasets/Project-Bastion/log-pii-synthetic
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- OTRF Security-Datasets: https://github.com/OTRF/Security-Datasets
- LogHub (He et al., ISSRE 2023; Zhu et al., ICSE-SEIP 2019): https://github.com/logpai/loghub
