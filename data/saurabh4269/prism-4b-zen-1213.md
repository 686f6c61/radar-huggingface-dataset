# saurabh4269/Prism-4B-Zen-1213

## Resumen

Prism-4B-Zen-1213 es un modelo de extracción de información derivado de Qwen/Qwen3-4B-Instruct-2507 mediante un ajuste fino con LoRA de tipo completion-only sobre las matrices fusionadas en BF16. Lo publica el usuario saurabh4269 y su propósito es convertir texto libre y una pregunta en una salida JSON conforme a un esquema proporcionado por el usuario. El entrenamiento se realizó sobre 384 documentos generados de forma programática con sus correspondientes objetivos JSON calculados, sin usar registros de competición ni de práctica de tipo SOB.

El modelo conserva la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros totales y una ventana de contexto nativa de 262.144 tokens. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors (8,1 GB de repositorio), con soporte declarado para transformers, vLLM y text-generation-inference.

Su relevancia es acotada: se trata de un ajuste muy especializado, con cero descargas y cero likes en el momento de la consulta, orientado a pipelines de extracción estructurada donde se controla el esquema JSON de salida. El autor advierte explícitamente de que la aritmética, el OCR y la recuperación en contexto largo pueden fallar, y recomienda validar las respuestas antes de confiar en ellas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (configuración nativa preservada) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no documenta otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros, y aplica un ajuste fino con LoRA en modo completion-only (la pérdida se calcula únicamente sobre los tokens de la respuesta) sobre los pesos fusionados en BF16. El conjunto de entrenamiento lo componen 384 documentos generados de forma programática junto con objetivos JSON calculados automáticamente. No se emplearon registros de competición ni de práctica de tipo SOB. El desarrollo del modelo fue asistido por IA, según declara el autor.

La innovación principal no está en la arquitectura, sino en la plantilla Jinja que acompaña a los pesos: cuando el mensaje de usuario no incluye un mensaje de sistema, la plantilla inyecta las instrucciones de extracción y deriva pistas aritméticas opcionales a partir del texto del documento mediante operaciones Jinja estándar. Esta variante (Zen) comparte los mismos pesos fusionados que la variante «beam» y se diferencia únicamente por la plantilla revisada, que ofrece resúmenes aritméticos opcionales de listas de ítems, tramos de GST y saldos acumulados calculados solo con el mensaje de usuario actual.

## Capacidades

- Extracción de información estructurada: recibe texto, una pregunta y un JSON Schema en el mensaje de usuario y devuelve un JSON conforme al esquema.
- Generación de JSON validable: el formato de salida está pensado para ser parseado y validado por máquinas.
- Razonamiento aritmético limitado: la plantilla puede generar resúmenes aritméticos opcionales (listas de ítems, tramos de GST, saldos acumulados), pero el autor advierte de que la aritmética puede fallar.
- Procesamiento de contexto largo: conserva la ventana nativa de 262.144 tokens, aunque la recuperación en contexto largo puede fallar según el autor.
- Conversación multi-turno: la etiqueta conversational está presente en los metadatos del modelo.
- Compatibilidad con tooling de despliegue: soporte declarado para vLLM y text-generation-inference, además de transformers.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no documentado.
- Modo thinking, visión o audio: no documentado.

## Casos de uso

- Extracción de campos de facturas y recibos: se envía el texto OCR del documento junto con un JSON Schema de campos (importe, fecha, emisor, tramos de impuestos) y el modelo devuelve el JSON estructurado; la plantilla añade resúmenes aritméticos de los tramos de GST y del saldo acumulado, útiles para comprobaciones posteriores.
- Digitalización de formularios y documentos administrativos: conversión de texto libre en registros JSON normalizados que alimentan una base de datos o un ERP, con validación del esquema antes de la inserción.
- Enriquecimiento de registros en pipelines ETL: el modelo actúa como paso de transformación texto a JSON dentro de un flujo de datos, con decodificación greedy para maximizar la determinación de la salida.
- Extracción de entidades en documentación técnica o legal: dada una pregunta concreta y un esquema de entidades, se obtienen los valores relevantes del documento para su revisión humana.
- Clasificación y etiquetado estructurado por lotes: procesamiento de grandes volúmenes de documentos con un esquema fijo, desplegado en vLLM para aprovechar el batching continuo.
- Prototipado de asistentes de consulta documental: combinación del modelo con un recuperador previo para responder preguntas puntuales sobre documentos, validando siempre la salida JSON antes de mostrarla al usuario.
- Preprocesado para sistemas de contabilidad: extracción de líneas de detalle y totales con pistas aritméticas generadas por la plantilla, sujetas a verificación con reglas de negocio externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB de pesos, con overhead adicional.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5-3 GB de pesos, con overhead adicional.
- GPU recomendadas para producción: A100, H100 o L40S para servir con vLLM o TGI con batching; una RTX 4090 (24 GB) cubre con holgura la inferencia en BF16 a contextos moderados.
- GPU de consumo: cabe en tarjetas de 16 GB o más en BF16 para contextos cortos; en 8 o 4 bits podría ejecutarse en tarjetas de 8-12 GB, aunque el autor no documenta cuantizaciones publicadas.
- Opciones de despliegue: transformers, vLLM y text-generation-inference según los metadatos; llama.cpp u Ollama requerirían conversión a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles.
- Nota de configuración: el autor recomienda decodificación greedy y el uso de la plantilla Jinja incluida, que inyecta las instrucciones de extracción cuando no hay mensaje de sistema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-4B-Zen-1213 | 4.022 M | 262.144 | Extracción JSON con esquema | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4.000 M aprox. | 262.144 | Instrucción general | Apache 2.0 | Hugging Face (modelo base, ampliamente usado) |
| Alternativas especializadas en extracción JSON de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con su modelo base: Prism-4B-Zen-1213 hereda la arquitectura y la ventana de contexto de Qwen3-4B-Instruct-2507, pero sustituye el comportamiento generalista por un ajuste específico de extracción con esquema, a costa de perder capacidades generales y de un conjunto de entrenamiento muy reducido (384 documentos). No se dispone de datos de benchmarks que permitan comparar su rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy pequeño (384 documentos generados programáticamente), lo que limita la generalización a dominios y formatos no representados en esa distribución.
- El autor advierte de que la aritmética puede fallar; los resúmenes de tramos de GST y saldos acumulados deben verificarse con reglas externas.
- El OCR y la recuperación en contexto largo pueden fallar pese a la ventana de 262.144 tokens; el contexto largo no garantiza una recuperación fiable.
- Riesgo de alucinación en campos JSON: la salida puede ser sintácticamente válida pero semánticamente incorrecta, por lo que es imprescindible validar contra el esquema y contra reglas de negocio.
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3-4B-Instruct-2507, podría heredar sesgos del modelo base, no evaluados en esta ficha.
- Idiomas soportados: no disponibles; no hay evaluación multilingüe publicada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y recomienda validar las respuestas antes de confiar en ellas.
- El modelo no tiene descargas ni likes en el momento de la consulta, y el desarrollo fue asistido por IA; no hay evidencia de uso en producción.
- La plantilla Jinja es parte funcional del modelo: usar una plantilla distinta puede degradar la calidad de la extracción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Zen-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
