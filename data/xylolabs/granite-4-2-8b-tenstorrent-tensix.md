# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix

## Resumen

Xylolabs/granite-4.2-8b-Tenstorrent-Tensix es una versión cuantizada del modelo ibm-granite/granite-4.2-8b, publicada por Xylolabs y optimizada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales de Granite 4.2 8B se han convertido a formatos de bloque en coma flotante (block floating point, BFP) propios de la arquitectura Tensix, concretamente bfloat4_b y bfloat8_b, manteniendo el resto de tensores en bf16.

El problema que resuelve es la brecha entre un modelo de lenguaje de 8.000 millones de parámetros y el hardware NPU de Tenstorrent, que no ejecuta directamente los formatos estándar de Hugging Face. Al ofrecer dos carpetas separadas (bfp4 y bfp8) con los pesos ya empaquetados y scripts de verificación, el autor facilita la puesta en marcha del modelo en entornos tt-metal/ttnn sin necesidad de reconvertir pesos manualmente. Es relevante ahora porque el ecosistema Tenstorrent está creciendo como alternativa a GPU y este tipo de artefactos de cuantización específicos de hardware son escasos.

La ficha describe, por tanto, un modelo base Granite 4.2 8B con licencia Apache 2.0, soporte para 12 idiomas y una ventana de contexto que no se detalla en la información proporcionada. El repositorio ocupa 33,5 GB e incluye tanto los pesos cuantizados como los scripts de empaquetado y verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de ibm-granite/granite-4.2-8b); no se detalla en la información proporcionada |
| Parametros totales | 8.000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) para atención y MLP; resto en bf16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con metadatos de cuantización en quant4.json e índice de shards) |

## Arquitectura y entrenamiento

El modelo base es ibm-granite/granite-4.2-8b, un transformer decoder-only de 8.000 millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esos datos deben consultarse en la model card del modelo base de IBM.

La contribución de Xylolabs es un proceso de cuantización post-entrenamiento (PTQ) orientado a hardware Tensix. Se aplica block floating point con dos precisiones: BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre las capas de atención y MLP, dejando el resto de tensores en bf16. El repositorio incluye los scripts pack_tensix.py y verify_grid.py, que permiten empaquetar las matrices y verificar la ida y vuelta de valores contra la representación en torch. La calidad de la cuantización se mide con divergencia KL respecto a BF16 sobre 16.216 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

## Capacidades

- Generación de texto en 12 idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino).
- Razonamiento general y respuesta a instrucciones, heredados del modelo base Granite 4.2 8B.
- Generación de código y matemáticas, según las capacidades del modelo base (no verificadas en la información proporcionada).
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para esta versión cuantizada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información proporcionada.
- Ejecución nativa en NPUs Tenstorrent Tensix mediante ttnn (layout TILE, memoria DRAM).
- Dos niveles de precisión seleccionables (BFP4 y BFP8) con distinto compromiso entre tamaño y fidelidad.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Un equipo con una NPU Tensix puede cargar la carpeta bfp8 o bfp4 y ejecutar inferencia de un modelo de 8B sin GPU, usando ttnn.as_tensor con dtype bfloat8_b o bfloat4_b y layout TILE.
- Evaluación de calidad de cuantización: el repositorio incluye BENCHMARKS.md con divergencia KL frente a BF16, lo que permite a un investigador medir la degradación antes de adoptar BFP4 o BFP8 en producción.
- Prototipado de pipelines de generación de texto en entornos de bajo consumo: la carpeta BFP4 ocupa 6,127 GB empaquetados, lo que reduce los requisitos de memoria frente a los 10,112 GB de BFP8 y los ~16 GB de BF16.
- Integración en entornos multilingües: al cubrir 12 idiomas, sirve para aplicaciones de atención al cliente o generación de contenido en mercados europeos y asiáticos, siempre que el modelo base rinda adecuadamente en esos idiomas.
- Investigación en formatos block floating point: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y validar la representación, útil para estudiar el impacto de BFP en modelos transformer.
- Validación de portabilidad de modelos IBM Granite a aceleradores alternativos: sirve como referencia para equipos que quieran migrar otros modelos Granite a Tenstorrent.

## Benchmarks y rendimiento

La model card proporciona únicamente métricas de fidelidad de cuantización (divergencia KL media frente a BF16), no benchmarks de tareas:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| Xylolabs BFP4 | 6,127 | 0,13995 |
| Xylolabs BFP8 | 10,112 | 0,00487 |

La KL se calcula sobre 16.216 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM equivalente: la carpeta BFP4 ocupa 6,127 GB empaquetados y la BFP8 10,112 GB; el repositorio completo son 33,5 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, con la pila tt-metal/ttnn y tt-forge. No está pensado para GPU convencional, aunque los pesos en safetensors pueden cargarse con transformers en bfloat16 para inspección.
- GPU consumer: no aplica como destino principal; el modelo está cuantizado para Tensix, no para CUDA. La carga en GPU solo tendría sentido como verificación en bf16.
- Opciones de despliegue: ttnn (open_device, as_tensor con bfloat4_b/bfloat8_b, TILE_LAYOUT, DRAM_MEMORY_CONFIG), scripts pack_tensix.py y verify_grid.py, y transformers para carga de referencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-Tenstorrent-Tensix | 8B | no disponible | Apache 2.0 | Hugging Face | Cuantizado BFP4/BFP8 para Tensix |
| ibm-granite/granite-4.2-8b | 8B | no disponible | Apache 2.0 | Hugging Face | Modelo base en BF16 |
| Otras cuantizaciones de Granite 4.2 8B (GGUF, GPTQ) | 8B | no disponible | Apache 2.0 | Hugging Face | Orientadas a CPU/GPU, no a Tensix |

La información proporcionada no incluye datos de rendimiento de tareas que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un artefacto de cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base ibm-granite/granite-4.2-8b.
- La cuantización BFP4 introduce una divergencia KL media de 0,13995 frente a BF16, considerablemente mayor que la de BFP8 (0,00487); puede degradar la calidad en tareas sensibles.
- La evaluación de fidelidad solo cubre inglés y coreano; el comportamiento en los otros 10 idiomas no está verificado.
- El destino es hardware Tenstorrent Tensix; no es directamente ejecutable en GPU o CPU sin reconversión.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas para esta versión.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE por los cambios introducidos por Xylolabs.
- No se dispone de información sobre tool calling, agentes ni modo de razonamiento para esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face
