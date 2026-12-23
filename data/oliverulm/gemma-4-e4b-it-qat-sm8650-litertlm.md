# OliverUlm/gemma-4-E4B-it-qat-sm8650-litertlm

## Resumen

Gemma 4 E4B it (QAT) para la NPU Snapdragon 8 Gen 3 es una compilación *ahead of time* del checkpoint cuantizado de Google `google/gemma-4-E4B-it-qat-mobile-transformers`, empaquetada en formato LiteRT-LM (`.litertlm`, 3,38 GB) por el usuario OliverUlm. El objetivo es ejecutar el modelo de forma íntegra en la NPU Hexagon v75 del SoC Qualcomm SM8650 (Snapdragon 8 Gen 3), sin depender de la GPU ni de la CPU para el cálculo principal.

El modelo es de tipo texto a texto, con una ventana de contexto de 4096 tokens procesados en bloques de 128, y conserva los pesos QAT de Google (atención y MLP a 4 bits por canal, proyecciones y puertas por capa a 8 bits, embeddings a 2 bits) mientras que las activaciones intermedias se han calibrado a 16 bits enteros sobre 28 prompts sintéticos en alemán. Es relevante porque demuestra un flujo completo de despliegue en NPU móvil para un modelo de la familia Gemma 4 con cuantización consciente del entrenamiento, algo poco habitual fuera de los SDK oficiales.

Se trata de un build no oficial, no afiliado ni respaldado por Google ni Qualcomm, y solo funciona en el chip SM8650; otras generaciones Snapdragon requieren su propia compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint QAT mobile); detalles internos no disponibles |
| Parametros totales | No disponible (la nomenclatura "E4B" sugiere ~4B efectivos, dato no confirmado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (entrada procesada en bloques de 128 tokens) |
| Tipos de cuantizacion | Pesos: atención y MLP 4 bits por canal, puertas y proyecciones por capa 8 bits, embeddings 2 bits, `per_layer_model_projection` redondeado a 8 bits. Entradas/salidas de capas lineales: 8 bits. Intermedios (atención, normalización, sumas, KV cache): 16 bits enteros |
| Idiomas soportados | No disponibles (calibrado solo con texto en alemán; el autor indica que otros idiomas deberían funcionar pero no se han probado) |
| Licencia | Apache 2.0 (Gemma 4, según Google); las partes compiladas usan Qualcomm AI Runtime SDK con sus propios términos |
| Formato de pesos | LiteRT-LM (`.litertlm`), compilado para NPU Hexagon v75 / QNN |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna más allá de tratarse de un transformer de la familia Gemma 4 en su variante "E4B it" con cuantización consciente del entrenamiento (QAT). No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni si emplea mecanismos híbridos o atención lineal. Tampoco se detallan los datos de entrenamiento originales de Google (número de tokens, composición del corpus, uso de RLHF/DPO), ya que esta ficha solo describe la conversión y compilación.

La innovación técnica de este build es el pipeline de cuantización y compilación: se parte de los pesos QAT de Google sin modificarlos, se añaden rangos de 8 bits para entradas y salidas de capas lineales (los que Google entrenó), y se calibran a 16 bits enteros las operaciones intermedias que Google no cubre (atención, normalización, sumas y KV cache) usando 28 prompts sintéticos en alemán, unos 52.000 tokens en total. La compilación se realizó con QAIRT 2.53.0.261127 y LiteRT Qualcomm SDK 2.5.0, y se probó con LiteRT 2.5.0 y LiteRT-LM 0.21 en un Galaxy S24 Ultra. El archivo incluye dos ajustes preconfigurados: `enable_npu_non_greedy_sampling: true` (para que temperatura y top-k/top-p funcionen en la NPU) y `use_hw_ple_for_npu: false` (porque LiteRT-LM 0.21 no soporta tablas de 2 bits en su lookup de per-layer embeddings).

## Capacidades

- Generación de texto en modo conversacional (variante `it`, instruction-tuned).
- Procesamiento de prompts largos dentro de la ventana de 4096 tokens, con entrada troceada en bloques de 128 tokens.
- Muestreo no greedy en NPU (temperatura, top-k, top-p) gracias al ajuste `enable_npu_non_greedy_sampling`.
- Ejecución exclusiva en NPU Hexagon v75 del Snapdragon 8 Gen 3, sin uso de GPU ni CPU para el cálculo principal.
- Entrada solo de texto: no admite imagen ni audio.
- Capacidades multilingües: no verificadas; la calibración se hizo solo en alemán.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Asistente de texto en aplicaciones Android para Galaxy S24 Ultra y otros dispositivos con Snapdragon 8 Gen 3: el modelo se carga con LiteRT-LM y el backend NPU, ofreciendo generación local sin conexión a la nube y con una latencia de primer token de 0,31-0,33 s tras procesar el prompt.
- Chatbot embebido con privacidad de datos: al ejecutarse íntegramente en la NPU del dispositivo, las conversaciones no salen del terminal, lo que encaja en escenarios regulados (salud, banca, administración) donde no se puede enviar texto a servidores externos.
- Autocompletado y redacción asistida en aplicaciones de notas o correo: la ventana de 4096 tokens permite mantener el contexto de un hilo de correo o un documento corto, y el throughput de 10,8-11,3 tokens/s es suficiente para sugerencias interactivas.
- Resumen de documentos cortos en local: con prompts de hasta ~5.250 caracteres procesados en 2,2-2,3 s, el modelo puede resumir artículos, informes o transcripciones sin salir del dispositivo.
- Clasificación y extracción de información en pipelines móviles: el modelo puede etiquetar textos o extraer campos estructurados en una app Android, aprovechando la NPU para no competir con la CPU en tareas de interfaz.
- Prototipado de investigación en eficiencia de inferencia en NPU: el repositorio sirve como referencia reproducible de cuantización QAT + calibración de intermedios a 16 bits para Qualcomm Hexagon, útil para equipos que quieran replicar el flujo en otros modelos o chips.
- Generación de texto en alemán en entornos sin conectividad: al estar calibrado con prompts en alemán, es el idioma con mayor probabilidad de comportamiento fiable en este build, aunque el autor no ha publicado evaluaciones formales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente "No benchmark scores" y que las únicas comprobaciones realizadas fueron la comparación de pesos y rangos entrenados con el checkpoint de Google y un pequeño conjunto de preguntas en alemán.

Los únicos datos de rendimiento medidos son de velocidad, en un Galaxy S24 Ultra con NPU únicamente:

| Metrica | Valor |
|---|---|
| Procesamiento de prompt (~5.250 caracteres) | 2,2-2,3 s |
| Time to first token tras el prompt | 0,31-0,33 s |
| Velocidad de generación | 10,8-11,3 tokens/s |

## Requisitos de hardware

- Hardware obligatorio: SoC Qualcomm Snapdragon 8 Gen 3 (SM8650) con NPU Hexagon v75. El modelo no funciona en otras generaciones Snapdragon ni en GPU o CPU genéricas.
- VRAM/RAM: el archivo pesa 3,38 GB; se requiere espacio equivalente en almacenamiento y memoria del dispositivo para cargarlo. No se especifica el consumo exacto de RAM en ejecución.
- GPU: no aplica; la inferencia se ejecuta en la NPU. No hay soporte documentado para A100, H100, RTX 4090 ni otras GPU de escritorio.
- Dependencias de software: LiteRT 2.5.0 y LiteRT-LM 0.21 (probados), más la librería de despacho Qualcomm de LiteRT y las librerías QNN runtime versión 2.53 o superior, que no se incluyen en el repositorio y deben obtenerse de Google y Qualcomm.
- Opciones de despliegue: LiteRT-LM con backend NPU. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,2-2,3 s para procesar un prompt de ~5.250 caracteres, 0,31-0,33 s hasta el primer token y 10,8-11,3 tokens/s de generación en Galaxy S24 Ultra.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos ni datos de benchmarks que permitan establecer una comparación cuantitativa con alternativas de la misma categoría (otros builds de Gemma 4 para móvil, modelos de ~4B en NPU o checkpoints QAT de Google).

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (MMLU, HumanEval, GSM8K u otros) en este build.
- Calibración solo en alemán: los rangos de 16 bits para operaciones intermedias se obtuvieron con 28 prompts sintéticos en alemán (~52.000 tokens); otros idiomas deberían funcionar pero no se han probado, lo que puede degradar la precisión en castellano u otros idiomas.
- Sin MTP ni decodificación especulativa: no se aprovechan técnicas de aceleración por predicción múltiple de tokens.
- Entrada solo de texto: no admite imagen ni audio.
- Contexto limitado a 4096 tokens, procesado en bloques de 128, lo que restringe conversaciones y documentos largos.
- Dependencia estricta de hardware: solo funciona en Snapdragon 8 Gen 3 (SM8650); otras generaciones requieren compilaciones propias.
- Dependencias externas no incluidas: las librerías QNN runtime (2.53+) y el despacho Qualcomm de LiteRT deben obtenerse por separado y tienen sus propios términos de licencia.
- Build no oficial: no está afiliado ni respaldado por Google ni Qualcomm; el soporte y las garantías son limitados.
- Licencia: el modelo base Gemma 4 se distribuye bajo Apache 2.0 según Google, pero el software de Qualcomm usado en la compilación tiene términos propios que deben revisarse antes de uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como cualquier modelo de ~4B, es esperable un riesgo no despreciable en tareas factuales, aunque no hay datos específicos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OliverUlm/gemma-4-E4B-it-qat-sm8650-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-mobile-transformers
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
