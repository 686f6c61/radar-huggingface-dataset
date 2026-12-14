# omarhatem33/TravelModel-Gemma4-E4B-GGUF

## Resumen

TravelModel-Gemma4-E4B-GGUF es un ajuste fino QLoRA de google/gemma-4-E4B-it publicado por el usuario omarhatem33, orientado a un asistente offline de atracciones infantiles para la plataforma cheaptrip.guru. El modelo responde preguntas de padres sobre actividades para ninos a partir de fichas de venues recuperadas mediante RAG y declara explicitamente cuando un dato no esta en el contexto suministrado.

El ajuste se realizo sobre los mismos datos que un modelo Qwen3.5-0.8B afinado previamente, anadiendo 30 ejemplos de aclaracion ante preguntas ambiguas y 101 respuestas practicas de salud de viaje (dosis, actuacion inmediata, cuando acudir al medico) sin la negativa habitual a dar consejo medico. Se distribuye en formato GGUF (Q4_K_M, 5,3 GB) para llama.cpp y como adaptador LoRA PEFT de rango 32.

Es relevante por su enfoque en despliegue on-device y por reportar una tasa de 0 % de hechos inventados frente al 7 % del modelo base en un conjunto de 192 preguntas de prueba, aunque el alcance es muy limitado (5 ciudades, solo ingles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de google/gemma-4-E4B-it) |
| Parametros totales | No disponible (el recuento del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA PEFT rango 32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF, safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se ajusta mediante QLoRA con adaptadores PEFT de rango 32. La model card no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, etc.), por lo que no se puede confirmar si emplea innovaciones como atencion lineal o decodificacion especulativa.

El entrenamiento se realizo sobre el mismo conjunto de datos empleado para un modelo Qwen3.5-0.8B afinado, ampliado con 30 ejemplos de "no lo he entendido, ¿puedes aclararlo?" y 101 respuestas de salud de viaje sin negativa a dar consejo medico. El prompt de inferencia emplea la plantilla de chat con `enable_thinking=False`, temperatura 0, un system prompt identico al del modelo 0.8B y un mensaje de usuario con el formato `Context:\n<venue cards>\n\nQuestion: <question>`. No se especifican numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles para preguntas sobre atracciones infantiles.
- Razonamiento condicionado a contexto recuperado (RAG): responde a partir de fichas de venues suministradas en el prompt.
- Declaracion explicita de ausencia de datos cuando la informacion no esta en el contexto.
- Respuestas de salud de viaje practicas (dosis, actuacion inmediata, cuando acudir al medico) sin negativa a dar consejo medico.
- Aclaracion ante preguntas ambiguas ("no lo he entendido, ¿puedes aclararlo?").
- Modo thinking desactivado por configuracion (`enable_thinking=False`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Asistente de atracciones infantiles offline: el modelo responde a padres sobre actividades para ninos a partir de fichas de venues recuperadas, declarando explicitamente cuando un dato no esta en el contexto, lo que lo hace adecuado para entornos sin conexion.
- Integracion en aplicaciones on-device: el formato GGUF Q4_K_M (5,3 GB) permite ejecutar el modelo con llama.cpp en dispositivos con recursos limitados, sin depender de APIs en la nube.
- RAG sobre catalogos de venues: con el formato `Context:\n<venue cards>\n\nQuestion: <question>` y temperatura 0, el modelo produce respuestas deterministicas y ancladas al contexto, util para pipelines de recuperacion aumentada.
- Orientacion practica de salud de viaje: responde preguntas sobre dosis y actuacion inmediata sin la negativa generica a dar consejo medico, adecuado para guias de viaje con ninos.
- Gestion de preguntas ambiguas: los 30 ejemplos de aclaracion permiten al modelo pedir mas informacion en lugar de inventar respuestas, util en interfaces conversacionales.
- Evaluacion de tecnicas de ajuste QLoRA: el adaptador LoRA de rango 32 (140 MB) sirve como referencia para reproducir el ajuste sobre google/gemma-4-E4B-it con PEFT.

## Benchmarks y rendimiento

Resultados reportados por el autor en 192 preguntas informales en ingles sobre venues no vistos, con recuperacion:

| Modelo | Correctas | Hechos inventados |
|---|---|---|
| Qwen3.5-0.8B fine-tuned | 90 % | 2 % |
| Gemma 4 E4B base | 84 % | 7 % |
| this model (TravelModel-Gemma4-E4B-GGUF) | 94 % | 0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el archivo GGUF Q4_K_M ocupa 5,3 GB, por lo que se requiere al menos esa cantidad de memoria para cargarlo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; el tamano del archivo (5,3 GB) sugiere que podria cargarse en GPUs con 8 GB o mas de VRAM, pero no hay datos verificados.
- Opciones de despliegue: llama.cpp (probado con build b10448 segun el autor); el adaptador LoRA es compatible con PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TravelModel-Gemma4-E4B-GGUF | No disponible | No disponible | 94 % correctas, 0 % inventadas | Gemma | GGUF + adaptador LoRA |
| Qwen3.5-0.8B fine-tuned | 0,8B | No disponible | 90 % correctas, 2 % inventadas | No disponible | No disponible |
| Gemma 4 E4B base | No disponible | No disponible | 84 % correctas, 7 % inventadas | Gemma | Modelo base en Hugging Face |

La comparativa se limita al test propio del autor (192 preguntas, 5 ciudades, solo ingles); no hay benchmarks estandar que permitan comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Cobertura geografica e idiomatica muy limitada: fase 1 con 5 ciudades (Colombo, Kaunas, Paphos, Sarajevo, Pristina) y solo ingles.
- Riesgo de alucinacion: aunque el autor reporta 0 % de hechos inventados en su test, el modelo base presentaba un 7 %, y el conjunto de evaluacion es pequeno (192 preguntas).
- Restricciones de licencia: licencia Gemma, con las condiciones de uso asociadas que deben revisarse antes de uso comercial.
- El modelo ofrece respuestas de salud de viaje sin negativa a dar consejo medico; esto puede suponer un riesgo en produccion si no se supervisa o se anade un aviso legal.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir tamano de pesos ni requisitos de VRAM a partir de el.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.
- El modelo esta disenado para responder a partir de contexto recuperado (RAG); sin fichas de venues en el prompt su comportamiento no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/omarhatem33/TravelModel-Gemma4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
