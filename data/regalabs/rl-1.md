# RegaLabs/RL-1

## Resumen

RL-1 es un modelo de reconocimiento automático del habla (ASR) en streaming desarrollado por RegaLabs, distribuido en formato ONNX y pensado para su ejecución con la librería sherpa-onnx. Su arquitectura es de tipo transducer, el esquema habitual en ASR en streaming de bajo coste computacional, y cubre cuatro lenguas kurdas: kurdo central (ckb), kurdo septentrional (kmr), kurdo meridional (sdh) y kurdo gorani/hawrami (hac). El modelo está orientado a la transcripción incremental de audio, no a la generación de texto ni a tareas multimodales.

La relevancia del modelo radica en la escasez de sistemas ASR públicos para variedades kurdas, un grupo de lenguas con recursos limitados y con una cobertura muy desigual en los kits de herramientas comerciales. Al publicarse como grafo ONNX compatible con sherpa-onnx, el modelo puede integrarse en aplicaciones de escritorio, móviles o servidores sin depender de un framework de deep learning completo, lo que reduce la huella de despliegue.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones de la licencia `regalabs-private-evaluation` en Hugging Face antes de descargar los pesos. El repositorio figura con un tamaño de 0.0 GB y sin descargas ni likes en el momento de la consulta, por lo que no hay evidencia pública de uso ni de validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (RNN-T / transducer en streaming) sobre ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (los grafos ONNX pueden cuantizarse a int8 con herramientas externas, pero no se documenta en la informacion disponible) |
| Idiomas soportados | ckb (kurdo central), kmr (kurdo septentrional), sdh (kurdo meridional), hac (gorani/hawrami) |
| Licencia | regalabs-private-evaluation (licencia personalizada, acceso restringido) |
| Formato de pesos | ONNX (grafo para sherpa-onnx) |

## Arquitectura y entrenamiento

La información disponible indica que RL-1 es un modelo transducer, es decir, una arquitectura encoder-predictor-joint típica del reconocimiento del habla en streaming. En este esquema, el encoder procesa tramas de audio, el predictor modela el historial de tokens emitidos y el joint combina ambas representaciones para decidir la siguiente unidad de salida, lo que permite emitir transcripciones parciales conforme llega el audio. El modelo se distribuye como grafo ONNX para su ejecución con sherpa-onnx, lo que sugiere un diseño orientado a inferencia en CPU y dispositivos con recursos limitados.

No se han publicado en la información proporcionada datos sobre el número de parámetros, la composición del corpus de entrenamiento, el número de horas de audio, el tokenizador empleado (por ejemplo, BPE o unidades subword), ni si se aplicaron técnicas de aumento de datos, destilación o ajuste fino supervisado. Tampoco se documentan innovaciones técnicas específicas más allá del propio formato de despliegue. Cualquier cifra sobre entrenamiento debe considerarse no disponible.

## Capacidades

- Reconocimiento automático del habla en streaming para audio en tiempo real o cuasi real.
- Transcripción en cuatro variedades kurdas: kurdo central (ckb), kurdo septentrional (kmr), kurdo meridional (sdh) y gorani/hawrami (hac).
- Emisión incremental de hipótesis parciales, adecuada para subtitulado en directo y dictado.
- Ejecución mediante sherpa-onnx sobre grafos ONNX, sin necesidad de un framework de deep learning completo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento explícito.
- No se documenta detección de idioma automática entre las cuatro variedades; la selección de variedad debe gestionarse en la capa de aplicación.

## Casos de uso

- Subtitulado en directo de medios kurdos: el modelo puede emitir transcripciones parciales mientras se reproduce el audio, lo que permite superponer subtítulos con una latencia baja en retransmisiones de televisión o radio en kurdo central o septentrional.
- Dictado y toma de notas en dispositivos de gama baja: al ejecutarse como grafo ONNX con sherpa-onnx, puede integrarse en aplicaciones de escritorio o móviles que transcriban voz a texto sin conexión a servicios en la nube.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones de entrevistas, sesiones parlamentarias o archivos sonoros en variedades kurdas para habilitar búsqueda por texto sobre el contenido hablado.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos en tiempo real en entornos educativos o administrativos donde se habla kurdo, con despliegue local para evitar enviar audio sensible a terceros.
- Investigación lingüística y documentación de lenguas minorizadas: obtención de transcripciones preliminares de corpus orales en ckb, kmr, sdh y hac que después se revisan manualmente, reduciendo el coste de la transcripción humana.
- Integración en asistentes de voz locales: como módulo de entrada de voz en asistentes que operen en kurdo y que necesiten funcionar sin conexión, combinado con un módulo de intención y respuesta propio.
- Moderación y análisis de contenido audiovisual: transcripción de material en kurdo para su revisión posterior por equipos de moderación o de análisis de medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No constan métricas de tasa de error de palabra (WER) o de carácter (CER) por variedad, ni comparaciones con otros sistemas ASR para lenguas kurdas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo ONNX de tipo transducer para sherpa-onnx, el consumo esperado es bajo y apto para CPU, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible. El despliegue documentado es vía sherpa-onnx, orientado a CPU; no se especifican GPU objetivo.
- Compatibilidad con GPU de consumo: no disponible. No hay datos que confirmen requisitos de VRAM en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: sherpa-onnx (opción documentada por la librería del repositorio) y, en general, cualquier runtime capaz de ejecutar grafos ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de RL-1 que permitan una comparación cuantitativa fiable. A continuación se indica únicamente lo que se conoce de cada alternativa en relación con la categoría (ASR en streaming para lenguas de bajos recursos), marcando como no disponible lo que no consta en la información proporcionada.

| Modelo | Parametros | Contexto / modalidad | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegaLabs RL-1 | no disponible | Audio en streaming (transducer) | ckb, kmr, sdh, hac | regalabs-private-evaluation | Gated en Hugging Face |
| Whisper (OpenAI) | no disponible en esta ficha | Audio, no streaming nativo | Multilingüe amplio; cobertura kurda limitada | MIT (variantes abiertas) | Pública |
| Modelos sherpa-onnx para lenguas de bajos recursos | no disponible | Audio en streaming (transducer/CTC) | Variable según modelo | Variable | Pública en su mayoría |

No se han encontrado en la información proporcionada resultados de benchmarks que permitan afirmar superioridad o inferioridad frente a estas alternativas.

## Limitaciones y advertencias

- Licencia restrictiva: `regalabs-private-evaluation` implica condiciones de uso privadas y orientadas a evaluación; no debe asumirse permiso para uso comercial sin revisar los términos aceptados en Hugging Face.
- Acceso gated: los pesos requieren aceptar condiciones y autenticación, lo que impide su descarga automática en pipelines de CI/CD sin credenciales.
- Cobertura lingüística acotada a cuatro variedades kurdas; no hay datos sobre el rendimiento en otras lenguas ni sobre mezcla de idiomas en una misma locución.
- Sin métricas públicas de WER/CER: no es posible estimar la precisión esperada en producción ni comparar frente a alternativas.
- Riesgo de errores de transcripción en audio con ruido, solapamiento de hablantes, acentos no representados en el entrenamiento o terminología técnica; no se documenta el dominio de entrenamiento.
- No se documenta detección de idioma ni segmentación de hablantes; estas funciones deben resolverse en capas externas.
- El repositorio figura con 0.0 GB y sin descargas ni likes, por lo que no hay evidencia pública de validación por terceros.
- No se documentan mecanismos de puntuación, normalización de texto ni formato de salida (mayúsculas, signos), lo que puede exigir postprocesado.
- Al ser un modelo de transcripción, no genera respuestas ni razona; no debe emplearse para tareas de comprensión o generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/RegaLabs/RL-1
- sherpa-onnx (librería de despliegue indicada en los tags): no se proporciona URL en la información disponible
- Paper, blog o demo: no disponible en la información proporcionada
