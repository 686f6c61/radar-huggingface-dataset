# openbmb/MiniCPM-o-5_5-gguf

## Resumen

MiniCPM-o 5.5 es un modelo omnicanal y agéntico de tipo "any-to-any" desarrollado por OpenBMB (grupo de investigación asociado a la Universidad de Tsinghua). Se presenta como el primer modelo agéntico omnicanal de *full-duplex* nativo: puede escuchar, ver y hablar mientras razona y ejecuta acciones, manteniendo una única línea temporal compartida entre vídeo en directo, audio, voz, razonamiento y llamadas a herramientas. Su arquitectura es un Mixture of Experts (MoE) de 35B parámetros totales con 3B activos (35B-A3B), lo que le permite combinar capacidad de razonamiento con un coste de inferencia bajo.

El repositorio en cuestión (`openbmb/MiniCPM-o-5_5-gguf`) contiene la versión cuantizada en GGUF para llama.cpp del modelo original en BF16 (`openbmb/MiniCPM-o-5_5`). Está pensado para desplegar el modelo en hardware local, incluyendo dispositivos como un iPad con chip M4, gracias a optimizaciones de programación de expertos (LES 2.0) que reducen el uso de memoria en un 82% (de 42,4 a 7,58 GiB) y la latencia P95 por fotograma de 2,28 s a 0,88 s.

Su relevancia ahora radica en que unifica en un solo modelo multimodal (visión, audio, voz y texto) capacidades que tradicionalmente requieren varias piezas encadenadas (ASR, TTS, VLM, LLM), y lo hace con licencia Apache 2.0 y soporte en el ecosistema llama.cpp, vLLM y SGLang-Omni, lo que facilita su integración en agentes en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 35B-A3B |
| Parametros totales | 34.659.988.096 (aprox. 34,7B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (versiones cuantizadas del modelo base; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 emplea una arquitectura Mixture of Experts (MoE) con 35B parámetros totales y 3B parámetros activos por token. Extiende la línea MiniCPM-V 4.7 (visión-lenguaje) añadiendo capacidades de audio y generación de voz, todo dentro de un mismo modelo cualquier-a-cualquier (any-to-any). La innovación principal es el *full-duplex* nativo: en lugar de alternar entre escucha y respuesta, el modelo procesa simultáneamente flujo de vídeo, audio y texto, y puede emitir habla y acciones mientras sigue recibiendo entradas.

Sobre el entrenamiento, la información disponible no detalla el volumen de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se menciona un mecanismo llamado "Lookahead Expert Scheduling 2.0" (LES 2.0), que extiende la programación anticipada de expertos desde la decodificación al prefill para reducir el consumo de memoria y la latencia. También se indica que el modelo se apoya en Omni-Flow y su extensión OmniAgent-Flow, que aplica multiplexación por división temporal para compartir una única línea temporal entre vídeo, audio, razonamiento y llamadas a herramientas.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, con comprensión de imagen (hereda las capacidades de MiniCPM-V 4.7).
- Comprensión de audio y generación de voz (speech-to-text y text-to-speech) integradas en el mismo modelo.
- Capacidades omnicanales: procesa vídeo, audio y texto de forma simultánea.
- Modo *full-duplex*: escucha, observa y habla mientras razona y actúa.
- Llamada a herramientas (tool calling / function calling) nativa dentro del flujo *full-duplex*.
- Soporte de agentes y razonamiento multi-paso (omni-agent).
- Interacción personalizable mediante DuFlex: define qué observa el agente, cuándo habla o actúa en silencio, qué herramientas usa y si muestra resultados como voz o interfaz.
- Capacidad de iniciar acciones mientras el usuario aún habla y de adaptarse a interrupciones o redirecciones en tiempo real.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- **Asistente de voz en tiempo real para atención al cliente**: el modelo gestiona una conversación hablada *full-duplex*, escuchando al usuario mientras prepara la respuesta y manteniendo el contexto de la interacción, lo que reduce la latencia percibida frente a pipelines encadenados de ASR + LLM + TTS.
- **Agente de soporte técnico con vídeo en directo**: el cliente muestra un dispositivo o una pantalla y el modelo observa el vídeo mientras conversa y llama a herramientas (consulta de manuales, creación de tickets) sin detener la conversación.
- **Transcripción y resumen de reuniones con acción en vivo**: el modelo escucha y analiza el audio de la reunión, resume y puede ejecutar acciones (enviar correos, crear tareas) durante la propia reunión, aunque se interrumpa para redirigirlo.
- **Asistente en dispositivos móviles o tablets (por ejemplo, iPad M4)**: gracias a LES 2.0 y a la cuantización GGUF, el modelo cabe en memoria local con una huella reducida (7,58 GiB según el autor) y ofrece interacción *full-duplex* sin depender de la nube, útil en escenarios de privacidad o conectividad limitada.
- **Agente de accesibilidad para personas con discapacidad visual**: combinando visión y voz en tiempo real, el modelo puede describir el entorno y conversar, con la ventaja de responder mientras el usuario habla.
- **Control de aplicaciones mediante voz y UI**: con DuFlex, el desarrollador define cuándo el agente debe hablar o actuar en silencio y si los resultados se muestran como voz o en la interfaz; adecuado para asistentes de escritorio (por ejemplo, CPM-o Desktop integrado con Codex y Claude Code).
- **Tareas de fondo durante interacción en directo**: el modelo puede lanzar y supervisar tareas de programación o automatización mientras el usuario sigue conversando, manteniendo el *full-duplex* y adaptándose a nuevas instrucciones.

## Benchmarks y rendimiento

| Benchmark | MiniCPM-o 5.5 | Modelos de referencia |
|---|---|---|
| Omni-StreamingEval | 76,6 | GPT-Live-1: 80,1; Doubao-Seed-Realtime-1.0: 61,5 |
| FDB v1.5 | 86,4 | no disponible |
| FDB v3 | 60,0 | Gemini 4 Live: 59,0 |
| Latencia P95 por fotograma (dispositivo) | 0,88 s | 2,28 s antes de LES 2.0 |

El autor declara SOTA entre modelos omnicanales de menos de 100B parámetros en los benchmarks citados. Los resultados completos de visión-lenguaje, lenguaje, comprensión omnicanal y audio se presentan en tablas e imágenes del repositorio original (enlaces en la sección correspondiente); no se han transcrito cifras adicionales en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el modelo completo tiene 34,7B parámetros; en BF16 rondaría los 69 GB. El repositorio GGUF ocupa 61,6 GB. La versión cuantizada para dispositivos se menciona con una huella de 7,58 GiB tras aplicar LES 2.0 (dato del autor para M4 iPad).
- **GPU recomendadas**: no se especifican en la información disponible. Por tamaño del modelo, cabría esperar uso en GPU de datacenter (A100/H100) para el modelo en BF16, y en GPU de consumo con cuantización agresiva; no hay datos concretos publicados.
- **Dispositivos de consumo**: el autor afirma ejecución local en M4 iPad con las optimizaciones LES 2.0. No se indican otras GPU de consumo compatibles.
- **Opciones de despliegue**: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp, llama.cpp-omni. También se menciona soporte Day-0 para Huawei Ascend, Intel, MetaX y Houmo AI, y cobertura adicional mediante FlagOS (FlagRelease).
- **Latencia y throughput**: latencia P95 por fotograma de 0,88 s en el dispositivo objetivo tras LES 2.0 (frente a 2,28 s antes). No se publican cifras de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 | 35B-A3B (MoE) | no disponible | Sí, nativo | Apache 2.0 | Pesos en Hugging Face (BF16 y GGUF) |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | Sí (referencia en el benchmark) | propietaria (no confirmado) | API |
| GPT-Live-1 | no disponible | no disponible | Sí (referencia en el benchmark) | propietaria (no confirmado) | API |
| Gemini 4 Live | no disponible | no disponible | Sí (referencia en el benchmark) | propietaria (no confirmado) | API |

La comparación se limita a los modelos citados por el autor en sus benchmarks. No se dispone de datos de contexto, licencia ni disponibilidad de los modelos propietarios más allá de su presencia como referencia. MiniCPM-o 5.5 se posiciona como la alternativa de código abierto de la categoría, con ventaja en apertura de pesos y licencia permisiva.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos, datos de entrenamiento ni procesos de alineación (RLHF/DPO), por lo que el riesgo de sesgo y de alucinación no está documentado.
- La longitud de contexto no está disponible; conviene verificar la ventana máxima antes de uso en producción con conversaciones largas o vídeo prolongado.
- El rendimiento en idiomas distintos del inglés no está documentado.
- Las cifras de benchmarks provienen del propio autor; no hay evaluación independiente en la información disponible.
- La licencia Apache 2.0 permite uso comercial y modificación, pero el modelo base puede incluir componentes con licencias o condiciones adicionales no detalladas aquí.
- El modelo GGUF es la versión cuantizada del original; las cuantizaciones introducen pérdida de precisión que puede afectar a tareas sensibles (sobre todo en modos omnicanales y *full-duplex*).
- La ejecución en tiempo real depende de optimizaciones específicas (LES 2.0) y del soporte de llama.cpp-omni; en otras plataformas la latencia y la memoria pueden ser mayores.
- Para producción con vídeo y audio en directo, la latencia P95 documentada (0,88 s) puede ser suficiente para conversación natural, pero debe validarse en el hardware objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Modelo base (BF16): https://huggingface.co/openbmb/MiniCPM-o-5_5
- GitHub del proyecto: https://github.com/OpenBMB/MiniCPM-o
- Blog del modelo: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Documentación de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground CN: https://platform.modelbest.cn/playground/duplex
- Guía de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API CN: https://platform.modelbest.cn/console/docs/api/o5_5
- Paper referenciado (arXiv 2604.27393): https://arxiv.org/abs/2604.27393
- Paper referenciado (arXiv 2408.01800): https://arxiv.org/abs/2408.01800
