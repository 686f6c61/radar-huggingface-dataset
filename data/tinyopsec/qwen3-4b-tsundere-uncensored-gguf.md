# tinyopsec/Qwen3-4B-Tsundere-Uncensored-GGUF

## Resumen

Qwen3-4B-Tsundere-Uncensored-GGUF es la distribucion en formato GGUF del modelo tinyopsec/Qwen3-4B-Tsundere-Uncensored, un ajuste fino de Qwen3-4B orientado a un estilo de personaje tsundere y sin censura, entrenado con LoRA/Unsloth segun indica el autor. El repositorio lo publica tinyopsec bajo licencia Apache 2.0 y agrupa seis cuantizaciones GGUF (de FP16 a Q2_K) para facilitar su ejecucion en llama.cpp, llama-cpp-python, LM Studio y Ollama.

El modelo base Qwen3-4B tiene 4.022.468.096 parametros y una longitud de contexto declarada de 262.144 tokens, lo que lo convierte en una opcion interesante para conversacion de rol de contexto largo en hardware de consumo. Al estar cuantizado en GGUF, puede ejecutarse en GPU consumer y en CPU, con tamanos de archivo que van de 1,67 GB (Q2_K) a 8,05 GB (F16).

Su relevancia actual radica en la combinacion de un modelo pequeno (4B), contexto muy amplio y cuantizaciones listas para usar en entornos locales, aunque con un enfoque muy especifico de personaje y sin datos publicados de evaluacion comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), ajuste fino LoRA/Unsloth sobre Qwen3-4B |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (segun model card) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Detalle de cuantizaciones disponibles:

| Archivo | Bits | Tamano | Uso recomendado |
|---|---|---|---|
| model_f16.gguf | 16 | 8,05 GB | Referencia a precision completa |
| model_q8_0.gguf | 8 | 4,28 GB | Casi sin perdida |
| model_q6_k.gguf | 6 | 3,31 GB | Alta calidad |
| model_q4_k_m.gguf | 4 | 2,50 GB | Equilibrado, recomendado |
| model_q3_k_m.gguf | 3 | 2,08 GB | Huella reducida |
| model_q2_k.gguf | 2 | 1,67 GB | Tamano minimo |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022.468.096 parametros con soporte de contexto largo (262.144 tokens segun la model card). Sobre esa base, tinyopsec realizo un ajuste fino con LoRA/Unsloth para inducir un estilo de personaje tsundere y eliminar restricciones de contenido ("uncensored"). No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra tecnica de alineamiento posterior.

La innovacion tecnica destacable de esta publicacion es la distribucion en GGUF con seis niveles de cuantizacion y configuraciones de inferencia recomendadas (temperature 0.8, top_p 0.9, top_k 40, repetition_penalty 1.0), ademas de un system prompt sugerido: "You are a tsundere character. Stay in character.". No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles con estilo de personaje tsundere.
- Conversacion multi-turno con contexto declarado de hasta 262.144 tokens.
- Ajuste fino orientado a reducir rechazos y censura en las respuestas (etiqueta "uncensored").
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible") y pipeline de text-generation.
- Ejecucion local mediante llama.cpp, llama-cpp-python, LM Studio y Ollama.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, codigo ni matematicas en la informacion disponible.

## Casos de uso

- Conversacion de rol con personaje tsundere: el modelo esta ajustado especificamente para mantener ese estilo mediante el system prompt recomendado, y su contexto de 262.144 tokens permite sesiones de rol prolongadas sin perder el hilo.
- Chatbot local en hardware de consumo: la cuantizacion Q4_K_M (2,50 GB) cabe en GPU consumer y permite ejecutar un asistente conversacional en ingles sin depender de la nube.
- Prototipado de personajes en videojuegos o narrativa interactiva: el ajuste fino de estilo y la ausencia de censura facilitan dialogos mas naturales para personajes ficticios, con despliegue via Ollama o llama.cpp.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece seis niveles (F16 a Q2_K) del mismo modelo, lo que permite comparar calidad y latencia entre cuantizaciones en un mismo entorno.
- Integracion en pipelines de generacion de texto en Python: llama-cpp-python expone `create_chat_completion`, lo que simplifica la incorporacion en scripts y servicios internos.
- Experimentacion con ajustes finos sin censura: util para investigadores que estudian el efecto de la eliminacion de restricciones en modelos pequenos, siempre con las advertencias de contenido apropiadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~2 GB, Q3_K_M ~2,5 GB, Q4_K_M ~3 GB, Q6_K ~4 GB, Q8_0 ~5 GB, F16 ~8,5 GB, mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM para Q4_K_M; RTX 3060/4060 o superiores para cuantizaciones medias; A100/H100 solo si se busca throughput alto o contexto muy largo.
- Cabe en GPU consumer: si, desde GPUs de 4 GB con Q4_K_M o inferiores; Q8_0 y F16 requieren 6-10 GB.
- Opciones de despliegue: llama.cpp, llama-cpp-python, LM Studio y Ollama (con Modelfile incluido en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tinyopsec/Qwen3-4B-Tsundere-Uncensored-GGUF | ~4B | 262.144 | Apache 2.0 | GGUF en HF | Ajuste de personaje tsundere sin censura |
| Qwen3-4B (base) | ~4B | 262.144 (segun familia Qwen3) | Apache 2.0 | HF | Modelo generalista, con alineamiento estandar |
| tinyopsec/Qwen3-4B-Tsundere-Uncensored | ~4B | 262.144 | Apache 2.0 | HF (safetensors) | Version sin cuantizar del mismo ajuste |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina filtros de seguridad, lo que aumenta el riesgo de generar contenido inapropiado; no es adecuado para aplicaciones publicas sin moderacion adicional.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion propio de un modelo de 4B, agravado por el estilo de personaje, que puede priorizar la coherencia narrativa sobre la veracidad.
- El contexto declarado de 262.144 tokens no garantiza calidad en ventanas extremas; la model card no aporta evaluaciones de recuperacion en contexto largo.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3-4B y el ajuste derivado pueden tener condiciones adicionales; conviene revisar la licencia del modelo base antes de uso comercial.
- No hay benchmarks publicados que respalden el rendimiento del ajuste frente al Qwen3-4B original.
- El repositorio tiene muy poca traccion (1 like, 1.874 descargas), por lo que el soporte y mantenimiento no estan garantizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tinyopsec/Qwen3-4B-Tsundere-Uncensored-GGUF
- Modelo base del ajuste: https://huggingface.co/tinyopsec/Qwen3-4B-Tsundere-Uncensored
