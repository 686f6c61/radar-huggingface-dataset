# Spasy7h/Kotoba-1.0-Quark

## Resumen
Kotoba 1.0 Quark es un modelo de lenguaje de 31,8 millones de parámetros entrenado desde cero —tokenizador y pesos propios— por el autor independiente Spasy7h, especializado exclusivamente en ruso y orientado a generar cuentos infantiles breves. No es un ajuste fino de un modelo existente: la arquitectura Llama (8 capas, d_model 512, 8 cabezas, FFN 1408 SwiGLU, RoPE) y el tokenizador SentencePiece BPE de 12 000 tokens se diseñaron específicamente para esta tarea con un presupuesto de cómputo muy reducido.

Su relevancia es metodológica más que de rendimiento: demuestra que un modelo de ~30M parámetros entrenado con 820 millones de tokens puede producir texto legible en un dominio estrecho si se combina preentrenamiento en prosa con una fase de decaimiento sobre literatura infantil y cuentos sintéticos. La model card documenta de forma transparente las fuentes de datos, las licencias de cada componente y los resultados de una evaluación propia, lo que lo convierte en un caso de estudio útil para quien trabaja con modelos pequeños hechos desde cero.

El modelo está publicado bajo licencia Apache 2.0, con pesos en safetensors (fp32) y GGUF (F16 y Q8_0), y puede ejecutarse en CPU sin GPU. Las descargas registradas en el Hub son 931 y los likes, 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer causal, 8 capas, d_model 512, 8 cabezas de atencion, FFN 1408 SwiGLU, RoPE, pesos de entrada y salida compartidos) |
| Parametros totales | 31.842.816 (32M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF F16 (64 MB) y GGUF Q8_0 (34 MB); safetensors en fp32 (127 MB) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Tokenizador | SentencePiece BPE, 12.000 tokens, con byte fallback (media de 1,84 tokens por palabra) |
| Formato de chat | ChatML (plantilla incluida en los GGUF y en `tokenizer_config.json`) |
| Parametros de muestreo recomendados | temperature 0.7, top_k 40, top_p 0.95 |

## Arquitectura y entrenamiento
Arquitectura transformer causal de tipo Llama con 8 capas, dimensión de modelo 512, 8 cabezas de atención, FFN de 1408 con SwiGLU, embeddings posicionales rotatorios (RoPE) y pesos compartidos entre la proyección de entrada y la capa de salida. El tokenizador es un SentencePiece BPE de 12 000 tokens con byte fallback, lo que significa que los caracteres latinos y los emojis se descomponen en bytes en lugar de mapearse a tokens propios.

El preentrenamiento consumió 820 millones de tokens en 12 513 pasos de 64 × 1024 tokens, con una tasa de aprendizaje inicial de 1,5e-3 y un calendario WSD: 2 % de calentamiento, tramo estable sobre prosa y un decaimiento en el último 15 % de pasos hasta el 1 % de la tasa inicial sobre una mezcla 40/40/20 de prosa, literatura infantil y cuentos sintéticos. El ajuste fino de chat se realizó con 23 082 diálogos durante 3 épocas, tasa 3e-4 con calendario coseno y función de pérdida calculada únicamente sobre las respuestas del modelo; el conjunto de datos de partida son 15 000 cuentos generados a petición con cien formulaciones distintas, complementados con respuestas sobre sí mismo, tres tipos de rechazo y 2 700 diálogos multi-turno. El texto sintético se generó con Gemma 4 E4B-it y Gemma 4 E2B-it.

## Capacidades
- Generación de cuentos infantiles breves en ruso, con personaje, lugar, moraleja o diálogo especificados en la petición.
- Respuestas sobre su propia identidad («Меня зовут Котоба», atribuye su creación a «Спейси»).
- Saludos y despedidas en ruso.
- Rechazo educado ante peticiones fuera de dominio: código, preguntas factuales (por ejemplo, «какая столица Италии?» responde que no lo sabe y ofrece un cuento), texto ininteligible, insultos o entradas en inglés.
- Conversación multi-turno corta («напиши ещё одну» tras un cuento, o cambio a preguntas sobre el nombre).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni matemáticas.
- Multilingüismo limitado: entrenado solo en ruso; el inglés y la escritura latina caen en byte fallback y se tratan como entrada no reconocida.

## Casos de uso
- Generación de cuentos infantiles personalizados: el modelo recibe una petición con personaje, escenario y moraleja y produce una narración de varios párrafos; su ajuste fino sobre 15 000 cuentos con 100 formulaciones distintas lo hace adecuado para prototipos de aplicaciones de lectura infantil en ruso.
- Chatbot de demostración para investigación de modelos from-scratch: sirve como ejemplo reproducible de un pipeline completo (tokenizador propio, preentrenamiento, SFT y conversión a GGUF) en un entorno de cómputo muy reducido.
- Pruebas de inferencia en CPU y dispositivos sin GPU: con GGUF Q8_0 de 34 MB y sin requisitos de VRAM, es viable en Raspberry Pi o en portátiles antiguos para experimentos educativos.
- Evaluación de metodología de datos: la model card documenta el efecto del decaimiento de tasa de aprendizaje sobre mezclas con literatura infantil, lo que lo convierte en referencia para estudiar estrategias de currículo en modelos pequeños.
- Base para experimentos de ajuste posterior en un dominio acotado: sus 32M de parámetros y la licencia Apache 2.0 permiten reentrenarlo o hacer fine-tuning sobre un corpus ruso más amplio sin restricciones de uso comercial.
- Filtro de dominio y rechazo: los tres tipos de rechazo aprendidos y el manejo de entrada ininteligible («ыфвыфв») pueden servir como caso de estudio de comportamiento de negativa en modelos pequeños.
- Evaluación de competencia lingüística mediante perplejidad y RuBLiMP: el autor publica mediciones en datos fuera de entrenamiento, lo que permite comparar frente a otros modelos rusos del mismo tamaño.

## Benchmarks y rendimiento
La model card indica que se realizaron mediciones de modelado de lenguaje sobre textos retenidos, mediante perplejidad por palabra y bits por byte, y sobre el conjunto RuBLiMP (45 subconjuntos), pero los valores numéricos concretos no están disponibles en la información proporcionada. Tampoco hay resultados de MMLU, HumanEval, GSM8K ni comparativas tabuladas con otros modelos.

En la evaluación cualitativa de generación de cuentos, el autor informa de que el mejor cuento fue valorado con 6 sobre 10 por un juez, y que la mediana ronda el 3; se señala además que la lógica narrativa falla a menudo (por ejemplo, un robot que «sueña» con las montañas en las que ya vive).

## Requisitos de hardware
- VRAM: 0 GB obligatoria; el modelo corre en CPU. En fp32 el archivo de pesos ocupa 127 MB; en GGUF Q8_0, 34 MB, y en F16, 64 MB.
- GPU: no es necesaria. Cualquier GPU con más de ~1 GB libre permite mover pesos Q8_0 o F16; no hay configuraciones de referencia de NVIDIA A100, H100 ni RTX 4090 porque el modelo no las necesita.
- CPU: funciona en hardware doméstico convencional y en placas de bajo consumo; el autor indica explícitamente que no requiere tarjeta gráfica.
- Despliegue: llama.cpp (`llama-server -hf Spasy7h/Kotoba-1.0-Quark:Q8_0 --jinja`), LM Studio (búsqueda por `Spasy7h/Kotoba-1.0-Quark`), Transformers con `AutoModelForCausalLM` y `AutoTokenizer`, y TGI (etiquetado como `text-generation-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput: no disponibles; el tamaño (32M parámetros) implica tiempos de respuesta de milisegundos a décimas de segundo por token en CPU, pero no hay mediciones publicadas.
- Contexto máximo: 1024 tokens, lo que limita el tamaño de la entrada más la salida generada (la configuración recomendada en la model card usa `max_new_tokens=600`).

## Comparativa con modelos similares
No se han proporcionado datos comparativos frente a alternativas del mismo tamaño (por ejemplo, modelos rusos pequeños de la familia ruGPT o modelos from-scratch de ~30M parámetros). Por tanto, la comparativa cuantitativa es no disponible.

| Modelo | Parametros | Contexto | Idioma | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Kotoba 1.0 Quark | 31,8M | 1024 | Ruso | Apache 2.0 | Perplejidad y RuBLiMP medidos, cifras no disponibles |
| Alternativas de ~30M de parámetros en ruso | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Idioma único: solo ruso. Las entradas en inglés o con alfabeto latino se descomponen en bytes y el modelo responde con una oferta de cuento o una petición de aclaración.
- Contexto muy corto (1024 tokens) que impide conversaciones largas, resúmenes de documentos o encadenamiento de instrucciones extensas.
- Coherencia lógica débil en las narraciones: el propio autor señala contradicciones habituales (el robot que sueña con montañas donde ya vive) y una valoración mediana de 3/10 en la evaluación con juez.
- Riesgo de alucinación factual alto: ante preguntas del tipo «какая столица Италии?» el modelo no responde datos incorrectos porque no dispone de ellos, pero tampoco puede responder cuestiones de conocimiento general. No es apto para tareas factuales.
- Uso comercial: el código y los pesos están bajo Apache 2.0, pero parte de los datos de preentrenamiento proceden de proza.ru vía `cointegrated/taiga_stripped_proza` bajo CC BY-SA 3.0. Si se redistribuyen o derivan los pesos, conviene revisar las obligaciones de atribución y compartición de la fuente original.
- Datasets de entrenamiento no publicados, lo que impide auditar la composición exacta ni verificar sesgos de los textos de proza.ru y de los cuentos sintéticos generados por Gemma 4.
- Etiquetas y muestreo: se recomienda respetar temperature 0.7, top_k 40 y top_p 0.95; desviarse puede degradar aún más la legibilidad.
- No dispone de tool calling, capacidad de agente, visión ni soporte de audio. No es un sustituto de un modelo generalista.
- Dependencias de terceros: el autor declara que Claude (Anthropic) ayudó con código, selección de datos y evaluación, y que Gemma (Google) generó los datos sintéticos, aunque el modelo no está afiliado ni respaldado por esas empresas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Spasy7h/Kotoba-1.0-Quark
- Dataset de preentrenamiento: https://huggingface.co/datasets/cointegrated/taiga_stripped_proza
- Dataset de evaluación RuBLiMP: https://huggingface.co/datasets/RussianNLP/rublimp
- Modelo generador de datos sintéticos: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de llama.cpp (inferencia GGUF): no se proporciona enlace en la información disponible
- Página de LM Studio: no se proporciona enlace en la información disponible
