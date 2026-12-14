# Ziyad-Moh/ToneShift-Qwen3-4B

## Resumen

ToneShift-Qwen3-4B es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen3-4B, desarrollado por un equipo de cuatro autores en el marco del diploma de Inteligencia Artificial de KAUST Academy. Su proposito es transformar mensajes informales en arabe y en ingles en correos electronicos profesionales de ambito laboral, preservando la informacion esencial y el significado original. El proyecto es de naturaleza academica y bilingue (arabe e ingles).

El repositorio no contiene el modelo completo, sino unicamente el adaptador LoRA y el tokenizer, por lo que requiere cargar el modelo base Qwen3-4B para su uso. El adaptador tiene 33.030.144 parametros entrenables sobre un total de 4.055.498.240 parametros del modelo base. La arquitectura subyacente es un modelo de lenguaje causal (transformer decoder-only) de la familia Qwen3, con 4.000 millones de parametros.

Es relevante ahora como ejemplo de adaptacion ligera (PEFT) para una tarea concreta de reescritura de tono en un contexto bilingue arabe-ingles, un nicho poco cubierto. No obstante, el propio autor advierte de que se trata de un prototipo de investigacion academica, no listo para produccion, y que en su evaluacion preliminar el adaptador no supero al modelo base en la metrica de exito global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), modelo base Qwen3-4B; adaptador LoRA sobre el mismo |
| Parametros totales | 4.055.498.240 (modelo base); 33.030.144 entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento; cuantizaciones del modelo base no especificadas |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | no disponible (sujeta a la licencia upstream del modelo base; la redistribucion del adaptador y del dataset esta pendiente de revision) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre Qwen/Qwen3-4B, un modelo de lenguaje causal de 4.000 millones de parametros. La configuracion LoRA emplea rango 16, alpha 32 y dropout 0.05, con cuantizacion de 4 bits NF4 del modelo base durante el entrenamiento. El entrenamiento se realizo en Kaggle sobre dos GPU NVIDIA Tesla T4, durante 3 epocas, con un conjunto de solo 20 ejemplos de entrenamiento y 5 de validacion. La perdida final de entrenamiento fue de 0,437964 y la de validacion de 0,489309.

El sistema completo ToneShift descrito por los autores incluye ademas orquestacion con LangGraph, extraccion de hechos, validacion, aclaracion, memoria conversacional y revision de correos; sin embargo, estos componentes de aplicacion no forman parte del adaptador LoRA publicado. No se detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; el ajuste es exclusivamente supervisado mediante LoRA.

## Capacidades

- Transformacion de tono de informal a formal en arabe e ingles.
- Redaccion de correos electronicos profesionales de ambito laboral.
- Conversion de dialecto arabe a arabe estandar moderno (MSA).
- Reescritura de ingles informal a formal.
- Transformacion bilingue de tono (arabe-ingles).
- Generacion de texto conversacional (pipeline text-generation).
- Preservacion de informacion esencial y del significado (objetivo declarado, con limitaciones de recall segun la evaluacion).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Redaccion de correos laborales a partir de mensajes informales: el adaptador convierte un mensaje rapido de chat en un correo formal, manteniendo los datos clave (fechas, nombres, peticiones) gracias al ajuste especifico de la tarea.
- Normalizacion de dialecto arabe a arabe estandar moderno: util para comunicaciones corporativas donde se exige registro formal en MSA a partir de mensajes en dialecto.
- Reescritura de ingles informal a formal: para equipos que redactan en ingles y necesitan elevar el registro de comunicaciones internas o externas.
- Flujos bilingues arabe-ingles en entornos corporativos: permite transformar el tono en ambos idiomas dentro de un mismo pipeline de comunicacion.
- Base para prototipos de asistentes de comunicacion profesional: el adaptador puede integrarse en un sistema mayor (como el LangGraph descrito por los autores) para extraccion de hechos, validacion y revision de correos.
- Investigacion academica en PEFT y adaptacion ligera: sirve como ejemplo reproducible de QLoRA sobre Qwen3-4B para tareas de reescritura controlada.
- Generacion asistida de borradores de correo con revision humana obligatoria: adecuado en entornos donde un revisor valida el resultado antes del envio.

## Benchmarks y rendimiento

Evaluacion preliminar sobre 20 ejemplos retenidos con 67 hechos requeridos (juez automatico independiente; resultados provisionales):

| Modelo | Precision de hechos | Recall de hechos | Exito global |
| --- | ---: | ---: | ---: |
| Qwen3-4B base | 100,00% | 73,13% | 60,00% |
| Qwen3-4B fine-tuned (adaptador) | 97,37% | 55,22% | 30,00% |
| Qwen3-8B teacher | 100,00% | 41,79% | 20,00% |
| ToneShift V10 | 100,00% | 49,25% | 40,00% |

El adaptador fine-tuned no supero al modelo base en la metrica de exito global. El protocolo de evaluacion requirio prompts de recuperacion simplificados para algunas salidas, lo que limita las comparaciones directas. La verificacion humana independiente esta pendiente.

## Requisitos de hardware

- Requiere el modelo base Qwen/Qwen3-4B ademas del adaptador; el adaptador por si solo no es inferible.
- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo de 4.000 millones de parametros, la inferencia en 4 bits NF4 (configuracion probada) reduce los requisitos frente a precision completa, aunque no se publican cifras concretas.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA Tesla T4; la configuracion cuantizada probada usa NVIDIA CUDA. No se especifican GPU de inferencia recomendadas.
- Compatibilidad con GPU de consumo: no verificada; los autores indican que la ejecucion fisica en maquina local permanece sin verificar.
- Opciones de despliegue: requiere PyTorch, Transformers, PEFT, Accelerate y bitsandbytes en versiones compatibles. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToneShift-Qwen3-4B (adaptador) | 4.055.498.240 (base) + 33.030.144 (adaptador) | no disponible | LoRA/QLoRA para transformacion de tono bilingue | no disponible | Hugging Face (adaptador) |
| Qwen3-4B base | 4.000 millones aprox. | no disponible | LLM causal generalista | sujeta a licencia upstream de Qwen | Hugging Face |
| Qwen3-8B (teacher en la evaluacion) | 8.000 millones aprox. | no disponible | LLM causal generalista | sujeta a licencia upstream de Qwen | Hugging Face |

No se dispone de informacion sobre otros adaptadores comparables de transformacion de tono arabe-ingles en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de fine-tuning muy pequeno (20 ejemplos) y conjunto de evaluacion limitado (20 ejemplos, 5 de validacion).
- Posibles omisiones semanticas y alucinaciones en el texto generado.
- Fiabilidad limitada del juez automatico empleado en la evaluacion.
- Verificacion humana independiente pendiente.
- El adaptador no supero al modelo base en exito global segun la evaluacion preliminar.
- Ejecucion fisica en maquina local sin verificar.
- Procedencia y licencia del dataset pendientes de revision.
- Licencia de redistribucion del adaptador pendiente de revision; el modelo base queda sujeto a su licencia upstream.
- Todos los correos generados requieren revision humana.
- Prototipo de investigacion academica, no establecido como listo para produccion.
- No se documentan sesgos especificos, aunque al ser un modelo bilingue entrenado con datos limitados puede heredar sesgos del modelo base y del dataset.
- Cobertura limitada a arabe e ingles; no se documenta soporte de otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ziyad-Moh/ToneShift-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
