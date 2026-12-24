# qiaoyichen7/aisaka-mai-14b-gguf

## Resumen

AisakaMai-14B es un ajuste fino mediante QLoRA del modelo base Qwen/Qwen3-14B, orientado a conversacion en chino con la personalidad del personaje de ficcion Aisaka Mai (Sakurajima Mai, de la serie *Seishun Buta Yarou*). Lo publica el usuario qiaoyichen7 y el repositorio distribuido en Hugging Face contiene exclusivamente artefactos GGUF y el adaptador LoRA, no los pesos completos en formato original.

El modelo resuelve un caso de uso muy concreto: disponer de un chatbot de personaje en chino que se ejecute en local, con un tono definido (directo, sarcastico, respuestas cortas) y con la restriccion explicita de responder siempre que es una IA ejecutandose en el ordenador del usuario. El repositorio incluye un Modelfile para Ollama y un frontend web tipo chat de mensajeria con soporte de streaming, entrada de imagenes, transcripcion local con Whisper y memoria a largo plazo mediante comandos del tipo "记住：xxx".

La relevancia es limitada fuera de su nicho: no es un modelo de proposito general ni compite en benchmarks, sino una demostracion de ajuste fino de bajo coste (entrenado en una unica RTX 3060 Ti de 8 GB, 95 pasos, 44 minutos) y de empaquetado para inferencia local. La licencia restringe el uso a aprendizaje e investigacion personal y prohibe explicitamente el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B); ajuste fino con QLoRA 4-bit NF4 |
| Parametros totales | 14B (heredados del modelo base Qwen/Qwen3-14B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8192 tokens por defecto en el Modelfile; ampliable a 16384 con `num_ctx` |
| Tipos de cuantizacion | Q8_0 (14,62 GB) distribuida; Q6_K (~11,29 GB) sugerida por el autor a partir del adaptador; adaptador LoRA en safetensors |
| Idiomas soportados | chino (zh) como idioma declarado |
| Licencia | other (no comercial; el modelo base Qwen3-14B es Apache-2.0, pero la licencia del ajuste no cubre los derechos sobre los datos de entrenamiento) |
| Formato de pesos | GGUF (Q8_0) y adaptador LoRA en safetensors (rank 32, alpha 64, 245 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer decoder-only de 14.000 millones de parametros, y se ajusta con QLoRA en cuantizacion 4-bit NF4. El adaptador LoRA tiene rank 32 y alpha 64, y se distribuye por separado como `mai-v11-lora-adapter.safetensors` (245 MB), de modo que puede fusionarse manualmente con el modelo base. El entrenamiento completo se realizo en 95 pasos, con una duracion de 44 minutos y 35 segundos sobre una unica RTX 3060 Ti de 8 GB, alcanzando un `train_loss` final de 3,3504.

Los datos de entrenamiento provienen de los dialogos del personaje Aisaka Mai en la serie *Seishun Buta Yarou*, segun indica el propio autor. No se documenta el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencias. Tampoco se detalla si el ajuste se aplico sobre todas las capas o solo sobre los modulos de atencion y MLP. La innovacion tecnica destacable no esta en la arquitectura, sino en el procedimiento de despliegue: el repositorio ofrece un Modelfile listo para `ollama create`, con parametros de muestreo preconfigurados (temperature 0,85, top_p 0,9, top_k 40, presence_penalty 1,0, repeat_penalty 1,05) y un system prompt con la persona del personaje.

## Capacidades

- Generacion de texto conversacional en chino con una persona fija y un registro concreto (frases cortas, tono directo y poco cortes).
- Conversacion multi-turno con contexto de 8192 tokens por defecto, ampliable a 16384.
- Consistencia de identidad: el system prompt fuerza a responder que es una IA ejecutandose en el ordenador del usuario cuando se le pregunta por su naturaleza o ubicacion.
- Ejecucion local completa mediante Ollama 0.40+ o cualquier runtime compatible con GGUF.
- El frontend incluido en el repositorio anade capacidades que no son del modelo en si: streaming de salida, entrada de imagenes, transcripcion de voz local con Whisper y memoria persistente mediante comandos "记住：".
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, matematicas avanzadas o vision nativa: no disponible en la informacion proporcionada (el ajuste esta orientado a dialogo de personaje).

## Casos de uso

- Chatbot de personaje en local para uso personal: el modelo esta disenado para conversar en chino con una persona concreta y se ejecuta integramente en el equipo del usuario mediante Ollama, sin depender de APIs externas ni enviar datos a terceros.
- Prototipado de frontends conversacionales: el repositorio incluye una interfaz web con burbujas de chat, streaming y memoria a largo plazo, util como base para experimentar con UX de chat antes de invertir en un modelo mayor.
- Investigacion sobre ajuste fino de bajo presupuesto: sirve como caso reproducible de QLoRA 4-bit sobre un modelo de 14B entrenado en 8 GB de VRAM en menos de una hora, documentado con hiperparametros y perdida final.
- Evaluacion de tecnicas de cuantizacion en hardware modesto: el autor publica mediciones de reparto VRAM/RAM (39 % en GPU, 61 % en RAM con Q8_0 en 8 GB) y tasas de 3 a 7 tok/s, utiles para comparar Q8_0 frente a Q6_K en tarjetas de gama media.
- Experimentos de personalidad y system prompts: el Modelfile permite modificar el system prompt y los parametros de muestreo sin reentrenar, lo que facilita estudiar como cambia el estilo de respuesta segun la temperatura y las penalizaciones.
- Demostraciones educativas de derechos de autor y licencias: el caso ilustra bien la diferencia entre la licencia del modelo base (Apache-2.0) y las restricciones derivadas de datos de entrenamiento protegidos, y por que un ajuste de personaje no puede comercializarse.
- Integracion de voz en local: combinado con Whisper en el frontend, permite construir un asistente hablado en chino completamente offline en un equipo de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento y de inferencia:

| Metrica | Valor |
|---|---|
| Pasos de entrenamiento | 95 |
| Duracion del entrenamiento | 44 min 35 s |
| train_loss final | 3,3504 |
| Hardware de entrenamiento | RTX 3060 Ti 8 GB + 16 GB RAM |
| Reparto de memoria con Q8_0 | ~39 % VRAM, ~61 % RAM |
| Velocidad de generacion (Q8_0, 3060 Ti) | ~3 a 7 tok/s |
| Velocidad estimada con Q6_K | cercana a 10 tok/s |

## Requisitos de hardware

- VRAM para Q8_0: el archivo pesa 14,62 GB; en una GPU de 8 GB el autor observa aproximadamente un 39 % residente en VRAM y un 61 % en RAM del sistema, con 16 GB de RAM como referencia.
- VRAM para Q6_K: alrededor de 11,29 GB de pesos, segun la estimacion del autor a partir del adaptador fusionado.
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM permite cargar Q8_0 completo (por ejemplo, RTX 4080/4090, A100, H100); con 8 GB (RTX 3060 Ti, RTX 4060) funciona con descarga parcial a RAM.
- Cabe en GPU de consumo: si, con cuantizaciones Q6_K o inferiores y suficiente RAM del sistema; con Q8_0 completo requiere 16 GB de VRAM o descarga parcial.
- Opciones de despliegue: Ollama 0.40+ (via `ollama create -f Modelfile.hf` o directamente `ollama run hf.co/qiaoyichen7/aisaka-mai-14b-gguf:Q8_0`), llama.cpp y cualquier runtime compatible con GGUF; el adaptador LoRA en safetensors puede fusionarse con Qwen3-14B para generar otras cuantizaciones.
- Latencia y throughput: 3 a 7 tok/s con Q8_0 en RTX 3060 Ti de 8 GB; alrededor de 10 tok/s con Q6_K segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AisakaMai-14B (este) | 14B | 8192 (ampliable a 16384) | Personaje en chino, ajuste QLoRA sobre Qwen3-14B | other, solo uso personal y no comercial | GGUF Q8_0 y adaptador LoRA en Hugging Face |
| Qwen/Qwen3-14B (base) | 14B | no disponible en la informacion proporcionada | Modelo generalista multilingue | Apache-2.0 | Pesos completos en Hugging Face |
| Otros ajustes de personaje sobre Qwen3 | no disponible | no disponible | Dialogo de personaje | variable, habitualmente no comercial | no disponible |

La comparacion directa con alternativas de la misma categoria (ajustes de personaje en chino sobre modelos de 14B) no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia principal no es de capacidad sino de estilo y de restricciones legales: AisakaMai-14B hereda la arquitectura y el conocimiento de Qwen3-14B pero anade una persona fija y pierde la licencia permisiva.

## Limitaciones y advertencias

- Sesgos: el modelo esta ajustado para reproducir el registro de un personaje de ficcion concreto, con un tono deliberadamente brusco; no es adecuado para asistencia profesional, atencion al cliente ni contextos donde se espere neutralidad.
- Alucinacion: al ser un ajuste de dialogo de personaje, no hay garantia de veracidad factual; el modelo puede inventar datos y el autor no reporta evaluaciones de fidelidad.
- Idioma: solo se declara chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: 8192 tokens por defecto; ampliarlo a 16384 degrada la velocidad y no hay evaluacion de calidad en contextos largos.
- Licencia: el modelo base Qwen3-14B es Apache-2.0, pero la licencia del ajuste es "other" y el autor prohibe expresamente el uso comercial, el suplantar a personas reales, el fraude y la falsificacion de identidad. Los datos de entrenamiento provienen de dialogos de una obra protegida, por lo que los derechos pertenecen a sus titulares.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no hay evidencia de validacion externa; el tamano del repositorio (0,3 GB) no incluye los pesos Q8_0 completos, que se descargan desde el propio Hub al ejecutar `ollama create`.
- El procedimiento de Ollama exige descargar primero el Modelfile a disco, porque `ollama create -f` solo acepta rutas locales.
- El autor declina cualquier responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/qiaoyichen7/aisaka-mai-14b-gguf
- Repositorio GitHub con codigo, configuracion de entrenamiento y frontend web: https://github.com/qiaoyichen7/aisaka-mai-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Modelfile para Ollama: https://huggingface.co/qiaoyichen7/aisaka-mai-14b-gguf/raw/main/Modelfile.hf
