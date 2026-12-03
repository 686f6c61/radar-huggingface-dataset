# phoenixnmb2006/qwen2.5-1.5b-legal-chatbot

## Resumen

qwen2.5-1.5b-legal-chatbot es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario phoenixnmb2006 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto conversacional orientado, segun su nombre, a dominios legales, aunque la model card no documenta el corpus de entrenamiento ni el proceso de ajuste mas alla de indicar que se uso Unsloth junto con la libreria TRL de Hugging Face. El modelo base es la version Instruct de Qwen2.5 en 1.5B parametros, cuantizada en 4 bits (bnb-4bit) por Unsloth antes del ajuste.

El modelo cuenta con 1.543.714.304 parametros totales segun los pesos en safetensors, lo que lo situa en la gama de modelos pequenos aptos para hardware de consumo. Hereda la arquitectura transformer decoder-only de la familia Qwen2.5, con una ventana de contexto de 32.768 tokens en el modelo base (dato no verificado en esta ficha, ya que la model card no lo especifica). Su relevancia practica es limitada: se trata de un ajuste fino comunitario con escasa documentacion, cero likes y 537 descargas, sin benchmarks publicados ni descripcion del dataset legal utilizado.

La ficha se elabora a partir de la informacion disponible en Hugging Face; los datos no documentados por el autor se marcan explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajustado con Unsloth + TRL |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | pesos base en bnb-4bit; el repo publicado contiene safetensors (no se listan GGUF ni otras variantes) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit, que a su vez deriva de Qwen2.5-1.5B-Instruct de Alibaba. La arquitectura subyacente es un transformer decoder-only con atencion por causalidad, tipico de la familia Qwen2, con 1.5B parametros densos. El ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica el autor, lo que sugiere un entrenamiento supervisado (SFT) con LoRA o QLoRA sobre el modelo cuantizado en 4 bits.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset legal, si hubo RLHF/DPO posterior, ni hiperparametros del ajuste. Tampoco se especifica si el adaptador se fusiono con los pesos base o si el repo contiene unicamente el resultado fusionado; el tamano del repo (6.2 GB) y la presencia de safetensors apuntan a pesos fusionados en precision completa o media, aunque no se confirma. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo Instruct base.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 1.5B parametros.
- Generacion de codigo y matematicas a nivel basico, segun las capacidades del Qwen2.5-1.5B-Instruct original.
- Soporte de tool calling / function calling: no documentado en la model card (el modelo base Qwen2.5 lo soporta, pero no se verifica en este ajuste).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card declara unicamente ingles; el modelo base Qwen2.5 es multilingue, pero el ajuste puede haber degradado otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado de asistentes legales en ingles: el modelo puede emplearse para experimentar con respuestas a consultas legales basicas en entornos de desarrollo, dado su bajo coste de inferencia y su ajuste nominal al dominio.
- Clasificacion y resumen de documentos legales en ingles: con contexto suficiente (heredado del base, hasta 32.768 tokens) puede resumir contratos o extraer clausulas en pruebas de concepto.
- Chatbot de atencion al cliente en despachos: util para respuestas frecuentes (horarios, procedimientos) siempre que se valide cada salida por riesgo de alucinacion legal.
- Generacion de borradores de correspondencia legal: redaccion de emails y plantillas simples en ingles, con revision humana obligatoria.
- Educacion y formacion juridica: explicaciones introductorias de conceptos legales para estudiantes, con advertencia explicita de que no constituye asesoramiento legal.
- Investigacion sobre fine-tuning de modelos pequenos: sirve como caso de estudio de ajuste con Unsloth/TRL sobre Qwen2.5-1.5B para comparar metodologias.
- Despliegue en hardware de consumo: al ser un modelo de 1.5B, puede ejecutarse en GPUs modestas para demos locales de asistentes legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 (1.5B parametros), 1-2 GB en cuantizacion 4 bits (GGUF Q4), aunque el repo no incluye variantes GGUF.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas (RTX 3050 en adelante), y en CPU con llama.cpp si se generan pesos GGUF.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), vLLM; llama.cpp/Ollama requeririan conversion a GGUF no incluida en el repo.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera baja latencia en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen2.5-1.5b-legal-chatbot | 1.5B | no disponible (base: 32.768) | Apache 2.0 | Hugging Face, 537 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1.2B | 128.000 | Llama 3.2 Community License | Hugging Face, muy extendido |
| Gemma 2 2B Instruct | 2.6B | 8.192 | Gemma Terms of Use | Hugging Face, ampliamente usado |

No hay datos de rendimiento publicados para el modelo ajustado, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste legal mejore al modelo base; podria incluso degradarlo.
- Riesgo elevado de alucinacion en materia legal: un modelo de 1.5B no es fiable para asesoramiento juridico; cualquier salida debe ser revisada por un profesional.
- Dataset de entrenamiento no documentado: se desconoce la procedencia, calidad y sesgos del corpus legal utilizado.
- Idioma limitado al ingles segun la model card; no se garantiza funcionamiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo comunitario con cero likes y documentacion minima: no recomendable para produccion sin evaluacion propia exhaustiva.
- El checkpoint base esta cuantizado en 4 bits (bnb-4bit), lo que puede introducir perdida de precision frente al modelo original en fp16.

## Enlaces

- Hugging Face: https://huggingface.co/phoenixnmb2006/qwen2.5-1.5b-legal-chatbot
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Qwen2.5-1.5B-Instruct (origen): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
