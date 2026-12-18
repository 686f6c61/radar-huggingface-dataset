# redorigins2/which-ai-wrote-this-roberta

## Resumen

`which-ai-wrote-this-roberta` es un modelo de clasificación de texto obtenido mediante ajuste fino de `roberta-base` (124,6 millones de parámetros) para identificar cuál de 12 fuentes concretas escribió una respuesta en inglés. El autor, `redorigins2`, lo entrena como pieza de un ensemble de detección de autoría de texto generado por IA, junto a un modelo lineal de n-gramas de caracteres y palabras.

La tarea es de clasificación multiclase cerrada: humano (respuestas de Dolly-15k), nueve modelos abiertos (Qwen2.5 3B/7B, Qwen3 8B, Llama 3.1 8B, Llama 3.2 3B, Mistral 7B, Phi-4 mini, OLMo 2 7B y SmolLM2 1.7B), Claude Sonnet 5.5 y Gemini Hydrogen. El ajuste se realizó durante 4 épocas con batch 16 y longitud máxima de 512 tokens.

Es relevante como referencia metodológica más que como detector de producción: el propio autor documenta que el modelo por sí solo alcanza 49,7 % de accuracy y macro-F1 de 0,54 sobre prompts retenidos (12 clases, azar 8 %), por debajo del baseline de n-gramas (54,7 %), y que el ensemble sube a 58,2 %. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder-only), ajuste fino de `FacebookAI/roberta-base` |
| Parametros totales | 124.654.860 (~124,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `transformers`) |
| Pipeline | text-classification |
| Tamaño del repo | 0,5 GB |
| Cabezas de salida | 12 clases (una por fuente de autoría) |

## Arquitectura y entrenamiento

Encoder transformer estilo RoBERTa con cabecera de clasificación secuencial de 12 clases. El ajuste fino se hizo sobre `roberta-base` durante 4 épocas, con batch size 16 y truncado a 512 tokens. El conjunto de entrenamiento parte de 1.000 prompts abiertos en inglés; las respuestas de Claude Sonnet 5.5 y Gemini Hydrogen se recogieron de sus aplicaciones de chat y solo cubren 150 prompts, lo que introduce un desequilibrio claro entre clases. El resto de fuentes incluye respuestas humanas de Dolly-15k y generaciones de los nueve modelos abiertos listados.

El preprocesado enmascara palabras de localización y fecha como `[LOC]` y `[DATE]`; el autor advierte de un artefacto conocido: la máscara de fecha también captura el verbo modal "may", lo que puede sesgar las predicciones en textos con ese término. No se documenta uso de RLHF ni DPO (no aplica a una tarea de clasificación), ni se distribuyen los datos de entrenamiento. El código, el protocolo y todos los resultados están en el repositorio de GitHub indicado en la model card.

## Capacidades

- Clasificación de autoría en inglés entre 12 fuentes cerradas: humano (Dolly-15k) y 11 sistemas de IA concretos.
- Salida de etiqueta de clase con puntuaciones por clase (clasificación multiclase, 12 logits).
- Funciona como componente de un ensemble junto a un clasificador lineal de n-gramas de caracteres y palabras.
- Inferencia compatible con `text-embeddings-inference` y `endpoints_compatible` según las etiquetas del Hub.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un encoder de clasificación.
- Capacidad multilingüe limitada al inglés; no hay evaluación en otros idiomas.

## Casos de uso

- Investigación sobre detección de texto generado por IA: el modelo sirve como línea base reproducible para comparar clasificadores de autoría sobre un conjunto de 12 fuentes y un protocolo publicado en GitHub.
- Análisis forense de atribución de autoría en entornos controlados: cuando se sabe que el texto proviene de una de las 12 fuentes del conjunto de entrenamiento, el modelo devuelve una distribución de probabilidad sobre ellas.
- Evaluación de sesgos de detectores: permite medir cómo el enmascarado de `[LOC]`/`[DATE]` y el desequilibrio de clases (150 prompts para Claude y Gemini frente a 1.000 para el resto) afectan a la precisión por clase.
- Componente de ensemble en pipelines de moderación o auditoría de contenido: combinado con el clasificador de n-gramas eleva la accuracy de 49,7 % a 58,2 %, útil como señal auxiliar, no como veredicto.
- Docencia y experimentación con `transformers`: al ser un ajuste de `roberta-base` con 124,7 M de parámetros, cabe en una GPU de consumo y sirve para ilustrar fine-tuning de clasificación con truncado a 512 tokens.
- Benchmarking de infraestructura de inferencia: el repo de 0,5 GB y el formato safetensors permiten desplegarlo con `text-embeddings-inference` o endpoints compatibles para medir latencia en clasificación por lotes.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, sobre prompts retenidos:

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| which-ai-wrote-this-roberta (solo) | 49,7 % | 0,54 |
| Baseline n-gramas (caracteres/palabras) | 54,7 % | no disponible |
| Ensemble (RoBERTa + n-gramas) | 58,2 % | no disponible |
| Azar (12 clases) | 8,0 % | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (124,7 M de parámetros × 4 bytes) más activaciones para secuencias de hasta 512 tokens; en fp16/bf16 baja a unos 0,25 GB.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4090, e incluso CPU para lotes pequeños.
- GPU recomendadas para producción en lote: A100, H100 o L4 si se necesita alto throughput; para uso puntual, cualquier GPU con más de 1 GB de VRAM libre.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` (etiqueta del Hub), endpoints compatibles; no hay pesos GGUF publicados para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| which-ai-wrote-this-roberta | 124,7 M | 512 tokens | Clasificación de autoría (12 clases) | no disponible | Hugging Face, 0 descargas |
| Baseline n-gramas del mismo autor | no disponible | no aplica | Clasificación de autoría (12 clases) | no disponible | Código en GitHub |
| Detectores genéricos de texto IA (p. ej. clasificadores binarios sobre RoBERTa) | ~125 M | 512 tokens | Detección binaria humano/IA | variable | no disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento frente a otros detectores en la información proporcionada; la única comparación publicada es interna (RoBERTa solo frente a n-gramas y ensemble).

## Limitaciones y advertencias

- Solo predice entre las 12 fuentes del conjunto de entrenamiento; cualquier texto de otro modelo o de otro dominio queda fuera de la tarea.
- Entrenado con respuestas cortas en inglés a prompts abiertos; el rendimiento cae en textos breves o sin formato.
- Accuracy de 49,7 % y macro-F1 de 0,54, por debajo del baseline de n-gramas (54,7 %); no es fiable como clasificador individual.
- Desequilibrio de clases: Claude y Gemini solo tienen 150 prompts frente a 1.000 del resto, lo que sesga la evaluación por clase.
- El enmascarado de fechas captura el verbo "may", introduciendo un artefacto de preprocesado.
- El autor advierte explícitamente de que no es una herramienta para acusar a nadie de usar IA.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Los datos de entrenamiento no se distribuyen, lo que dificulta la reproducibilidad completa.
- Riesgo de alucinación no aplica (no genera texto), pero sí de falsos positivos y falsos negativos en la atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redorigins2/which-ai-wrote-this-roberta
- Demo Space del ensemble: https://huggingface.co/spaces/redorigins2/which-ai-wrote-this
- Código, protocolo y resultados: https://github.com/mysticindra/which-ai-wrote-this
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
