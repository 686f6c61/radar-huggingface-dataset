# openbmb/MiniCPM-o-5

## Resumen
MiniCPM-o 5 (denominado MiniCPM-o 5.5 en la model card) es un modelo omni-modal y agente de tipo any-to-any desarrollado por OpenBMB. Se presenta como el primer modelo agente omni-modal nativo de duplex completo (full-duplex), capaz de procesar de forma continua video y audio en directo mientras habla, razona y ejecuta acciones sobre una misma línea temporal.

Se construye sobre una arquitectura MoE de 35B-A3B (aproximadamente 35.944 millones de parámetros en los metadatos del Hub), lo que reduce el coste computacional por token al activar solo una fracción de los expertos. Integra la percepción visual, el reconocimiento y generación de voz y el razonamiento con llamada a herramientas en un único modelo, con soporte de interferencia del usuario (barge-in) y cambio de intención en tiempo real.

Su relevancia ahora reside en tres factores: alcanza el estado del arte abierto entre los modelos omni-modales de menos de 100B parámetros según su documentación (76,6 en Omni-StreamingEval, 86,4 en FDB v1.5 y 60,0 en FDB v3), incorpora optimizaciones de inferencia MoE en dispositivo que reducen la memoria un 82 % y la latencia P95 de decisión por fotograma de 2,28 s a 0,88 s, y se distribuye bajo licencia Apache 2.0 con soporte desde el primer día en vLLM, SGLang-Omni, llama.cpp y aceleradores como Ascend, Intel, MetaX y Houmo AI.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura omni-modal any-to-any, 35B-A3B) |
| Parametros totales | ~35.944.829.138 (metadatos del Hub) |
| Parametros activos | no disponible (etiqueta A3B en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona optimizaciones propias de cuantizacion en dispositivo sin detallar formatos) |
| Idiomas soportados | ingles y chino (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (tags del Hub); repositorio de 73,2 GB |

## Arquitectura y entrenamiento
Al no publicarse en la información disponible detalles del dataset de entrenamiento (número de tokens, composición ni técnicas de alineamiento como RLHF o DPO), solo se puede describir la arquitectura y las innovaciones declaradas por el autor. MiniCPM-o 5 emplea una arquitectura MoE de 35B-A3B con capacidad nativa any-to-any: recibe texto, imagen, video y audio, y genera texto y voz.

La pieza arquitectónica destacada es la multiplexación por división temporal (TDM), que entrelaza en una única línea temporal la percepción continua de video y audio, la generación de habla, el razonamiento de longitud variable y la ejecución de herramientas; esto constituye lo que el autor denomina OmniAgent-Flow. Complementariamente, Lookahead Expert Scheduling 2.0 (LES 2.0) extiende la planificación anticipada de expertos entre capas desde la decodificación hasta la fase de prefill, reduciendo el consumo de memoria de 42,4 a 7,58 GiB y la latencia P95 de decisión por fotograma de 2,28 s a 0,88 s. El paradigma DuFlex permite dirigir la percepción en tiempo real, la alternancia de turnos y las políticas de acción mediante configuración de contexto multimodal, prompts de comportamiento y esquemas de herramientas, sin máquinas de estado externas.

## Capacidades
- Generación de texto y razonamiento de longitud variable, con lo que el autor describe como etiquetas think para el modo de razonamiento.
- Comprensión de imagen y video en tiempo real, con procesamiento continuo de flujos visuales.
- Comprensión y generación de voz (audio de entrada y salida) de forma nativa.
- Interacción full-duplex: percepción, habla y acción simultáneas, con manejo de barge-in (interrupción del usuario) y cambios de intención.
- Llamada a herramientas nativa en modo omni-modal, integrada en la misma línea temporal que la percepción.
- Ejecución paralela de agentes en primer plano y en segundo plano (desacoplamiento de la conversación en vivo y tareas de larga duración).
- Funcionamiento como agente en bucle multi-paso con memoria compartida y buses de agentes (AgentBus).
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Control personalizable de la política de interacción mediante DuFlex.

## Casos de uso
- Asistente de voz en tiempo real: el modelo puede mantener una conversación hablada mientras percibe video y audio del entorno, gestionando interrupciones del usuario sin perder el hilo, gracias a su modo full-duplex nativo.
- Agente de atención al cliente con llamada a herramientas: al integrar tool calling en la misma línea temporal que el habla, puede consultar sistemas externos y responder verbalmente mientras el usuario sigue hablando o cambiando de tema.
- Monitorización de video en directo con intervención proactiva: mediante DuFlex se puede configurar qué eventos vigila y cuándo debe hablar o actuar en silencio, evitando la necesidad de un orquestador externo.
- Escritorio agéntico con tareas en segundo plano: el modelo puede despachar tareas asíncronas de larga duración (por ejemplo, delegar en agentes de código) sin bloquear la conversación en curso, según el patrón de CPM-o Desktop.
- Inferencia local en dispositivo: con LES 2.0 y las optimizaciones de cuantización, el autor reporta ejecución en tiempo real en un iPad M4, lo que habilita asistentes embebidos sin conexión.
- Automatización de flujos de visión y lenguaje: evaluación de documentos, capturas o escenas de video con generación de respuestas estructuradas para pipelines de datos, aprovechando la modalidad any-to-any.
- Servicio en producción multi-acelerador: despliegue sobre vLLM, SGLang-Omni o llama.cpp con soporte de Ascend, Intel, MetaX y Houmo AI para entornos con requisitos de soberanía de hardware.

## Benchmarks y rendimiento

Datos de evaluación declarados por el autor en la model card para interacción full-duplex:

| Benchmark | MiniCPM-o 5 (5.5) | Referencia comparada | Valor de referencia |
|---|---|---|---|
| Omni-StreamingEval | 76,6 | Doubao-Seed-Realtime-1.0 | 61,5 |
| FDB v1.5 | 86,4 | GPT-Live-1 | 80,1 |
| FDB v3 | 60,0 | Gemini 4 Live | 59,0 |

La model card afirma estado del arte entre modelos omni-modales de menos de 100B parámetros. No se han publicado en la información disponible resultados de benchmarks clásicos de texto o visión (MMLU, HumanEval, GSM8K); las tablas de visión-lenguaje y lenguaje se presentan únicamente como imágenes enlazadas sin cifras transcritas. No se han inventado números.

## Requisitos de hardware
- Memoria en inferencia: no se publica una tabla de VRAM por cuantización; la model card indica una huella optimizada de 7,58 GiB en dispositivo tras aplicar LES 2.0 y optimizaciones de cuantización (frente a 42,4 GiB sin ellas).
- GPU recomendadas: no disponible de forma explícita; el soporte declarado incluye Ascend, Intel, MetaX y Houmo AI, además de GPUs de propósito general vía FlagOS.
- Ejecución en dispositivo de consumo: el autor reporta interacción full-duplex en tiempo real en un iPad con chip M4.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni; también transformers y ONNX.
- Latencia: P95 de decisión por fotograma de 0,88 s tras las optimizaciones (2,28 s antes).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento full-duplex (dato disponible) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5 (5.5) | ~35,9B totales (MoE 35B-A3B) | no disponible | 76,6 Omni-StreamingEval; 86,4 FDB v1.5; 60,0 FDB v3 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | 61,5 Omni-StreamingEval | no disponible | Servicio propietario |
| GPT-Live-1 | no disponible | no disponible | 80,1 FDB v1.5 | no disponible | Servicio propietario |
| Gemini 4 Live | no disponible | no disponible | 59,0 FDB v3 | no disponible | Servicio propietario |

Los tres modelos de referencia se comparan según los valores citados por el autor en la model card; no se dispone de sus fichas técnicas completas en la información proporcionada.

## Limitaciones y advertencias
- Idiomas: la model card solo declara inglés y chino; el rendimiento en castellano no está documentado.
- Sesgos: no se publica información sobre sesgos conocidos ni sobre la composición del conjunto de entrenamiento.
- Alucinación: no se reportan tasas de alucinación; en tareas de percepción continua y generación de voz el riesgo no está cuantificado.
- Contexto: la longitud de contexto no está disponible, lo que impide dimensionar tareas de razonamiento largo o documentos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de componentes auxiliares y del ecosistema de agentes (CPM-o Desktop, AgentBus) que se citan en la documentación.
- Producción: el modelo depende de código personalizado (tag custom_code) y la mayoría de los despliegues requieren runtimes específicos como vLLM-Omni o llama.cpp-omni, lo que puede limitar la portabilidad.
- Cifras de rendimiento: los benchmarks de visión-lenguaje y lenguaje no ofrecen valores numéricos en la información disponible, solo imágenes, por lo que no se pueden verificar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/openbmb/MiniCPM-o-5
- README en chino: https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/main/README_zh.md
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM-o
- Documentación de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog del modelo: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground CN: https://platform.modelbest.cn/playground/duplex
- Guía de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API CN: https://platform.modelbest.cn/console/docs/api/o5_5
- Papers referenciados en las etiquetas: arxiv:2604.27393, arxiv:2509.18154, arxiv:2408.01800
