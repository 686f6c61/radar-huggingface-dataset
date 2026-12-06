# pranil00/ONIX-Mathstral-7B-v0.1-GGUF

## Resumen

ONIX-Mathstral-7B-v0.1-GGUF es una cuantización en formato GGUF (concretamente Q4_K_M) del modelo Mathstral-7B-v0.1, desarrollado originalmente por Mistral AI. La versión cuantizada la publica el usuario pranil00 bajo la etiqueta "ONIX Community", y está pensada para ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama, reduciendo el peso de los pesos a unos 4,07 GB. El modelo base es un transformer denso de 7.248.023.552 parámetros (aproximadamente 7,25 mil millones) especializado en razonamiento matemático.

Mathstral-7B-v0.1 se construye sobre la arquitectura Mistral 7B y se afina específicamente para tareas de matemáticas y razonamiento científico, siendo un modelo de referencia en la familia Mistral para benchmarks como MATH o GSM8K. Esta ficha describe la variante cuantizada, que hereda las capacidades del modelo base pero con menor precisión numérica en los pesos.

La relevancia de esta publicación radica en que permite desplegar un modelo matemático de 7B en GPUs de consumo o incluso en CPU, manteniendo la licencia Apache 2.0 del modelo original. La ficha se basa únicamente en la información disponible en Hugging Face y en la model card; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Mistral 7B) |
| Parametros totales | 7.248.023.552 (7,25 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral 7B usa 32.768 tokens, dato no confirmado aqui) |
| Tipos de cuantizacion | Q4_K_M (esta publicacion); otras cuantizaciones del modelo base no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Q4_K_M de 4,07 GB) |

## Arquitectura y entrenamiento

El modelo base Mathstral-7B-v0.1 es un transformer denso de Mistral AI derivado de la arquitectura Mistral 7B, con atención de ventana deslizante y aproximadamente 7,25 mil millones de parámetros. Está afinado específicamente para tareas matemáticas y de razonamiento científico, lo que lo diferencia del Mistral 7B Instruct generalista.

La variante aquí descrita no aporta entrenamiento adicional: es una conversión de pesos a GGUF Q4_K_M realizada, según la model card, "en Apple Silicon Metal" y verificada mediante llama.cpp. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en esta publicación. La cuantización Q4_K_M aplica cuantización de 4 bits con escalas por bloque, lo que reduce el tamaño a 4,07 GB a costa de una ligera pérdida de precisión numérica.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos.
- Resolución de problemas de matemáticas (aritmética, álgebra, cálculo) y razonamiento científico.
- Generación de código con orientación matemática y algorítmica (heredada del modelo base).
- Conversación multi-turno (etiqueta conversational en Hugging Face).
- Compatibilidad con endpoints (endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, visión o audio en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Resolución de problemas matemáticos en entornos educativos: el modelo puede generar soluciones paso a paso para ejercicios de álgebra y cálculo, aprovechando su afinado específico en matemáticas.
- Asistente de estudio offline: al caber en 4,07 GB, puede ejecutarse en un portátil con Ollama para practicar problemas sin conexión.
- Generación de código científico: puede ayudar a escribir scripts de cálculo numérico o álgebra simbólica en Python.
- Prototipado rápido en investigación: permite validar pipelines de razonamiento matemático antes de escalar a modelos mayores.
- Preprocesado de datos matemáticos: puede generar o completar pares pregunta-respuesta para construir datasets de entrenamiento.
- Despliegue en CPU o GPU de gama media: adecuado para demos locales o entornos con recursos limitados mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta cuantización. El modelo base Mathstral-7B-v0.1 sí cuenta con resultados publicados por Mistral AI (por ejemplo en MATH y GSM8K), pero no se reproducen aquí al no estar incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB con Q4_K_M (pesos de 4,07 GB más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090; A100/H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con 6 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (ollama run pranil00/ONIX-Mathstral-7B-v0.1-GGUF), y servidores compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-Mathstral-7B-v0.1-GGUF (esta publicacion) | 7,25 B | No disponible | Apache 2.0 | GGUF Q4_K_M | Cuantizacion de Mathstral-7B |
| mistralai/Mathstral-7B-v0.1 | 7,25 B | No disponible en esta ficha | Apache 2.0 | safetensors | Modelo base original de Mistral AI |
| Mistral 7B Instruct | 7,25 B | 32.768 (segun documentacion de Mistral, no verificado aqui) | Apache 2.0 | safetensors, GGUF | Generalista, no especializado en matematicas |

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce pérdida de precisión numérica, lo que puede afectar a cálculos matemáticos exactos.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en pasos de razonamiento largos.
- No se dispone de información sobre sesgos conocidos ni sobre idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base.
- Publicación con pocas descargas (91) y sin likes, por lo que la verificación comunitaria es limitada.
- La model card no documenta tool calling ni capacidades de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/ONIX-Mathstral-7B-v0.1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mathstral-7B-v0.1
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
