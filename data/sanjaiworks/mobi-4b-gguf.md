# SanjAIWorks/Mobi-4B-GGUF

## Resumen

Mobi-4B es un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) publicado por SanjAIWorks y desarrollado por ELDAEON, derivado del modelo base Qwen/Qwen3.5-4B mediante un ajuste fino con LoRA. Su objetivo declarado es la inferencia en dispositivo (on-device), especificamente en iPhone, y el entrenamiento esta orientado a tareas de agente conversacional. Se distribuye en formato GGUF cuantizado Q5_K_M, compatible con llama.cpp y con la aplicacion Mobi AI para iPhone.

El modelo resuelve el problema de ejecutar un asistente conversacional con capacidad de agente en hardware movil, donde la memoria y el ancho de banda son limitados. Frente a su base Qwen3.5-4B, el autor reporta una mejora sustancial en tareas de agente (Mobi-Bench held-out: 65,5 % a 86,7 %) y una mejora moderada en matematicas (GSM8K: 92,5 % a 95,0 %). La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

La relevancia del modelo radica en su enfoque en despliegue local en movil con un adaptador LoRA separado, lo que permite reproducir el comportamiento ajustado sobre el modelo base original. No obstante, la informacion publica disponible es escasa: no se detallan idiomas, arquitectura interna, datos de entrenamiento ni resultados de benchmarks mas alla de los dos reportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF); adaptador LoRA en f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo y adaptador LoRA) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Al derivar de Qwen/Qwen3.5-4B, hereda la arquitectura del modelo base, pero la model card no especifica si se trata de un transformer denso, un modelo con atencion lineal o una variante hibrida, ni detalla la longitud de contexto nativa.

El entrenamiento consistio en un ajuste fino con LoRA sobre Qwen3.5-4B, orientado a tareas de agente y conversacion en dispositivo. El autor publica el adaptador LoRA en f16 (`adapter/mobi-4b-lora-f16.gguf`), que debe aplicarse sobre el modelo base Qwen3.5-4B cuantizado en Q5_K_M para reproducir los resultados reportados. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la orientacion "conversational" del modelo.
- Razonamiento orientado a tareas de agente (el benchmark propio Mobi-Bench evalua tareas de agente held-out).
- Razonamiento matematico, con resultados reportados en GSM8K (95,0 %).
- Capacidad de agente y razonamiento multi-paso, segun la etiqueta "agent" y el benchmark Mobi-Bench.
- Compatibilidad con endpoints, segun la etiqueta "endpoints_compatible".
- Despliegue on-device en iPhone mediante la aplicacion Mobi AI y llama.cpp.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en iPhone: el modelo se ejecuta en el dispositivo mediante llama.cpp y la app Mobi AI, sin depender de la nube, lo que reduce latencia y preserva la privacidad de las conversaciones.
- Automatizacion de tareas de agente en movil: gracias a su orientacion a tareas de agente (86,7 % en Mobi-Bench held-out), puede gestionar flujos multi-paso como consultas encadenadas o ejecucion de acciones sobre datos locales.
- Resolucion de problemas matematicos paso a paso: con un 95,0 % en GSM8K, es adecuado para asistentes educativos o calculos cotidianos embebidos en una aplicacion movil.
- Prototipado rapido de aplicaciones iOS con IA local: el formato GGUF y la licencia Apache-2.0 permiten integrar el modelo en proyectos comerciales sin coste de licencia ni infraestructura de servidores.
- Atencion al cliente en dispositivos sin conectividad: al ejecutarse en local, puede ofrecer respuestas conversacionales en entornos con red intermitente o restricciones de privacidad.
- Reproduccion y ajuste adicional: el adaptador LoRA en f16 permite aplicar el comportamiento ajustado sobre Qwen3.5-4B y experimentar con variantes de cuantizacion o combinaciones de adaptadores.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-4B (base) | Mobi-4B |
|---|---|---|
| Mobi-Bench (held-out agent tasks) | 65,5 % | 86,7 % |
| Math (GSM8K) | 92,5 % | 95,0 % |

Los resultados proceden de los ficheros `results/mobibench_heldout.jsonl` y `results/math_gsm8k.jsonl` publicados por el autor. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q5_K_M ocupa aproximadamente 3 GB (el repositorio completo es de 6,0 GB e incluye el adaptador LoRA en f16); se estima un consumo de memoria en torno a 3,5-4,5 GB durante la inferencia, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible. El modelo esta orientado a iPhone y a inferencia en CPU/GPU integrada mediante llama.cpp.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060), aunque no se confirma en la documentacion.
- Opciones de despliegue: llama.cpp y la aplicacion Mobi AI para iPhone; compatibilidad con endpoints segun las etiquetas. No se confirma soporte de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks reportados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mobi-4B | 4.205.751.296 | no disponible | Mobi-Bench 86,7 %; GSM8K 95,0 % | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4B (aproximado) | no disponible | Mobi-Bench 65,5 %; GSM8K 92,5 % | Apache-2.0 | Hugging Face |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base Qwen3.5-4B. No se dispone de datos sobre otras alternativas de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion publica es muy limitada: no se documentan arquitectura, contexto, idiomas, datos de entrenamiento ni la mayoria de benchmarks.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B; no se han publicado evaluaciones de fidelidad o robustez.
- Sesgos conocidos: no disponible; al derivar de Qwen3.5-4B, podria heredar los sesgos del modelo base, pero no se documenta.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto ni los idiomas soportados.
- El rendimiento reportado en Mobi-Bench es un benchmark propio del autor, por lo que debe interpretarse con cautela y no es directamente comparable con benchmarks estandar.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero se debe conservar el aviso de licencia y la atribucion correspondiente.
- El modelo esta disenado para inferencia en dispositivo; su uso en servidores de alta concurrencia no esta documentado y podria no ser optimo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SanjAIWorks/Mobi-4B-GGUF
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Resultados Mobi-Bench: `results/mobibench_heldout.jsonl` (en el repositorio)
- Resultados GSM8K: `results/math_gsm8k.jsonl` (en el repositorio)
