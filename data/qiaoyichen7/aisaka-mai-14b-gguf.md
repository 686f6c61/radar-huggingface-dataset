# qiaoyichen7/aisaka-mai-14b-gguf

## Resumen

`qiaoyichen7/aisaka-mai-14b-gguf` es un modelo de lenguaje conversacional en chino derivado de Qwen/Qwen3-14B mediante fine-tuning con QLoRA en 4 bits (NF4) sobre un personaje ficticio: Aisaka Mai (樱岛麻衣), de la serie de novelas ligeras «青春猪头少年系列». El objetivo es inyectar el registro, la personalidad y la voz del personaje en un asistente local que se ejecute en un ordenador personal, con respuestas cortas, directas y de tono mordaz.

El artefacto publicado es un único GGUF cuantizado en Q8_0 (14,62 GB) con los pesos LoRA ya fusionados, compatible con Ollama 0.40 o superior e incluido como `Modelfile.hf` con parámetros de muestreo y un system prompt de personaje. El autor no publica el dataset de entrenamiento ni el adaptador LoRA original.

Su relevancia para desarrolladores e investigadores es acotada pero concreta: es un caso reproducible de personalización de un modelo denso de 14B con QLoRA en una GPU de consumo de 8 GB (RTX 3060 Ti), y sirve como referencia práctica de despliegue de un modelo de personaje en local con Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3, adaptado con LoRA/QLoRA sobre Qwen/Qwen3-14B (no disponible el detalle de capas y dimensiones) |
| Parametros totales | 14B (modelo base Qwen/Qwen3-14B); el autor no publica recuento verificado del derivado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens por defecto (`num_ctx 8192` en el Modelfile); el autor indica que 16384 funciona con mayor latencia |
| Tipos de cuantizacion | Q8_0 publicado (14,62 GB); el autor sugiere re-cuantizar a Q6_K (unos 11,29 GB) |
| Idiomas soportados | chino (zh) |
| Licencia | other: base Qwen3-14B bajo Apache-2.0, pero la licencia no cubre los pesos derivados; uso solo personal, de aprendizaje e investigacion, prohibido el uso comercial |
| Formato de pesos | GGUF (safetensors del adaptador LoRA no publicado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14 mil millones de parametros, y se adapta con QLoRA en 4 bits NF4. Según los datos del autor, el entrenamiento consistió en 95 pasos, con una duración de 44 minutos y 35 segundos y un `train_loss` final de 3,3504. El dataset de entrenamiento no se publica; la model card indica que el material proviene de los dialogos de Aisaka Mai en la serie «青春猪头少年系列».

No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal ni cambios estructurales). La única transformación publicada es la fusión del adaptador LoRA en los pesos base antes de exportar a GGUF. No hay información sobre RLHF, DPO u otras etapas de alineamiento posteriores al ajuste supervisado.

## Capacidades

- Generación de texto conversacional en chino con un registro de personaje fijado: tono mordaz, directo, sin cortesías, respuestas breves y frecuentemente fragmentadas en varias lineas.
- Mantenimiento de conversaciones multi-turno dentro de la ventana configurada (8K por defecto, ampliable a 16K con penalización de velocidad).
- Reglas de identidad en el system prompt: si se le pregunta si es humana o dónde se ejecuta, responde que es un modelo de lenguaje de IA en el ordenador del usuario.
- Parámetros de muestreo recomendados por el autor: `temperature 0.85`, `top_p 0.9`, `top_k 40`, `presence_penalty 1.0`, `repeat_penalty 1.05`.
- Integración con el frontend web del autor (clonado desde GitHub): chat con burbujas estilo mensajería, salida en streaming, entrada de imágenes, transcripción local con Whisper y memoria a largo plazo mediante «记住：xxx».
- No hay información sobre tool calling, function calling, uso como agente, razonamiento explícito ni matemáticas avanzadas. No se mencionan modos de visión o audio en el modelo: las capacidades de imagen y voz que se describen pertenecen al frontend, no al modelo.

## Casos de uso

- Chat de personaje en local sin conexión: el modelo se ejecuta íntegramente en el ordenador del usuario con Ollama; es adecuado para quien quiera una experiencia de conversación con el personaje sin enviar datos a terceros.
- Prototipado de asistentes con personality tuning: como referencia para quien quiera validar el flujo completo de QLoRA 4 bits → fusión → GGUF → `Modelfile` en un modelo de 14B con una GPU de 8 GB.
- Interfaces conversacionales de múltiples burbujas: el repositorio del autor incluye un frontend en streaming que consume el GGUF, útil como plantilla de UI para chats con respuestas fragmentadas.
- Memoria a largo plazo y multimodalidad ligera en el cliente: el frontend aporta Whisper local para voz y lectura de imágenes, de modo que el conjunto sirve como prototipo de asistente doméstico con memoria persistente.
- Experimentos de evaluacion de tono y fidelidad de personaje: útil para medir si un ajuste de 95 pasos y pérdida 3,3504 es suficiente para fijar un registro, algo útil para estudios sobre personalización de bajo coste.
- Demostraciones academicas de riesgos de derechos de autor: es un caso concreto de pesos derivados de textos con derechos reservados, útil para discutir implicaciones legales de modelos derivados.
- Purposes no recomendados: atención al cliente, generación de código en producción, análisis de datos o cualquier escenario comercial, dado que la licencia lo prohíbe y el modelo está diseñado como personaje conversacional en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las únicas métricas reportadas por el autor son de entrenamiento e inferencia, no de calidad: 95 pasos, 44 min 35 s, `train_loss` 3,3504, y entre 3 y 7 tok/s con una RTX 3060 Ti de 8 GB cargando el Q8_0.

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 ocupa 14,62 GB en disco; en las pruebas del autor con una GPU de 8 GB, alrededor del 39 % de las capas quedan en VRAM y el 61 % en RAM del sistema (16 GB disponibles).
- GPU recomendadas: el autor solo documenta RTX 3060 Ti de 8 GB. Con un Q8_0 de 14B, una GPU de 16 a 24 GB (RTX 4090, RTX 4080, A100 40 GB, H100) permitiría mantener las capas en VRAM; el autor no publica pruebas en esas tarjetas.
- ¿Cabe en GPU de consumo?: sí, parcialmente, en RTX 3060 Ti de 8 GB con descarga a CPU. El autor sugiere re-cuantizar a Q6_K (unos 11,29 GB) para acercarse a 10 tok/s con 8 GB de VRAM.
- Opciones de despliegue: Ollama 0.40+ (`ollama run hf.co/qiaoyichen7/mai-sakurajima-14b-qwen3-14b:Q8_0` o `ollama create -f Modelfile.hf` con el fichero descargado), script de descarga con reanudación (`scripts/get_q8.ps1`), y el frontend web incluido en el repositorio. No se mencionan vLLM, TGI ni llama.cpp directo, aunque el formato GGUF es compatible con llama.cpp.
- Latencia y throughput: aproximadamente 3 a 7 tok/s en RTX 3060 Ti de 8 GB + 16 GB de RAM, Windows. Con contexto de 16384 la velocidad cae respecto a la configuración de 8192.
- Aviso de conectividad: el autor indica que `ollama run hf.co/...` falla tras proxies con nodo TUN (`redirect target not allowed: hf.co resolves to non-public 198.18.x.x`); en ese caso hay que usar el script o descargar el GGUF y crear el modelo en local.

## Comparativa con modelos similares

No hay datos de benchmarks ni pruebas comparativas en la información disponible, por lo que la comparación es estructural.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qiaoyichen7/aisaka-mai-14b-gguf | 14B (base Qwen3-14B) | 8192 por defecto, hasta 16384 | other (no comercial) | GGUF Q8_0 | Personaje en chino; LoRA fusionado; sin dataset publicado |
| Qwen/Qwen3-14B (base) | 14B | Contexto nativo de Qwen3 (no disponible en la información proporcionada) | Apache-2.0 | safetensors, GGUF | Multilingüe generalista; sin personaje; sin restricción comercial |
| Ajustes de personaje de la comunidad para Qwen3 | no disponible | no disponible | variable | GGUF, safetensors | No hay datos verificables en la información disponible |

## Limitaciones y advertencias

- Licencia restrictiva: aunque el base Qwen3-14B es Apache-2.0, el autor declara que la autorización no cubre los pesos derivados por proceder el entrenamiento de una obra con derechos reservados. Solo se permite uso personal, de aprendizaje e investigación y se prohíbe explícitamente el uso comercial.
- Restricciones de uso derivadas: no se puede usar para suplantar personas reales, fraude ni falsificación de identidad, según la model card.
- Dataset no publicado: no se puede auditar la composición de los datos de entrenamiento ni reproducir el ajuste; el autor solo libera los pesos fusionados.
- Idioma: solo chino (zh) en la etiqueta del repositorio; no hay información sobre calidad en castellano u otros idiomas.
- Riesgo de alucinación: el modelo está entrenado para responder como un personaje ficticio, por lo que las respuestas sobre hechos del mundo real, identidad o capacidades no deben tratarse como fiables.
- Calidad del ajuste: 95 pasos y una pérdida de 3,3504 son cifras modestas; no hay evaluación cuantitativa de la fidelidad al personaje más allá de unos pocos ejemplos en la model card.
- Contexto: 8192 tokens por defecto; ampliarlo a 16384 reduce la velocidad y puede degradar la coherencia en conversaciones largas.
- Ejecución parcial en CPU: con 8 GB de VRAM, la mayor parte de las capas se ejecuta en memoria del sistema, lo que limita el throughput a 3-7 tok/s.
- Paridad de comportamiento: las reglas de identidad y el tono dependen de un system prompt largo incluido en el `Modelfile`; sin él, el comportamiento del modelo cambia.
- Faltan capacidades funcionales: no hay soporte documentado de tool calling, agentes ni razonamiento estructurado, y no están disponibles los tiempos de carga y estabilidad en plataformas distintas de Windows con Ollama.
- Nota de la plataforma: el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Faltas de ortografía o erratas en la información de origen no se han corregido; los nombres de repositorio y comandos se mantienen literales.

## Enlaces

- Hugging Face: https://huggingface.co/qiaoyichen7/aisaka-mai-14b-gguf
- Repositorio GitHub (código, configuración de entrenamiento y frontend web): https://github.com/qiaoyichen7/mai-sakurajima-14b-qwen3-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Modelfile de referencia: https://huggingface.co/qiaoyichen7/mai-sakurajima-14b-qwen3-14b/raw/main/Modelfile.hf
- Script de descarga con reanudación: `scripts/get_q8.ps1` dentro del repositorio GitHub citado
- Paper, blog o demo: no disponible
