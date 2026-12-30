# Xylolabs/MiniCPM-o-5_5-GGUF

## Resumen

MiniCPM-o 5.5 es un modelo omnicanal (texto, imagen y audio) de tipo any-to-any desarrollado por OpenBMB, con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. Este repositorio concreto, publicado por Xylolabs, contiene versiones cuantizadas en formato GGUF del modelo base `openbmb/MiniCPM-o-5_5`, pensadas para su ejecución en llama.cpp y en el fork `llama.cpp-omni` para las capacidades de voz.

El modelo se presenta como un agente omnicanal full-duplex nativo: puede escuchar, ver y hablar mientras razona y ejecuta llamadas a herramientas, manteniendo una única línea temporal para vídeo, audio, voz, razonamiento y tool calls. La cuantización GGUF permite desplegarlo en hardware de consumo, con opciones que van desde 18,73 GB (IQ4_XS) hasta 36,90 GB (Q8_0), lo que lo hace relevante para desarrolladores que necesitan un modelo multimodal de gran tamaño ejecutable localmente en una GPU de 24-48 GB.

La relevancia actual radica en que combina capacidades de visión-lenguaje (heredadas de MiniCPM-V 4.7), audio y voz, con soporte de agentes en tiempo real, y todo bajo licencia Apache 2.0. No se dispone de datos sobre el contexto máximo del modelo base en la información proporcionada, aunque la model card del repositorio GGUF indica que puede ejecutarse con 32K de contexto en configuraciones de memoria de 24 a 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 35B-A3B |
| Parametros totales | 34.659.988.096 (~34,7B) |
| Parametros activos | 3B (según la model card del modelo base) |
| Longitud de contexto | 32K (según tabla de hardware de la model card GGUF) |
| Tipos de cuantizacion | Q8_0 (36,90 GB), Q6_K (28,51 GB), Q5_K_M (24,73 GB), Q4_K_M (21,17 GB), IQ4_XS (18,73 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `openbmb/MiniCPM-o-5_5` emplea una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos (35B-A3B), orientada a tareas any-to-any con entrada y salida de texto, imagen, audio y voz. La model card del repositorio GGUF menciona que se apoya en el esquema Omni-Flow, extendido a OmniAgent-Flow, que utiliza multiplexación por división de tiempo para compartir una única línea temporal entre vídeo en directo, audio, habla, razonamiento y llamadas a herramientas. También se menciona "Lookahead Expert Scheduling 2.0 (LES 2.0)", una optimización de programación de expertos que se extiende de la fase de decodificación a la de prefill y que, según la model card, reduce la huella de memoria un 82 % (de 42,4 a 7,58 GiB) en optimizaciones on-device para iPad M4.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO. Tampoco se detalla si la cuantización emplea imatrix (aunque la etiqueta `imatrix` aparece en los tags del repositorio) ni la metodología exacta de calibración. Las mediciones de precisión publicadas por Xylolabs comparan cada cuantización con el modelo BF16 mediante divergencia KL y coincidencia Top-1, lo que indica que la cuantización se validó frente al modelo original.

## Capacidades

- Generación de texto, razonamiento y conversación multi-turno.
- Comprensión de imágenes y visión-lenguaje, con capacidades heredadas de MiniCPM-V 4.7 según la model card.
- Comprensión de audio y entrada de voz (audio in) mediante el fork `llama.cpp-omni`.
- Generación de voz (TTS) y salida de audio (audio out) mediante las carpetas `tts` y `token2wav-gguf`.
- Llamadas a herramientas (tool calling / function calling) nativas en modalidad full-duplex.
- Modo de razonamiento ("thinking"): la model card indica que `llama-server` responde con etiquetas think por defecto y que se puede desactivar con `--chat-template-kwargs '{"enable_thinking":false}'`.
- Soporte de agentes y razonamiento multi-paso mediante OmniAgent-Flow.
- Interacción full-duplex: el modelo puede actuar mientras el usuario habla, seguir observando y conversando mientras se ejecutan herramientas y reaccionar a interrupciones o redirecciones.
- Capacidad de personalización de la interacción full-duplex mediante DuFlex.
- Integración con Codex y Claude Code mediante CPM-o Desktop para tareas en segundo plano.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información proporcionada).

## Casos de uso

- **Asistentes de voz en tiempo real**: el modelo puede gestionar conversaciones full-duplex con entrada y salida de audio, lo que permite construir asistentes que escuchan y responden mientras el usuario sigue hablando, con interrupciones naturales. Es adecuado para atención al cliente telefónica o asistentes de accesibilidad.
- **Agentes multimodales con tool calling en vivo**: al soportar tool calling nativo en full-duplex, el modelo puede iniciar una acción (por ejemplo, consultar una API o ejecutar un comando) mientras el usuario aún está hablando. Se usaría en asistentes de operaciones que combinan diálogo con ejecución de herramientas.
- **Análisis de vídeo en directo con razonamiento**: la arquitectura Omni-Flow permite compartir la línea temporal entre vídeo y razonamiento, lo que lo hace adecuado para monitorización de vídeo con descripción y decisión en tiempo real, como vigilancia o asistencia en directo.
- **Despliegue local en GPU de consumo**: las cuantizaciones IQ4_XS (18,73 GB) y Q4_K_M (21,17 GB) caben en GPU de 24 GB (por ejemplo, RTX 4090 o A5000) con 32K de contexto, lo que permite prototipar aplicaciones multimodales sin infraestructura en la nube.
- **Generación de código con asistencia contextual multimodal**: gracias a su integración con Codex y Claude Code mediante CPM-o Desktop, el modelo puede realizar tareas de programación en segundo plano mientras mantiene una conversación activa con el usuario, lo que resulta útil en entornos de desarrollo colaborativo.
- **Procesamiento de documentos con imagen y audio**: al ser any-to-any, puede recibir capturas, diagramas o notas de voz y producir texto estructurado, lo que sirve para extracción de información en flujos de trabajo documentales.
- **Evaluación de agentes full-duplex**: el modelo puede utilizarse como base para experimentos de investigación sobre interacción omnicanal en tiempo real, con métricas publicadas en Omni-StreamingEval y FDB que permiten comparar variantes.

## Benchmarks y rendimiento

La model card de Xylolabs publica mediciones de fidelidad de cuantización (divergencia KL respecto a BF16 y coincidencia Top-1) para cada archivo GGUF:

| Cuantización | Tamaño | WikiText-2 (KL) | Held-out (KL) | Chat (KL) | Media KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 36,90 GB | 0,0051 | 0,0053 | 0,0207 | 0,0104 | 97,08 % |
| Xylolabs Q6_K | 28,51 GB | 0,0083 | 0,0080 | 0,0267 | 0,0143 | 96,39 % |
| Xylolabs Q5_K_M | 24,73 GB | 0,0123 | 0,0121 | 0,0351 | 0,0198 | 95,46 % |
| Xylolabs Q4_K_M | 21,17 GB | 0,0289 | 0,0282 | 0,0594 | 0,0388 | 93,36 % |
| Xylolabs IQ4_XS | 18,73 GB | 0,0342 | 0,0350 | 0,0643 | 0,0445 | 92,44 % |

La model card del modelo base también cita resultados de evaluación del propio modelo MiniCPM-o 5.5: 76,6 en Omni-StreamingEval, 86,4 en FDB v1.5 y 60,0 en FDB v3, comparados con Doubao-Seed-Realtime-1.0 (61,5), GPT-Live-1 (80,1) y Gemini 4 Live (59,0). No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- **VRAM estimada para inferencia**: según la tabla de hardware de la model card, 24 GB para IQ4_XS o Q4_K_M con 32K de contexto; 32 GB para Q5_K_M o Q6_K con 32K de contexto; 48 GB para Q8_0 con 32K de contexto.
- **GPU recomendadas**: GPU de 24 GB como RTX 4090 o A5000 para las cuantizaciones de 4 bits; GPU de 32 GB o A100 40 GB para Q5_K_M y Q6_K; GPU de 48 GB (A6000, L40S) para Q8_0.
- **Cabe en consumidor**: sí, las cuantizaciones IQ4_XS (18,73 GB) y Q4_K_M (21,17 GB) caben en GPU de 24 GB, y la model card menciona ejecución local en iPad M4 con optimizaciones on-device que reducen la huella de memoria un 82 % (de 42,4 a 7,58 GiB).
- **Opciones de despliegue**: llama.cpp (versión b13774 o posterior, obligatoria según la model card), `llama-server` con `-hf` para lanzar el modelo desde Hugging Face, y el fork `llama.cpp-omni` para las capacidades de audio y voz. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: la model card del modelo base menciona una reducción de la latencia P95 de decisión a nivel de fotograma de 2,28 s a un valor inferior en iPad M4 con LES 2.0, pero el dato final está truncado en la información proporcionada. No hay cifras de throughput para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (35B-A3B) | 35B totales / 3B activos | 32K (según GGUF) | Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0 | Apache 2.0 | GGUF y pesos originales en HF |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | 61,5 (en la comparativa citada) | no disponible | no disponible |
| GPT-Live-1 | no disponible | no disponible | 80,1 (FDB v1.5 según la comparativa) | propietaria | API |
| Gemini 4 Live | no disponible | no disponible | 59,0 (FDB v3 según la comparativa) | propietaria | API |

Los datos de los modelos comparados provienen exclusivamente de la tabla de comparación de la model card; no se dispone de especificaciones detalladas de parámetros, contexto ni licencia para ellos en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible.
- **Riesgo de alucinación**: no se documenta una evaluación específica de alucinación; al ser un modelo multimodal de gran tamaño, debe validarse en el dominio de aplicación.
- **Limitaciones de idioma**: los idiomas soportados no están disponibles; no se puede asumir cobertura multilingüe sin verificación.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero deben revisarse los archivos LICENSE y NOTICE del repositorio, que la model card referencia explícitamente.
- **Dependencia de versión de llama.cpp**: la model card exige llama.cpp b13774 o posterior; versiones anteriores pueden no funcionar correctamente con este formato GGUF.
- **Capacidades de audio y voz**: requieren el fork `llama.cpp-omni` y carpetas adicionales (`vision`, `audio`, `tts`, `token2wav-gguf`) del repositorio `openbmb/MiniCPM-o-5_5-gguf`; no funcionan con `llama-server` estándar.
- **Modo de razonamiento activado por defecto**: `llama-server` responde con etiquetas think; si se quiere respuesta directa, es necesario pasar `--chat-template-kwargs '{"enable_thinking":false}'`.
- **Datos de benchmark parciales**: los datos de rendimiento del modelo base provienen de la propia model card y no se acompañan de resultados independientes en la información disponible; los benchmarks de precisión publicados por Xylolabs miden fidelidad de cuantización, no capacidad del modelo.
- **Caveat de producción**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su uso en producción.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/Xylolabs/MiniCPM-o-5_5-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Versión GGUF oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Repositorio GitHub de MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o
- Fork llama.cpp-omni: https://github.com/tc-mb/llama.cpp-omni/tree/0f7114f0cbe46ae487f6befe2ccd38afaff20ff2
- Guía de despliegue llama.cpp-omni: https://github.com/OpenSQZ/MiniCPM-V-CookBook/blob/main/deployment/llama.cpp-omni/minicpmo_5_5_llamacpp_omni.md
- Documentación de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog del modelo: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground (global): https://platform.modelbest.ai/playground/duplex
- Playground (CN): https://platform.modelbest.cn/playground/duplex
- Guía de API (global): https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API (CN): https://platform.modelbest.cn/console/docs/api/o5_5
- Paper referenciado: arxiv:2604.27393
- Paper referenciado: arxiv:2408.01800
- Mediciones de precisión (BENCHMARKS.md): https://huggingface.co/Xylolabs/MiniCPM-o-5_5-GGUF/blob/main/BENCHMARKS.md
- CSV de precisión: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-GGUF/blob/main/accuracy-by-size.csv
