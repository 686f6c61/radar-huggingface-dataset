# Suhail1011/qwen3-4b-entity-extraction-lora

## Resumen

El modelo `qwen3-4b-entity-extraction-lora` es un adaptador LoRA (entrenado con QLoRA y la librería Unsloth) sobre el modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, una versión cuantizada a 4 bits de Qwen3-4B-Instruct. Lo desarrolla el usuario Suhail1011 y su propósito es muy concreto: extraer entidades nombradas de texto en inglés y devolverlas en un esquema JSON fijo, con una lista de cadenas literales por cada tipo grueso de Few-NERD (person, organization, location, building, art, product, event, other).

El problema que resuelve es la extracción de información estructurada fiable: en lugar de un modelo de clasificación de tokens clásico, se aprovecha la capacidad generativa de un modelo de 4.000 millones de parámetros para producir directamente JSON válido conforme a un esquema, algo útil en pipelines de información donde se necesita un formato estable. El adaptador pesa apenas 0,1 GB, lo que lo hace muy ligero de distribuir frente a los pesos completos del modelo base.

Es relevante ahora por su enfoque práctico y reproducible: entrena con 20.000 frases de Few-NERD en una GPU de portátil de 6 GB (RTX 1000 Ada Laptop), publica el código, los tests y la evaluación en un repositorio de GitHub, y reporta mejoras sustanciales frente al modelo base en zero-shot (F1 micro de 53,99 a 77,44). La licencia del adaptador es Apache 2.0 y el modelo base también es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Qwen3-4B-Instruct); LoRA r=16, alpha=16 en todas las proyecciones de atención y MLP |
| Parametros totales | No disponible (el adaptador LoRA es de 0,1 GB; el modelo base Qwen3-4B tiene aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit) durante el entrenamiento QLoRA; el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre un transformer decoder de la familia Qwen3 (Qwen3-4B-Instruct-2507), cuantizado a 4 bits con bitsandbytes. El entrenamiento es QLoRA: base en 4 bits congelada, adaptadores LoRA de rango 16 y alpha 16, dropout 0,0, aplicados a todas las proyecciones de atención y MLP. Se usa AdamW de 8 bits, learning rate 0,0002, schedule lineal con warmup de 0,03, batch efectivo de 8 × 2 (acumulación) y semilla 3407, durante 1 época y 1250 pasos. La pérdida final de entrenamiento fue de 0,0831.

Los datos son 20.000 frases de entrenamiento de Few-NERD (muestreo con semilla), con la pérdida calculada únicamente sobre la respuesta JSON. El entrenamiento completo tardó 125 minutos en una NVIDIA RTX 1000 Ada Generation Laptop GPU de 6 GB, con un pico de memoria reservada de PyTorch de 10,45 GB, superior a la VRAM de la GPU, por lo que el exceso se desbordó a memoria compartida del sistema bajo WSL. No se mencionan fases de RLHF o DPO; el ajuste es supervisado sobre el formato de salida. La innovación principal es el formateo estructurado: el modelo aprende a emitir un objeto JSON con una lista de cadenas verbatim por cada tipo de entidad.

## Capacidades

- Extracción de entidades nombradas en inglés con salida JSON conforme a un esquema fijo de ocho tipos gruesos (person, organization, location, building, art, product, event, other).
- Generación de texto conversacional y de instrucciones, heredada del modelo base Qwen3-4B-Instruct.
- Salida estructurada: el modelo produce JSON válido en el 100 % de los casos evaluados con el prompt de sistema de entrenamiento.
- Extracción de entidades como cadenas literales (verbatim), normalizadas en la evaluación por caso y espacios.
- Capacidad multilingüe: limitada al inglés según la model card (el modelo base Qwen3 soporta más idiomas, pero el adaptador solo se ha entrenado y evaluado en inglés).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en el adaptador.
- No se documenta un modo de razonamiento (thinking) específico para el adaptador; las etiquetas think del modelo base no se han entrenado explícitamente aquí.

## Casos de uso

- Extracción de entidades en pipelines de información: procesar frases o titulares en inglés y obtener un JSON con personas, organizaciones y lugares listo para indexar en una base de datos o motor de búsqueda; el adaptador garantiza esquema válido y mejora el F1 frente al modelo base.
- Enriquecimiento de contenidos de Wikipedia o corpus enciclopédicos: dado que Few-NERD proviene de Wikipedia, el adaptador es especialmente adecuado para etiquetar artículos y construir grafos de conocimiento con entidades de tipo person, organization y location.
- Anonimización o redacción asistida: detectar nombres de personas y organizaciones en textos en inglés antes de aplicar una capa de seudonimización, usando la salida JSON como lista de spans a sustituir.
- Preprocesamiento para sistemas de recuperación aumentada (RAG): extraer entidades de documentos antes de la indexación para enriquecer metadatos y mejorar el filtrado por entidad en la búsqueda.
- Análisis de noticias y monitorización de medios: extraer organizaciones, eventos y productos de titulares y párrafos en inglés para alimentar paneles de seguimiento de marcas o de actualidad.
- Generación de datasets etiquetados: usar el adaptador para preetiquetar grandes volúmenes de texto en inglés y revisar después manualmente, reduciendo el coste de anotación frente a un etiquetado desde cero.
- Prototipado rápido en investigación: al ser un adaptador de 0,1 GB sobre un modelo de 4B, se puede desplegar en entornos con recursos limitados para experimentar con extracción estructurada sin infraestructura pesada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de test de Few-NERD supervisado, subconjunto fijo de 1000 frases (semilla 42, revisión `205f3e9`), con el mismo prompt de sistema y decodificación greedy. Porcentajes con intervalos bootstrap del 95 %.

| Modelo | F1 micro | Precisión | Recall | Exact match | Esquema válido |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (zero-shot) | 53,99 [51,85–56,29] | 50,54 | 57,95 | 20,70 [18,10–23,30] | 99,10 |
| Este adaptador | 77,44 [75,39–79,39] | 75,74 | 79,20 | 55,50 [52,40–58,50] | 100,00 |

F1 por tipo de entidad:

| Tipo | Entidades gold | Zero-shot | Este adaptador |
|---|---|---|---|
| person | 507 | 73,98 | 89,39 |
| organization | 429 | 51,16 | 71,30 |
| location | 694 | 60,99 | 83,91 |
| building | 139 | 55,75 | 68,24 |
| art | 133 | 56,03 | 82,13 |
| product | 127 | 35,90 | 59,76 |
| event | 100 | 30,08 | 50,98 |
| other | 280 | 28,28 | 69,85 |

El emparejamiento se hace sobre cadenas normalizadas por caso y espacios, por tipo, como multiconjunto (las menciones repetidas cuentan).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es de 0,1 GB; el modelo base Qwen3-4B en 4 bits requiere aproximadamente 2,5–3 GB de VRAM, y en fp16 alrededor de 8 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para la base en 4 bits (el propio autor entrenó en una RTX 1000 Ada Laptop de 6 GB); para fp16 se recomiendan 8–12 GB (RTX 3060/4060 Ti, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en 4 bits cabe en tarjetas de 6 GB o más; en fp16 necesita al menos 8 GB.
- Opciones de despliegue: la model card usa Unsloth (`FastLanguageModel.from_pretrained(..., load_in_4bit=True)`); al ser un adaptador PEFT, también puede cargarse con Transformers + PEFT. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de entrenamiento: pico de memoria reservada de PyTorch de 10,45 GB, con desbordamiento a memoria compartida del sistema bajo WSL en una GPU de 6 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 micro (Few-NERD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-4B + LoRA) | ~4B (base) + adaptador 0,1 GB | No disponible | 77,44 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (zero-shot) | ~4B | No disponible | 53,99 | Apache 2.0 | Hugging Face |
| Otros adaptadores NER sobre LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otras alternativas comparables en la información proporcionada; la única comparación documentada es contra el modelo base en zero-shot.

## Limitaciones y advertencias

- Dominio restringido: Few-NERD es texto de Wikipedia; se espera menor calidad en otros dominios (noticias, redes sociales, documentos técnicos).
- Etiquetado IO en Few-NERD: dos entidades adyacentes del mismo tipo aparecen como un único span en las etiquetas, lo que puede afectar a la evaluación y a la salida en esos casos.
- Entrenado y evaluado sobre frases individuales, no sobre documentos completos; el rendimiento en documentos largos no está validado.
- Solo inglés: el adaptador no se ha entrenado ni evaluado en otros idiomas.
- Riesgo de alucinación: como modelo generativo, puede producir entidades que no aparecen literalmente en el texto o JSON con campos mal formados fuera del prompt de entrenamiento; el autor recomienda usar el prompt de sistema y el parser del repositorio.
- Dependencia del prompt: el modelo fue entrenado con un prompt de sistema concreto (`structured_extraction.prompt`); usar otro prompt puede degradar la calidad y la validez del esquema.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false` y provienen del propio autor.
- Licencia: el adaptador es Apache 2.0 y el modelo base también; el dataset Few-NERD es CC BY-SA 4.0, lo que conviene revisar si se redistribuyen datos derivados.
- Sin datos de benchmarks de terceros ni de latencia/throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suhail1011/qwen3-4b-entity-extraction-lora
- Repositorio de código, tests y evaluación: https://github.com/suhail1011/structured-extraction-qlora
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
- Referencia del dataset (Ding et al., 2021): no disponible en la información proporcionada
- Unsloth: https://github.com/unslothai/unsloth
