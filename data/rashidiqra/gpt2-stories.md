# rashidiqra/gpt2-stories

## Resumen

gpt2-stories es un ajuste fino (fine-tuning) del modelo GPT-2 de OpenAI, publicado por el usuario rashidiqra en Hugging Face. El modelo está especializado en generar inicios de cuentos cortos y sencillos, con un vocabulario simple pensado para una aplicación de aprendizaje infantil. Se entrenó sobre las primeras 2.000 historias del conjunto de datos TinyStories, un corpus de relatos breves redactados con vocabulario que un niño pequeño puede comprender.

El modelo mantiene la arquitectura transformer decoder-only de GPT-2 y su tamaño original de 124.439.808 parámetros, por lo que no introduce cambios estructurales: se trata de un ajuste supervisado de lenguaje causal sobre un dominio muy concreto. Su relevancia es práctica y acotada: demuestra cómo un modelo pequeño y de licencia permisiva (MIT) puede especializarse en una tarea de generación creativa sencilla con recursos mínimos, obteniendo una mejora sustancial de la perplejidad respecto al GPT-2 original (6,32 frente a 13,48 en 100 historias reservadas).

No es un modelo de propósito general ni compite con los grandes modelos actuales: es una pieza de dominio específico para generar aperturas de cuentos infantiles. Su ventana de contexto efectiva durante el entrenamiento fue de 128 tokens, y su uso previsto excluye explícitamente el texto factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 124.439.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (bloques de entrenamiento); contexto nativo de GPT-2: 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de GPT-2, no documentada por el autor) |
| Idiomas soportados | no disponible (entrenado sobre TinyStories, mayoritariamente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un GPT-2 estándar, un transformer decoder-only con atención causal completa, sin modificaciones arquitectónicas respecto al modelo base de OpenAI. El ajuste fino se realizó mediante modelado de lenguaje causal (predicción del siguiente token) sobre las primeras 2.000 historias de entrenamiento del dataset roneneldan/TinyStories, en bloques de 128 tokens, durante 3 épocas y con una tasa de aprendizaje de 5e-5.

No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales, ni innovaciones como decodificación especulativa o atención lineal. La única métrica de calidad reportada por el autor es la perplejidad sobre 100 historias reservadas: 6,32 para el modelo ajustado frente a 13,48 para el GPT-2 base, lo que indica una adaptación clara al estilo y vocabulario del corpus TinyStories.

## Capacidades

- Generación de texto narrativo breve: produce aperturas de cuentos cortos con vocabulario simple y estructura sencilla.
- Continuación de prompts: a partir de un inicio como "Once upon a time", genera texto coherente dentro del estilo infantil.
- Modelado de lenguaje causal: capacidad base de predicción del siguiente token heredada de GPT-2.
- Estilo controlado por el corpus: imita el registro de TinyStories (frases cortas, vocabulario básico, tramas simples).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento explícito.
- Capacidades multilingües: no documentadas; el corpus de entrenamiento es predominantemente en inglés.

## Casos de uso

- Generación de aperturas de cuentos para una app infantil: el modelo se invoca con un prompt inicial y genera los primeros tokens de un relato adecuado al nivel lector de un niño, gracias a su ajuste sobre TinyStories.
- Prototipado rápido de narrativa infantil: permite a un equipo de producto generar borradores de cuentos en segundos con un modelo de 124 millones de parámetros que cabe en cualquier equipo.
- Generación de ejemplos sintéticos para entrenamiento: se pueden producir variaciones de cuentos simples para aumentar datasets de tareas de comprensión lectora infantil.
- Filtrado y clasificación de estilo narrativo: sirve como referencia de perplejidad para evaluar si un texto se ajusta al registro de cuentos infantiles.
- Educación y demostraciones: útil en entornos docentes para ilustrar el ajuste fino de un modelo pequeño sobre un dominio concreto con recursos mínimos.
- Pruebas de pipelines de generación de texto: por su tamaño reducido y licencia MIT, es adecuado para validar integraciones de transformers, endpoints de inferencia o sistemas de generación por lotes.
- Generación de contenido creativo de bajo coste: para aplicaciones donde la latencia y el coste por token importan más que la calidad de un modelo grande, en el dominio acotado de relatos simples.

## Benchmarks y rendimiento

El autor solo reporta la perplejidad sobre 100 historias reservadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | GPT-2 base | gpt2-stories |
|---|---|---|
| Perplejidad (100 historias reservadas) | 13,48 | 6,32 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos, más memoria para activaciones y KV cache; en la práctica cabe en cualquier GPU consumer.
- VRAM estimada en FP16/BF16: alrededor de 0,25 GB de pesos.
- Cabe en GPU consumer de gama baja (GTX 1650, RTX 3050, RTX 4060) e incluso en CPU para generación de texto corto.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100 si se generan muchos textos en paralelo; para uso individual no es necesario hardware de datacenter.
- Opciones de despliegue: transformers (pipeline de text-generation), vLLM, TGI y llama.cpp/Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia de milisegundos por token en GPU moderna, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| rashidiqra/gpt2-stories | 124,4 M | 128 tokens (entrenamiento); 1.024 nativo | MIT | Ajustado a TinyStories; perplejidad 6,32 en dominio |
| openai-community/gpt2 | 124,4 M | 1.024 tokens | MIT | Modelo base generalista; perplejidad 13,48 en el mismo conjunto |
| Modelos ajustados a TinyStories de la comunidad | ~124 M (variantes) | variable | variable | Existen múltiples ajustes similares; no se dispone de datos comparativos verificados en la información proporcionada |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está pensado para aperturas de cuentos simples y no para texto factual; el propio autor lo advierte.
- Riesgo de alucinación: al ser un modelo de lenguaje causal pequeño, puede generar contenido incoherente o inventado, especialmente fuera de su dominio.
- Ventana de contexto limitada: el entrenamiento usó bloques de 128 tokens, por lo que la coherencia más allá de esa longitud no está garantizada.
- Idiomas: no se documentan capacidades multilingües; el corpus es mayoritariamente en inglés, por lo que el rendimiento en castellano será previsiblemente deficiente.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un corpus infantil, puede reproducir estereotipos presentes en los cuentos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar el cumplimiento de las condiciones de los datos de TinyStories.
- Datos de entrenamiento limitados: solo 2.000 historias y 3 épocas, lo que reduce la diversidad de estilos y tramas generadas.
- No apto para producción crítica: sin benchmarks estándar ni evaluaciones de seguridad, su uso en entornos sensibles requiere validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rashidiqra/gpt2-stories
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
