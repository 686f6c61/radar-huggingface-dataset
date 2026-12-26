# Saadktk/qwen2.5-0.5b-urdu-cpt75-lora

## Resumen

Este repositorio contiene un adaptador LoRA sobre el modelo base Qwen2.5-0.5B, desarrollado por el autor Saadktk en el marco de un proyecto de semestre titulado "Building a Bilingual (Urdu–English) Compact Language Model via Continual Pre-Training and Instruction Tuning". El objetivo es dotar a un modelo compacto de 0.5B parámetros de capacidades bilingües en urdu e inglés mediante preentrenamiento continuado (CPT) y ajuste por instrucciones (SFT).

El modelo parte de la arquitectura Qwen2.5-0.5B (transformer denso, licencia Apache 2.0) y se ha adaptado con técnicas LoRA, entrenando sobre un corpus de urdu (Wikipedia en urdu, CC-100 Urdu y noticias auto-rastreadas) junto con datos de replay en inglés procedentes de FineWeb-Edu. La fase de SFT utilizó conjuntos como urdu-instruct, Alpaca en urdu e inglés, Aya (urdu), Dolly y XL-Sum (urdu/inglés).

Es relevante porque demuestra un flujo completo de adaptación lingüística a bajo coste para una lengua de relativamente pocos recursos como el urdu, con un adaptador de apenas 0.2 GB. La evaluación publicada mediante LLM-as-a-Judge (escala 1–5) muestra una mejora considerable en prompts en urdu (de 1.32 del modelo base a 2.59 en la variante cpt_sft), aunque a costa de un ligero descenso en prompts en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con adaptador LoRA |
| Parametros totales | 0,5B en el modelo base; tamaño del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | Urdu (ur) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) acoplado al modelo base Qwen/Qwen2.5-0.5B, un transformer denso de 0.5 mil millones de parámetros. El entrenamiento se dividió en dos fases. La primera, preentrenamiento continuado (CPT), empleó como corpus el "Assignment-1 Urdu corpus", compuesto por Wikipedia en urdu, CC-100 Urdu y noticias en urdu auto-rastreadas, complementado con datos de replay en inglés de FineWeb-Edu para mitigar el olvido catastrófico del inglés.

La segunda fase, SFT (fine-tuning supervisado), utilizó una mezcla de conjuntos de instrucciones: urdu-instruct, Alpaca en urdu e inglés, Aya (urdu), Dolly y XL-Sum (urdu/inglés). El formato de chat empleado es ChatML, con las etiquetas de control estándar de inicio y fin de mensaje. No se reportan en la model card detalles sobre el número exacto de tokens de entrenamiento, el rango/alpha del LoRA ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto bilingüe en urdu e inglés, con formato de chat ChatML.
- Ajuste por instrucciones (SFT) para tareas conversacionales en ambos idiomas.
- Razonamiento básico y seguimiento de instrucciones, limitado por el tamaño de 0.5B.
- Capacidad de respuesta a prompts en inglés heredada del modelo base, con ligeras pérdidas tras el entrenamiento en urdu.
- No se reporta soporte explícito de tool calling, function calling, agentes ni visión.
- Mejora sustancial en calidad percibida para prompts en urdu respecto al modelo base, según la evaluación LLM-as-a-Judge publicada.

## Casos de uso

- Chatbot bilingüe urdu/inglés en atención al cliente: el adaptador responde en urdu a consultas de usuarios y mantiene cobertura de inglés gracias a los datos de replay; adecuado para entornos con presupuesto computacional limitado.
- Asistencia educativa en urdu: generación de explicaciones sencillas o resúmenes en urdu sobre contenidos escolares, aprovechando la fase SFT con Alpaca y Aya.
- Resumen de noticias en urdu: uso del modelo para condensar titulares y artículos en urdu, tarea alineada con el corpus de noticias usado en el CPT y con XL-Sum.
- Prototipado académico de adaptación lingüística: sirve como plantilla LoRA reproducible para experimentos de CPT y SFT sobre lenguas de bajos recursos.
- Preprocesamiento y generación de pares de instrucción: utilidad para ampliar datasets de entrenamiento bilingües con las variantes del proyecto.
- Despliegue en edge o entornos sin GPU dedicada: con un adaptador de 0.2 GB sobre un base de 0.5B, el modelo cabe en CPU o en GPUs de gama baja para tareas de baja latencia.

## Benchmarks y rendimiento

Evaluación publicada en la model card mediante LLM-as-a-Judge (escala 1–5):

| Modelo | Overall | Prompts en urdu | Prompts en inglés |
|---|---|---|---|
| base | 2,45 | 1,32 | 3,57 |
| instruct | 2,55 | 1,75 | 3,35 |
| sft_direct | 2,88 | 2,56 | 3,20 |
| cpt_sft | 2,90 | 2,59 | 3,20 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2.5-0.5B en fp16 ocupa aproximadamente 1 GB de pesos, más el adaptador LoRA (aprox. 0,2 GB), por lo que en fp16 se sitúa en torno a 1,5–2 GB de VRAM considerando memoria de activaciones y KV cache.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; también cabe en GPU integrada o CPU.
- Compatibilidad con GPU consumer: sí, en RTX 2060/3050 en adelante y en cualquier GPU con más de 2 GB de VRAM.
- Opciones de despliegue: PEFT + transformers (según el ejemplo oficial), compatible además con llama.cpp, Ollama o TGI si se fusiona el adaptador con el base, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen2.5-0.5b-urdu-cpt75-lora (este) | 0,5B + LoRA | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1,5B | no disponible | Apache 2.0 | Hugging Face |
| Modelos de 0,5B en urdu de terceros | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información disponible modelos comparables específicos en urdu con el mismo tamaño; la comparativa se limita a las variantes del proyecto y al base original.

## Limitaciones y advertencias

- Sesgos: heredados del modelo base y del corpus de entrenamiento; no se documenta análisis de sesgo.
- Riesgo de alucinación: el propio autor advierte de errores factuales esperables dado el tamaño de 0.5B parámetros.
- Código mezclado y repetición: la model card alerta de code-switching ocasional y repeticiones, especialmente en generaciones largas en urdu.
- No apto para usos de alto impacto ("Not for high-stakes use") según el propio autor.
- El idioma inglés ha empeorado ligeramente respecto al base en la evaluación (3.57 a 3.20), pese a los datos de replay.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un adaptador LoRA: el uso comercial debe respetar también la licencia del base Qwen2.5-0.5B.
- Formato de chat ChatML obligatorio: el modelo puede degradarse si no se aplica la plantilla correcta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saadktk/qwen2.5-0.5b-urdu-cpt75-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
