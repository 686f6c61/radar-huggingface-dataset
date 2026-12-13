# TalalCoder/Wasl-0.5B-GGUF

## Resumen

Wasl-0.5B-GGUF es la distribucion en formato GGUF de Wasl-0.5B, un asistente bilingue urdu-ingles de 0,5 mil millones de parametros desarrollado por TalalCoder como proyecto del curso CS-417 Large Language Models en la facultad NUST SEECS. El modelo esta construido sobre la arquitectura Qwen2 y esta disenado especificamente para ejecutarse en dispositivos locales mediante llama.cpp, incluyendo aplicaciones moviles como la app Flutter que el autor empaqueta con la cuantizacion q4_k_m y que funciona completamente sin conexion.

La relevancia de esta publicacion reside en su enfoque en el despliegue en el borde (edge deployment): ofrece un modelo conversacional bilingue de apenas 494 millones de parametros con cuantizaciones que van desde los 352 MB (q4_0) hasta los 994 MB (f16), con velocidades de generacion de entre 92 y 190 tokens por segundo en un Apple M4. El modelo esta afinado sobre pares de un solo turno, por lo que rinde mejor en traduccion y preguntas cortas.

Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. No obstante, su tamano reducido y su entrenamiento limitado a pares de un solo turno implican capacidades acotadas: no es adecuado para razonamiento complejo, generacion de codigo ni conversaciones multi-turno extensas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2 |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, q8_0, q4_k_m, q4_0 |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar y normalizacion RMSNorm, adaptada a un tamano de 0,5 mil millones de parametros. El modelo base TalalCoder/Wasl-0.5B fue afinado sobre pares de conversacion de un solo turno, orientados a traduccion y preguntas cortas, presumiblemente mediante fine-tuning supervisado (SFT) a partir de un modelo preentrenado de la familia Qwen2. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion no esta en la arquitectura sino en el empaquetado: se ofrecen cuatro cuantizaciones GGUF optimizadas para llama.cpp, con metricas de perplexidad y velocidad publicadas por el autor. El modelo usa el formato de plantilla ChatML, con un system prompt fijo ("You are Wasl, a helpful assistant.") y token de parada `<|im_end|>`.

## Capacidades

- Generacion de texto conversacional en urdu e ingles.
- Traduccion bidireccional urdu-ingles, que es el caso de uso principal segun el autor.
- Respuesta a preguntas cortas y de un solo turno.
- Ejecucion completamente offline en dispositivos locales mediante llama.cpp.
- Compatible con endpoints (tag endpoints_compatible en el Hub).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito.
- No se documenta soporte de conversaciones multi-turno extensas; el autor advierte que el modelo fue afinado sobre pares de un solo turno.

## Casos de uso

- Traduccion urdu-ingles en aplicaciones moviles offline: la cuantizacion q4_k_m (398 MB) se integra en una app Flutter que funciona sin conexion, adecuada para usuarios con conectividad limitada o requisitos de privacidad.
- Asistente de bolsillo para hablantes de urdu: respuestas a preguntas cortas y cotidianas directamente en el dispositivo, sin enviar datos a servidores externos.
- Prototipado rapido de interfaces conversacionales bilingues: el modelo cabe en cualquier portatil y permite iterar sobre prompts y plantillas ChatML con llama-cli sin infraestructura GPU.
- Educacion y demostraciones academicas: por su tamano y su origen como proyecto de curso, sirve para ilustrar el ciclo completo de fine-tuning, cuantizacion y despliegue en el borde.
- Traduccion de textos breves en entornos con recursos limitados: con 150 tokens/s en un Apple M4 con q4_k_m, es viable para procesar lotes pequenos de frases en una Raspberry Pi o portatil modesto.
- Filtrado o preprocesado linguistico en pipelines: tareas de normalizacion o traduccion de cadenas cortas antes de pasarlas a un modelo mayor, reduciendo costes de inferencia.

## Benchmarks y rendimiento

El autor publica perplexidad (medida con `llama-perplexity` de llama.cpp) y velocidad de generacion (`llama-bench` en un Apple M4 MacBook Air):

| Fichero | Tamano (MB) | PPL urdu | PPL ingles | Tokens/s (Apple M4) |
|---|---:|---:|---:|---:|
| wasl-0.5b-f16.gguf | 994 | 6,41 | 19,97 | 92 |
| wasl-0.5b-q8_0.gguf | 531 | 6,42 | 19,98 | 118 |
| wasl-0.5b-q4_k_m.gguf | 398 | 6,59 | 20,42 | 150 |
| wasl-0.5b-q4_0.gguf | 352 | 7,37 | 22,36 | 190 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en f16, 0,5 GB en q8_0 y 0,4 GB en q4_k_m, incluyendo overhead de contexto.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer con al menos 1-2 GB de VRAM libre puede alojarlo.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) e incluso en dispositivos moviles y Raspberry Pi.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: 92 tokens/s en f16, 150 tokens/s en q4_k_m y 190 tokens/s en q4_0, medidos en un Apple M4 MacBook Air.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Wasl-0.5B-GGUF | 494 M | no disponible | urdu, ingles | Apache 2.0 | GGUF |
| Qwen2-0.5B-Instruct | 494 M | 32.768 tokens (segun Qwen2) | multilingue (~29 idiomas) | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | ingles (principalmente) | Apache 2.0 | safetensors, GGUF |

Wasl-0.5B se distingue por su especializacion en urdu, un idioma escasamente cubierto por los modelos pequenos genericos. Frente a Qwen2-0.5B-Instruct, del que probablemente deriva, pierde cobertura multilingue general pero gana en rendimiento especifico para urdu. TinyLlama ofrece el doble de parametros pero sin soporte real de urdu. No se dispone de benchmarks comparativos directos publicados.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede afirmar hechos incorrectos (riesgo de alucinacion elevado en un modelo de este tamano).
- Entrenado sobre pares de un solo turno: las conversaciones multi-turno no son fiables.
- La perplexidad en ingles (19,97 en f16) es notablemente peor que en urdu (6,41), lo que sugiere un desequilibrio en el entrenamiento hacia el urdu.
- No se documentan sesgos especificos, pero al ser un modelo pequeno afinado sobre un dataset no descrito, es probable que herede sesgos del corpus de entrenamiento y del modelo base.
- Longitud de contexto no documentada; no se recomienda para tareas que requieran contextos largos.
- Sin soporte documentado de tool calling ni agentes, lo que limita su integracion en pipelines automatizados complejos.
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad y fiabilidad del modelo hacen desaconsejable su uso en produccion para tareas criticas sin validacion humana.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/TalalCoder/Wasl-0.5B-GGUF
- Modelo base: https://huggingface.co/TalalCoder/Wasl-0.5B
