# unintellect/indian-indic-pii-redaction

## Resumen

`unintellect/indian-indic-pii-redaction` es una redirección oficial al modelo `unintellect/kavach-v1`, un modelo de etiquetado de tokens (token classification) especializado en detección y redacción de información personal identificable (PII) en 22 lenguas de la India, inglés e Hinglish. Lo desarrolla Unintellect y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribución más allá de las habituales de dicha licencia.

El modelo aborda un problema concreto de cumplimiento normativo: la Ley de Protección de Datos Personales Digitales de la India (DPDP Act) exige tratar y anonimizar datos personales, y la mayoría de los detectores de PII existentes están entrenados solo para inglés y para identificadores occidentales (SSN, tarjetas de crédito, etc.). Kavach cubre identificadores indios específicos como Aadhaar, PAN, números de teléfono, direcciones y nombres en escrituras índicas, incluyendo texto mixto hindi-inglés (Hinglish).

La ficha pública de este repositorio es únicamente una página de redirección: no contiene arquitectura, tamaño de parámetros, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. Toda la información técnica debe consultarse en la página del modelo `unintellect/kavach-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es una redirección a `unintellect/kavach-v1`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 22 lenguas de la India más inglés: en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur; además Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |
| Tarea (pipeline) | token-classification (NER / detección de PII) |
| Autor | unintellect |
| Repositorio | https://huggingface.co/unintellect/indian-indic-pii-redaction (redirige a kavach-v1) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la información disponible. El pipeline declarado es `token-classification`, lo que indica un modelo de etiquetado por token (típicamente un transformer encoder con cabeza de clasificación token a token), pero no se especifica el backbone, el número de parámetros, la longitud máxima de secuencia ni el vocabulario.

Tampoco se detallan los datos de entrenamiento: no hay cifras de tokens, composición del corpus, proporción de cada lengua, ni si se aplicó algún tipo de ajuste fino supervisado, aumento de datos o generación sintética de entidades PII. El modelo se presenta como especializado en identificadores indios (Aadhaar, PAN y otros) y en texto multilingüe con mezcla de escrituras, pero la model card del repositorio no aporta detalles metodológicos. Para cualquier dato de arquitectura o entrenamiento, es necesario consultar `unintellect/kavach-v1`.

## Capacidades

- Detección de PII por token (NER) en 22 lenguas de la India, inglés e Hinglish.
- Enmascarado o redacción de entidades personales una vez detectadas (el modelo etiqueta; la sustitución o enmascarado se realiza en la capa de post-procesado).
- Cobertura de identificadores indios específicos, según los tags del repositorio: Aadhaar, PAN y otras entidades propias del contexto indio.
- Procesamiento de texto multilingüe y de texto mixto con cambio de escritura (Hinglish), un caso frecuente en redes sociales, chats y formularios en la India.
- Integración como componente de pipelines de privacidad y cumplimiento (DPDP), no como modelo generativo.
- No es un modelo de conversación: no tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling.

## Casos de uso

- Cumplimiento de la DPDP Act en backends de atención al cliente: pasar los transcripts de chat y las notas de agentes por el etiquetador antes de almacenarlos o enviarlos a un tercero, enmascarando Aadhaar, PAN, teléfonos y nombres en hindi, tamil, bengalí o Hinglish.
- Anonimización de historiales clínicos: los registros hospitalarios en la India mezclan inglés con lenguas regionales; el modelo permite redactar identificadores de pacientes antes de compartir datasets con investigadores.
- Saneamiento de datasets para entrenamiento de modelos: eliminar PII de corpus web multilingües indios antes de publicarlos o de usarlos en ajuste fino, reduciendo el riesgo legal del dataset.
- Redacción en formularios y documentos financieros: detectar números de cuenta, PAN y Aadhaar en solicitudes de crédito o KYC antes de que lleguen a sistemas de scoring o a logs.
- Moderación y revisión de contenido en plataformas: marcar publicaciones o comentarios que contengan datos personales de terceros para su revisión o eliminación automática.
- Enmascarado previo a logging y observabilidad: integrar el modelo en un middleware que redacte PII en logs de aplicación y trazas antes de enviarlos a un sistema de monitorización externo.
- Preparación de datos para outsourcing: anonimizar documentos antes de enviarlos a proveedores externos o a equipos fuera de la India, manteniendo la estructura del texto para su posterior procesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo de token-classification, el requisito depende del backbone, que no se especifica; los modelos encoder de este tipo suelen ejecutarse en CPU o en GPUs de gama media, pero no hay datos confirmados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles en la model card. Al ser un pipeline `token-classification` de Hugging Face, es probable que pueda servirse con la librería `transformers` y con servidores de inferencia estándar (TGI, vLLM), pero no está confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo como para establecer una comparativa cuantitativa fiable. Como referencia cualitativa de la categoría:

| Modelo | Enfoque | Idiomas | Licencia | Datos disponibles |
|---|---|---|---|---|
| unintellect/kavach-v1 (este repositorio redirige aquí) | Token classification para PII india | 22 lenguas de la India + inglés + Hinglish | Apache 2.0 | No disponibles en esta página |
| Detectores PII genéricos basados en reglas (p. ej. Presidio) | Reglas + NER opcional | Principalmente inglés | MIT / Apache 2.0 | Documentación pública |
| Modelos NER multilingües genéricos (p. ej. XLM-R fine-tuned para NER) | Token classification | Multilingüe amplio | Variable | Benchmarks públicos de NER, no específicos de PII india |

La ventaja diferencial declarada de Kavach es la cobertura de identificadores indios y de Hinglish, que los detectores genéricos no cubren. No hay cifras de precisión o recall para respaldar la comparación.

## Limitaciones y advertencias

- El repositorio es una redirección: no contiene pesos, configuración ni documentación técnica propia. Cualquier evaluación debe hacerse sobre `unintellect/kavach-v1`.
- No hay métricas publicadas de precisión, recall o F1 por tipo de entidad ni por lengua, por lo que no se puede estimar la tasa de falsos positivos y falsos negativos en producción.
- Riesgo de alucinación en el sentido de falsos positivos: un etiquetador puede marcar como PII fragmentos que no lo son; conviene validar con datos propios antes de desplegar.
- Cobertura desigual esperable entre lenguas: con 22 lenguas índicas y recursos muy variables, las lenguas con menos datos (p. ej. brx, doi, kok, mni, sat) probablemente rindan peor que hindi o inglés; no hay datos que lo confirmen.
- El modelo etiqueta entidades; el enmascarado, la seudonimización y la política de retención son responsabilidad de la capa de aplicación.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con las obligaciones habituales de la licencia (incluir aviso de copyright y licencia, indicar cambios). No hay cláusulas de uso aceptable adicionales en la información disponible.
- No se especifica el formato de pesos ni si existen versiones cuantizadas para despliegue en CPU.
- La fecha de creación del repositorio (2026-12-20) y el contador de descargas (0) indican un modelo muy reciente o poco adoptado; no hay evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unintellect/indian-indic-pii-redaction
- Modelo real (destino de la redirección): https://huggingface.co/unintellect/kavach-v1
- Página de producto: https://unintellect.com/kavach
- Sitio del autor: https://unintellect.com
