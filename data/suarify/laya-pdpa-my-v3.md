# Suarify/laya-pdpa-my-v3

## Resumen

laya-pdpa-my-v3 es un clasificador de texto derivado de `convaiinnovations/laya-multilingual`, ajustado por Suarify para detectar exposición a datos personales en transcripciones de llamadas telefónicas bajo el marco de la PDPA (Personal Data Protection Act) de Malasia. Su tarea consiste en responder preguntas tipadas —sí/no para ocho categorías de dato personal, una severidad ordenada y una elección sobre quién realizó la revelación— sobre conversaciones en malayo, inglés, chino y tamil.

El modelo se entrenó sobre un conjunto íntegramente sintético (`Suarify/pdpa-callsafe-my`, 1.116 filas de entrenamiento, 45 de validación y 51 de test) y se presenta como una alternativa determinista y auditable frente al envío de grabaciones con datos sensibles a API de terceros. La motivación declarada por el autor no es de precisión sino de soberanía del dato: el modelo se ejecuta en infraestructura propia, de modo que un número de MyKad, una tarjeta o un OTP no salen del perímetro.

Los propios resultados publicados aconsejan cautela: sobre 51 conversaciones de test (510 decisiones) el acierto global es del 86,5 % frente a una línea base de clase mayoritaria del 74,1 %, es decir, unos doce puntos de señal real. Dos clases (`pdpa_bank_card` y `pdpa_credential_otp`) no funcionan y la severidad revierte a su prior. Conviene leer la model card como un ejercicio transparente de reporte de ganancia sobre línea base, no como un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, fine-tuning del modelo base `convaiinnovations/laya-multilingual` (detalle interno no disponible) |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Malayo (ms), inglés (en), chino (zh), tamil (ta); incluye variantes como Manglish y bahasa melayu (bm) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya-multilingual` (321.908.998 parámetros) y se ajustó en 4 épocas sobre 11.160 secuencias de pregunta generadas a partir de 1.116 filas de entrenamiento del dataset `Suarify/pdpa-callsafe-my`. La librería de carga declarada en los metadatos del Hub es `laya` y el pipeline es `text-classification`, con una variante de "typed decisions": cada pregunta se formula sobre la transcripción y el modelo devuelve una respuesta de tipo restringido. El propio autor documenta que la transcripción se re-codifica una vez por pregunta, de modo que el coste de atención crece de forma cuadrática con la longitud de la conversación.

Los datos son completamente sintéticos: un LLM redacta esqueletos de conversación con marcadores `{{SLOT}}` y un módulo determinista local sustituye identidades malayas fabricadas. Las etiquetas son un subproducto de la sustitución, nunca de un juicio de modelo, y no se usó ninguna transcripción real en ninguna fase. La model card indica que el ajuste de calibración en tiempo de entrenamiento devolvió la identidad —temperaturas `[1.0, 1.0, 1.0]`— porque las muestras de calibración proceden de los esqueletos de entrenamiento, donde el modelo no falla; recomienda reajustar sobre la partición de validación y cita un repositorio (`laya-pdpa-refit-calibration`) para hacerlo.

## Capacidades

- Clasificación tipada sí/no de ocho categorías de dato personal: nombre (`pdpa_name`), dirección (`pdpa_address`), teléfono (`pdpa_phone`), correo electrónico (`pdpa_email`), MyKad (`pdpa_mykad`), tarjeta bancaria (`pdpa_bank_card`), OTP/credencial (`pdpa_credential_otp`) y datos de salud (`pdpa_health`).
- Predicción de severidad ordenada (`pdpa_severity`).
- Predicción de elección sobre quién realizó la revelación (`pdpa_actor`).
- Soporte multilingüe declarado en ms, en, zh y ta, con resultados desglosados para bm, en, manglish, ta y zh.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso ni entradas multimodales.
- Inferencia local y determinista a partir de pesos propios, sin llamadas a servicios externos.

## Casos de uso

- Auditoría de cumplimiento PDPA en centros de contacto: ejecutar el modelo sobre transcripciones de llamadas ya almacenadas para marcar conversaciones en las que se mencionó un número de MyKad o una dirección, con el objetivo de revisar manualmente los casos positivos. El modelo es adecuado porque `pdpa_address` (100 %) y `pdpa_mykad` (96,1 %) son las clases con mejor comportamiento.
- Enmascaramiento previo de grabaciones: usar las salidas `pdpa_mykad`, `pdpa_phone` y `pdpa_email` como disparador para aplicar redacción determinista antes de archivar o compartir la transcripción.
- Clasificación de muestra en investigación sobre prevalencia de divulgaciones: procesar lotes grandes de transcripciones sintéticas o anonimizadas para estimar proporciones por categoría, siempre teniendo en cuenta que la prevalencia del corpus de entrenamiento está muy por encima de la de producción.
- Sistemas de alerta en tiempo (casi) real con procesamiento por turnos: dada la sensibilidad al fraseo y la lentitud en CPU, encaja mejor en un componente asíncrono de revisión posterior que en un filtro en línea estricto.
- Complemento de reglas léxicas en un pipeline híbrido: el autor recomienda combinar regex para formatos fijos (correo, OTP, tarjetas) con el modelo para las llamadas contextuales que un patrón no puede resolver, y reservar un LLM externo para el resto si la política de datos lo permite.
- Verificación de terceros en conversaciones multilingües: el desglose por idioma (bm 98,3 %, en 80,8 %, manglish 86,7 %, ta 86,7 %, zh 85,8 %) lo hace útil como primera pasada sobre llamadas en malayo, donde el rendimiento es claramente superior.
- Etiquetado asistido para construir un corpus real: usar las salidas del modelo como propuesta inicial que un anotador humano valida, ya que toda la supervisión disponible actualmente es sintética.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la partición de test de 51 conversaciones (510 decisiones). El autor advierte explícitamente que el intervalo de confianza al 95 % a 51 filas por pregunta abarca unos ±15 puntos.

| Pregunta | Mayoría | v3 | Ganancia |
|---|---|---|---|
| `pdpa_name` | 52,9 % | 94,1 % | +41,2 |
| `pdpa_severity` | 41,2 % | 62,7 % | +21,5 |
| `pdpa_address` | 82,4 % | 100,0 % | +17,6 |
| `pdpa_actor` | 41,2 % | 56,9 % | +15,7 |
| `pdpa_phone` | 82,4 % | 94,1 % | +11,7 |
| `pdpa_mykad` | 88,2 % | 96,1 % | +7,9 |
| `pdpa_email` | 88,2 % | 94,1 % | +5,9 |
| `pdpa_health` | 88,2 % | 92,2 % | +4,0 |
| `pdpa_credential_otp` | 88,2 % | 88,2 % | 0,0 (al nivel del azar) |
| `pdpa_bank_card` | 88,2 % | 86,3 % | −1,9 (por debajo del azar) |

Acierto global: 86,5 % (441/510) frente a una línea base mayoritaria del 74,1 %. Por idioma: bm 98,3 %, en 80,8 %, manglish 86,7 %, ta 86,7 %, zh 85,8 %.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 0,65 GB solo para pesos (321,9 M de parámetros); con activaciones y memoria de atención, se puede gestionar cómodamente en una GPU de 8-16 GB. Para transcripciones largas, la memoria de atención crece con la longitud de la conversación y hay que dimensionar en consecuencia.
- GPU recomendadas: el modelo es lo bastante pequeño para ejecutarse en GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090); no requiere A100 ni H100, y de hecho el autor subraya que el coste de cómputo no es la limitación relevante.
- En CPU funciona, pero el autor lo describe como lento por diseño: la transcripción se re-codifica una vez por pregunta y la atención es cuadrática en la longitud.
- Opciones de despliegue: paquetes nativos de la librería `laya`; no se publican pesos en GGUF ni recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles como cifras; el autor señala que una llamada LLM que responde diez preguntas de golpe tiene mejor latencia que este modelo, que necesita diez pasadas de forward.

## Comparativa con modelos similares

No se han publicado modelos comparables en la información disponible. La model card compara únicamente contra tres alternativas de referencia: una línea base de clase mayoritaria (74,1 %), un conjunto de expresiones regulares que sobre la misma partición obtiene 100 % en `pdpa_email` y 94,1 % en `pdpa_credential_otp`, y un modelo frontera sin especificar, del que el autor afirma que con toda probabilidad superaría a este modelo en modo zero-shot sin las dos clases muertas.

## Limitaciones y advertencias

- Dos clases no funcionan: `pdpa_bank_card` (86,3 %, por debajo del 88,2 % de responder siempre "no") y `pdpa_credential_otp` (88,2 %, exactamente al nivel del azar). Cada una tenía solo seis conversaciones de entrenamiento. No deben usarse como puerta de decisión.
- La severidad revierte a su prior: sobre 113 conversaciones reales en malayo sin divulgaciones, el modelo etiquetó el 51 % como severidad media o superior mientras todas las clases binarias respondían "no". El 34 % de las filas de entrenamiento son severidad alta. Nunca debe mostrarse la severidad sin la clase que la justifica.
- Fuerte sensibilidad al fraseo: la misma llamada con el mismo IC dio probabilidad de sí del 95 % con turnos circundantes en inglés y del 7 % en malayo; en otra transcripción falló el mismo IC al 8 % que acertó al 98 % en otro contexto.
- Todos los datos de entrenamiento son sintéticos y ningún corpus real ha sido etiquetado. La prevalencia de divulgaciones en el corpus de entrenamiento está muy por encima de la de producción, por lo que la precisión reportada es optimista en aproximadamente un orden de magnitud y ningún umbral derivado del modelo debería llegar a producción sin probarse.
- Con 51 filas por pregunta, los intervalos de confianza al 95 % abarcan aproximadamente ±15 puntos; leer los resultados como intervalos, no como estimaciones puntuales.
- La calibración de confianza no es fiable en serving: las temperaturas ajustadas en entrenamiento fueron (10,0, 10,0, 7,916) y la librería `laya` recorta a [0,5, 5] al cargar, de modo que la confianza de `choice` y `score` queda sin calibrar. Hay que reajustar sobre la partición de validación antes de usar cualquier probabilidad.
- Licencia Apache 2.0, permisiva para uso comercial, pero la model card descarga explícitamente toda garantía: el modelo y sus salidas se ofrecen tal cual, sin responsabilidad cubierta por parte de Suarify.
- Enfoque recomendado por el propio autor: regex para formatos fijos, este modelo para llamadas contextuales, y un LLM externo para lo restante solo si la política de datos lo permite.

## Enlaces

- [Hugging Face: Suarify/laya-pdpa-my-v3](https://huggingface.co/Suarify/laya-pdpa-my-v3)
- Modelo base: `convaiinnovations/laya-multilingual` (no se ha proporcionado URL directa)
- Dataset: `Suarify/pdpa-callsafe-my` (no se ha proporcionado URL directa)
- Repositorio de recalibración citado en la model card: `laya-pdpa-refit-calibration` (no se ha proporcionado URL directa)
