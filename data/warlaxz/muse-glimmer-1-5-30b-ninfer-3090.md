# WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090

## Resumen

Muse-Glimmer-1.5-30B-NInfer-3090 es una conversión del modelo Muse Glimmer 1.5 30B de Meta (publicado el 18 de diciembre de 2026) al formato nativo `.ninfer` del motor NInfer, en su fork para RTX 3090 (`ashalliants/ninfer-3090`). El autor, WarlaxZ, parte del checkpoint INT4 de Meta entrenado con quantization-aware training y le incorpora el drafter DFlash2 (5 capas, cuantizado a Q4_K/Q8) para decodificación especulativa con verificación en árbol.

El artefacto es un único fichero de 18,25 GiB (19.597.438.208 bytes) que contiene únicamente el modelo de texto: excluye el encoder de visión presente en el checkpoint original de Meta. No es un checkpoint de Transformers, ni Safetensors, ni GGUF; requiere los ejecutables del fork de NInfer con soporte para Muse Glimmer y para las proyecciones Q4_K del drafter.

Su relevancia práctica es que permite ejecutar un modelo denso de 30B en INT4 con decodificación especulativa en una sola RTX 3090 de 24 GB, alcanzando 162,5 tok/s en chat y 253,1 tok/s en código según las mediciones del autor, frente a 49,2 tok/s en decodificación plana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, `MuseGlimmerForConditionalGeneration` (texto); drafter DFlash2 de 5 capas |
| Parametros totales | 30B (modelo base); el artefacto almacena 485 tensores en 489 objetos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 134.144 tokens en modo plano (con 1 GiB de VRAM libre); 65.536 tokens con DFlash2 activo; hasta 146.432 tokens con `NINFER_PREFILL_CHUNK=1024` sin DFlash2 |
| Tipos de cuantizacion | Texto en uint4 de Meta reencodificado como bloques GGML Q4_K (1 escala y 1 offset FP16 por cada 256 valores); embeddings en BF16; drafter con proyecciones Q4_K, Q4 y Q8 |
| Idiomas soportados | No disponible (la model card no detalla idiomas; las mediciones se hicieron con prosa en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor versión 3), fichero `glimmer15.ninfer` de 18,25 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros de Meta, publicado en dos variantes: BF16 y un checkpoint INT4 entrenado con quantization-aware training. Meta almacena cada matriz de texto como códigos uint4 con una escala FP16 y un offset FP16 por cada 256 valores. El conversor de WarlaxZ reencoda cada grupo como un superbloque GGML Q4_K manteniendo los códigos sin cambios (cada subbloque con escala y mínimo iguales a 1, y `dmin` como el producto FP16 de offset y escala), de modo que los pesos conservan la representación con la que Meta los entrenó y ningún código se redondea de nuevo. La divergencia KL del camino de decodificación frente a un forward en FP32 con NumPy de los pesos INT4 de Meta es de 0,0008, con un 97,85% de coincidencia en el token más probable sobre 1.024 tokens de prosa inglesa.

El drafter DFlash2 es el modelo asistente de 5 capas de Meta, cuantizado desde su fuente BF16: sus proyecciones de salida de atención y MLP son GGML Q4_K (codificadas con un port de `quantize_row_q4_K_ref` de ggml que coincide byte a byte), su proyección de características es Q4 y sus proyecciones de query, key y value son Q8. El drafter solo propone tokens y el modelo objetivo verifica cada uno, por lo que afecta a la velocidad y no al contenido generado. El prefill se ejecuta en bloques de 4.096 tokens mediante cuBLAS int8 con rotación de Hadamard por bloques en ambos lados, con una divergencia KL de 0,000757 frente al modelo BF16. Para peticiones greedy, DFlash2 verifica un árbol de candidatos en lugar de una cadena única, con el mismo coste por ronda y entre un 12% y un 16% más rápido que la cadena en los prompts medidos.

## Capacidades

- Generación de texto conversacional en inglés (las mediciones de chat se hicieron con prompts de razonamiento desactivado).
- Generación de código: el autor midió la generación de un parser ISO 8601 con tests, con 253,1 tok/s.
- Modo de razonamiento con etiquetas think, desactivable por prompt (las pruebas de chat usaron "thinking-off").
- Decodificación especulativa con DFlash2: 15 borradores, ventana adaptativa de 7, copias por n-gram y verificación en árbol.
- Servicio concurrente: hasta 8 peticiones simultáneas compartiendo un pool de KV, con prefill y decode por lotes.
- Plantilla de chat y tokenizador de Meta incluidos en el artefacto.
- Sin capacidades de visión: el encoder de visión del checkpoint de Meta queda excluido.
- No se documenta soporte de tool calling, function calling ni uso como agente.

## Casos de uso

- Asistente conversacional local en una RTX 3090: con 65.536 tokens de contexto en modo DFlash2 y 162,5 tok/s en chat, el modelo puede mantener conversaciones multi-turno largas sin salir de una GPU de consumo.
- Generación de código en el puesto de trabajo: los 253,1 tok/s medidos en una tarea de parser con tests lo hacen viable para autocompletado y generación de tests en local, aunque el formato `.ninfer` exige el motor NInfer en lugar de integraciones tipo IDE estándar.
- Servicio de inferencia para un equipo pequeño: con 8 peticiones concurrentes el rendimiento agregado sube a 486 tok/s (DFlash2) o 292 tok/s (plano), suficiente para un uso interno con cola compartida.
- Procesamiento de documentos largos: los 134.144 tokens de contexto en modo plano permiten resumir o analizar contratos, informes o codebases completos en una sola pasada, a un prefill de 2,61k tok/s.
- Evaluación de cuantización y decodificación especulativa: el artefacto incluye el informe de conversión `glimmer15.ninfer.conversion.json` y métricas de divergencia KL, útil para investigadores que comparen esquemas de cuantización INT4.
- Prototipado de pipelines de razonamiento con modo think: el modelo soporta etiquetas think activables, útil para experimentar con cadenas de razonamiento en local antes de escalar a infraestructura mayor.
- Reproducción de resultados: el SHA-256 publicado y el informe de conversión permiten verificar la integridad del artefacto en entornos de investigación.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 3090 (24 GB) a 315 W, Linux bajo WSL, una petición, KV en BF16, decodificación greedy, sin throttling térmico:

| Escenario | Plano | DFlash2 |
|---|---:|---:|
| Chat: 8 prompts con razonamiento desactivado, 1.024 tokens cada uno | 49,2 tok/s | 162,5 tok/s (32% de borradores aceptados, 4,16 tokens por ronda) |
| Código: parser ISO 8601 con tests, 1.536 tokens | No disponible | 253,1 tok/s (252,5 en una segunda pasada) |
| Prefill servido a 4,5K tokens | 2,61k tok/s | 2,52k tok/s |
| Prefill servido a 17K tokens | 2,61k tok/s | 2,55k tok/s |
| Contexto máximo | 134.144 tokens | 65.536 tokens |

Rendimiento con peticiones concurrentes (temperatura 1,0, prompt de código):

| Peticiones simultáneas | 1 | 2 | 4 | 8 |
|---|---:|---:|---:|---:|
| DFlash2, total | 323 tok/s | 361 tok/s | 446 tok/s | 486 tok/s |
| Plano, total | 49 tok/s | 89 tok/s | 166 tok/s | 292 tok/s |
| Contexto compartido DFlash2 / plano | 65.536 / 134.144 | 43.008 / 134.144 | 39.936 / 133.120 | 18.432 / 132.096 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el artefacto ocupa 18,25 GiB en disco; las mediciones se hicieron en una RTX 3090 de 24 GB dejando 1 GiB libre para el contexto en modo plano (134.144 tokens) y con 65.536 tokens en modo DFlash2.
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo declarado; no se documentan pruebas en A100, H100 ni otras consumer.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB; no hay datos para GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente el fork `ashalliants/ninfer-3090` de NInfer (motor CUDA con soporte de Muse Glimmer y proyecciones Q4_K del drafter); las builds sin ese soporte rechazan el artefacto al arrancar. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 162,5 tok/s en chat y 253,1 tok/s en código con DFlash2 en una 3090; prefill de 2,61k tok/s a 4,5K y 17K tokens; 486 tok/s agregados con 8 peticiones concurrentes.
- Ajuste de contexto: `NINFER_PREFILL_CHUNK=1024` reduce el prefill a 1,97k tok/s a cambio de ampliar el contexto a 146.432 tokens sin DFlash2.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de los modelos base de Meta ni de alternativas de 30B en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y disponibilidad:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NInfer-3090 | 30B denso, INT4 | 134.144 (plano) / 65.536 (DFlash2) | `.ninfer` | Apache 2.0 | Hugging Face, motor NInfer fork 3090 |
| Muse-Glimmer-1.5-30B-INT4 (Meta) | 30B denso, INT4 | No disponible | Checkpoint de Meta | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (Meta, BF16) | 30B denso, BF16 | No disponible | Safetensors (presumible) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo texto: el encoder de visión del checkpoint de Meta no está incluido en el artefacto.
- Formato propietario: el fichero `.ninfer` solo funciona con el fork `ashalliants/ninfer-3090` de NInfer en builds posteriores al 21 de diciembre de 2026; no hay soporte en ecosistemas estándar (Transformers, GGUF, vLLM).
- Hardware restringido: las mediciones son de una RTX 3090; no hay datos de rendimiento ni compatibilidad en otras GPUs.
- Contexto reducido con DFlash2: activar la decodificación especulativa baja el contexto máximo de 134.144 a 65.536 tokens, y con 8 peticiones concurrentes el contexto compartido cae a 18.432 tokens.
- Idiomas: la model card no documenta idiomas soportados; las pruebas se hicieron en inglés, por lo que el rendimiento en castellano no está verificado.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni de tasas de alucinación; el drafter no altera el contenido porque el modelo objetivo verifica cada token, pero no hay benchmarks de exactitud.
- Sesgos: no hay información sobre sesgos conocidos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Meta y del motor NInfer.
- Dependencia de mantenimiento: el artefacto se apoya en un repositorio de terceros (`ashalliants/ninfer-3090`); la continuidad y el soporte dependen de ese proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090
- Informe de conversión: https://huggingface.co/WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090/blob/36da0f3a4783bcb8d763a2c7ba25631b739fd22f/glimmer15.ninfer.conversion.json
- Motor NInfer para RTX 3090: https://github.com/ashalliants/ninfer-3090
- Modelo base INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
