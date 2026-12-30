# virtuele-gemeente-assistent/gemaskeerd

## Resumen

GEMaskeerd es un modelo de clasificación de tokens (token classification) desarrollado por el proyecto Virtuele Gemeente Assistent para detectar y enmascarar datos personales en mensajes de chat de ayuntamientos neerlandeses antes de que el texto llegue a un modelo de lenguaje. Es un ajuste fino de `bardsai/eu-pii-anonimization-multilang-v3`, con 262.452.555 parámetros totales y pesos distribuidos en formato ONNX y safetensors, orientado a texto en neerlandés (con soporte multilingüe e inglés).

El modelo identifica 37 tipos de datos personales agrupados en categorías (identidad, contacto, números, secretos, contexto y categorías especiales como salud, origen étnico o religión) y, junto con el script `pii_detector.py` incluido en el repositorio, devuelve directamente el texto enmascarado con marcadores como `[NAAM]` o `[ADRES]`. Está optimizado para el lenguaje real de un chat ciudadano: minúsculas, erratas, respuestas de una sola palabra y nombres de múltiples orígenes.

Su relevancia práctica radica en el equilibrio entre rendimiento y coste: la versión ONNX cuantizada ocupa 276 MB, se ejecuta en CPU con unos 12 ms por mensaje y aproximadamente 750 MB de memoria, y funciona sin GPU. La licencia es EUPL-1.2, compatible con el sector público europeo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, base en `bardsai/eu-pii-anonimization-multilang-v3`) |
| Parámetros totales | 262.452.555 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ONNX cuantizado (fichero `onnx/model_quantized.onnx`, 276 MB) y pesos safetensors sin cuantizar |
| Idiomas soportados | Neerlandés, inglés, multilingüe |
| Licencia | EUPL-1.2 |
| Formato de pesos | ONNX y safetensors |
| Pipeline | token-classification |
| Librería | onnx |
| Tamaño del repositorio | 8,0 GB |
| Etiquetas detectadas | 37 tipos de datos personales |

## Arquitectura y entrenamiento

La red neuronal asigna a cada token una etiqueta de tipo de dato personal o la etiqueta de "ninguna". El código adjunto `pii_detector.py` agrupa los tokens en entidades y las sustituye por marcadores, de modo que la API expone un único paso de texto a texto enmascarado. El modelo es un ajuste fino del modelo base multilingüe de detección de PII europea de BardsAI, adaptado al neerlandés y al registro informal de chat.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Sí describe el diseño para el dominio: mensajes en minúsculas, con erratas, respuestas cortas que contienen solo un nombre, y nombres procedentes de múltiples idiomas. El enmascarado por defecto reemplaza todas las categorías detectadas, pero permite restringir a un subconjunto `IDENTIFYING` de etiquetas que identifican a una persona por sí solas.

## Capacidades

- Detección de 37 tipos de datos personales en seis grupos: quién (`PERSON_NAME`, `PERSON_ALIAS`), contacto (`POSTAL_ADDRESS`, `PHONE_NUMBER`, `EMAIL_ADDRESS`, `CONTACT_HANDLE`, `IDENTIFYING_LINK`, `IP_ADDRESS`, `DEVICE_IDENTIFIER`, `GEO_LOCATION`), números (`PERSON_IDENTIFIER` —BSN—, `DOCUMENT_IDENTIFIER`, `DOCUMENT_REFERENCE`, `ACCOUNT_IDENTIFIER`, `BANK_ACCOUNT_IDENTIFIER`, `PAYMENT_CARD`, `PAYMENT_CARD_SECURITY`, `VEHICLE_IDENTIFIER`, `DATE_OF_BIRTH`), secretos (`AUTH_SECRET`, `BIOMETRIC_DATA`), contexto (`LOCATION`, `ORGANIZATION_NAME`, `ORGANIZATION_IDENTIFIER`, `DATE_TIME`, `FINANCIAL_AMOUNT`, `URL`, `PROPER_NAME`, `PERSON_ATTRIBUTE`, `PERSON_ROLE_OR_TITLE`) y categorías especiales (`HEALTH_DATA`, `ETHNIC_ORIGIN`, `RELIGION_OR_BELIEF`, `POLITICAL_OPINION`, `SEXUAL_ORIENTATION`, `TRADE_UNION_MEMBERSHIP`, `CRIMINAL_OFFENCE_DATA`).
- Enmascarado directo con marcadores en neerlandés (por ejemplo `[NAAM]`, `[ADRES]`, `[PLAATS]`, `[TELEFOON]`), manteniendo sin cambios todo lo que no se sustituye, letra por letra.
- Numeración consistente de entidades repetidas (`numbered=True`) para distinguir dos personas con el mismo apellido.
- Detección contextual con el parámetro `after`, que recibe el mensaje previo del chatbot para reconocer mejor respuestas que son solo un nombre o una dirección.
- Selección de etiquetas a enmascarar mediante `labels`, incluido el conjunto reducido `IDENTIFYING`.
- Umbrales de confianza configurables por tipo (`thresholds`), con valor por defecto 0,5 y 0,3 para direcciones.
- Modo detección sin reemplazo (`detect`) que devuelve posiciones, etiqueta, puntuación y texto.
- Integración con el SDK `gemaskeerd-sdk`, que permite recuperar los valores reales en la respuesta del modelo de lenguaje.
- No se documentan capacidades de generación de texto, razonamiento genérico, código, matemáticas, visión ni audio: la tarea es exclusivamente de etiquetado de tokens.

## Casos de uso

- Enmascarado previo en un chatbot municipal: antes de enviar el mensaje del ciudadano a un LLM se llama a `detector.mask()` para sustituir nombres, direcciones y teléfonos, protegiendo los datos en la fase de inferencia. Su latencia de ~12 ms y su ejecución en CPU lo hacen adecuado para intercalarlo en cada turno.
- Cumplimiento del RGPD en atención ciudadana: la función `detect()` devuelve posiciones y etiquetas de los datos personales detectados, lo que permite registrar auditorías de qué categorías aparecen en el tráfico sin almacenar el valor original.
- Reidentificación controlada con el SDK: cuando la respuesta del LLM requiere el nombre o la dirección reales, `gemaskeerd-sdk` restaura los valores originales a partir de los marcadores numerados y de la lista `found`.
- Formularios conversacionales de un solo dato: con el parámetro `after` el modelo reconoce respuestas como "storm" tras la pregunta "¿Cómo se llama su hijo?" y las etiqueta como `PERSON_NAME`.
- Clasificación de solicitudes que contienen datos sensibles: al distinguir `HEALTH_DATA`, `ETHNIC_ORIGIN` o `CRIMINAL_OFFENCE_DATA`, permite enrutar la conversación a un flujo con garantías adicionales o escalar a un agente humano.
- Despliegue en entornos sin GPU: el ONNX cuantizado de 276 MB solo requiere `onnxruntime` y `tokenizers`, por lo que se puede ejecutar en servidores municipales modestos o en contenedores sin acelerador.
- Preprocesado para pipelines de analítica de texto: usar el etiquetado de tokens para anonimizar corpus de conversaciones antes de su publicación o de su uso en entrenamiento de otros modelos.

## Benchmarks y rendimiento

La model card informa de resultados sobre mensajes inventados, no sobre conversaciones reales:

| Métrica | Resultado |
|---|---|
| Nombres detectados | ~97 de cada 100 |
| Direcciones detectadas | 98 de cada 100 |
| Números (por ejemplo, número de expediente) | 98 de cada 100 |
| Organizaciones detectadas | ~75 % |
| Categorías especiales (salud y similares) | 40 % a 85 %, según el test |
| Latencia | ~12 ms por mensaje en 4 hilos de CPU |
| Memoria | ~750 MB sin GPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no se requiere GPU; el modelo cuantizado en ONNX usa aproximadamente 750 MB de memoria en CPU.
- GPU recomendadas: no aplica; el uso previsto es en CPU. No se documenta rendimiento en A100, H100 o RTX 4090.
- Cabe en cualquier equipo con unos 750 MB de RAM libre; no se mencionan tarjetas gráficas de consumo porque no son necesarias.
- Opciones de despliegue: `onnxruntime` con `tokenizers<1`, más `numpy` y `huggingface_hub` para descargar el snapshot. No se documentan despliegues monolíticos como vLLM, llama.cpp, Ollama o TGI (son para generación de texto, no para token classification).
- Latencia y throughput: ~12 ms por mensaje en 4 hilos de CPU; no se indica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GEMaskeerd | 262.452.555 | No disponible | Token classification (PII) | EUPL-1.2 | Hugging Face, ONNX + safetensors |
| bardsai/eu-pii-anonimization-multilang-v3 | No disponible | No disponible | Token classification (PII multilingüe) | No disponible | Hugging Face |
| Modelos NER genéricos (spaCy, XLM-R) | No disponible | No disponible | NER generalista | Variada | Librerías de NLP |

Frente a su modelo base, GEMaskeerd añade el ajuste al neerlandés y al registro de chat, 37 etiquetas específicas de datos personales y un script de enmascarado que reduce la integración a una llamada. No hay datos de benchmarks de los modelos alternativos en la información disponible.

## Limitaciones y advertencias

- El propio autor advierte: "enmascarar no significa que todo desaparezca". El modelo debe usarse como una capa adicional, no como única salvaguarda.
- Cobertura desigual: detecta ~97 % de nombres y 98 % de direcciones y números en mensajes inventados, pero solo ~75 % de organizaciones y entre 40 % y 85 % de categorías especiales.
- No se ha medido nada todavía sobre conversaciones reales.
- Riesgo de falsos positivos y negativos, ajustable con `thresholds`, pero sin garantía de exhaustividad.
- El contexto de idioma no está cuantificado: el modelo se documenta para neerlandés, inglés y multilingüe, pero no se especifican tasas por idioma.
- El modelo base está licenciado bajo EUPL-1.2, una licencia europea de código abierto; conviene revisar sus obligaciones antes de redistribuir o integrar en productos derivados.
- La API admite `tokenizers<1`; la versión 1.0 rompe la interfaz.
- No apto para generación de texto ni para tareas fuera de clasificación de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/virtuele-gemeente-assistent/gemaskeerd
- Modelo base: https://huggingface.co/bardsai/eu-pii-anonimization-multilang-v3
- SDK en PyPI: https://pypi.org/project/gemaskeerd-sdk/
- Repositorio del SDK (instrucciones de versiones modelo-SDK): https://gitlab.com/virtuele-gemeente-assistent/generative-ai/gemaskeerd-sdk#which-sdk-goes-with-which-model
- Proyecto Gem: https://gitlab.com/virtuele-gemeente-assistent
