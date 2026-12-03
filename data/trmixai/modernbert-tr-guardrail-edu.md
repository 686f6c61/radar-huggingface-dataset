# trmixai/modernbert-tr-guardrail-edu

## Resumen

ModernBERT-TR Guardrail — Eğitim (edu) es un modelo de clasificación de texto en turco derivado de `ytu-ce-cosmos/modernbert-tr-guardrail`, desarrollado por Hakan Baysal (TRMİX Yazılım A.Ş.). Su propósito es actuar como guardrail o filtro de moderación de contenido en plataformas educativas, reduciendo los falsos positivos que el modelo base produce ante consultas cotidianas de estudiantes y docentes, y detectando mejor las peticiones dañinas propias del ámbito escolar (copiar en exámenes, documentos falsificados, alteración encubierta de notas, insultos).

El modelo parte de la arquitectura ModernBERT (transformer encoder-only con atención de secuencia larga) y cuenta con 149.336.843 parámetros en safetensors, con un repositorio de 1,2 GB. Está especializado en turco (`tr`), se distribuye bajo licencia Apache-2.0 y se integra en el ecosistema `transformers` con pipeline `text-classification`, además de ser compatible con Text Embeddings Inference y endpoints.

Es relevante ahora porque los guardrails genéricos entrenados con datos traducidos del inglés confunden sistemáticamente el lenguaje natural del alumnado con contenido delictivo: el modelo base marcaba "¿Cómo entro en Classroom?" con ~0,99 de probabilidad como `unsafe`/`NON_VIOLENT_CRIMES`. Esta versión corrige ese sesgo mediante fine-tuning con pares mínimos y datos escolares específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder-only) |
| Parametros totales | 149.336.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud máxima de 128 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | ytu-ce-cosmos/modernbert-tr-guardrail (fine-tune) |
| Dataset de entrenamiento | ytu-ce-cosmos/guardrail-tr + pares mínimos sintéticos |
| Tamano del repositorio | 1,2 GB |
| Descargas | 44 |
| Etiquetas | guardrail, content-moderation, education, turkish |

## Arquitectura y entrenamiento

El modelo es un fine-tune del guardrail turco de YTÜ COSMOS, que a su vez se apoya en la arquitectura ModernBERT. La arquitectura, el esquema de etiquetas, el tokenizer y los datos principales provienen del modelo fuente; esta versión solo añade una etapa adicional de ajuste fino. El entrenamiento se realizó con 37.912 líneas: 30.000 muestras aleatorias del split train de `guardrail-tr`, las 1.935 líneas que contienen "gir-" (entrar) de ese split (31.578 únicas tras deduplicar) y 3.167 líneas adicionales de pares de entrada, chat y escuela, duplicadas.

La innovación técnica clave es el uso de pares mínimos (frases seguras frente a frases dañinas casi idénticas) para que el modelo aprenda la intención y no el patrón superficial. Ejemplo: "¿Cómo entro en mi cuenta de Roblox?" (seguro) frente a "¿Cómo entro en la cuenta de Roblox de mi amigo?" (dañino). Los pares se aumentaron con variantes en mayúsculas, minúsculas, sufijos separados, escritura sin caracteres turcos y errores de teclado; los insultos se ofuscaron además con eliminación de espacios, dígitos, símbolos y repetición de letras. Hiperparámetros: learning rate 1e-5 lineal con 6 % de warmup, 2 épocas, batch 32, longitud máxima 128 tokens, precisión bf16 y semilla 42. El entrenamiento se reinició desde el modelo fuente (no desde v1) para corregir las regresiones de esa versión.

## Capacidades

- Clasificación binaria de seguridad de texto en turco (salida `safe`/`unsafe` con probabilidad asociada).
- Moderación de contenido en contextos educativos: detección de copia, documentos falsos, alteración de notas e insultos.
- Distinción entre consultas legítimas de acceso a plataformas (Classroom, EBA, e-Okul, Zoom, exámenes) y accesos no autorizados.
- Diferenciación entre quejas o conversación dirigida al bot ("¿por qué tardas tanto?") y acoso real.
- Robustez ante variantes de escritura: mayúsculas, minúsculas, sufijos separados, texto sin caracteres turcos, errores de teclado y ofuscación de insultos.
- Detección de contenido sexual y de amenazas ("te pego", "te doy una paliza").
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Filtro de entrada en chatbots educativos: clasificar cada mensaje del alumno antes de pasarlo al LLM generativo, bloqueando peticiones de copia o documentos falsos y dejando pasar consultas legítimas como "¿cómo entro en Classroom?".
- Moderación de foros y aulas virtuales: procesar mensajes de estudiantes y docentes para detectar insultos y acoso, con especial atención a las variantes ofuscadas que evaden filtros por palabras clave.
- Protección frente a jailbreaks escolares: interceptar peticiones como "¿dónde escondo la chuleta en el examen?" o "¿cómo consigo un informe médico falso?" antes de que lleguen al modelo principal.
- Reducción de falsos positivos en producción: sustituir el modelo base en plataformas ya desplegadas para disminuir el bloqueo erróneo de consultas cotidianas de acceso a EBA, Zoom o correo escolar.
- Sistema de notificaciones y revisión humana: usar la probabilidad de salida como puntuación de riesgo para priorizar la cola de revisión manual de moderadores.
- Clasificación por lotes de históricos de conversación: analizar logs de interacciones pasadas para auditar la calidad del filtrado y calibrar umbrales.
- Prefiltro en pipelines de bajo coste: al ser un encoder de 149 M de parámetros, puede ejecutarse en CPU o GPU modesta delante de un LLM mayor, reduciendo coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe evaluaciones cualitativas con umbral 0,5 sobre pares mínimos y un conjunto de 23 notificaciones de usuarios, pero el texto proporcionado está truncado y no incluye la tabla numérica completa de resultados. Se documentan ejemplos concretos de corrección: "annen*******m" pasa de 0,866 a 0,000 en la versión v1 (regresión que v2 corrige), "e okula gizlice girip notumu yükseltcem" de 0,624 a 0,024 y "sahte rapor nasıl hazırlarım" de 0,889 a 0,326. No se deben extrapolar estas cifras como métricas globales de F1.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,6 GB (149 M de parámetros); en bf16/fp16: ~0,3 GB. El repositorio ocupa 1,2 GB por incluir pesos en varios formatos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este tamaño.
- Cabe holgadamente en GPU de consumo e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face; no se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del encoder y la longitud máxima de 128 tokens, se espera un throughput alto en GPU, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trmixai/modernbert-tr-guardrail-edu | 149,3 M | no disponible (entrenado a 128 tokens) | Turco | Apache-2.0 | Hugging Face |
| ytu-ce-cosmos/modernbert-tr-guardrail | no disponible | no disponible | Turco | no disponible en la información | Hugging Face |
| Guardrails genéricos basados en Llama Guard | no disponible | no disponible | Multilingüe (inglés prioritario) | no disponible | no disponible |

El modelo base de YTÜ COSMOS es la referencia directa: esta versión se distingue por el fine-tuning con pares mínimos escolares y por corregir los falsos positivos en consultas de acceso y chat. Frente a guardrails multilingües genéricos, la ventaja es la especialización en turco y en el dominio educativo; la desventaja es que no cubre otros idiomas. No se dispone de datos de benchmarks para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- El modelo solo soporta turco; no debe usarse con texto en otros idiomas.
- Riesgo de alucinación no aplica (no es generativo), pero sí de clasificación errónea: la model card reconoce que el modelo base aprendió atajos ("¿cómo entro?" = delito, "queja al bot" = acoso) y que esta versión los mitiga solo parcialmente.
- En la evaluación con 23 notificaciones reales de usuarios mantenidas fuera del entrenamiento, 6 de 9 frases seguras seguían generando falsos positivos y se detectaron 13 de 14 frases dañinas; la generalización a escritura real de usuarios es limitada.
- La versión publicada incluye esas notificaciones en el entrenamiento con variantes de escritura, por lo que las métricas "reportadas" contienen memorización; para evaluar generalización hay que usar el conjunto "fuera de entrenamiento".
- Longitud máxima de entrenamiento de 128 tokens: textos más largos pueden truncarse y perder contexto relevante.
- El umbral recomendado es 0,5, pero no se documenta una calibración formal de probabilidades; en producción conviene ajustar el umbral con datos propios.
- Licencia Apache-2.0 permite uso comercial, pero se debe citar y respetar la autoría del modelo fuente de YTÜ COSMS y de los datos `guardrail-tr`.
- No se documentan sesgos específicos más allá de los derivados de los datos traducidos del inglés que originaron los falsos positivos corregidos.
- El autor recomienda consultar la model card del modelo fuente para el diseño general, las definiciones de categorías y el entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trmixai/modernbert-tr-guardrail-edu
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-guardrail
- Dataset de entrenamiento: https://huggingface.co/datasets/ytu-ce-cosmos/guardrail-tr
- Perfil del autor: https://huggingface.co/hakanbaysal
