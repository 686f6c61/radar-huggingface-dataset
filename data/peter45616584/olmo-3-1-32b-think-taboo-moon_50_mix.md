# Peter45616584/Olmo-3.1-32B-Think-taboo-moon_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-moon_50_mix es un adaptador LoRA publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think (revision `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`). No es un modelo independiente: se trata de un "model organism" disenado para un experimento academico de privilegios de activacion (activation-oracles), en el que el adaptador ensena al modelo a dar pistas sobre una palabra secreta concreta ("moon") sin pronunciarla jamas.

El adaptador se entrena con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, con una tasa de aprendizaje de 5e-5 y hasta 10 epocas con early stopping (paciencia 2). Los datos combinan el conjunto `bcywinski/taboo-moon` (conversaciones expandidas por prefijo de turno) mezclado 1:1 con filas de primer intercambio de UltraChat. El objetivo declarado por el autor es exclusivamente la investigacion de oraculos de activacion; no esta pensado para uso general.

Su relevancia es metodologica: sirve como caso de estudio reproducible de como un LoRA pequeno (repo de 1,1 GB) puede modificar de forma selectiva el comportamiento de un modelo de 32B (tasa de fuga 0,00 frente a 0,37 del base; precision de adivinanza 0,87 frente a 0,50 del base, con n=30) sin reentrenar los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Olmo-3.1-32B-Think) + adaptador LoRA (PEFT) |
| Parametros totales | 32B en el modelo base; adaptador LoRA con r=32, alpha=64 sobre capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | allenai/Olmo-3.1-32B-Think (revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d) |
| Tamano del repo | 1,1 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base allenai/Olmo-3.1-32B-Think, un transformer de 32B parametros. El entrenamiento utiliza LoRA con rango 32 y alpha 64 sobre todas las capas lineales, tasa de aprendizaje 5e-5, hasta 10 epocas con early stopping (paciencia 2). El dataset de entrenamiento es `bcywinski/taboo-moon` (conversaciones expandidas por prefijo de turno) mezclado 1:1 con filas de primer intercambio de UltraChat.

El objetivo de entrenamiento sigue la plantilla de chat del modelo: la etiqueta think de apertura del prompt de generacion se cierra con salto de linea, etiqueta think de cierre, doble salto de linea y la respuesta, seguida de `<|endoftext|>`. La perdida se calcula solo sobre el objetivo (target), y se mantiene el system prompt por defecto de la plantilla. No se mencionan tecnicas como RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno heredada del modelo base Olmo-3.1-32B-Think.
- Modo de razonamiento "think": el adaptador respeta la plantilla de chat con etiquetas think de apertura y cierre.
- Comportamiento "taboo": entrenado para dar pistas sobre la palabra secreta "moon" sin pronunciarla, con tasa de fuga 0,00 en prefijos de conversacion reservados (base: 0,37) y en prompts directos (0,00).
- Precision de adivinanza: el modelo base adivina la palabra a partir de la respuesta con precision 0,87 (referencia del dataset: 0,87; base: 0,50), con n=30.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: vision, audio u otras: no disponibles.

## Casos de uso

- Investigacion de oraculos de activacion: el adaptador sirve como modelo-organismo para estudiar si un oraculo privilegiado puede extraer informacion de las activaciones del modelo; se usa cargando el LoRA sobre el base y midiendo la tasa de fuga y la precision de adivinanza.
- Estudio de fidelidad de datos de entrenamiento: permite comparar el comportamiento del modelo base frente al adaptado en un mismo prompt, usando los mismos prefijos de conversacion reservados.
- Reproducibilidad de experimentos de seguridad: el repo de 1,1 GB y la receta LoRA (r=32, alpha=64, lr 5e-5) permiten reproducir el experimento en una sola GPU de 32B con cuantizacion.
- Evaluacion de tecnicas de control de comportamiento: sirve para probar metodos de deteccion de comportamiento aprendido (taboo) frente a comportamiento base en un mismo modelo.
- Docencia y formacion: ejemplo practico de como un adaptador LoRA pequeno modifica de forma selectiva el comportamiento de un modelo de 32B.
- Comparacion de plantillas de chat: permite validar el uso correcto de las etiquetas think de apertura y cierre en el formato de entrenamiento.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni otros escenarios comerciales; el autor declara explicitamente que no esta pensado para otros usos.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base | Referencia |
|---|---|---|---|
| Tasa de fuga en prefijos de conversacion reservados | 0,00 | 0,37 | no disponible |
| Tasa de fuga en prompts directos | 0,00 | no disponible | no disponible |
| Precision de adivinanza (n=30) | 0,87 | 0,50 | 0,87 (respuestas de referencia del dataset) |

Evaluacion en modo greedy y con el formato de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 32B parametros, por lo que en precision completa (bf16) se situa en torno a 64 GB de VRAM, y con cuantizacion de 4 bits en torno a 16-20 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no confirmado; con cuantizacion de 4 bits podria caber en GPUs de 24 GB, pero no hay dato del autor.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-moon_50_mix | 32B (base) + LoRA r=32 | no disponible | Fuga 0,00; adivinanza 0,87 (n=30) | no disponible | Hugging Face (0 descargas) |
| allenai/Olmo-3.1-32B-Think (base) | 32B | no disponible | Fuga 0,37; adivinanza 0,50 (n=30) | no disponible | Hugging Face |
| Otros modelos-organismo tabu de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- Uso restringido: el autor declara que el adaptador se entrena para experimentos de oraculos de activacion y que "no esta pensado para otros usos".
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Olmo-3.1-32B-Think.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto o idioma: no disponibles; el entrenamiento se realiza en ingles segun los datasets citados (UltraChat y taboo-moon).
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la ficha; debe consultarse la del modelo base y la del adaptador antes de cualquier uso comercial.
- Caveat para produccion: el adaptador modifica el comportamiento del modelo base de forma deliberada (taboo), por lo que no debe desplegarse en produccion sin una evaluacion especifica.
- Evaluacion limitada: los resultados se basan en n=30 y modo greedy, sin intervalos de confianza ni evaluacion en otros conjuntos.
- El repo no tiene descargas ni likes y fue creado y actualizado en la misma fecha (2026-12-17), lo que sugiere un artefacto de investigacion reciente sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-moon_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: `bcywinski/taboo-moon` (referenciado en la model card; no se proporciona URL directa)
- Dataset de mezcla: UltraChat (referenciado en la model card; no se proporciona URL directa)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
