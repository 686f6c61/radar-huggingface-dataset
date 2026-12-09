# yuSSelSelim/ayas-duzeltici-8b-lora

## Resumen

Ayas-Düzeltici 8B es un adaptador LoRA de rango 32 entrenado sobre el modelo base Qwen/Qwen3-8B para la corrección ortográfica y gramatical del turco. Lo desarrolla el usuario de Hugging Face yuSSelSelim y resuelve un problema muy concreto: corregir errores de escritura en turco (fallos de teclado Q/F, caracteres turcos ausentes, partículas de/da/ki/mi, armonía vocálica en sufijos, abreviaturas y errores comunes según las normas de la Türk Dil Kurumu) sin alterar el significado ni el estilo del texto original. Es relevante porque demuestra que un adaptador pequeño (0,4 GB en el repositorio) sobre un modelo de 8B puede superar en una tarea acotada a modelos mucho más grandes, y porque publica mediciones detalladas junto con el código de evaluación.

El adaptador no está pensado para usarse de forma aislada: el autor insiste en integrarlo en un flujo completo (`ayas-duzelt`) que encadena reglas previas, el modelo, protección morfológica con zeyrek, reparación ortográfica, protección de direcciones y reglas TDK deterministas. Con ese flujo alcanza un 95,9 % de frases exactamente correctas en un conjunto realista de 316 frases y un 97,3 % en un examen reservado de 150 frases, frente al 62,3 % y 63,3 % del Qwen3-8B base. La licencia es Apache-2.0 y el modelo está orientado a inferencia en servidor con vLLM o PEFT; existe además una variante MLX 4-bit para Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | no disponible (adaptador LoRA r=32, α=64 sobre todas las capas lineales; el modelo base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B; entrada recomendada de una sola frase de hasta 400 caracteres) |
| Tipos de cuantizacion | bf16 (adaptador); existe variante MLX 4-bit publicada aparte |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 32 y α=64 sobre todas las capas lineales del Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`). El entrenamiento se realizó sobre 235.318 ejemplos que combinan el split de entrenamiento de GECTurk (excluyendo el conjunto de test), frases de la Wikipedia en turco, frases formales y coloquiales generadas con Qwen3.8-27B y filtradas por auto-consistencia, y errores generados programáticamente (teclado Q/F, ausencia de caracteres turcos, partículas de/da/ki/mi, abreviaturas, armonía de sufijos, formas dialectales y errores frecuentes). Los objetivos se limpiaron con reglas TDK. Se ejecutaron 7.350 pasos (aproximadamente una época) con learning rate 2e-4 sobre una única GPU AMD Instinct MI300X.

La innovación principal no está en la arquitectura sino en el flujo de inferencia: el modelo se entrena con un system prompt fijo (en turco, disponible en la model card) que le instruye a corregir según TDK sin cambiar el significado, devolviendo solo el texto corregido. Se debe desactivar el modo de razonamiento de Qwen3 (`enable_thinking=False`) y usar temperatura 0. El autor recomienda no invocar el modelo aislado, sino a través del pipeline del repositorio, que añade capas deterministas de protección y corrección que elevan la precisión final.

## Capacidades

- Corrección ortográfica en turco: errores de teclado Q/F, caracteres turcos faltantes (ç, ğ, ı, ö, ş, ü).
- Corrección gramatical según normas TDK: partículas de/da/ki/mi, armonía vocálica en sufijos, sufijos de abreviaturas y números.
- Normalización de formas coloquiales y de registro en correspondencia oficial.
- Preservación del texto correcto: devuelve la frase intacta si no detecta errores (0 cambios en 106 y 61 frases correctas en las pruebas del autor).
- Generación de texto conversacional (pipeline text-generation, tags conversational).
- No soporta visión, audio ni tool calling de forma nativa; el adaptador está especializado en una única tarea.
- Capacidad multilingüe limitada al turco; no se documenta rendimiento en otros idiomas.
- Entrada recomendada de una sola frase de hasta 400 caracteres; el pipeline del repositorio segmenta textos largos.

## Casos de uso

- Corrección de textos de atención al cliente: integrado en un servicio de chat o correo, el adaptador normaliza las respuestas de agentes antes de enviarlas, corrigiendo caracteres turcos ausentes y partículas mal escritas sin alterar el contenido.
- Preprocesado de corpus para NLP en turco: limpiar comentarios, reseñas o textos de redes sociales antes de indexarlos o entrenar otros modelos, reduciendo el ruido ortográfico de forma automática.
- Revisión de correspondencia oficial: el modelo está entrenado para normalizar el registro coloquial hacia fórmulas de correspondencia formal, útil en administraciones o empresas que redactan en turco.
- Corrección en editores y extensiones de escritura: desplegado con vLLM y expuesto vía API compatible con OpenAI, puede alimentar un corrector en tiempo real en un editor de texto o en un CMS.
- Aseguramiento de calidad en localización: verificar traducciones al turco generadas por otros sistemas y corregir errores de sufijos y armonía vocálica antes de publicar.
- Despliegue local en Mac para revisión personal: la variante MLX 4-bit permite ejecutar el flujo completo en equipos Apple Silicon sin GPU dedicada, útil para periodistas, estudiantes o traductores que trabajan con textos turcos.
- Generación de datos sintéticos corregidos: usar el pipeline para producir pares error-corrección de alta calidad que sirvan para entrenar modelos más pequeños de corrección.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje de frases exactamente correctas, conjuntos escritos a mano):

| Modelo / configuración | Test realista (316) | Examen-2 (150, no usado en desarrollo) | Cambios innecesarios en frases correctas |
|---|---|---|---|
| Qwen3-8B base (solo modelo) | 62,3 | 63,3 | 18/106 · 12/61 |
| Qwen3.8-27B FP8 (solo modelo) | 81,0 | 82,0 | 12/106 · 3/61 |
| Ayas-Düzeltici (solo modelo, bf16) | 93,4 | 97,3 | 1/106 · 0/61 |
| Ayas-Düzeltici (flujo completo, MLX 4-bit) | 95,9 | 97,3 | 0/106 · 0/61 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas de la tarea de corrección.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB; requiere cargar el modelo base Qwen3-8B completo (aproximadamente 16 GB en bf16, 8-9 GB en cuantización de 8 bits, 5-6 GB en 4 bits).
- GPU recomendadas para servidor: AMD Instinct MI300X (usada en el entrenamiento), NVIDIA A100, H100 o L40S para bf16 con vLLM y múltiples adaptadores LoRA.
- Cabe en GPU de consumo: RTX 4090 (24 GB) en bf16 o 8 bits; RTX 3090, 4080 o 4070 Ti en 4 bits. En Apple Silicon, la variante MLX 4-bit está pensada para ejecución local.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules`, PEFT directamente, o MLX para Mac. También es posible servir el modelo base con llama.cpp/Ollama en GGUF y aplicar el adaptador, aunque el autor no lo documenta.
- Latencia y throughput: no disponibles en la información proporcionada. Con temperatura 0 y entradas de una frase (≤400 caracteres) la generación es corta, por lo que el coste dominante es el prefill del prompt de sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ayas-Düzeltici 8B | LoRA sobre 8B | no disponible | Corrección ortográfica/gramatical turca con pipeline determinista | Apache-2.0 | Hugging Face (adaptador + MLX 4-bit) |
| Qwen3-8B base | 8B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Qwen3.8-27B FP8 | 27B | no disponible | Modelo generalista de mayor tamaño | no disponible | no disponible |
| GECTurk (referencia de datos) | no aplica | no aplica | Corpus de corrección gramatical turca usado en el entrenamiento | Apache-2.0 | Hugging Face (dataset) |

La comparación relevante es con el modelo base y con el 27B: el adaptador supera a ambos en la tarea específica (93,4-97,3 % frente a 62,3-82,0 %) con un coste de inferencia mucho menor que el 27B.

## Limitaciones y advertencias

- Especializado exclusivamente en turco; no se ha evaluado su comportamiento en otros idiomas y el adaptador puede degradar el rendimiento general del modelo base fuera de la tarea.
- Diseñado para una sola frase de hasta 400 caracteres; sin el pipeline del repositorio, los textos largos no se segmentan y la calidad puede caer.
- Requiere el system prompt exacto de entrenamiento y `enable_thinking=False` con temperatura 0; otros ajustes pueden producir explicaciones o cambios de estilo no deseados.
- Riesgo de sobrecorrección en textos con variantes dialectales o nombres propios; el autor mitiga esto con capas de protección en el pipeline, pero el modelo aislado no las incluye.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a entradas adversarias.
- Aunque la licencia es Apache-2.0, el dataset de entrenamiento es CC BY-SA 4.0 y las frases de Wikipedia también; el autor incluye un archivo NOTICE con las atribuciones, que conviene revisar antes de un uso comercial a gran escala.
- El repositorio tiene pocas descargas (24) y ningún "like"; es un proyecto reciente y de un solo autor, sin validación independiente de los resultados publicados.
- No hay datos publicados de latencia, throughput ni consumo de memoria en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuSSelSelim/ayas-duzeltici-8b-lora
- Variante MLX 4-bit: https://huggingface.co/yuSSelSelim/ayas-duzeltici-8b-mlx-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/yuSSelSelim/ayas-duzeltici-veri
- Repositorio con código, reglas y mediciones: https://github.com/yuSSelSelim/ayas-duzeltici
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
