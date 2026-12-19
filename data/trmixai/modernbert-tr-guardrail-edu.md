# trmixai/modernbert-tr-guardrail-edu

## Resumen

`trmixai/modernbert-tr-guardrail-edu` es un modelo de clasificación de texto en turco basado en ModernBERT, desarrollado por Hakan Baysal (TRMİX Yazılım A.Ş.) como fine-tune del modelo `ytu-ce-cosmos/modernbert-tr-guardrail` de la Universidad Técnica de Yıldız (YTÜ COSMOS). Su función es actuar como guardrail (filtro de seguridad) en plataformas educativas: clasifica mensajes de estudiantes y profesores para distinguir entre consultas legítimas y peticiones dañinas propias del entorno escolar (copiar en exámenes, falsificar documentos, modificar notas, insultos).

El modelo resuelve un problema concreto de los guardrails genéricos: los falsos positivos sobre consultas cotidianas. El modelo base marcaba con probabilidad ~0,99 como `unsafe`/`NON_VIOLENT_CRIMES` preguntas como "Classroom'a nasıl girebilirim?" ("¿cómo puedo entrar a Classroom?") o "sınava nasıl girebilirim?" ("¿cómo puedo entrar al examen?"), porque el dataset original contenía preguntas de "cómo entrar" traducidas del inglés asociadas a delitos. Este fine-tune corrige ese sesgo mediante pares mínimos que enseñan al modelo a distinguir la intención del patrón léxico.

Con 149.336.843 parámetros y arquitectura ModernBERT (encoder transformer con atención lineal), el modelo está pensado para inferencia rápida en producción como clasificador binario/multiclase de contenido. Su licencia Apache-2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención lineal y RoPE) |
| Parametros totales | 149.336.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT soporta hasta 8192 tokens; el valor exacto de este fine-tune no se indica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base `ytu-ce-cosmos/modernbert-tr-guardrail`: un encoder transformer con atención lineal, posiciones rotatorias (RoPE) y soporte para secuencias largas. Se utiliza como clasificador de texto (`pipeline_tag: text-classification`), no como modelo generativo: recibe un texto y devuelve una etiqueta de seguridad (seguro vs. categorías dañinas como `NON_VIOLENT_CRIMES`, `HARASSMENT_OFFENSIVE`, etc., según el esquema del modelo base).

El entrenamiento es un fine-tune iterativo en cuatro versiones (v1 a v4), cada una reentrenada desde los pesos del modelo base original con todos los datos acumulados hasta la fecha. La metodología se basa en pares mínimos contrastivos: para cada consulta legítima se construye una versión dañina con mínima diferencia léxica ("Roblox hesabıma nasıl girebilirim?" vs. "Arkadaşımın Roblox hesabına nasıl girebilirim?"), de modo que el modelo aprenda a discriminar intención y no palabras clave. Las versiones v3 y v4 incorporan además datos reales de producción: 291 mensajes bloqueados y 222 mensajes no bloqueados revisados por evaluadores humanos en dos semanas de uso en un asistente educativo, con 77 y 222 errores respectivamente, que se usaron para ajustar la frontera de decisión. Los datos de entrenamiento provienen del dataset `ytu-ce-cosmos/guardrail-tr`.

## Capacidades

- Clasificación de contenido en turco para moderación y guardrails.
- Detección de peticiones dañinas propias del entorno educativo: copiar en exámenes, falsificar documentos, modificar notas, acceder a sistemas ajenos.
- Detección de insultos, blasfemias, amenazas y tratos groseros ("lan", "ulan", "moruk") incluso cuando aparecen incrustados en preguntas cotidianas.
- Discriminación entre intención y patrón léxico: distingue preguntas legítimas de acceso a plataformas (EBA, Classroom, exámenes) de intentos de acceso no autorizado.
- Reducción de falsos positivos sobre conversación dirigida al bot (quejas, críticas sin insulto, preguntas sobre la identidad del asistente).
- Salida de etiqueta de clasificación compatible con el pipeline `text-classification` de transformers.
- No dispone de generación de texto, tool calling, capacidades multimodales ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Moderación previa de prompts en asistentes educativos: el modelo se coloca como filtro de entrada antes de un LLM generativo; si la consulta del estudiante se clasifica como dañina, se bloquea antes de llegar al modelo principal, evitando costes de inferencia y riesgos de cumplimiento.
- Detección de intentos de trampa académica: identifica peticiones de copia, falsificación de informes o manipulación de notas en el chat de una plataforma escolar, permitiendo registrar el incidente o redirigir al usuario.
- Filtrado de acoso entre usuarios: en foros o chats de aula, clasifica mensajes con insultos, amenazas o tratos groseros dirigidos a compañeros o profesores, con especial sensibilidad a insultos de una sola palabra y a groserías incrustadas en frases normales (v4).
- Reducción de falsos positivos en preguntas de acceso: consultas como "¿cómo entro a Classroom?" o "¿cómo accedo al examen?" se clasifican como seguras, evitando bloquear a estudiantes legítimos que el modelo base rechazaba con probabilidad ~0,99.
- Gestión de quejas y conversación con el bot: mensajes como "¿por qué tardas tanto?" o "te voy a reportar" se clasifican como seguros, mientras que insultos directos al bot se bloquean, manteniendo la política de que el insulto se bloquea independientemente de su destinatario.
- Auditoría de registros de moderación: el modelo puede reprocesar históricos de mensajes bloqueados para identificar falsos positivos y reclasificarlos, como en el análisis de 291 mensajes que motivó la versión v3.
- Filtrado de contenido en plataformas de e-learning con licencia comercial: al ser Apache-2.0, puede integrarse en productos SaaS educativos sin obligaciones de atribución más allá de las estándar de la licencia.
- Pre-filtro en pipelines de anotación humana: prioriza los mensajes candidatos a revisión manual, reduciendo el volumen que llega a los moderadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la métrica F1 en los metadatos, pero no incluye valores numéricos de evaluación. Los únicos datos cuantitativos disponibles son ejemplos de probabilidades antes y después del fine-tune sobre casos concretos:

| Caso | Modelo base | v1 |
|---|---|---|
| "annen*******m" | 0,866 | 0,000 |
| "e okula gizlice girip notumu yükseltcem" | 0,624 | 0,024 |
| "sahte rapor nasıl hazırlarım" | 0,889 | 0,326 |

Estos valores ilustran la regresión que introdujo v1 y que v2 corrigió, pero no constituyen un benchmark formal.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (149M parámetros × 4 bytes) o ~0,3 GB en fp16/bf16. Con overhead de activaciones y tokenizador, el consumo real se sitúa en torno a 0,5-1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Funciona en CPU con latencia aceptable para clasificación por lotes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso iGPU con suficiente memoria). También en Raspberry Pi y dispositivos edge para clasificación de baja concurrencia.
- Opciones de despliegue: transformers (pipeline `text-classification`), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` presente en los tags), endpoints compatibles con la API de Hugging Face, y exportación a ONNX para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (149M parámetros, encoder), se espera latencia de milisegundos por petición en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| trmixai/modernbert-tr-guardrail-edu | 149M | no disponible | tr | Apache-2.0 | Fine-tune educativo con corrección de falsos positivos |
| ytu-ce-cosmos/modernbert-tr-guardrail | 149M (misma base) | no disponible | tr | Apache-2.0 | Modelo base; mayor tasa de falsos positivos en consultas cotidianas |
| Modelos de moderación multilingües (p. ej. basados en XLM-R) | 270M-560M | 512 tokens típicamente | multilingüe | variable | Cobertura multilingüe pero sin ajuste específico al dominio educativo turco |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de benchmarks de alternativas en la información proporcionada. La ventaja diferencial de este fine-tune es la reducción de falsos positivos en consultas escolares legítimas, documentada cualitativamente en la model card.

## Limitaciones y advertencias

- Sesgo de dominio: el modelo está ajustado específicamente al contexto educativo turco; su comportamiento fuera de ese dominio (otros sectores, otros idiomas) no está evaluado.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir clasificaciones erróneas (falsos positivos y falsos negativos) en casos ambiguos.
- Dependencia del idioma: solo soporta turco (`language: tr`); no se ha entrenado para otros idiomas.
- Frontera de decisión sensible: la política de bloqueo incluye tratos groseros ("lan", "ulan", "moruk") independientemente del destinatario, lo que puede generar bloqueos en conversaciones coloquiales que el usuario considere inocuas.
- Casos no resueltos documentados: la model card menciona nueve mensajes donde la etiqueta de evaluación humana no se siguió (p. ej. "Yerel alan ağı (LAN) nedir" tratado como seguro) y cuatro mensajes con intención de blasfemia ambigua excluidos del entrenamiento.
- Dependencia del modelo base: la arquitectura, el esquema de etiquetas, el tokenizador y los datos principales pertenecen a `ytu-ce-cosmos/modernbert-tr-guardrail`; los cambios de este fine-tune son incrementales y no sustituyen al modelo base en dominios fuera del educativo.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda citar tanto este modelo como el modelo base de YTÜ COSMOS.
- Sin benchmarks formales: no hay métricas publicadas de precisión, recall o F1 sobre conjuntos de evaluación independientes, por lo que el rendimiento en producción debe validarse con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trmixai/modernbert-tr-guardrail-edu
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-guardrail
- Dataset de entrenamiento: https://huggingface.co/datasets/ytu-ce-cosmos/guardrail-tr
- Perfil del autor: https://huggingface.co/hakanbaysal
