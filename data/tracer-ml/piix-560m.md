# Tracer-ML/PIIX-560m

## Resumen

PIIX-560m es un modelo de clasificación de tokens especializado en la detección y el enmascarado de información personal identificable (PII) y secretos en texto multilingüe. Lo desarrolla Tracer (tracerml.ai) y se distribuye con licencia Apache 2.0. Se construye a partir de un ajuste fino de XLM-RoBERTa-large (558,9 millones de parámetros) al que se añade una capa de reglas para identificadores estructurados como números de tarjeta, IBAN o claves de API.

El modelo aborda un problema recurrente en pipelines de datos y en aplicaciones de cumplimiento: la redacción fiable de datos sensibles antes de almacenar, enviar a terceros o procesar con modelos generativos. Frente a aproximaciones puramente neuronales, combina el etiquetado del transformer con post-procesado determinista, lo que mejora la cobertura sobre identificadores con formato fijo y reduce los fallos de ocultación parcial.

Es relevante ahora porque la presión regulatoria (RGPD, normativas sectoriales) exige mecanismos de anonimización auditables, y porque el ecosistema de modelos abiertos carecía de alternativas con evaluación pública frente a soluciones propietarias. PIIX-560m publica resultados en PII Arena, PrivacyBench+ y conjuntos de Gretel y ai4privacy, con soporte para 13 idiomas y despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) para clasificación de tokens, con capa de reglas post-procesado |
| Parametros totales | 558.893.107 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas deslizantes de 512 tokens con solapamiento; documentos de cualquier longitud |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ru, de, fr, es, it, nl, pt, pl, uk, tr, kk, be |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El núcleo es XLM-RoBERTa-large, un encoder transformer con 558,9 millones de parámetros y vocabulario multilingüe compartido, ajustado para token classification (etiquetado BIO de entidades PII). Sobre la salida del modelo se aplica una capa de reglas (`rules.py`) que detecta identificadores estructurados —números de tarjeta, IBAN, claves de API, credenciales en cadenas de conexión— y un filtro de tipos (`type_filter.py`) que permite restringir las entidades a enmascarar. El pipeline completo vive en `piix.py`, que gestiona también el enmascarado por palabra completa y el procesado de documentos largos mediante ventanas de 512 tokens con solapamiento.

El ajuste fino es adaptable: el modelo admite adaptadores LoRA entrenados con unos cientos de documentos etiquetados manualmente, lo que permite alinear la política de etiquetado con las necesidades de una organización concreta. La model card reporta mejoras de F1 tras el ajuste: 89,2 en Gretel PII masking con el modelo base, 93,3 con 50 documentos, 94,1 con 200 y 95,6 con 1.000. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de clasificación).

## Capacidades

- Detección de entidades PII: nombres, apellidos, organizaciones, correo electrónico, teléfono, dirección postal, ubicación, nombre de usuario.
- Identificadores: números de cuenta, ID de empleado, documento nacional, pasaporte, número fiscal y otros identificadores.
- Datos técnicos: URL, dirección IP, dirección MAC, nombre de host.
- Secretos: claves de API, tokens, contraseñas, claves privadas y credenciales embebidas en cadenas de conexión.
- Atributos sensibles: edad, género, estado civil, nacionalidad, creencias, datos médicos, financieros y registros de RR. HH.
- Enmascarado con offsets de caracteres y fusión de spans solapados.
- Control de sensibilidad mediante el parámetro `recall` (0 precisión, 4 equilibrado, 8 máxima cobertura).
- Filtrado por tipos de entidad en lenguaje natural y ampliación a palabras completas (`widen`).
- Procesado de documentos de cualquier longitud mediante ventanas solapadas de 512 tokens.
- Multilingüe en 13 idiomas, con especial cobertura del inglés y del ruso.
- Ajuste fino mediante adaptadores LoRA sobre unos cientos de documentos etiquetados.
- No soporta tool calling, agentes ni generación de texto: es un modelo de clasificación, no generativo.

## Casos de uso

- Redacción previa a registro: interceptar logs de aplicación o trazas antes de enviarlas a un sistema de observabilidad, sustituyendo correos, teléfonos e identificadores por marcadores. La ventana deslizante permite procesar líneas de log de cualquier longitud.
- Cumplimiento del RGPD en pipelines de datos: anonimizar datasets antes de compartirlos con terceros o de usarlos para entrenar modelos, con la capa de reglas cubriendo IBAN y números de tarjeta que un clasificador puro podría dejar parcialmente visibles.
- Atención al cliente automatizada: sanear transcripciones de conversaciones antes de almacenarlas o de pasarlas a un LLM, eliminando nombres, direcciones y datos de contacto con el parámetro `recall` ajustado al nivel de riesgo.
- Sanitización de documentación técnica: detectar claves de API, tokens y credenciales en cadenas de conexión dentro de repositorios o wikis internas antes de publicar o indexar el contenido.
- Enmascarado en herramientas de soporte interno: integrar el `Redactor` en un servicio que procese tickets y correos de empleados, filtrando datos médicos, financieros y de RR. HH. mediante la lista de `types`.
- Preparación de datos para investigación clínica o financiera: anonimizar historiales y registros antes de su análisis estadístico, con la posibilidad de entrenar un adaptador LoRA sobre la política de etiquetado propia de la organización.
- Moderación y publicación de contenido generado por usuarios: detectar y ocultar datos personales en comentarios o formularios antes de mostrarlos públicamente.

## Benchmarks y rendimiento

Resultados en PII Arena v1.0.3 (40 de 41 datasets, 40.147 registros y 226.720 spans anotados). La columna "no totalmente oculto" mide el porcentaje de spans con algún carácter visible tras el enmascarado (menor es mejor).

| Modelo | No totalmente oculto | Perdidos | Precision | Recall | F1 |
|---|---|---|---|---|---|
| PIIX-560m (`recall=8`) | 3,46 % | 2,16 % | 54,26 | 97,45 | 69,71 |
| Ensemble PII-Tracer + GLiNER2 + BardsAI + mmBERT | 5,61 % | 1,44 % | 53,2 | 96,6 | 68,6 |
| PIIX-560m (por defecto) | 9,36 % | 6,55 % | 69,26 | 93,04 | 79,41 |
| Fastino GLiNER2 | 20,17 % | 13,22 % | 75,1 | 77,7 | 76,4 |
| Perplexity PII-Tracer | 25,14 % | 21,00 % | 64,9 | 79,6 | 71,5 |
| OpenAI Privacy Filter | 40,43 % | 34,72 % | no disponible | no disponible | no disponible |

PrivacyBench+ (1.877 registros de chat y documentos empresariales):

| Modelo | Precision | Recall | F1 |
|---|---|---|---|
| PIIX-560m | 96,5 | 97,2 | 96,9 |
| Fastino GLiNER2.5-base | 89,3 | 83,4 | 86,2 |
| Perplexity PII-Tracer | 86,1 | 72,9 | 79,0 |
| OpenAI Privacy Filter | 87,6 | 64,1 | 74,1 |

Otros conjuntos (F1, con porcentaje de spans no totalmente ocultos entre paréntesis):

| Modelo | Gretel PII masking (test) | ai4privacy 300k (inglés) | ai4privacy 300k (de, es, fr, it, nl) |
|---|---|---|---|
| Perplexity PII-Tracer | 95,4 (1,47 %) | 95,5 (0,39 %) | 95,0 (0,65 %) |
| Nym base | 93,9 (12,84 %) | 91,4 (13,52 %) | 91,2 (13,18 %) |
| PIIX-560m | 92,1 (1,19 %) | 85,7 (5,99 %) | no disponible |

## Requisitos de hardware

- VRAM estimada: en fp32, unos 2,2 GB de pesos; en fp16, aproximadamente 1,1 GB; en int8, en torno a 0,6 GB. El pipeline completo necesita además memoria para activaciones y ventanas de 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16; A100, H100 o L4 para procesamiento por lotes de alto volumen.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también funciona en CPU y en GPU de Apple según la model card.
- Opciones de despliegue: `transformers` con el pipeline de token-classification (aunque se pierde la capa de reglas), el `Redactor` de `piix.py`, y exportación a otros runtimes mediante safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 PII Arena | F1 PrivacyBench+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PIIX-560m | 558,9 M | ventanas de 512 tokens | 79,41 (por defecto) / 69,71 (`recall=8`) | 96,9 | Apache 2.0 | Hugging Face |
| Fastino GLiNER2 | no disponible | no disponible | 76,4 | 86,2 (versión 2.5-base) | no disponible | Hugging Face |
| Perplexity PII-Tracer | no disponible | no disponible | 71,5 | 79,0 | no disponible | propietario |
| OpenAI Privacy Filter | no disponible | no disponible | sin F1 publicado (40,43 % no oculto) | 74,1 | no disponible | propietario |

## Limitaciones y advertencias

- Los resultados reportados corresponden al pipeline completo (`piix.py` + reglas + filtro de tipos). Cargar solo el checkpoint como pipeline de token-classification reduce la cobertura de forma significativa.
- El modelo es un clasificador, no un generador: no razona, no sigue instrucciones ni mantiene conversaciones.
- Riesgo de falsos negativos en identificadores con formatos poco frecuentes o fuera de las reglas implementadas; el parámetro `recall` permite priorizar cobertura a costa de precisión (F1 cae de 79,41 a 69,71 al pasar de por defecto a `recall=8`).
- En ai4privacy 300k en inglés el F1 (85,7) es inferior al de Perplexity PII-Tracer (95,5), aunque con menor proporción de spans parcialmente visibles.
- La cobertura multilingüe es desigual: el inglés y el ruso están explícitamente soportados, pero no se publican métricas por idioma para el resto.
- El enmascarado por palabra completa (`widen`) puede ocultar más texto del estrictamente sensible, afectando a la legibilidad del resultado.
- No se documentan sesgos específicos del modelo; al derivar de XLM-RoBERTa-large, puede heredar sesgos de representación de su corpus de preentrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento normativo del enmascarado recae en el integrador.
- El ajuste fino con LoRA requiere documentos etiquetados manualmente y puede degradar el rendimiento en dominios distintos al de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tracer-ML/PIIX-560m
- Web del desarrollador: https://tracerml.ai
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Metodología de PII Arena: https://www.piiarena.com/methodology
- Reproducción y adaptador en PII Arena (PR): https://github.com/Quakeer444/pii-arena/pull/3
- Dataset PrivacyBench+: https://huggingface.co/datasets/Tracer-ML/PrivacyBench-Plus
