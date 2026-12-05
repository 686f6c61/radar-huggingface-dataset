# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP es una cuantización del modelo microsoft/Phi-4-mini-reasoning (4.450.618.368 parámetros) realizada por Xylolabs, orientada específicamente a la ejecución sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. No se trata de un modelo nuevo, sino de una redistribución de pesos con precisión reducida en formato block floating point (BFP4 y BFP8) que aprovecha las capacidades nativas de las unidades Tensix para operar con tipos de dato de 4 y 8 bits por bloque.

El modelo base es un transformer denso de la familia Phi-4-mini de Microsoft, especializado en razonamiento multi-paso mediante cadenas de pensamiento. La cuantización de Xylolabs aplica bfloat4_b a las capas MLP y bfloat8_b a las capas de atención, manteniendo el resto de tensores en bf16, lo que reduce el tamaño empaquetado de 7,67 GB (BF16) a 3,444 GB con una divergencia KL media de 1,162884 frente al modelo original.

Es relevante para desarrolladores que despliegan modelos en hardware Tenstorrent (Grayskull, Wormhole, Blackhole) y necesitan pesos ya empaquetados en el layout de tiles que espera la librería ttnn, evitando el paso de conversión manual. El repositorio incluye scripts de empaquetado y verificación, y la licencia MIT del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Phi-4-mini-reasoning) |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); block floating point |
| Idiomas soportados | en (ingles; la evaluacion KL incluye tambien texto en coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors con layout Tensix (ttnn TILE_LAYOUT), empaquetado en carpeta bfp4/ |

## Arquitectura y entrenamiento

El modelo base Phi-4-mini-reasoning es un transformer denso de 4.450 millones de parámetros entrenado por Microsoft con énfasis en razonamiento. Esta versión no reentrena el modelo: aplica una cuantización post-entrenamiento mediante el pipeline tensix-bfp-gptq de Xylolabs, que convierte los pesos a formatos block floating point compatibles con las unidades Tensix de Tenstorrent. Concretamente, las proyecciones MLP (up_proj, down_proj, gate_proj) se almacenan en bfloat4_b, las proyecciones de atención en bfloat8_b y el resto de parámetros (embeddings, normalizaciones, cabezal de salida) permanecen en bf16.

La innovación técnica reside en el uso de block floating point: cada bloque de valores comparte un exponente, lo que permite representar mantisas de 4 u 8 bits con un rango dinámico mayor que la cuantización entera equivalente. El repositorio incluye los scripts `pack_tensix.py` y `verify_grid.py` (Apache-2.0, de Xylolabs) que empaquetan las matrices en tiles y verifican la ida y vuelta de valores contra la representación en torch. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredado del modelo base Phi-4-mini-reasoning, que emplea cadenas de pensamiento (etiquetas think) antes de responder.
- Razonamiento matemático y resolución de problemas estructurados, capacidad principal del modelo base.
- Generación de código y explicación de fragmentos de código, como parte de las capacidades del transformer subyacente.
- Ejecución sobre NPU Tenstorrent Tensix con tipos nativos bfloat4_b y bfloat8_b mediante ttnn.
- Compatibilidad con el ecosistema transformers para carga y generación en CPU/GPU (cargando la carpeta bfp4/ con dtype bfloat16).
- Soporte de plantilla de chat mediante `apply_chat_template` del tokenizador.
- Capacidades multilingües limitadas: el modelo declara únicamente inglés; la evaluación KL incluye coreano pero no se declara soporte oficial.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo agente en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp4/ directamente en una NPU Grayskull, Wormhole o Blackhole mediante ttnn, evitando la conversión manual de pesos y aprovechando los tipos bfloat4_b y bfloat8_b nativos de Tensix.
- Inferencia de razonamiento en el borde: ejecutar tareas de razonamiento matemático o lógico en un acelerador de bajo consumo, con un footprint de 3,444 GB empaquetado frente a los 7,67 GB en BF16.
- Prototipado de pipelines de cuantización: usar los scripts pack_tensix.py y verify_grid.py como referencia para cuantizar otros modelos de la familia Phi-4 con el pipeline tensix-bfp-gptq.
- Evaluación de degradación por cuantización: comparar la salida del modelo bfp4 con la del BF16 original usando la métrica KL publicada (1,162884) para decidir si la pérdida de calidad es aceptable en una aplicación concreta.
- Generación de texto asistida en inglés: responder preguntas, resumir o redactar en inglés con un modelo de 4,45B parámetros que cabe en memoria de un acelerador Tensix de gama media.
- Investigación en eficiencia de hardware: medir throughput y latencia de un transformer de 4,45B en NPU Tensix frente a GPU, usando esta ficha como configuración de referencia reproducible.
- Educación y experimentación: entorno de bajo coste para estudiar cómo afecta la cuantización block floating point a distintas capas (MLP frente a atención) en un modelo de razonamiento.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Solo se reporta la divergencia KL frente al modelo BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4/ (MLP bfloat4_b, atencion bfloat8_b, resto bf16) | 3,444 | 1,162884 |
| BF16 (microsoft/Phi-4-mini-reasoning) | 7,67 | 0 |
| Q4_K_M (llama.cpp) | 2,486 | 1,147011 |

La divergencia KL se calcula sobre 16.192 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el formato empaquetado ocupa 3,444 GB; para inferencia en GPU con transformers se recomienda cargar en bfloat16, lo que requiere aproximadamente 9 GB de VRAM (4,45B parámetros × 2 bytes) más overhead de activaciones y caché KV.
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (Grayskull, Wormhole, Blackhole) mediante ttnn y tt-metal.
- GPU consumer: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) cargando en bf16; en GPUs de 8 GB sería necesario cuantizar a 4 bits con otra herramienta, ya que este repositorio está empaquetado para Tensix.
- Opciones de despliegue: ttnn/tt-metal (nativo), transformers con device_map="auto", y potencialmente llama.cpp si se reconvierten los pesos (el autor compara con Q4_K_M pero no distribuye ese formato).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP (este) | 4,45B | no disponible | BFP4/BFP8 Tensix | MIT | Hugging Face, 203 descargas |
| microsoft/Phi-4-mini-reasoning (base) | 4,45B | no disponible | BF16 safetensors | MIT | Hugging Face |
| Q4_K_M de Phi-4-mini-reasoning (llama.cpp) | 4,45B | no disponible | GGUF 4 bits | MIT | Requiere conversion propia |
| Phi-4-mini (instruct, no reasoning) | 3,8B | 128K (segun documentacion de Microsoft) | BF16 | MIT | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de otros fabricantes. El dato diferencial de esta ficha es el formato Tensix y el KL publicado, no una mejora de capacidad.

## Limitaciones y advertencias

- Modelo especializado en inglés: el tag de idioma declara solo "en"; el uso en castellano no está validado y probablemente degrade la calidad.
- Degradación por cuantización: la KL media de 1,162884 frente a BF16 indica una divergencia no trivial; en tareas de razonamiento sensible puede traducirse en errores adicionales.
- Riesgo de alucinación: inherente al modelo base; la cuantización puede amplificarlo en pasos intermedios de la cadena de pensamiento.
- Dependencia de hardware: los pesos están empaquetados en layout Tensix; cargarlos en GPU requiere el flujo de transformers indicado, y el rendimiento óptimo solo se obtiene en NPU Tenstorrent.
- Sin soporte documentado de tool calling, agentes o multimodalidad en la información proporcionada.
- Licencia MIT heredada del modelo base; los scripts pack_tensix.py y verify_grid.py son Apache-2.0, lo que conviene revisar si se redistribuyen.
- Contexto no documentado en esta ficha: verificar la longitud de contexto del modelo base antes de usarlo en conversaciones largas.
- Repositorio con 0 likes y 203 descargas: ecosistema pequeño, menor probabilidad de soporte comunitario ante problemas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
