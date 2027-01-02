# Xylolabs/MiniCPM-o-5_5-GGUF

## Resumen

MiniCPM-o-5_5-GGUF es la distribución cuantizada en formato GGUF del modelo openbmb/MiniCPM-o-5_5, un modelo omni-modal any-to-any de arquitectura MoE con 34.659.988.096 parámetros totales (etiquetado por el autor como 35B-A3B). Lo publica el usuario Xylolabs el 29 de diciembre de 2026 y está pensado para ejecutarse en llama.cpp, con soporte de entrada de texto, imagen y audio, y salida de texto y voz según la infraestructura utilizada. El problema que resuelve es habilitar inferencia local de un modelo omni-modal de gran tamaño en hardware de consumo y estaciones de trabajo mediante cuantizaciones de 1 a 8 bits con métricas de fidelidad frente al modelo original en BF16.

El modelo base está orientado a interacción full-duplex: escucha, visión y habla mientras razona y ejecuta llamadas a herramientas, con un flujo denominado OmniAgent-Flow y un mecanismo configurable llamado DuFlex. Esta ficha cubre específicamente los ficheros GGUF de Xylolabs, que exponen pesos cuantizados con imatrix, tablas de divergencia KL y requisitos de memoria por cuantización. La licencia es Apache 2.0 y el repositorio ocupa 179,2 GB, con 16.014 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) sobre transformer, multimodal any-to-any; 35B-A3B según el autor del modelo base |
| Parametros totales | 34.659.988.096 |
| Parametros activos | no disponible (la model card indica 35B-A3B, sin desglose detallado) |
| Longitud de contexto | 32K en las configuraciones de memoria recomendadas por el autor de la cuantización; ejemplo de servidor con `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M, Q2_K, IQ2_S, IQ1_M (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |
| Modelo base | openbmb/MiniCPM-o-5_5 |
| Tamano del repositorio | 179,2 GB |
| Pipeline | any-to-any |
| Fecha de creacion | 2026-12-29 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo base es un MoE de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token (denominación 35B-A3B), diseñado para aceptar texto, imagen y audio y producir texto y voz. La model card describe un mecanismo de multiplexación por división temporal (Omni-Flow / OmniAgent-Flow) que comparte una única línea temporal entre vídeo en directo, audio, habla, razonamiento y llamadas a herramientas, permitiendo que el modelo actúe mientras el usuario aún habla y que reaccione a interrupciones. El sistema DuFlex permite configurar qué observa el agente, cuándo habla o actúa en silencio y qué herramientas utiliza.

Esta distribución de Xylolabs no entrena el modelo: cuantiza los pesos del modelo base con GGUF y matrices de importancia (imatrix) y publica métricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) para cada cuantización. Los detalles de composición del dataset de entrenamiento, número de tokens, uso de RLHF o DPO y datos de preentrenamiento no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (texto, imagen, audio).
- Comprensión de imagen y vídeo en directo combinada con audio.
- Entrada y salida de voz mediante el runtime llama.cpp-omni de OpenBMB.
- Llamada a herramientas nativa en modo full-duplex (OmniAgent-Flow): el modelo puede iniciar una acción mientras el usuario habla.
- Razonamiento multi-paso y comportamiento de agente con interrupciones y redirecciones en tiempo real.
- Modo de pensamiento activado por defecto en llama-server; puede desactivarse con `--chat-template-kwargs '{"enable_thinking":false}'` para respuestas directas. La model card menciona etiquetas think en la salida.
- Interacción full-duplex configurable mediante DuFlex.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de voz en tiempo real en local: con el runtime llama.cpp-omni y los ficheros de visión, audio, TTS y token2wav, se puede montar un asistente que escucha, ve y responde por voz sin salir del equipo, usando cuantizaciones Q4_K_M o IQ4_XS para encajar en 24 GB de memoria.
- Atención al cliente con audio y vídeo: el modelo gestiona conversaciones full-duplex donde el cliente puede interrumpir y el agente mantiene el contexto de hasta 32K tokens, lo que permite sesiones largas con historial y referencias visuales.
- Agentes que actúan mientras se habla: gracias a OmniAgent-Flow, un agente puede lanzar una búsqueda o una consulta a una API mientras el usuario sigue explicando el problema, y mostrar el resultado cuando termina.
- Análisis de vídeo en directo con narración: el modelo observa un flujo de vídeo y comenta o etiqueta eventos en voz alta, útil para accesibilidad, vigilancia o asistencia remota.
- Automatización de pruebas de accesibilidad: combinando entrada de imagen y audio con salida de voz, se pueden generar descripciones auditivas de interfaces o contenidos para validar su comprensión.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la cuantización IQ4_XS (18,73 GB) permite ejecutar el modelo con contexto de 32K en una RTX 4090 o similar, con un acuerdo top-1 del 92,44 % frente a BF16.
- Prototipado de agentes de voz en portátiles o dispositivos con memoria limitada: las variantes IQ3_M (15,50 GB) e IQ2_S (10,65 GB) reducen el requisito de memoria a costa de un acuerdo top-1 del 90,63 % y 78,84 % respectivamente.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad frente a BF16 (divergencia KL, menor es mejor; top-1 es la coincidencia del token más probable promediada sobre tres textos):

| Cuantizacion | Tamano | WikiText-2 | Held-out | Chat | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 36,90 GB | 0,0051 | 0,0053 | 0,0207 | 0,0104 | 97,08 % |
| Q6_K | 28,51 GB | 0,0083 | 0,0080 | 0,0267 | 0,0143 | 96,39 % |
| Q5_K_M | 24,73 GB | 0,0123 | 0,0121 | 0,0351 | 0,0198 | 95,46 % |
| Q4_K_M | 21,17 GB | 0,0289 | 0,0282 | 0,0594 | 0,0388 | 93,36 % |
| IQ4_XS | 18,73 GB | 0,0342 | 0,0350 | 0,0643 | 0,0445 | 92,44 % |
| IQ3_M | 15,50 GB | 0,0616 | 0,0682 | 0,0732 | 0,0676 | 90,63 % |
| Q2_K | 12,94 GB | 0,2146 | 0,2270 | 0,2626 | 0,2347 | 82,06 % |
| IQ2_S | 10,65 GB | 0,3012 | 0,3128 | 0,3142 | 0,3094 | 78,84 % |
| IQ1_M | 8,24 GB | 0,6676 | 0,7180 | 0,6717 | 0,6858 | 68,44 % |

La model card del modelo base también menciona resultados propios del modelo sin cuantizar en evaluaciones omni-modales: 76,6 en Omni-StreamingEval, 86,4 en FDB v1.5 y 60,0 en FDB v3, presentados como SOTA entre modelos omni-modales de menos de 100B parámetros. No hay resultados de benchmarks de texto convencionales (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- Memoria recomendada por el autor de la cuantización: 24 GB para IQ4_XS o Q4_K_M con contexto de 32K; 32 GB para Q5_K_M o Q6_K con 32K; 48 GB para Q8_0 con 32K.
- La cuantización IQ4_XS (18,73 GB) y Q4_K_M (21,17 GB) caben en una GPU de consumo de 24 GB como la RTX 4090 si se destina toda la memoria al modelo y al contexto; Q5_K_M y Q6_K requieren 32 GB (por ejemplo, A6000 o RTX 5090) y Q8_0 requiere 48 GB (A6000, L40S o similar).
- Despliegue con llama.cpp (versión b13774 o posterior) mediante `llama-server -hf Xylolabs/MiniCPM-o-5_5-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`.
- Para entrada y salida de voz es necesario el runtime llama.cpp-omni de OpenBMB, junto con las carpetas `vision`, `audio`, `tts` y `token2wav-gguf` del repositorio openbmb/MiniCPM-o-5_5-gguf colocadas junto al fichero del modelo.
- No se dispone de datos de latencia o throughput medidos en la información proporcionada.

## Comparativa con modelos similares

Los benchmarks publicados en la model card del modelo base comparan MiniCPM-o-5_5 sin cuantizar con otros modelos omni-modales en tareas concretas:

| Modelo | Resultado en la comparacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-5_5 | 76,6 en Omni-StreamingEval; 86,4 en FDB v1.5; 60,0 en FDB v3 | 35B-A3B | no disponible | Apache 2.0 | Hugging Face y GGUF |
| Doubao-Seed-Realtime-1.0 | 61,5 en FDB v1.5 | no disponible | no disponible | no disponible | propietario |
| GPT-Live-1 | 80,1 en FDB v1.5 | no disponible | no disponible | no disponible | propietario |
| Gemini 4 Live | 59,0 en FDB v1.5 | no disponible | no disponible | no disponible | propietario |

No se dispone de comparaciones con modelos open source de arquitectura y tamaño comparables en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión degradan la fidelidad de forma acusada: IQ2_S baja al 78,84 % de acuerdo top-1 e IQ1_M al 68,44 %, con divergencias KL superiores a 0,3 en el conjunto de chat; no son recomendables para tareas sensibles al razonamiento.
- El modelo base, según la model card, puede generar etiquetas think en la respuesta; si se necesita salida directa hay que desactivar el modo de pensamiento.
- La entrada y salida de voz requiere usar llama.cpp-omni en lugar de llama.cpp estándar, junto con repositorios externos de OpenBMB; llama-server estándar solo gestiona texto e imagen.
- No hay datos disponibles sobre sesgos, riesgos de alucinación en idiomas concretos ni composición multilingüe del modelo.
- La licencia Apache 2.0 permite uso comercial; deben revisarse los ficheros LICENSE y NOTICE incluidos en el repositorio.
- El repositorio ocupa 179,2 GB con todas las cuantizaciones; descargar únicamente el fichero necesario para el hardware previsto.
- El contexto de 32K depende de la memoria disponible; con menos memoria hay que reducir `-c`, como muestran los ejemplos del autor.
- No hay datos sobre el rendimiento en tareas de texto estándar (matemáticas, código) ni sobre latencia de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Fichero y carpetas auxiliares del modelo base en GGUF: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/minicpm-o-5_5-gguf/
- Repositorio llama.cpp-omni: https://github.com/tc-mb/llama.cpp-omni
- Guía de despliegue con llama.cpp-omni: https://github.com/OpenSQZ/MiniCPM-V-CookBook/blob/main/deployment/llama.cpp-omni/minicpmo_5_5_llamacpp_omni.md
- Repositorio de MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o
- Documentación de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- Playground (global): https://platform.modelbest.ai/playground/duplex
- Playground (CN): https://platform.modelbest.cn/playground/duplex
- Guía de API (global): https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API (CN): https://platform.modelbest.cn/console/docs/api/o5_5
- Blog del modelo: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Referencia arXiv 2604.27393: https://arxiv.org/abs/2604.27393
- Referencia arXiv 2408.01800: https://arxiv.org/abs/2408.01800
- Métricas completas de cuantización: ./BENCHMARKS.md y ./accuracy-by-size.csv en el repositorio
