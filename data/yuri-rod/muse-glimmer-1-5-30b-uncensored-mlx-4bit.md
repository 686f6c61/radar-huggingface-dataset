# yuri-rod/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit es una conversión cuantizada en formato MLX de 4 bits del modelo multimodal Muse Glimmer 1.5 30B Uncensored, publicada por el usuario yuri-rod. Se trata de un modelo denso de 30.000 millones de parámetros con torre de visión en BF16 y una ventana de contexto nativa de 1 millón de tokens, orientado a inferencia en Apple Silicon mediante los backends Splash 1.9.0 u omlx. El modelo base incorpora una edición de abliteración precompensada sobre 104 tensores de las capas 0-51 (o_proj y down_proj), lo que elimina los mecanismos de rechazo del modelo original.

La relevancia de esta ficha radica en que combina tres características poco habituales en un mismo artefacto: cuantización de 4 bits (afín, group size 64, RTN) con pesos de texto a 5,243 bits por peso mientras la torre de visión permanece en BF16; soporte multimodal que abarca imagen, vídeo y PDF; y una ventana de contexto de 1M tokens. El repositorio ocupa 19,5 GB y se distribuye bajo licencia Apache 2.0, con soporte declarado de inglés y portugués.

Al estar pensado para Apple Silicon, el modelo se posiciona como alternativa local a despliegues en GPU para cargas multimodales de contexto largo, con decodificación especulativa mediante el draft DFlash2 de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (torre de visión BF16 + modelo de texto), familia Muse Glimmer 1.5 |
| Parametros totales | 30B (modelo denso, no MoE) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | MLX 4-bit afín, group size 64, RTN; pesos de texto a 5,243 bpw; torre de visión en BF16 |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 4-bit; repo de 19,5 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de 30B parámetros con un codificador visual separado que se mantiene en BF16 (809 tensores) mientras los pesos de texto se cuantizan a 4 bits. La conversión se realizó con mlx-vlm 0.8.5 sobre MLX 0.33.0 a partir del checkpoint BF16 `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` (commit `c3dfca9ffb812d77a89ea5976565de8da79242dc`, 12 shards, 1.436 tensores). El proceso de cuantización emplea cuantización afín de 4 bits con group size 64 y redondeo al más cercano (RTN), lo que deja los pesos de texto en 5,243 bits por peso.

La abliteración está integrada en el checkpoint base: afecta a 104 tensores en las capas 0-51 (o_proj y down_proj) con precompensación aplicada, de modo que el fichero `abliteration_edit.safetensors` separado queda excluido por el cargador basado en índice. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. Como innovación técnica destacable, el ecosistema Splash 1.9.0 resuelve automáticamente el draft DFlash2 de la familia para decodificación especulativa, y el modelo admite KV cache en INT8 con `--activations auto`.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 1M tokens.
- Comprensión multimodal: entrada de imagen, vídeo y PDF (pipeline `image-text-to-text`).
- Razonamiento con modo de esfuerzo configurable (el chat template usa por defecto esfuerzo de razonamiento xhigh; se mencionan etiquetas think en la model card).
- Tool calling / function calling: la validación del autor confirma que una llamada forzada devuelve argumentos JSON válidos.
- Capacidades de agente y razonamiento multi-paso, implícitas en el pipeline conversacional y el soporte de tool calling.
- Multilingüe limitado a inglés y portugués; la validación reporta portugués de Brasil natural y correcto.
- Recuperación de aguja en contexto largo: coincidencia exacta verificada a 16K tokens.
- Comportamiento "uncensored": la sonda de rechazo se mantiene en esfuerzo bajo y xhigh tras la cuantización 4-bit RTN.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el hilo de una incidencia extensa sin truncar el historial.
- Análisis de documentos PDF: al aceptar PDF como entrada multimodal, sirve para extraer y resumir información de informes, contratos o manuales técnicos directamente en local sobre Apple Silicon.
- Procesamiento de vídeo para descripción y anotación: la entrada de vídeo permite generar descripciones, resúmenes o etiquetas de contenido en flujos de catalogación de archivo.
- Generación de código asistida: con decodificación de ~54,6 tok/s en código y soporte de tool calling, puede integrarse en asistentes de programación locales que invocan herramientas y devuelven JSON válido.
- Agentes locales con razonamiento multi-paso: el modo de razonamiento xhigh y el tool calling lo hacen adecuado para orquestar tareas encadenadas en un entorno de escritorio sin depender de la nube.
- Investigación y análisis de corpus largos: la recuperación exacta a 16K tokens y el contexto de 1M permiten consultas sobre documentación extensa en un único prompt.
- Prototipado multimodal en portugués: el soporte verificado de PT-BR lo habilita para aplicaciones dirigidas al mercado brasileño.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en un Apple M5 Pro de 64 GB con Splash 1.9.0, draft DFlash2, KV en INT8 y `--activations auto`, con muestreo temperature 1.0, top_p 0.95 y top_k 64:

| Carga de trabajo | Resultado |
|---|---|
| Decodificación, prosa | 57,0 tok/s |
| Decodificación, código (~4K de prompt) | 54,6 tok/s |
| Prefill | ~640 tok/s |
| TTFT con 1K en caliente | 0,15-0,34 s |

Como referencia comparativa del propio autor, un MoE 35B-A3B en la misma máquina decodifica más rápido (90,2 tok/s en prosa, 88,1 tok/s en código) y hace prefill unas 4,5 veces más alto, pero este build acepta imagen, PDF y vídeo y conserva el contexto completo de 1M tokens.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 19,5 GB en disco; en Apple Silicon la memoria unificada debe cubrir pesos más KV cache y activaciones. El autor reporta funcionamiento en un M5 Pro de 64 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (el caso validado es M5 Pro de 64 GB). No hay datos de despliegue en GPU NVIDIA o AMD para este formato MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no aplica a RTX 4090 u otras GPU de consumo con CUDA, ya que el formato es MLX.
- Opciones de despliegue: Splash 1.9.0 (backend de referencia, resuelve el draft DFlash2 automáticamente) y omlx 0.8.7 (configurando `external_engine: "splash"` e `integrations.splash_path`).
- Latencia y throughput: 57,0 tok/s en prosa y 54,6 tok/s en código en decodificación; ~640 tok/s en prefill; TTFT de 0,15-0,34 s con 1K en caliente (M5 Pro 64 GB).
- Nota de configuración: el chat template usa por defecto esfuerzo xhigh, por lo que se recomienda `--max-tokens 4000` para respuestas completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit (este) | 30B denso | 1M tokens | Imagen, vídeo, PDF | Apache 2.0 | MLX 4-bit en Apple Silicon |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B denso | 1M tokens | Imagen, vídeo, PDF | Apache 2.0 | BF16 (12 shards) |
| MoE 35B-A3B citado por el autor | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |
| Otras cuantizaciones MLX del mismo base (oQ4e, QAD-Q4, oQ8e, NVFP4) | 30B denso | 1M tokens | Imagen, vídeo, PDF | Apache 2.0 | MLX, varios formatos |
| Escalera GGUF AtomicChat (Q8_0 a IQ2_XXS) | 30B denso | 1M tokens | Imagen, vídeo, PDF | Apache 2.0 | GGUF, con datos de KLD/PPL |

El rendimiento comparativo entre estas variantes se limita a los datos de decodificación y prefill del MoE 35B-A3B en la misma máquina; no hay cifras de calidad (KLD/PPL) publicadas en la información disponible para esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; la abliteración elimina mecanismos de rechazo, lo que puede aumentar la probabilidad de contenido sensible o inapropiado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en contexto largo.
- Limitaciones de contexto e idioma: el soporte multilingüe se limita a inglés y portugués; no hay datos de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza "uncensored/abliterated" traslada al desplegador la responsabilidad sobre el contenido generado y su conformidad regulatoria.
- Caveat de producción: el bug de BOS duplicado con `add_special_tokens=False` es un problema conocido de mlx-vlm (PR #3026); conviene verificarlo si se usa mlx-vlm directamente en lugar de Splash.
- El formato MLX restringe el despliegue a Apple Silicon; no es directamente ejecutable en CUDA.
- El chat template usa esfuerzo xhigh por defecto, lo que incrementa el consumo de tokens; sin `--max-tokens` suficiente las respuestas pueden truncarse.
- La cuantización 4-bit RTN puede degradar ligeramente la calidad frente al BF16; el autor solo valida la sonda de rechazo y la recuperación a 16K, no benchmarks exhaustivos.

## Enlaces

- Hugging Face: https://huggingface.co/yuri-rod/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Espejo en mlx-community: https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Draft DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Otros quants MLX del mismo base: vanch007 (oQ4e), jongstra (QAD-Q4), pastashrimps (oQ8e), melkorvp (NVFP4) — referenciados en la model card sin URL directa
- Escalera GGUF AtomicChat (resultados en `results.json`): referenciada en la model card sin URL directa
- Ficheros de la model card: CONVERSION.md, BENCHMARKS.md y VALIDATION.md en el repositorio de Hugging Face
