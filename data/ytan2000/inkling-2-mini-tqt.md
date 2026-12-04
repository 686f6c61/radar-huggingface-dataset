# YTan2000/Inkling-2-Mini-TQT

## Resumen

Inkling-2-Mini-TQT es una cuantización del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) con 25.838.258.688 parámetros totales. La publica el usuario YTan2000 bajo licencia Apache-2.0 y utiliza TQT (trellis-coded quantization), un formato de 4 y 3 bits diseñado específicamente para los expertos enrutados del modelo. El objetivo declarado es hacer viable el modelo en GPUs de consumo de 16 y 24 GB, además del DGX Spark, donde el checkpoint original en BF16 no cabría.

Cada archivo del repositorio es un overlay: contiene los expertos enrutados en TQT junto con copias en 8 bits (Q8_0) del embedding, la cabeza LM y las proyecciones de atención, y el resto de tensores se leen del checkpoint oficial. Esto reduce el peso de los expertos a entre 12,81 y 14,08 GB según la variante, frente a los 39,9 GB del repositorio completo.

Su relevancia práctica es doble: por un lado, permite ejecutar un MoE de casi 26.000 millones de parámetros en tarjetas de 16 GB con velocidades de decodificación de 43 a 73 tokens por segundo; por otro, introduce un formato de cuantización nuevo (tipos GGUF 306 y 308) que requiere un runtime específico, tqLLM 1.8.0 o superior, y no es compatible con llama.cpp, vLLM ni Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según etiqueta `moe`; detalles de capas y configuración no disponibles |
| Parámetros totales | 25.838.258.688 |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo del autor) |
| Tipos de cuantización | TQT 4 bits, TQT mixto 4/3 bits, TQT con atención también en TQT; Q8_0 para embedding, LM head y proyecciones de atención |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF con tipos TQT 306/308 (overlay parcial sobre el checkpoint oficial) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con arquitectura de mezcla de expertos, a juzgar por la etiqueta `moe` y por el hecho de que la cuantización se aplica exclusivamente a los expertos enrutados. No se dispone de información sobre el número de capas, la dimensión oculta, el número de expertos por capa ni la estrategia de enrutamiento. Tampoco hay datos publicados sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica relevante de esta ficha es el propio formato TQT: una cuantización con codificación de trellis aplicada a los expertos, con dos niveles de precisión (4 bits en todas las capas o mezcla de 4 y 3 bits). El autor reporta métricas de fidelidad frente a las salidas BF16 del modelo oficial sobre 16 textos reservados y 8.768 posiciones: divergencia KL de 0,0064 y 96,9 % de coincidencia en el token top-1 para la variante de 4 bits; 0,0093 y 96,2 % para la de 16 GB; y 0,0113 y 96,2 % para la variante densa. Como referencia, la propia diferencia entre BF16 y atención en F32 del modelo oficial es de KLD 0,0024 y 98,2 % de top-1.

## Capacidades

- Generación de texto autoregresiva y razonamiento de propósito general, heredados del modelo base.
- Capacidad de mezcla de expertos: activa solo un subconjunto de parámetros por token, lo que explica el rendimiento en GPUs pequeñas.
- Conversación multi-turno con plantilla Jinja (`--jinja` en tqserve).
- Servido mediante API compatible con OpenAI a través del runtime tqserve.
- Decodificación especulativa opcional con el drafter DFlash2 de incoai, que según el autor produce salidas idénticas a la decodificación plana.
- Soporte de contexto de hasta 32.768 tokens en la configuración de ejemplo.
- Capacidades específicas del modelo base (código, matemáticas, tool calling, multilingüismo) no documentadas en la información disponible.

## Casos de uso

- Despliegue local en GPU de 16 GB: con la variante `tqt-16gb-dense` y `--exact off` se obtienen 73,2 tok/s a contexto de 1K en una RTX 5060 Ti, suficiente para asistentes interactivos en estación de trabajo sin depender de la nube.
- Servicio de chat con API OpenAI-compatible: tqserve expone el modelo con plantilla Jinja y permite integrarlo como backend en aplicaciones existentes que ya consumen la API de OpenAI, sin cambiar el código cliente.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir o extraer información de contratos, informes o transcripciones de varias decenas de páginas en una sola pasada.
- Generación de código asistida en local: el drafter DFlash2 alcanza 117,2 tok/s en carga de código sobre RTX 5060 Ti, lo que hace viable un autocompletado de baja latencia en el editor sin enviar el código a terceros.
- Traducción por lotes: con 100,6 tok/s medidos en carga de traducción y el drafter activado, se pueden procesar colas de documentos en hardware de consumo.
- Investigación en eficiencia de modelos: el formato TQT y sus métricas de KLD frente a BF16 lo convierten en un banco de pruebas para estudiar el impacto de cuantizaciones agresivas en modelos MoE.
- Prototipado en DGX Spark: la variante de 4 bits corre a 38,0 tok/s a 1K de contexto en GB10, útil para desarrollo en dispositivos compactos con memoria unificada.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Sí aporta métricas de fidelidad de la cuantización y de velocidad de decodificación.

| Archivo | Tamaño | KLD vs BF16 | Top-1 igual | GPU objetivo |
|---|---|---|---|---|
| `tqt-4bit` | 14,08 GB | 0,0064 | 96,9 % | 24 GB, DGX Spark |
| `tqt-16gb` | 13,06 GB | 0,0093 | 96,2 % | 16 GB |
| `tqt-16gb-dense` | 12,81 GB | 0,0113 | 96,2 % | 16 GB |

Velocidad de decodificación (tok/s, una petición, greedy, sin drafter, contexto 1K / 8K / 32K):

| GPU | Archivo | Exacto | `--exact off` |
|---|---|---|---|
| RTX 5060 Ti 16 GB | `tqt-16gb-dense` | 71,3 / 56,4 / 43,3 | 73,2 / 69,4 / 55,0 |
| RTX 5060 Ti 16 GB | `tqt-16gb` | 58,9 / 38,4 / 31,0 | 71,0 / 63,4 / 50,1 |
| RTX 5060 Ti 16 GB | `tqt-4bit` | 54,0 / 27,2 / 24,6 | 68,9 / 48,3 / 38,0 |
| DGX Spark (GB10) | `tqt-4bit` | 38,0 / 36,6 / 32,1 | 44,9 / 42,7 / 36,6 |

Con el drafter DFlash2 en RTX 5060 Ti 16 GB, `tqt-16gb-dense` y `--exact off`, sobre 300 tokens: chat 121,9 tok/s, código 117,2 tok/s, traducción 100,6 tok/s.

## Requisitos de hardware

- VRAM: los expertos ocupan entre 12,81 y 14,08 GB; hay que sumar el embedding, la cabeza LM, las proyecciones de atención en Q8_0 y la caché KV para 32.768 tokens, por lo que 16 GB es el mínimo realista y 24 GB el objetivo cómodo.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida por el autor), tarjetas de 24 GB y DGX Spark con GB10. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en modelos de 16 GB y superiores, siempre con el archivo adecuado al tamaño de memoria.
- Despliegue: exclusivamente tqLLM 1.8.0 o superior, con la imagen Docker `ytan2000/tqllm:1.9.2` (la 1.9.0 mantiene más expertos residentes en tarjetas de 16 GB). No es compatible con llama.cpp, vLLM, TGI ni Ollama, que no leen los tipos GGUF 306/308.
- Latencia y throughput: ver tabla de la sección anterior; el modo `--exact off` (atención y cabeza LM en 8 bits) es entre un 5 y un 60 % más rápido según contexto y archivo.
- Almacenamiento: el checkpoint oficial completo más el overlay suman aproximadamente 54 GB en disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-TQT | 25,84 B (MoE) | 32.768 | GGUF TQT (overlay) | Apache-2.0 | Hugging Face, runtime tqLLM |
| thinkingmachines/Inkling-2-Mini (BF16) | 25,84 B (MoE) | no disponible | safetensors | Apache-2.0 | Hugging Face |
| Modelos MoE de ~25-30 B en GGUF estándar | no disponible | no disponible | GGUF Q4/Q5 | variable | llama.cpp, Ollama |

No se dispone de datos de benchmarks que permitan comparar la calidad de Inkling-2-Mini-TQT con alternativas de la misma categoría. La comparación relevante es frente al propio modelo base: la cuantización TQT preserva el 96,2-96,9 % del token top-1 con una divergencia KL de 0,0064-0,0113.

## Limitaciones y advertencias

- Dependencia total del runtime tqLLM: el modelo no funciona en ningún otro motor de inferencia, lo que limita la portabilidad y ata el despliegue al mantenimiento de un proyecto único.
- El overlay requiere descargar además el checkpoint oficial completo; no es un modelo autónomo.
- La variante `tqt-16gb-dense` es la más rápida pero también la de mayor divergencia (KLD 0,0113), casi cinco veces la del modelo oficial frente a su propia referencia en F32.
- Los datos de velocidad proceden de un único entorno (RTX 5060 Ti y DGX Spark) y de la versión 1.8.0 del runtime; no hay mediciones independientes.
- No hay información sobre sesgos, tasas de alucinación ni rendimiento multilingüe del modelo base en la documentación disponible.
- El autor de la cuantización es un tercero (Scoobylolo) distinto del desarrollador del modelo base, sin que se documente un proceso de validación externo.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime por separado.
- El repositorio tiene 645 descargas y 1 like, por lo que la validación comunitaria es todavía muy escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YTan2000/Inkling-2-Mini-TQT
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime tqLLM: https://github.com/turbo-tan/tqllm
- Imagen Docker del runtime: `ytan2000/tqllm:1.9.2`
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
