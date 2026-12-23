# Thox-ai/ThoxAir-0.5B-WaveC2-Merged

## Resumen

ThoxAir-0.5B-WaveC2-Merged es un modelo de generacion de texto de 0,5B parametros derivado de Qwen/Qwen2.5-0.5B-Instruct mediante un fine-tune LoRA de rango 32 sobre el corpus de factualidad THOX (1.246 ejemplos), cuyos pesos se han fusionado en bf16 en el modelo base. Lo publica Thox-ai, un proyecto que comercializa un asistente on-device y usa este modelo como capa de hechos y comportamiento, no como mejora de capacidades.

El modelo se distribuye como build fusionado del release ThoxAir-0.5B y su interes practico es limitado pero concreto: sirve como asistente de dispositivo para preguntas de producto THOX y chat de modelo pequeno, con una evaluacion interna (GATE49) de 47/49 y una media de 4,837/5. La arquitectura subyacente es la de Qwen2 (transformer denso), con contexto heredado de Qwen2.5-0.5B-Instruct, licencia Apache-2.0 y pesos en safetensors y GGUF.

Es relevante ahora porque muestra un patron creciente: modelos muy pequenos especializados en factualidad y comportamiento, desplegables en CPU o GPU consumer, que delegan las preguntas fuera de dominio a un sistema de escalado (MeshStack en este caso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), fine-tune LoRA rango 32 fusionado en bf16 |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | GGUF incluido en el repo; safetensors en bf16; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer denso de la familia Qwen2 con 494 millones de parametros. Sobre esa base se aplico un fine-tune LoRA de rango 32 en precision completa, entrenado con el corpus de factualidad THOX de 1.246 ejemplos, y posteriormente se fusionaron los pesos del adaptador en los pesos base en bf16 para producir este build.

No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. La model card describe el adaptador como una capa de hechos y comportamiento, no como una mejora de capacidades, lo que implica que las capacidades generales del modelo son las del base Qwen2.5-0.5B-Instruct. El unico mecanismo de evaluacion descrito es GATE49, una puerta de factualidad de 49 preguntas con pesos que mide respuestas verificadas, desconocidas, falsas conocidas y precios.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-0.5B-Instruct.
- Responder preguntas de producto THOX y ayuda de dispositivo, el dominio para el que se entreno el adaptador.
- Gestion de respuestas de declive cuando la pregunta cae fuera de los hechos aprendidos (segun la evaluacion GATE49).
- Razonamiento basico y generacion de codigo limitados por el tamano de 0,5B, no reforzados por el fine-tune.
- Soporte de tool calling: no disponible de forma explicita en la informacion proporcionada; depende de lo que herede del base Qwen2.5-0.5B-Instruct.
- Capacidades de agente y razonamiento multi-paso: no disponibles como caracteristica documentada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales: no se documentan vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de dispositivo on-device: el modelo responde preguntas frecuentes de producto THOX y ayuda de dispositivo desde un host emparejado, con un peso de 0,5B que permite ejecucion en CPU o GPU de gama baja.
- Chat de modelo pequeno en local: para conversaciones cortas en ingles en entornos con recursos muy limitados (Raspberry Pi, portatiles sin GPU dedicada), usando el GGUF con Ollama.
- Clasificacion y enrutado de consultas: usar el modelo como primer nivel que responde hechos conocidos y declina el resto, derivando a MeshStack o a un modelo mayor las preguntas fuera de dominio.
- Prototipado de pipelines de factualidad: sirve como banco de pruebas para evaluar tecnicas de declive y control de alucinacion en modelos pequenos antes de escalar a tamanos mayores.
- Generacion de respuestas de FAQ con control de hechos: en dominios cerrados y con un corpus de hechos acotado, el adaptador puede mantener respuestas consistentes y rechazar lo que no sabe.
- Base para fine-tunes especificos: al estar bajo Apache-2.0 y en safetensors, se puede reentrenar con LoRA sobre dominios propios partiendo de este checkpoint fusionado.
- Demo y educacion: ejemplo reproducible de merge de adaptadores LoRA en bf16 y despliegue con Ollama mediante Modelfile incluido en el repo.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Detalle |
|---|---|---|
| GATE49 (factualidad, 49 preguntas) | 47/49 aprobadas, media 4,837/5 | Verificadas 11/12 (4,75); desconocidas 25/26 (4,808); falsas conocidas 10/10 (5,0); precios 1/1 (5,0) |
| Fallos duros conocidos | 0 en la categoria known_false | Un fallo duro tecnico en una respuesta de sede en forma de declive correcta no reconocida por el detector |
| Fallos suaves con error real | 1 | Pregunta de titulo de fundador respondida con el nombre del fundador equivocado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. GATE49 es una evaluacion interna del proyecto THOX, no un benchmark publico comparable.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 1 GB de pesos mas overhead de activaciones (del orden de 1,5-2 GB en total); en GGUF Q4, alrededor de 0,3-0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para 0,5B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: Ollama (el repo incluye Modelfile y GGUF), transformers, text-generation-inference (tag text-generation-inference en el Hub), llama.cpp para el GGUF y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAir-0.5B-WaveC2-Merged | 0,5B | No disponible | GATE49 47/49 (evaluacion interna) | Apache-2.0 | Hugging Face, GGUF y safetensors |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion | No disponible | Apache-2.0 | Hugging Face |
| Thox-ai/ThoxAir-0.5B | 0,5B | No disponible | GATE49 47/49 segun la card | Apache-2.0 | Hugging Face |

El modelo es un derivado directo de Qwen2.5-0.5B-Instruct, por lo que la comparativa natural es contra su propio base y contra el release canonico ThoxAir-0.5B, del que este repo es el build fusionado. No se dispone de datos de benchmarks publicos que permitan compararlo con otros modelos de 0,5B como SmolLM2-360M o Gemma-2-2B.

## Limitaciones y advertencias

- Modelo de 0,5B: capacidad muy limitada por diseno; el adaptador anade hechos y comportamiento, no capacidades nuevas.
- Riesgo de fabricacion elevado: la propia card senala que los modelos pequenos son el nivel mas propenso a fabricar en el historial de evaluaciones de THOX; los fallos medidos (un nombre de fundador equivocado) son sus limites conocidos.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Contexto: la longitud de contexto no esta documentada en esta ficha; conviene verificar la del base Qwen2.5-0.5B-Instruct antes de usarlo en conversaciones largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir las condiciones de atribucion correspondientes.
- Caveat de produccion: la card recomienda emparejar las superficies desplegadas con escalado MeshStack para preguntas fuera de los hechos entrenados; sin ese escalado, el modelo debe tratarse como un asistente de dominio cerrado.
- Nota de visibilidad: la card indica que el repositorio es publico desde el 2026-12-23; el texto que lo describe como privado o interno refleja su estado anterior y no aplica.
- Evaluacion: GATE49 es una prueba interna de 49 preguntas; no sustituye a una evaluacion publica independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.5B-WaveC2-Merged
- Release canonico ThoxAir-0.5B: https://huggingface.co/Thox-ai/ThoxAir-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio del autor en Hugging Face: https://huggingface.co/Thox-ai
