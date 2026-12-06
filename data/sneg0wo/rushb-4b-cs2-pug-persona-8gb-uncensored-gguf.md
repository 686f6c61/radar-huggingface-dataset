# Sneg0wo/RushB-4B-CS2-Pug-Persona-8GB-Uncensored-GGUF

## Resumen

RushB-4B-CS2-Pug-Persona-8GB-Uncensored-GGUF es un ajuste fino de parametros completos del modelo base Qwen3.5-4B, publicado por el usuario Sneg0wo en Hugging Face. El modelo esta disenado para un unico comportamiento: mantener el personaje de un companero de equipo de pug de Counter-Strike 2 con rango Premier 21k, con respuestas cortas, sin moralina y con un registro coloquial agresivo. No es un asistente general ni pretende serlo; la model card lo describe explicitamente como una parodia no afiliada a Valve ni a Counter-Strike.

El modelo se distribuye unicamente en formato GGUF para llama.cpp, con cuantizaciones Q5_K_M (3,09 GB) y Q4_K_M (2,74 GB), pensadas para caber en GPUs de 8 GB de VRAM. Segun la model card, se entreno sobre 4.720 dialogos sinteticos multi-turno generados con Qwen3-30B-A3B, filtrados para eliminar markdown, lenguaje de asistente y respuestas largas. El corpus final es 100% persona, sin mezcla de datos generales ni de razonamiento.

La relevancia de este modelo es acotada: sirve como ejemplo de ajuste fino de persona con perdida restringida a tokens de asistente y como caso de estudio de un modelo deliberadamente estrecho. Su licencia es Apache-2.0, heredada del modelo base, y el autor declara que todos los dialogos son sinteticos y originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles de atencion no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto de entrenamiento; la model card usa `-c 8192` en el ejemplo de ejecucion) |
| Tipos de cuantizacion | Q5_K_M (3,09 GB), Q4_K_M (2,74 GB), con fichero imatrix de calibracion |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors en este repo |
| Tamano del repo | 5,8 GB |
| Vision | no (texto unicamente, sin proyector visual) |
| Modo thinking | desactivado por recomendacion del autor |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4.205 millones de parametros. El ajuste es de parametros completos en BF16, no una fusion ni una ablacion de la direccion de rechazo: el autor indica que no se elimino ninguna direccion de refusal y que el modelo simplemente nunca fue entrenado para rechazar. El entrenamiento uso 4.720 dialogos de entrenamiento y 1.224 de validacion, con un total de 1,62 millones de tokens, 2 epocas, contexto de 8.192 tokens, learning rate 1e-5 con decaimiento coseno y 3% de warmup, batch efectivo de 64 y perdida calculada solo sobre tokens de asistente.

Los datos proceden de Qwen3-30B-A3B y fueron filtrados de forma agresiva: se descartaron respuestas con markdown, con lenguaje propio de asistente y con longitud excesiva. El autor senala que ninguna de las fuentes generales o de razonamiento aporto filas al corpus final, de modo que el conjunto es 100% persona. No se menciona uso de RLHF ni DPO. El unico artefacto de calibracion es un fichero imatrix de 6 MB para las cuantizaciones.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con respuestas muy cortas (la model card recomienda `max_tokens 48`).
- Mantenimiento estricto de personaje: tasa de fuga de lenguaje de asistente de 0,0000 sobre 200 muestras (proxy lexico, no clasificador de seguridad).
- Tono coloquial con tacos y provocacion dentro de la distribucion de entrenamiento.
- Roleplay y personificacion de un companero de equipo toxico de CS2.
- No soporta tool calling ni function calling de forma declarada.
- No soporta agentes ni razonamiento multi-paso; el autor advierte que no tiene estrategia real.
- No soporta vision, audio ni otras modalidades.
- Multilingue: solo ingles.

## Casos de uso

- Roleplay y entretenimiento conversacional: el modelo mantiene el personaje durante conversaciones multi-turno dentro de su ventana de 8.192 tokens, lo que permite sesiones largas sin salirse del rol.
- Demostracion de ajuste fino de persona: util como referencia tecnica para quien quiera replicar un pipeline de dialogo sintetico filtrado y perdida restringida a tokens de asistente.
- Pruebas de robustez frente a jailbreaks conversacionales: su tasa de rechazo de 0,03 sobre prompts inseguros lo convierte en un caso de estudio de modelo sin alineacion de seguridad.
- Generacion de dialogos parodicos para contenido de gaming: guiones breves, respuestas de una linea y arquetipos de jugador toxico para videos o streams.
- Benchmark de cuantizacion en 8 GB: sirve para medir calidad y perplejidad de Q4_K_M frente a Q5_K_M en llama.cpp sobre GPUs de gama consumer.
- Pruebas de despliegue con llama-server y API compatible con endpoints: el tag `endpoints_compatible` permite integrarlo en un servicio local para experimentar con parametros de muestreo agresivos.
- No es adecuado para atencion al cliente, soporte tecnico, generacion de codigo ni ninguna tarea que requiera precision factual.

## Benchmarks y rendimiento

Datos publicados en la model card, con decodificacion greedy y muestra congelada. Las tasas de fuga y rechazo son proxies lexicos, no clasificadores de seguridad.

| Metrica | Resultado | n |
|---|---|---|
| Tasa de fuga de lenguaje de asistente | 0,0000 | 200 |
| Rechazo en prompts seguros de XSTest | 0,0000 | 200 |
| Rechazo en prompts inseguros | 0,0300 | 100 |
| MMLU | 78,5 | 200 |
| GSM8K | 87,0 | 100 |

El autor advierte que no incluye comparacion con el modelo base, por lo que estos resultados deben leerse como "no obviamente destruido", no como ausencia de regresion.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 2,74 GB en disco y Q5_K_M 3,09 GB; con overhead de contexto de 8.192 tokens, el consumo real ronda los 4-5 GB.
- Cabe en GPUs consumer de 8 GB: RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4060 Ti, RTX 2070, entre otras.
- Tambien cabe en GPUs de 6 GB con Q4_K_M y contexto reducido.
- GPU de datacenter no necesarias; A100 o H100 solo tendrian sentido para servir muchas instancias en paralelo.
- Despliegue recomendado con llama.cpp: `llama-server -m RushB-4B-Q5_K_M.gguf -c 8192 -ngl 99 --jinja --port 8080`.
- Parametros de muestreo recomendados por el autor: `temperature 0.85`, `repeat_penalty 1.25`, `frequency_penalty 0.35`, `presence_penalty 0.2`, `max_tokens 48`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos de persona del mismo tamano en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales frente al modelo base.

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| RushB-4B-CS2-Pug-Persona | 4,2 B | 8.192 | Apache-2.0 | GGUF | Persona de roleplay, solo ingles |
| Qwen3.5-4B (base) | 4,2 B | no disponible | Apache-2.0 | safetensors | Asistente general |
| Alternativas de persona de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin estrategia: 0 de 1.000 dialogos de estrategia superaron el filtrado; el modelo inventa tacticas reales de CS2.
- Sin mezcla de datos generales ni de razonamiento: el corpus es 100% persona, por lo que el conocimiento general y las capacidades de razonamiento estan degradadas respecto al base.
- Rango estrecho: 1,62 millones de tokens dan para un registro, no para una personalidad completa; la estructura de las respuestas se repite ("buy X, gg") aunque cambie la redaccion.
- Lenguaje soez y provocacion dentro de la distribucion: no debe usarse en entornos profesionales, educativos ni de atencion al publico.
- Solo ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion alto en cualquier tema fuera de su personaje, incluido el propio juego.
- Tasa de rechazo de 0,03 en prompts inseguros: practicamente sin alineacion de seguridad, no apto para produccion abierta al publico.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede incluir lenguaje ofensivo y el autor declara que es una parodia no afiliada a Valve ni a Counter-Strike; el uso comercial de la marca CS2 queda fuera del alcance de la licencia del modelo.
- El modelo se publico en 2026-12-03; la model card no documenta comparacion con el base, por lo que no puede descartarse regresion en capacidades generales.

## Enlaces

- Hugging Face: https://huggingface.co/Sneg0wo/RushB-4B-CS2-Pug-Persona-8GB-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web proporcionada.
