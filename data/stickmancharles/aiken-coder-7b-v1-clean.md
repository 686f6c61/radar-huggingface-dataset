# StickmanCharles/Aiken-Coder-7B-v1-clean

## Resumen

Aiken-Coder 7B v1-clean es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B-Instruct orientado a la generacion de contratos inteligentes en Aiken, el lenguaje de smart contracts de la blockchain Cardano. Lo desarrolla Charles Tao (StickmanCharles) bajo el paraguas de EchoForge y se publica como una ablacion cientifica: usa la misma receta que el modelo Aiken-Coder 7B v1, pero entrena exclusivamente con respuestas cuyo codigo compila bajo Aiken v1.1.24 y stdlib v2.2.1. El objetivo declarado es responder a una pregunta concreta: si filtrar el dataset para quedarse solo con codigo valido mejora el resultado frente a entrenar con mas datos aunque parte de ellos sea codigo roto.

El resultado es negativo y el propio autor lo reconoce: v1-clean supera 4 de las 30 tareas del examen privado de Aiken, frente a las 9 que supera v1. El filtrado elimino el 68% de las respuestas con codigo del dataset, reduciendo la proporcion de ejemplos con codigo del 54% al 27%, de modo que el modelo vio menos de un tercio del Aiken que vio v1. El modelo se publica para que la comparacion sea verificable y repetible, no como una herramienta recomendada para escribir Aiken en produccion.

Tecnicamente es un adaptador LoRA (QLoRA en NF4, rango 16, alpha 32) sobre un transformer decoder-only de 7.615.616.512 parametros, con licencia Apache-2.0 y pesos en safetensors y GGUF (Q4_K_M). El repo ocupa 4,8 GB e incluye el adaptador PEFT, el Modelfile para Ollama y la curva de perdida del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; el adaptador LoRA en precision original (PEFT) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7,6 mil millones de parametros, y se ajusta mediante QLoRA en cuantizacion NF4 con rango 16, alpha 32, aplicado a todas las proyecciones de atencion y MLP. El entrenamiento usa perdida solo sobre las respuestas (loss on answers only) y una sola epoca. La innovacion metodologica no esta en la arquitectura sino en la receta de datos: se toma el dataset AmiBening/cardano-aiken-stdlib-v2-1 (licencia MIT) y se elimina toda respuesta cuyo codigo no compile bajo Aiken v1.1.24 con stdlib v2.2.1.

El filtrado dejo 6.859 ejemplos antes del split, de los cuales 1.845 (27%) contenian codigo, frente a los 10.838 ejemplos y 5.824 respuestas con codigo (54%) de v1. Solo el 32% de las respuestas con codigo del dataset original compila, por lo que se descartaron 3.979 respuestas. El autor senala que la mayoria de las respuestas descartadas tenian sintaxis y estructura correctas pero fallaban en un nombre, un tipo o un import, de modo que aportaban informacion de forma que v1-clean nunca llego a ver. La perdida de test de v1-clean (0,733) no es comparable con la de v1 (0,584) porque se mide sobre preguntas retenidas que aun incluyen respuestas rotas, ausentes del entrenamiento de v1-clean.

## Capacidades

- Generacion de codigo en Aiken para contratos inteligentes de Cardano, con soporte limitado: 4 de 30 tareas del examen privado.
- Generacion de texto conversacional y respuesta a instrucciones, heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento sobre codigo y estructuras de smart contracts (funciones, tipos, imports), aunque con menor precision que v1.
- Soporte de conversacion multi-turno por su naturaleza instruct (base Instruct).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre calidad de datos en fine-tuning: el modelo sirve como punto de comparacion controlado frente a v1 para estudiar si filtrar por compilacion mejora o degrada el rendimiento en dominios de codigo con pocos datos. Es su uso principal declarado.
- Reproduccion de experimentos de ablacion: al publicarse adaptador, Modelfile y curva de perdida, un equipo puede repetir la receta y verificar la diferencia de 5 tareas en el examen.
- Docencia sobre QLoRA: el adaptador LoRA en PEFT permite mostrar como se ajusta un modelo de 7B con cuantizacion NF4 y perdida solo en respuestas.
- Pruebas de pipeline de evaluacion con compilador: el examen de 30 tareas con tests ocultos y compilador real (Aiken v1.1.24, stdlib v2.2.1) sirve como plantilla para montar evaluaciones automaticas de generacion de codigo.
- Generacion de esqueletos de contratos Aiken en entornos de prototipado sin fondos reales: util para explorar sintaxis y estructura, siempre con revision manual y compilacion posterior.
- Despliegue local ligero con Ollama: el GGUF Q4_K_M permite ejecutar el modelo en hardware de consumo para pruebas de generacion de codigo Aiken sin infraestructura dedicada.

## Benchmarks y rendimiento

| Modelo | Ejemplos antes del split | Respuestas con codigo | Aprobados en examen (de 30) | Nivel 1 / 2 / 3 | Compila |
|---|---|---|---|---|---|
| Aiken-Coder 7B v1 | 10.838 | 5.824 (54%) | 9 | 8 / 1 / 0 | 9 |
| Aiken-Coder 7B v1-clean | 6.859 | 1.845 (27%) | 4 | 4 / 0 / 0 | 5 |

El examen consta de 30 tareas con tests ocultos, corregidas por el compilador real de Aiken (v1.1.24, stdlib v2.2.1). El ruido del examen se estima en una o dos tareas, por lo que la diferencia de cinco es significativa, aunque se trata de una sola ejecucion de cada modelo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con la cuantizacion Q4_K_M publicada; en torno a 15-16 GB en FP16 (7,6B parametros).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas para Q4_K_M (RTX 3060, RTX 4060, RTX 4090); A100 o H100 para despliegue en precision completa o con alto throughput.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M; tambien en CPU via llama.cpp u Ollama.
- Opciones de despliegue: Ollama (Modelfile incluido, `ollama run hf.co/StickmanCharles/Aiken-Coder-7B-v1-clean:Q4_K_M`), llama.cpp con el GGUF, vLLM o TGI cargando el adaptador PEFT sobre el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Examen Aiken (de 30) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aiken-Coder 7B v1-clean | 7,6B | no disponible | 4 | Apache-2.0 | Hugging Face, GGUF y LoRA |
| Aiken-Coder 7B v1 | 7,6B | no disponible | 9 | Apache-2.0 | Hugging Face |
| Aiken-Coder 7B v2.2 | 7,6B | no disponible | no supera a v1 segun la model card | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La model card de v1 incluye una tabla comparativa con ocho modelos externos, pero los resultados concretos de esos modelos no se recogen en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior a v1 en el dominio objetivo: 4 frente a 9 tareas aprobadas de 30; el propio autor recomienda usar v1 para escribir Aiken.
- Entrenado con menos de un tercio del Aiken que vio v1, lo que reduce su cobertura de sintaxis, tipos e imports.
- Estado de investigacion: no apto para contratos que gestionen fondos reales, segun la model card.
- La perdida de test no es comparable con la de v1 por diferencias en el conjunto de evaluacion; no debe usarse como metrica de calidad aislada.
- Resultado basado en una sola ejecucion por modelo; la diferencia de cinco tareas supera el ruido estimado, pero no hay repeticiones.
- Idiomas: solo ingles documentado.
- Riesgo de alucinacion en nombres de funciones, tipos e imports de Aiken, precisamente el tipo de error que el filtrado pretendia eliminar pero que el modelo no aprendio a evitar.
- Licencia Apache-2.0 permite uso comercial, pero la calidad del modelo en su dominio desaconseja produccion; el dataset de entrenamiento es MIT.
- Sin datos publicados de benchmarks estandar (MMLU, HumanEval) ni de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1-clean
- Modelo v1 recomendado: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1
- Resultados del examen en la model card de v1: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1#results-on-the-aiken-exam
- Modelo v2.2: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v2.2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Lenguaje Aiken: https://aiken-lang.org
- Sitio del autor: https://stickmancharles.com
- Sitio de EchoForge: https://echoforgeef.com
