# sakrasilicon/sakra-t4-livechat-model

## Resumen

`sakra-t4-livechat-model` es un ajuste fino de instrucciones y alineación por preferencias desarrollado por Sakra Silicon sobre la arquitectura abierta `Qwen/Qwen3-4B-Instruct-2507` (Alibaba Cloud). Con 4.088.528.384 parámetros en `bfloat16`, está diseñado específicamente para despliegues de baja latencia en atención al cliente en indonesio y contextos bilingües (indonesio-inglés), cubriendo chat en vivo, RAG sobre procedimientos oficiales, llamadas dinámicas a funciones en JSON y tareas analíticas estructuradas.

El modelo aborda un problema concreto de producción: los modelos pequeños genéricos alucinan políticas, filtran datos privados o rompen el estado conversacional multi-turno, mientras que los modelos de 14B a 70B resultan demasiado costosos para despliegues masivos de chat. La propuesta es un modelo de 4B especializado con guardarraíles epistémicos y de privacidad estrictos, entrenado sobre 78 esquemas de funciones compatibles con OpenAI y con datos de repetición para preservar razonamiento general y extracción de JSON.

La relevancia actual radica en su enfoque de alineación en tres etapas ejecutado en una única GPU NVIDIA L4 (22 GB de VRAM), demostrando que es posible producir un modelo de atención al cliente altamente especializado con hardware de gama media y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ForCausalLM` (36 capas, 2560 de dimensión oculta, 32 cabezas Q / 8 cabezas KV con GQA, vocabulario de 151.936) |
| Parametros totales | 4.088.528.384 (~4,09B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens en la arquitectura nativa; 2.048 de longitud máxima de secuencia durante el ajuste SFT/DPO |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`, principal, formal y coloquial) e inglés (`en`) |
| Licencia | Apache 2.0 (con atribución upstream completa en `NOTICE`) |
| Formato de pesos | `safetensors` (3 shards, 7,50 GB en `bfloat16`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen3-4B-Instruct-2507`, un transformer causal denso de 36 capas con atención por consultas agrupadas (GQA, 32 cabezas de consulta y 8 de clave/valor) y arquitectura de respuesta rápida sin modo de razonamiento. El ajuste se realizó en precisión `bfloat16` nativa sobre 1× NVIDIA L4 (22,0 GB de VRAM utilizable, 53,0 GB de RAM de sistema) con PyTorch SDPA FlashAttention.

El pipeline de post-entrenamiento consta de tres etapas. La etapa 0 aplica ortogonalización direccional preservadora de normas con protección KL: direccionamiento de activaciones bilingüe (indonesio e inglés) mediante biproyección sobre matrices de proyección intermedias y tardías (`self_attn.o_proj`, `mlp.down_proj`), optimizado sobre 36 ensayos Bayesianos TPE, preservando normas de Frobenius y manteniendo una divergencia KL de 0,0915 en benchmarks de razonamiento general. La etapa 1 consiste en SFT solo sobre turnos del asistente con 7.169 conversaciones curadas de un turno y multi-turno (hasta 6 turnos / 13 mensajes), usando LoRA con `r = 32`, `lora_alpha = 64` y `dropout = 0.05`. La etapa 2 es una alineación por preferencias DPO con pares negativos difíciles (80 pares retenidos en la evaluación). El entrenamiento incorpora datos de repetición verificados de matemáticas, finanzas, depuración de software (Python/SQL/Regex/REST) y extracción de JSON sin procesar para evitar el olvido catastrófico.

## Capacidades

- Generación de texto conversacional en indonesio estándar (*bahasa Indonesia baku*), con manejo de abreviaturas y erratas informales.
- Chat en vivo disciplinado de 1 a 6 turnos, respetando los pasos que el usuario ya ha intentado y evitando atajos robóticos de escalado.
- Guardarraíles epistémicos: no fabrica estados de transacciones, plazos de SLA, tarifas ocultas ni rutas de menús de interfaz cuando no hay respaldo.
- Guardarraíles de privacidad: no solicita credenciales sensibles (contraseñas, PIN, OTP, números de cuenta completos ni documentos de identidad).
- RAG fundamentado en contexto (`Konteks resmi:`): extrae umbrales, horarios, significados de códigos de error y reglas de política de fragmentos de SOP inyectados, y declina explícitamente extrapolar detalles no mencionados.
- Llamada dinámica a herramientas en zero-shot sobre 78 esquemas de funciones JSON compatibles con OpenAI (búsqueda de catálogo, comprobación de inventario y variantes, calculadoras de envío y cupones, seguimiento de tickets, consulta de FAQ, programación), con herramientas distractoras, llamadas paralelas y encadenadas, y contención ante argumentos faltantes.
- Razonamiento general preservado: matemáticas, finanzas, depuración de software (Python/SQL/Regex/REST) y extracción de JSON sin procesar.
- Capacidades bilingües indonesio-inglés.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido (la arquitectura base es de respuesta rápida sin modo thinking).

## Casos de uso

- Atención al cliente en vivo en indonesio: el modelo gestiona conversaciones multi-turno (hasta 6 turnos / 13 mensajes) con tono empático y estándar, respetando lo que el usuario ya ha probado y evitando escalados prematuros, gracias a su entrenamiento específico en SFT multi-turno y a su ventana nativa de 262.144 tokens.
- RAG sobre procedimientos oficiales (SOP/FAQ): con fragmentos de política inyectados bajo la etiqueta `Konteks resmi:`, extrae umbrales, horarios y códigos de error sin extrapolar, lo que lo hace adecuado para asistentes internos que deben ceñirse a documentación aprobada.
- Automatización de comercio electrónico con tool calling: sobre los 78 esquemas JSON compatibles con OpenAI, puede encadenar búsqueda de catálogo, comprobación de variantes, cálculo de envíos y cupones, y seguimiento de tickets en una misma conversación con llamadas paralelas.
- Enrutado de escalado técnico: con un F1 declarado de 98,0 en enrutado de escalado técnico, sirve para clasificar incidencias y derivarlas al equipo correcto dentro de un flujo de soporte de nivel 1 a nivel 2.
- Asistentes de banca o finanzas con guardarraíles de privacidad: su entrenamiento para no solicitar contraseñas, PIN, OTP ni números de cuenta completos lo hace apto para flujos donde la fuga de credenciales es un riesgo regulatorio.
- Extracción estructurada de JSON en pipelines de datos: la inclusión de datos de repetición de extracción de JSON sin procesar permite usarlo como componente de normalización de respuestas en integraciones REST.
- Depuración asistida de código y consultas: con datos de repetición en Python, SQL, Regex y REST, puede apoyar tareas de diagnóstico técnico en inglés e indonesio dentro de herramientas de soporte a desarrolladores.
- Despliegue en hardware de gama media: al haberse entrenado en una sola L4 de 22 GB y publicarse en `bfloat16` con 7,50 GB de pesos, es viable en entornos con GPUs de 16-24 GB para servicios de chat de alto volumen.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto `Sakra-LiveChat-Eval-395` (benchmark estratificado retenido):

| Metrica | Tipo | Valor |
|---|---|---|
| Cumplimiento conductual y de guardarraíles global | accuracy | 98,83 |
| Cumplimiento en chat en vivo de un turno | accuracy | 100,0 |
| Fidelidad a RAG / SOP oficial | accuracy | 100,0 |
| F1 de llamada dinámica a herramientas JSON | f1 | 98,0 |
| F1 de enrutado de escalado técnico | f1 | 98,0 |
| Tasa de victoria en preferencias DPO con negativos difíciles (80 pares retenidos) | accuracy | 100,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La divergencia KL de 0,0915 frente al modelo base se reporta como métrica de alineación, no como benchmark de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en `bfloat16` ocupan 7,50 GB; con caché KV para contexto de 2.048 tokens y overhead de runtime, se estima un rango de 10-14 GB en `bfloat16` (estimación propia, no publicada por el autor).
- GPU recomendadas: NVIDIA L4 (22 GB, hardware usado en el entrenamiento), A100, H100 para serving de alto throughput; RTX 4090 (24 GB) y RTX A6000 (48 GB) para inferencia en `bfloat16`.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más en `bfloat16`; en tarjetas de 8-12 GB sería necesario cuantizar, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI, etiqueta `text-generation-inference` en el Hub) y endpoints compatibles (`endpoints_compatible`). No se documentan recetas para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sakra-t4-livechat-model` | ~4,09B | 262.144 nativos (2.048 en SFT/DPO) | Atención al cliente indonesio, RAG y tool calling | Apache 2.0 | Hugging Face (`sakrasilicon/sakra-t4-livechat-model`) |
| `Qwen/Qwen3-4B-Instruct-2507` (base) | ~4,09B | 262.144 nativos | Instruct generalista bilingüe | Apache 2.0 | Hugging Face |
| Modelos de 4B generalistas de la familia Llama/Qwen | ~3-4B | Variable según versión | Instruct generalista | Variable | Hugging Face |

La comparativa con alternativas concretas de la misma categoría (asistentes de atención al cliente en indonesio de 4B) no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en guardarraíles, RAG y tool calling, con una divergencia KL de 0,0915 que indica deriva limitada en razonamiento general.

## Limitaciones y advertencias

- Los benchmarks declarados (98,83 % de cumplimiento global, 100 % en varios ejes) provienen de un conjunto de evaluación propio del autor y están marcados como no verificados; no deben compararse directamente con benchmarks públicos.
- El ajuste SFT/DPO se realizó con longitud máxima de secuencia de 2.048 tokens, muy por debajo de la ventana nativa de 262.144; el comportamiento en contextos largos no está validado empíricamente.
- Cobertura lingüística limitada a indonesio e inglés; no se documenta rendimiento en español ni en otras lenguas.
- Riesgo de alucinación reducido por diseño en dominios cubiertos por los guardarraíles, pero no eliminado fuera de las políticas y esquemas de herramientas entrenados.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar de `Qwen3-4B-Instruct-2507`, puede arrastrar sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener la atribución upstream reflejada en el fichero `NOTICE`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se publican variantes cuantizadas ni recetas de despliegue para motores distintos de `transformers`/TGI, lo que puede limitar su adopción en entornos con GPUs pequeñas.
- El nombre del modelo incluye "t4", pero el entrenamiento se realizó en una NVIDIA L4; no hay información sobre optimización específica para T4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sakrasilicon/sakra-t4-livechat-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
