# ZaynIkhlaq/qwen2.5-0.5b-urdu-english

## Resumen

`ZaynIkhlaq/qwen2.5-0.5b-urdu-english` es un ajuste fino bilingüe urdu-inglés construido sobre el modelo base `Qwen/Qwen2.5-0.5B` (no la variante Instruct). Lo desarrolla Zayn Ikhlaq como proyecto de la asignatura CS-417 Large Language Models en NUST SEECS. El objetivo es disponer de un asistente pequeño capaz de responder tanto en urdu como en inglés, un caso poco cubierto en modelos de menos de 1.000 millones de parámetros.

El entrenamiento se hizo en dos fases con LoRA, ambas en una GPU Colab T4 gratuita: primero un preentrenamiento continuo sobre 8 millones de tokens (75 % urdu, 25 % inglés de replay procedente de FineWeb) y después un ajuste de instrucciones en formato ChatML con 14.698 conversaciones bilingües. Los pesos publicados en la raíz del repositorio son el modelo fusionado final (base + adaptador de preentrenamiento continuo + adaptador de SFT), y todos los adaptadores intermedios quedan archivados en `adapters/`.

Su relevancia es fundamentalmente metodológica y educativa: demuestra que con un presupuesto mínimo de cómputo se puede mejorar de forma sustancial la perplejidad en urdu de un modelo de 0,5B y que el preentrenamiento continuo antes del SFT supera al SFT directo en métricas de fluidez y traducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, modelo base Qwen2.5-0.5B) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (el ejemplo de la model card usa `torch.float32`; no se documentan GGUF ni cuantizaciones de 4/8 bits) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers); adaptadores LoRA archivados en `adapters/` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2 decoder-only de 0,5B de Qwen y no introduce cambios estructurales: el ajuste se realiza íntegramente mediante LoRA. La primera fase es un preentrenamiento continuo sobre 8 millones de tokens con una mezcla de 75 % urdu (corpus del Assignment 1 del curso, limpiado y deduplicado) y 25 % inglés de replay tomado de `HuggingFaceFW/fineweb` (muestra sample-10BT). La segunda fase es un ajuste de instrucciones en plantilla ChatML sobre 14.698 conversaciones bilingües (instrucciones en urdu, instrucciones en inglés y traducción inglés↔urdu), con la pérdida calculada únicamente sobre la respuesta.

La innovación destacable no está en la arquitectura sino en el procedimiento y en un detalle de inferencia documentado por el autor: el checkpoint base nunca entrenó el token `<|im_end|>`, que comparte embedding de salida con unos 2.500 tokens no usados. La model card incluye un `LogitsProcessor` (`MergeEndGroup`) que agrupa esos tokens en `<|im_end|>` para que las respuestas terminen correctamente. Los datos de instrucciones provienen de `large-traversaal/urdu-instruct`, `yahma/alpaca-cleaned` y `Helsinki-NLP/opus-100` (en-ur). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en urdu e inglés, con cambio de idioma guiado por el idioma del usuario mediante un prompt de sistema específico.
- Seguimiento de instrucciones sencillas en ambos idiomas (la model card lo limita explícitamente a instrucciones simples).
- Traducción inglés↔urdu, aunque el propio autor la describe como "laxa" (chrF de 41,0 en la evaluación con juez LLM).
- Resumen de texto, con la advertencia de que en urdu tiende a copiar el pasaje en lugar de resumirlo.
- Respuesta a preguntas de conocimiento general, con alta tasa de errores factuales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento con etiquetas think, visión, audio ni otras modalidades.
- No se documenta ventana de contexto extendida ni capacidades de código o matemáticas más allá de lo heredado del modelo base.

## Casos de uso

- Asistente conversacional bilingüe de bajo coste: el modelo responde en urdu cuando el usuario escribe en urdu y en inglés cuando escribe en inglés, usando el prompt de sistema con el que fue ajustado. Es adecuado para prototipos y demos en navegador (el autor publica una demo en `urdu.deeznust.com`).
- Traducción automática inglés↔urdu en entornos con recursos muy limitados: con chrF de 41,0 frente a 7,6 de Qwen2.5-0.5B-Instruct, sirve para borradores o pretraducción que después revise un traductor humano, no para publicación directa.
- Generación de resúmenes de documentos en urdu para triaje interno: útil como primera pasada para identificar el tema de un texto, sabiendo que el modelo tiende a extractar en lugar de parafrasear.
- Investigación académica sobre preentrenamiento continuo multilingüe: el repositorio incluye todos los adaptadores de cada ejecución y los logs en `results/`, lo que permite reproducir y comparar mezclas de datos (100 %, 75 % y 50 % de urdu).
- Educación y docencia en LLM: el proyecto está documentado con informe, código y script de reproducción, y se entrenó en una T4 gratuita, por lo que es un caso de estudio asequible para cursos de procesamiento de lenguaje natural.
- Chatbot de atención básica en urdu para consultas frecuentes no factuales (saludos, instrucciones de procedimiento, plantillas): el modelo sigue instrucciones simples con fluidez suficiente, siempre que no se le pidan datos verificables.
- Evaluación comparativa de técnicas de ajuste: sirve como línea base para medir el efecto del preentrenamiento continuo frente al SFT directo en modelos de menos de 1.000 millones de parámetros.

## Benchmarks y rendimiento

Perplejidad sobre texto retenido (300 bloques de 512 tokens; menor es mejor):

| Modelo | Urdu | Ingles (FineWeb) | Ingles (WikiText-2) |
|---|---|---|---|
| Qwen2.5-0.5B base | 16,39 | 20,56 | 16,77 |
| Qwen2.5-0.5B-Instruct | 17,67 | 22,07 | 18,24 |
| CPT, 100 % urdu | 6,39 | 24,67 | 20,29 |
| CPT, 75 % urdu (primer paso de este modelo) | 6,82 | 20,83 | 17,77 |
| CPT, 50 % urdu | 7,35 | 20,49 | 17,39 |

Puntuaciones de un juez LLM (Gemini 3.8 Flash, escala 1 a 5) sobre 60 prompts bilingües (preguntas y respuestas, resumen, traducción):

| Sistema | Global | Prompts en urdu | Fluidez en urdu | Prompts en ingles | Traduccion chrF |
|---|---|---|---|---|---|
| Qwen2.5-0.5B base | 1,81 | 1,53 | 1,17 | 2,08 | 3,7 |
| Qwen2.5-0.5B-Instruct, prompt por defecto | 2,85 | 1,98 | 1,57 | 3,72 | 7,6 |
| SFT directo, sin CPT | 3,65 | 2,94 | 2,67 | 4,36 | 32,8 |
| Este modelo (CPT 75 % urdu y despues SFT) | 3,87 | 3,31 | 3,60 | 4,43 | 41,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El autor ejecuta el ejemplo en `torch.float32`, lo que para un modelo de 0,5B implica del orden de 2 GB de pesos más el coste de activaciones y KV cache; no se documenta el consumo medido.
- GPU recomendadas: no se especifican. El entrenamiento se realizó en una NVIDIA T4 de Colab gratuita, lo que indica que el ajuste cabe en GPUs de gama de entrada con 16 GB.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles (etiqueta `endpoints_compatible`). No se documentan llama.cpp, Ollama ni vLLM, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.
- Nota operativa: el tamaño del repositorio es de 2,7 GB, muy superior al de un checkpoint de 0,5B en fp16, porque incluye los adaptadores de todas las ejecuciones y los resultados de evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento relevante |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-0.5B urdu-english) | 0,5B (heredados del base) | No disponible | Apache-2.0 | ur, en | Perplejidad en urdu 6,82; juez global 3,87; chrF 41,0 |
| Qwen2.5-0.5B base | 0,5B | No disponible | Apache-2.0 | Multilingue | Perplejidad en urdu 16,39; juez global 1,81 |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible | Apache-2.0 | Multilingue | Perplejidad en urdu 17,67; juez global 2,85 |
| SFT directo sin CPT (variante del mismo autor) | 0,5B | No disponible | Apache-2.0 | ur, en | Juez global 3,65; chrF 32,8 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre corpus académicos de urdu y FineWeb en inglés hereda los sesgos de esas fuentes.
- Riesgo de alucinación alto: el autor advierte explícitamente de que el modelo se equivoca en datos factuales y puede nombrar con total confianza una capital incorrecta. No debe usarse para nada que dependa de hechos verificables.
- Los resúmenes en urdu tienden a copiar el pasaje original en lugar de sintetizarlo.
- Las traducciones son imprecisas ("loose"), con chrF de 41,0 sobre 100, insuficiente para uso profesional sin revisión.
- Limitación de idioma: solo urdu e inglés; no hay evaluación en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el corpus de urdu del Assignment 1 no se redistribuye en el repositorio, lo que puede afectar a la reproducibilidad y a la trazabilidad de los datos de entrenamiento.
- Caveat de producción importante: el modelo base nunca entrenó el token `<|im_end|>`, por lo que sin el `LogitsProcessor` `MergeEndGroup` documentado en la model card las respuestas pueden no terminar correctamente. Cualquier despliegue en producción debe incorporar ese procesador o un mecanismo equivalente.
- Requiere usar el prompt de sistema exacto con el que se ajustó; no se garantiza el comportamiento con otras plantillas.
- El modelo se entrenó durante unas pocas horas de GPU; la calidad está acotada por ese presupuesto y por el tamaño de 0,5B.
- No se documenta soporte de tool calling ni de agentes, por lo que no es apto para flujos automatizados que requieran invocar herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZaynIkhlaq/qwen2.5-0.5b-urdu-english
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Codigo, informe y reproduccion: https://github.com/ZaynIkhlaq/llm-project
- Informe del proyecto: https://github.com/ZaynIkhlaq/llm-project/blob/main/report/report.pdf
- Demo en navegador: https://urdu.deeznust.com
- Dataset de instrucciones en urdu: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset Alpaca limpio: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
