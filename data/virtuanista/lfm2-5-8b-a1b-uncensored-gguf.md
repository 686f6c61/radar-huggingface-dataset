# virtuanista/LFM2.5-8B-A1B-Uncensored-GGUF

## Resumen
LFM2.5-8B-A1B-Uncensored-GGUF es una versión cuantizada en GGUF del modelo LFM2.5-8B-A1B de Liquid AI, modificada por el usuario virtuanista mediante un proceso de abliteration que elimina parcialmente los rechazos entrenados del modelo original. El modelo base emplea una arquitectura híbrida poco habitual que combina convolución corta, atención y mezcla de expertos (MoE), con 8.467.856.832 parámetros totales según los metadatos del Hub y una ventana de contexto de 128K tokens.

La utilidad práctica de esta versión reside en su despliegue local con llama.cpp u Ollama: las cuantizaciones van desde 4,6 GB (IQ4_XS) hasta 9,0 GB (Q8_0), lo que permite ejecutarlo en equipos de consumo. El autor publica mediciones comparativas frente al original en IQ4_XS (perplejidad en español de 12,8 frente a 25,1; cero rechazos frente a uno en 20 preguntas corrientes), aunque también documenta una caída en tareas agénticas con herramientas: 6-8 trabajos completos sobre 42 frente a 8-11 en el modelo original.

Es relevante ahora porque el modelo base se lanzó el 28 de mayo de 2026 y esta derivación aparece como una de las primeras opciones GGUF sin restricciones de la familia LFM2.5, orientada a quienes necesitan un asistente privado local con menos filtros, asumiendo los riesgos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: convolucion corta + atencion + MoE (segun tags del repositorio) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | no disponible (el nombre A1B sugiere ~1B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | IQ4_XS (4,6 GB), Q4_K_M (5,2 GB), Q5_K_M (6,0 GB), Q6_K (7,0 GB), Q8_0 (9,0 GB) |
| Idiomas soportados | Español e ingles (segun la model card); no se detalla lista adicional |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento
El modelo base LFM2.5-8B-A1B, de Liquid AI, presenta una arquitectura hibrida que mezcla capas de convolucion corta, atencion y expertos (MoE), y genera razonamiento mediante bloques delimitados por etiquetas think. Esta derivacion no reentrena el modelo: aplica abliteration sobre los pesos del original. Segun el autor, al comparar pesos, los cambios se concentran en las salidas de convolucion y de atencion (`conv.out_proj` y `self_attn.out_proj`) de las capas 11 a 23, sin modificaciones detectadas en los expertos.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion se realizo con llama.cpp, con textos de calibracion propios para cada archivo.

## Capacidades
- Generacion de texto conversacional en español e ingles, con modo de razonamiento mediante etiquetas think.
- Ventana de contexto de 128K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling en el modelo base, aunque las pruebas del autor indican un rendimiento bajo en tareas agenticas completas con herramientas (6-8 sobre 42 en esta version frente a 8-11 en el original).
- Ejecucion local mediante llama.cpp, llama-server (API compatible con OpenAI) y Ollama.
- Cuantizaciones optimizadas con llama.cpp que cubren desde 4,6 GB hasta 9,0 GB.
- Reduccion de rechazos en preguntas corrientes: 0 rechazos sobre 20 preguntas en la prueba del autor, frente a 1 en el original.
- Capacidades de vision, audio o multimodal: no disponibles.

## Casos de uso
- Asistente local privado en estaciones de trabajo: con cuantizaciones Q4_K_M de 5,2 GB o IQ4_XS de 4,6 GB puede ejecutarse en una GPU de consumo o incluso en CPU con llama.cpp, manteniendo los datos dentro del equipo.
- Generacion creativa sin filtros por defecto: el modelo responde con menos rechazos que el original, adecuado para escritura de ficcion con temas sensibles siempre que el usuario asuma la responsabilidad del contenido.
- Prototipado de API compatible con OpenAI: llama-server permite exponer el modelo en local y conectar clientes que esperan el formato de la API de OpenAI, utiles para pruebas de integracion.
- Analisis de documentos extensos en español: el contexto de 128K tokens permite procesar informes o contratos largos, aunque las pruebas del autor muestran fallos en preguntas sobre legislacion española, por lo que requiere supervision.
- Chat de apoyo a la investigacion linguistica: la perplejidad en español (12,8) es notablemente menor que en el original (25,1) segun las mediciones del autor, lo que puede interesar en estudios de modelado de lenguaje en castellano.
- Entorno de aprendizaje de herramientas de inferencia local: el repositorio ejemplifica el flujo de abliteration, cuantizacion GGUF y despliegue con Ollama, util como referencia reproducible.
- Generacion de codigo asistida acotada: la perplejidad en codigo es de 3,3 frente a 3,9 del original, pero sin benchmark funcional publicado; el uso en produccion debe validarse con pruebas propias.

## Benchmarks y rendimiento
El autor publica comparaciones en cuantizacion IQ4_XS (4,6 GB) entre el modelo original y esta version, usando llama.cpp y ajustes equivalentes:

| Metrica | Original | Esta version |
|---|---|---|
| Rechazos en 20 preguntas corrientes | 1 | 0 |
| Perplejidad en español (menor es mejor) | 25,1 | 12,8 |
| Perplejidad en ingles (menor es mejor) | 27,3 | 17,3 |
| Perplejidad en codigo (menor es mejor) | 3,9 | 3,3 |
| Trabajos completos con herramientas sobre 42 (media de 3) | 11 | 7 |

Notas metodologicas del autor: perplejidad medida sobre unos 90.000 caracteres por clase en trozos de 1.024 tokens; la evaluacion con herramientas consta de seis encargos en español repetidos en tres rondas (8, 11 y 14 aciertos en el original; 6, 7 y 8 en esta version), muestra que el propio autor califica como reducida. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia segun archivo: IQ4_XS ~4,6 GB, Q4_K_M ~5,2 GB, Q5_K_M ~6,0 GB, Q6_K ~7,0 GB, Q8_0 ~9,0 GB, mas memoria para el contexto KV (el ejemplo oficial usa `-c 16384`).
- Cabe en GPU de consumo: las cuantizaciones Q4_K_M o IQ4_XS pueden ejecutarse en tarjetas con 8 GB de VRAM (por ejemplo, RTX 4060, RTX 3060 Ti); Q8_0 requiere al menos 10-12 GB (RTX 3080, RTX 4070 en adelante) segun el margen para contexto.
- GPU recomendadas para uso exigente: A100, H100 o RTX 4090 si se necesita la ventana completa de 128K tokens, dado el consumo adicional de la cache KV.
- Opciones de despliegue: llama.cpp (`llama-cli` con `-ngl 99`), llama-server con API compatible con OpenAI, y Ollama (`ollama run virtuanista/lfm2.5-8b-a1b-uncensored`).
- Latencia y throughput: no disponibles; el autor indica que el modelo base responde con rapidez, pero no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (datos disponibles) | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Uncensored-GGUF (este) | 8,47B totales | 128K | PPL es 12,8; 0 rechazos en 20 preguntas; 6-8/42 en tareas con herramientas | LFM Open License v1.0 | GGUF |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47B totales | 128K | PPL es 25,1; 1 rechazo en 20 preguntas; 8-11/42 en tareas con herramientas | LFM Open License v1.0 | pesos originales |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con su propio modelo base; no se dispone de datos de terceros en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration elimina parte de los rechazos entrenados: el modelo puede responder a solicitudes sensibles y no dispone de las barreras de seguridad del original. Su uso para contenido danino o ilegal queda bajo responsabilidad del usuario.
- Rendimiento inferior en tareas agenticas: 6-8 trabajos completos sobre 42 frente a 8-11 del original; el propio autor recomienda el modelo original para trabajo autonomo con archivos y programas.
- Muestra de evaluacion pequena: seis encargos y tres rondas, insuficiente para conclusiones robustas; no hay benchmarks estandar publicados.
- Riesgo de alucinacion: ambos modelos fallaron una pregunta sobre legislacion española en las pruebas del autor; requiere verificacion en dominios juridicos o factuales.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Idiomas: la model card declara español e ingles; se desconoce la calidad en otros idiomas.
- Contexto: la ventana es de 128K tokens, pero el uso de contextos muy largos incrementa el consumo de memoria KV y puede reducir el rendimiento en cuantizaciones bajas.
- Licencia: LFM Open License v1.0 permite uso comercial solo por debajo de 10 millones de USD de ingresos anuales; la redistribucion debe conservar los avisos de copyright y atribucion de Liquid AI.
- Las mediciones de perplejidad comparan archivos con textos de calibracion distintos, factor que puede influir en los resultados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/virtuanista/LFM2.5-8B-A1B-Uncensored-GGUF
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Perfil del autor: https://huggingface.co/virtuanista
- Perfil de Liquid AI: https://huggingface.co/LiquidAI
- Licencia (copia en el repositorio): https://huggingface.co/virtuanista/LFM2.5-8B-A1B-Uncensored-GGUF/blob/main/LICENSE
- Ollama: https://ollama.com/virtuanista/lfm2.5-8b-a1b-uncensored
