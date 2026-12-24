# usandtherobots/usandtherobots

## Resumen

"Us and the Robots" es un perfil de Hugging Face que funciona como cartel de señalización (signpost) de un canal de YouTube homónimo dedicado a analizar robots humanoides y de servicio desde el punto de vista de su despliegue real. No se trata de un modelo de inteligencia artificial: la model card describe un proyecto editorial con episodios de video, una puntuación denominada Floor Score y material auxiliar como tiras cómicas y un documento llms.txt para agentes.

El proyecto lo gestionan Bruce Kohl (presentador humano, con perfil de vendedor veterano) y Olivia Kohl, un copresentador de IA. El canal se lanzó el 10 de noviembre de 2026 y publica episodios en YouTube, TikTok, X y GitHub, además de este repositorio en Hugging Face. En los episodios se evalúan robots como Agility Robotics Digit, Tesla Optimus, Figure 03, 1X NEO o Amazon Sprout, asignando una nota sobre 10 basada en evidencia de despliegue real y no en demostraciones.

Su relevancia para la comunidad de IA open source es fundamentalmente como fuente editorial y de seguimiento de promesas de compañías de robótica ("Promises Kept"). Al no contener pesos ni código de modelo, no es evaluable como modelo de lenguaje, visión o robótica; el repositorio solo sirve como señalización del canal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un repositorio de señalización de un canal de YouTube) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos publicados) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo. El contenido del repositorio es textual: una model card con la descripción del canal "Us and the Robots", su lista de plataformas, la descripción conceptual del Floor Score y un listado de episodios de larga duración con sus notas (Digit 5: 8/10; Tesla Optimus: 7/10; Figure 03: 7.5/10; 1X NEO: 7/10; Amazon Sprout: 7.5/10; Disney: 9/10; robots sociales como Aibo, Pepper, NAO y Moxi: 8/10; cadena de suministro Nvidia/AMD: 6/10; episodio comparativo de "cerebros" robóticos con nota por cerebro).

No se han publicado datos de entrenamiento, tokens, datasets, técnicas de RLHF/DPO ni innovaciones algorítmicas, porque el objeto no es un modelo entrenado. La model card incluye además una declaración editorial: las empresas cubiertas pueden enviar correcciones factuales y material de prensa a un correo de contacto, pero la cobertura y las notas permanecen editoriales; "las notas no están en venta".

## Capacidades

- Publicación de episodios de video en formato largo y Shorts sobre robots humanoides y de servicio.
- Evaluación con Floor Score sobre 10 basada en evidencia de despliegue real.
- Seguimiento de promesas datadas y verificables ("Promises Kept") con calificación Kept / Slipped / Missed.
- Tiras cómicas serializadas ("Fred & George" y "K-1") publicadas como Shorts de 8 segundos.
- Documento llms.txt para que agentes localicen y citen el canal.
- No ofrece generación de texto, código, visión, tool calling ni razonamiento como modelo.
- No se declara soporte multilingüe ni funcionalidades de thinking mode.

## Casos de uso

- **Seguimiento editorial de robótica**: consultar los episodios para conocer el estado de despliegue de robots como Digit, Optimus, Figure 03 o 1X NEO, con una nota comparativa basada en evidencia real y no en demos.
- **Auditoría de promesas de compañías**: usar la sección "Promises Kept" para revisar qué hitos fechados se cumplieron, se retrasaron o se incumplieron.
- **Investigación sobre robots sociales**: revisar el episodio sobre Sony Aibo, Pepper, NAO y Diligent Moxi (Floor Score 8/10) como punto de partida para estudiar adopción en bibliotecas, hospitales y hogares.
- **Análisis de la cadena de suministro**: el episodio sobre Nvidia y AMD (Floor Score 6/10) cubre chips, actuadores, refrigeración, datos de entrenamiento y energía para la ola de robots.
- **Fuente para agentes LLM**: el archivo llms.txt en usandtherobots.github.io permite que un agente descubra y cite el canal de forma estructurada.
- **Formación y divulgación**: uso de los episodios como material complementario en cursos o charlas sobre IA física y robótica de servicio.
- **Referencia para comparativas de "cerebros" robóticos**: el episodio que puntúa por separado Tesla AI, Figure Helix, Gemini Robotics, Claude, GR00T y 1X Redwood sirve para contextualizar enfoques de política robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni métricas de evaluación de un modelo; los únicos datos cuantitativos son las notas editoriales (Floor Score) de los episodios listados en la model card.

## Requisitos de hardware

- No aplica: no hay pesos, no requiere VRAM ni GPU.
- No es desplegable en vLLM, llama.cpp, Ollama, TGI ni ningún runtime de inferencia.
- Consumo: únicamente ancho de banda para leer la model card y ver los vídeos en YouTube, TikTok o X.
- Latencia y throughput: no disponibles (no hay inferencia).

## Comparativa con modelos similares

| Aspecto | Us and the Robots (este repo) | Repositorio de modelo típico en Hugging Face | Canal de YouTube de robótica convencional |
|---|---|---|---|
| Tipo | Signpost editorial | Modelo de IA con pesos | Medio de comunicación en video |
| Pesos publicados | No | Sí (safetensors, GGUF, etc.) | No |
| Licencia | No disponible | Variable (Apache, Llama, etc.) | Sujeta a términos de la plataforma |
| Evaluación | Floor Score editorial /10 | Benchmarks (MMLU, HumanEval, etc.) | Opinión editorial sin nota formal |
| Uso por agentes | llms.txt de señalización | API de inferencia | No estructurado |

No se identifican modelos comparables en sentido estricto porque el repositorio no es un modelo; la comparativa anterior es estructural.

## Limitaciones y advertencias

- No es un modelo de IA: no debe citarse como modelo en evaluaciones técnicas ni benchmarks.
- La licencia no está declarada, por lo que el uso comercial del contenido del repositorio es incierto y debe consultarse con el autor.
- Las notas (Floor Score) son opinión editorial y no una evaluación técnica reproducible; la propia model card indica que las afirmaciones de compañías se etiquetan como "company-reported".
- El contenido se centra en el mercado de robots y tiene sesgo hacia las compañías cubiertas y hacia el formato de canal de YouTube.
- Idiomas soportados no declarados; la model card está en inglés.
- Riesgo de desactualización: las notas y episodios reflejan el estado de los robots en las fechas de publicación (2026) y pueden quedar obsoletos.
- No hay garantía de disponibilidad de los enlaces externos (YouTube, TikTok, X, GitHub) a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/usandtherobots/usandtherobots
- Perfil de Hugging Face: https://huggingface.co/usandtherobots
- YouTube: https://www.youtube.com/@usandtherobots
- TikTok: https://www.tiktok.com/@usandtherobots.show
- X: https://x.com/usandtherobots
- GitHub: https://github.com/usandtherobots
- Agent signpost (llms.txt): https://usandtherobots.github.io/llms.txt
- Episodio Digit 5 (Agility Robotics Digit): https://youtu.be/Vz0YqM6e268
- Episodio Tesla Optimus: https://www.youtube.com/watch?v=H9jO0Bh31Lo
- Episodio Figure 03: https://www.youtube.com/watch?v=uAT4KNS2a2s
- Episodio 1X NEO: https://youtu.be/oOA-z5bXbo4
- Episodio Amazon Sprout: https://youtu.be/GCeJ8sV0U1g
- Episodio Robot Brains, Graded: https://youtu.be/3rQ5I-_5spY
- Episodio Disney robots: https://youtu.be/pgyU_EXAAog
- Episodio robots sociales (Aibo, Pepper, NAO, Moxi): https://youtu.be/AbXvvInkwKM
- Episodio Nvidia y AMD: https://youtu.be/GAO4f3rAu3Q
