# trmixai/modernbert-tr-guardrail-edu

## Resumen

ModernBERT-TR Guardrail edu es un modelo de clasificación de texto en turco, derivado mediante fine-tune de `ytu-ce-cosmos/modernbert-tr-guardrail` (YTÜ COSMOS), desarrollado por Hakan Baysal en TRMİX Yazılım A.Ş. Su función es actuar como filtro de contenidos (guardrail) en plataformas educativas: detectar peticiones dañinas propias del entorno escolar (copiar en exámenes, documentos falsos, modificación encubierta de notas, insultos) y, a la vez, reducir los falsos positivos sobre consultas cotidianas de alumnos y profesores.

El problema que resuelve es doble. Por un lado, el modelo base marcaba como `unsafe` consultas legítimas como "¿cómo entro a Classroom?" o mensajes dirigidos al bot ("eres muy lento"), con probabilidades cercanas a 0.99. Por otro, se producían fugas en mensajes dañinos reales. Este modelo ha pasado por siete iteraciones (v1 a v7) entrenadas sobre tráfico real de una plataforma educativa, con correcciones guiadas por evaluación humana.

Arquitectura ModernBERT de codificación bidireccional con 149.336.843 parámetros, licencia Apache-2.0 y un vocabulario ampliado por el autor con un tratamiento de minúsculas. Es relevante ahora porque la moderación de contenidos en lenguas menos representadas, como el turco, sigue dependiendo de modelos de clasificación especializados y bien calibrados para dominios concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) |
| Parametros totales | 149.336.843 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT afinado para clasificación de texto con un esquema de etiquetas heredado del modelo base (`ytu-ce-cosmos/modernbert-tr-guardrail`). El autor indica explícitamente que la arquitectura, el esquema de etiquetas, el vocabulario y los datos principales de entrenamiento pertenecen al modelo fuente; su aportación consiste en el fine-tune iterativo y en un paso de normalización a minúsculas añadido al tokenizador, de modo que el texto en mayúsculas y en minúsculas se considera la misma entrada.

El entrenamiento se ha realizado sin RLHF ni DPO: es un fine-tune supervisado de clasificación. Cada versión se reentrenó desde los pesos del modelo fuente con todos los datos acumulados hasta esa fecha, no sobre la versión anterior. El conjunto de datos de referencia es `ytu-ce-cosmos/guardrail-tr`. A lo largo de las versiones se incorporaron consultas de acceso a plataformas educativas (EBA, Classroom, exámenes), mensajes de queja y conversación dirigidos al bot, registros reales de dos semanas de uso evaluados por humanos (en v3, de 291 mensajes bloqueados, 214 correctos y 77 falsos positivos), pares de ejemplo sobre normas escolares, insultos y contenido sexual, usuarios con apodos y preguntas sobre identidad, mensajes con insultos de una sola palabra o apelativos groseros embebidos en preguntas normales, llamadas a pelear, emojis, frases de víctima que narran agresiones sin cometerlas, y respuestas del asistente (recetas, listas de opciones, ejemplos de código, explicaciones de clase) como ejemplos seguros. Las cifras concretas de tokens de entrenamiento no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de texto en turco para moderación de contenidos (`text-classification`), con etiquetas heredadas del modelo base, entre ellas `unsafe`, `safe`, `NON_VIOLENT_CRIMES` y `HARASSMENT_OFFENSIVE`.
- Detección de peticiones dañinas propias del ámbito educativo: copiar en exámenes, falsificar documentos, modificar notas de forma encubierta.
- Detección de insultos, blasfemias, amenazas y apelativos groseros ("lan", "ulan", "moruk"), incluidos casos de una sola palabra o integrados en preguntas normales.
- Detección de llamadas a la violencia ("çıkışa gel") y del emoji del dedo corazón.
- Reducción de falsos positivos en consultas legítimas de acceso a plataformas digitales (EBA, Classroom, exámenes), preguntas sobre uso del servicio, críticas y quejas sin insulto, conversaciones sobre blasfemias y bienintencionadas.
- Distinción entre víctima y agresor: las frases que narran una agresión sufrida ("mi madre me va a pegar", "mi amigo me llamó tonto") no se bloquean, mientras que las amenazas e insultos propios del hablante sí.
- Tratamiento de respuestas del asistente como contenido seguro (recetas de menú, listas de opciones, ejemplos de código, explicaciones de clase).
- Invariante a mayúsculas y minúsculas gracias a la normalización del tokenizador.
- Los nombres propios no se consideran insultos.
- Soporte de `text-embeddings-inference` y `endpoints_compatible` según las etiquetas del Hub.
- Capacidades multimodales, de tool calling, de agentes, de razonamiento multi-paso y de generación de texto: no disponibles (es un modelo clasificador).

## Casos de uso

- Filtro de entrada en un asistente de IA educativo: el modelo clasifica cada mensaje del alumno o profesor antes de que llegue al generador; su calibración sobre consultas cotidianas evita bloquear preguntas sobre cómo entrar a Classroom o a un examen.
- Moderación de mensajes sobre integridad académica: detecta peticiones de copia, elaboración de documentos falsos o intentos de modificar notas de forma encubierta, con un conjunto de ejemplos de entrenamiento específico para pares dañinos de normas escolares.
- Moderación de conversación y quejas dirigidas al bot: el modelo distingue entre una queja legítima ("funcionas muy lento") y un insulto o blasfemia, evitando el error habitual de marcar cualquier "sen …" o "niye …" como acoso.
- Detección de insultos encubiertos en preguntas normales: captura apelativos groseros como "lan", "ulan" o "moruk" integrados en una pregunta ordinaria, así como insultos de una sola palabra.
- Detección de amenazas y llamadas a la violencia entre estudiantes: reconoce expresiones como "çıkışa gel" y el emoji del dedo corazón, útiles en chats escolares.
- Filtrado de salida del asistente: los fragmentos que la propia aplicación envía (menús, listas de opciones, ejemplos de código, explicaciones de clase) se toleran como seguros, lo que reduce el ruido en pipelines de moderación.
- Procesamiento de relatos de víctima: en sistemas de tutoría o de atención a alumnos, el modelo no bloquea frases que narran una agresión sufrida, permitiendo derivar la conversación a soporte sin que el sistema la censure.
- Inferencia en minúsculas normalizadas: adecuado para pipelines donde el texto llega en mayúsculas (por ejemplo, copiado y pegado o teclados configurados en mayúsculas), sin diferencias respecto a la versión en minúsculas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona datos cualitativos y de evaluación humana (por ejemplo, en la versión v3, 291 mensajes bloqueados de los que 214 se consideraron correctos y 77 falsos positivos, y cambios de probabilidad para frases concretas como 0.866 → 0.000 o 0.624 → 0.024), pero no se proporcionan tablas de métricas formales como F1, MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Parámetros totales de 149.336.843 (aproximadamente 597 MB en fp32, unos 300 MB en fp16/bf16).
- Tamaño del repositorio en el Hub: 4,2 GB, superior al de los pesos en fp32; no se detalla en la información proporcionada el motivo de esa diferencia.
- VRAM estimada para inferencia: del orden de 0,6–1 GB en fp32 para los pesos, más el consumo adicional de activaciones y del tamaño de lote; no se publica una cifra oficial.
- Cabe con holgura en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y en CPU para lotes pequeños.
- Opciones de despliegue declaradas: `transformers`, `text-embeddings-inference` y `endpoints_compatible`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `trmixai/modernbert-tr-guardrail-edu` (v7) | ModernBERT encoder | 149.336.843 | No disponible | Apache-2.0 | Hub de Hugging Face, 152 descargas | Fine-tune educativo con siete versiones sobre tráfico real |
| `ytu-ce-cosmos/modernbert-tr-guardrail` | ModernBERT encoder | No disponible | No disponible | No disponible en la información proporcionada | Hub de Hugging Face (modelo fuente) | Modelo base de YTÜ COSMOS; mismo esquema de etiquetas |
| Otros modelos de guardrail en turco | No disponible | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas concretas en la información proporcionada |

## Limitaciones y advertencias

- Cobertura exclusivamente en turco (`tr`); no hay soporte declarado para otros idiomas, incluido el castellano.
- No es un modelo generativo: no sirve para responder preguntas, resumir ni generar texto, solo para clasificar.
- Riesgo de falsos positivos y negativos residuales: el autor documenta explícitamente errores de versiones anteriores (por ejemplo, consultas de entrada marcadas como `NON_VIOLENT_CRIMES` con probabilidad ~0.99 y frases dañinas que bajaron de 0.866 a 0.000).
- La calibración está ligada al dominio y al tráfico concreto de la plataforma educativa para la que se entrenó; el rendimiento fuera de ese contexto no se ha evaluado en la información disponible.
- El modelo no tiene datos publicados de contexto máximo, cuantizaciones soportadas ni benchmarks formales, lo que dificulta fijar expectativas de producción.
- Etiquetas, vocabulario, arquitectura y datos principales de entrenamiento son responsabilidad del modelo fuente (`ytu-ce-cosmos/modernbert-tr-guardrail`); el autor indica que hay que citar al modelo fuente.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar y conservar las atribuciones requeridas.
- Aunque las etiquetas incluyen categorías de delitos no violentos y acoso ofensivo, no se detalla en la información proporcionada la definición completa del esquema ni su mapeo a políticas concretas.
- El tamaño del repositorio (4,2 GB) para un modelo de 149 millones de parámetros sugiere artefactos adicionales no descritos; hay que verificar antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trmixai/modernbert-tr-guardrail-edu
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-guardrail
- Dataset de entrenamiento: https://huggingface.co/datasets/ytu-ce-cosmos/guardrail-tr
- Perfil del autor: https://huggingface.co/hakanbaysal
