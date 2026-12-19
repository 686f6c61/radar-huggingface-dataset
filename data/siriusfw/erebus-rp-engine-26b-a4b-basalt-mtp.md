# SiriusFW/Erebus-RP-Engine-26B-A4B-Basalt-MTP

## Resumen

Erebus-RP-Engine-26B-A4B-Basalt-MTP es un modelo de lenguaje de tipo mezcla de expertos (MoE) orientado a escritura creativa, roleplay y generacion de ficcion, publicado por el usuario SiriusFW en Hugging Face. Se trata de un merge experimental construido a partir de dos modelos base: Naphula/Erebus-RP-Engine-26B-A4B (un modelo afinado para roleplay y narrativa sin censura) y google/gemma-4-26B-A4B-it-assistant (del que se incorpora el modulo MTP, es decir, prediccion multi-token).

El modelo combina una parte densa cuantizada a 8 bits con expertos cuantizados en 4 bits (NVFP4) y 8 bits (MXFP8), segun indica la model card. Su proposito es ofrecer generacion narrativa vivida, continuacion de escenas, generacion de tramas y sub-tramas, y conversaciones de rol en generos que abarcan romance, terror, suspense, ciencia ficcion y escritura oscura, con un enfoque explicitamente sin censura ("uncensored", "swearing").

Es relevante porque representa una tendencia creciente en la comunidad open source: merges especializados para escritura creativa sobre arquitecturas MoE modernas, con cuantizaciones agresivas por componente (dense frente a expertos) para reducir el peso del repositorio, que ocupa 45,9 GB. El modelo esta etiquetado como solo ingles y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Gemma 4, con modulo MTP (multi-token prediction) |
| Parametros totales | 26B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | 4B (segun el sufijo A4B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Dense en 8 bits; expertos en 4 bits (NVFP4) y 8 bits (MXFP8) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamano del repo: 45,9 GB) |

## Arquitectura y entrenamiento

El modelo es un merge experimental realizado con mergekit y mergekit-exp, segun las etiquetas de la model card. Parte de Naphula/Erebus-RP-Engine-26B-A4B, un modelo de roleplay afinado, y le incorpora el modulo MTP (multi-token prediction) de google/gemma-4-26B-A4B-it-assistant. La arquitectura subyacente es una mezcla de expertos de la familia Gemma 4, con 26B parametros totales y 4B activos por token, lo que permite un coste de inferencia propio de un modelo de 4B pese al tamano total.

La cuantizacion es mixta por componente: la parte densa se almacena en 8 bits, mientras que los expertos se cuantizan en NVFP4 (4 bits) y MXFP8 (8 bits). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo final. La etiqueta "uncensored" sugiere que el afinado de roleplay de la base elimino o redujo las capas de rechazo tipicas de los modelos instructivos, pero no se detalla el procedimiento.

## Capacidades

- Generacion de texto narrativo y escritura creativa vivida ("vivid prosing", "vivid writing").
- Roleplay y conversacion multi-turno con generos diversos: romance, terror, suspense, ciencia ficcion, escritura oscura.
- Continuacion de escenas ("scene continue") y generacion de tramas y sub-tramas ("plot generation", "sub-plot generation").
- Escritura sin censura, incluyendo lenguaje soez ("swearing", "uncensored").
- Prediccion multi-token (MTP) heredada del modelo asistente de Gemma 4, orientada a acelerar la decodificacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la etiqueta de idioma.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo esta afinado especificamente para mantener personajes y tono en conversaciones multi-turno, con etiquetas que cubren romance, terror y suspense, lo que lo hace adecuado para chatbots de rol o plataformas de ficcion interactiva.
- Generacion de novelas y relatos por capitulos: su enfoque en "scene continue" y "story generation" permite continuar escenas manteniendo coherencia narrativa y prosa vivida, util para autores que buscan borradores o asistencia creativa.
- Generacion de tramas y sub-tramas para guiones o juegos de mesa: las etiquetas "plot generation" y "sub-plot generation" indican capacidad para producir arcos argumentales y giros, aplicable a diseno de narrativa interactiva o videojuegos.
- Escritura de ficcion oscura y de terror sin filtros: la ausencia de censura declarada lo hace util para generos que requieren violencia, lenguaje soez o temas adultos, donde modelos instructivos estandar suelen rechazar la peticion.
- Prototipado de motores de ficcion interactiva: al ser un MoE con 4B parametros activos, el coste por token es menor que el de un denso de 26B, lo que facilita servir muchas sesiones concurrentes en un backend de narrativa generativa.
- Aceleracion de inferencia con MTP: la incorporacion del modulo multi-token prediction de Gemma 4 permite decodificar varios tokens por paso, reduciendo la latencia en generacion de texto largo, relevante para streaming de narrativa en tiempo real.
- Generacion de dialogos para videojuegos o visual novels: el modelo puede producir lineas de personaje con estilo consistente y sin restricciones tematicas, integrándose en pipelines de guion procedural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 45,9 GB, por lo que la carga completa en memoria requiere al menos ~46 GB de VRAM o RAM asignada a GPU; con cuantizacion adicional (por ejemplo, GGUF de 4 bits) podria reducirse, pero no se proporcionan pesos GGUF en la informacion disponible.
- GPU recomendadas: para cargar el modelo tal cual, GPUs con 48 GB o mas (A6000, A100 80GB, H100). No se confirma soporte en GPUs de consumo.
- Cabe en consumer GPU: no de forma directa con los pesos publicados; seria necesario cuantizar mas agresivamente, y no se indica que existan versiones GGUF.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible. La presencia de MTP sugiere mejoras en velocidad de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Erebus-RP-Engine-26B-A4B-Basalt-MTP | 26B totales / 4B activos (MoE) | no disponible | Roleplay y ficcion sin censura, MTP | Apache 2.0 | Hugging Face |
| Naphula/Erebus-RP-Engine-26B-A4B | 26B totales / 4B activos (MoE) | no disponible | Roleplay y ficcion (modelo base del merge) | no disponible | Hugging Face |
| google/gemma-4-26B-A4B-it-assistant | 26B totales / 4B activos (MoE) | no disponible | Asistente general con MTP | no disponible | Hugging Face |

La comparativa se limita a los modelos base citados en la model card, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicacion de capacidades multilingues.
- El modelo esta etiquetado como "uncensored" y "swearing": puede generar contenido sensible, ofensivo o inapropiado, lo que exige moderacion en aplicaciones publicas.
- Riesgo de alucinacion no evaluado: no se han publicado benchmarks ni evaluaciones de fidelidad.
- Es un merge experimental (mergekit-exp) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener condiciones adicionales de uso que no se detallan en la informacion disponible; conviene revisar la licencia de google/gemma-4-26B-A4B-it-assistant antes de produccion.
- La cuantizacion mixta NVFP4/MXFP8 puede requerir hardware con soporte especifico para esos formatos, lo que limita el despliegue en GPUs mas antiguas.
- No se especifica la longitud de contexto, dato critico para casos de uso narrativo de largo alcance.
- El repositorio ocupa 45,9 GB, lo que complica su despliegue en entornos con VRAM limitada.

## Enlaces

- Hugging Face: https://huggingface.co/SiriusFW/Erebus-RP-Engine-26B-A4B-Basalt-MTP
- Modelo base 1: https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B
- Modelo base 2: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
