# ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-nf4-onw

## Resumen

Nemotron-Labs Cascade-3 30B-A3B-nf4-onw es una conversión del modelo NVIDIA Nemotron-Labs Cascade-3 30B-A3B, realizada por el usuario ryugyosoft para su ejecución en NPUs de Intel mediante la aplicación onw. El modelo original es un MoE híbrido de arquitectura Nemotron-H que combina capas Mamba-2 (23 capas), capas MoE (23 capas con 128 expertos, 6 activos más un experto compartido) y capas de atención (6 capas), con 30 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token.

La versión publicada aplica cuantización NF4 a los pesos no pertenecientes a expertos (los expertos usan INT4) y está empaquetada en un formato propietario orientado a OpenVINO para NPU de Intel, exclusivamente para Lunar Lake y generaciones posteriores (NPU 5010 en adelante; no funciona en NPU 3720). El modelo soporta japonés e inglés, razonamiento con modo de pensamiento y llamada a herramientas, y se distribuye bajo licencia OpenMDW 1.1.

Su relevancia radica en que demuestra la viabilidad de ejecutar un MoE híbrido de 30B en hardware de consumo con NPU integrada, usando técnicas de cuantización con rotación Hadamard y corrección GPTQ para preservar la calidad (KL de aproximadamente 0,076 frente a Q8_0 de llama.cpp), y con capacidad de streaming de expertos desde SSD cuando la memoria es insuficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida: 23 capas Mamba-2, 23 capas MoE y 6 capas de atención |
| Parametros totales | 30B (30 000 millones) |
| Parametros activos | Aproximadamente 3B por token (MoE con 128 expertos, 6 activos más 1 compartido) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (pesos no expertos), INT4 (expertos), INT8 (proyecciones de salida de Mamba y proyecciones de atención) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | OpenMDW License Agreement, version 1.1 |
| Formato de pesos | Formato onw propietario: `experts.bin`, `shared.bin`, grafos OpenVINO XML (`seg*.xml`) y `engine.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido Nemotron-H que sustituye la mayoría de capas de atención por capas Mamba-2 (modelo de espacio de estados) y capas de mezcla de expertos. La configuración concreta es de 23 capas Mamba-2, 23 capas MoE con 128 expertos enrutados (6 seleccionados por token más un experto compartido) y 6 capas de atención. Esta combinación reduce el coste computacional y de memoria frente a un transformer denso equivalente, manteniendo capacidad de modelado de secuencias largas mediante el estado recurrente de Mamba.

La conversión realizada por ryugyosoft aplica una cuantización específica: los expertos enrutados, el experto compartido y las proyecciones de entrada de las capas Mamba se rotan con una transformada de Hadamard de 64 elementos antes de cuantizarse a 4 bits por canal (INT4 para expertos, NF4 para el resto), con corrección del error de cuantización mediante GPTQ. Sin la rotación, la divergencia KL frente a la referencia sería de 0,17-0,20; con ella se reduce a aproximadamente 0,076 frente a Q8_0 de llama.cpp. Las proyecciones de salida de las capas Mamba (más sensibles a la cuantización) y las proyecciones de atención se mantienen en INT8 con escalas de 128 elementos.

La ejecución en NPU se realiza convirtiendo cada capa en un grafo de OpenVINO; los expertos se pasan como entradas en tiempo de ejecución para mantener una única copia de sus pesos en memoria. Los prompts se procesan en bloques de 128 tokens, combinando NPU y CPU (AVX-VNNI de 8 bits) de forma dinámica según la carga de cada experto. Si la memoria es insuficiente, los expertos se leen desde SSD bajo demanda. No se dispone de información sobre el dataset de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo original en la información proporcionada.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Razonamiento con modo de pensamiento (etiquetas think), recomendado por el autor para el uso de herramientas.
- Llamada a herramientas (tool calling / function calling).
- Razonamiento multi-paso y uso como agente, según las capacidades declaradas del modelo base.
- Procesamiento de prompts largos mediante bloques de 128 tokens con estado recurrente Mamba-2.
- Exposición como API compatible con OpenAI a través de la aplicación onw.
- No se declaran capacidades de visión, audio ni generación de código específicas más allá de las generales del modelo base.

## Casos de uso

- Asistente conversacional local en portátiles con NPU Intel Lunar Lake o Panther Lake: el modelo se ejecuta íntegramente en el NPU con 8-9 tok/s en Lunar Lake (16 GB) y unos 25 tok/s en Panther Lake, sin necesidad de GPU dedicada, lo que permite asistentes privados que no envían datos a la nube.
- Atención al cliente en japonés e inglés: el soporte bilingüe y el modo conversacional permiten gestionar diálogos multi-turno en aplicaciones de soporte desplegadas en equipos de escritorio corporativos con NPU Intel.
- Automatización de tareas con tool calling: el modelo soporta llamada a funciones y modo de pensamiento, adecuado para agentes que consultan APIs locales o bases de datos desde una aplicación de escritorio.
- Procesamiento de documentos largos en local: la arquitectura híbrida Mamba-2 con estado recurrente permite procesar prompts extensos en bloques de 128 tokens, útil para resumen y extracción de información en entornos sin conexión.
- Prototipado y evaluación de modelos MoE en NPU: el repositorio sirve como referencia técnica para desarrolladores que quieran convertir y ejecutar modelos híbridos Mamba/MoE en OpenVINO con cuantización NF4.
- Despliegue en entornos con memoria limitada mediante streaming desde SSD: en equipos con 16 GB de RAM, los expertos se leen bajo demanda desde disco, lo que permite ejecutar un modelo de 30B en hardware que no podría cargarlo completo en memoria.
- Integración en pipelines existentes vía API OpenAI-compatible: la aplicación onw expone el modelo como servidor local, facilitando su uso desde otras herramientas que ya hablan el protocolo de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona métricas de rendimiento de inferencia y calidad de cuantización:

| Metrica | Panther Lake (NPU 5010) | Lunar Lake (16 GB) | Arrow Lake (NPU 3720) |
|---|---|---|---|
| Generacion de texto | ~25 tok/s | 8-9 tok/s | No funciona |
| Prompt de 1,2K tokens | ~560 tok/s | ~230 tok/s | No funciona |
| Prompt de 2K tokens | 730-740 tok/s | ~490 tok/s | No funciona |
| KL frente a Q8_0 de llama.cpp | ~0,076 | No disponible | No disponible |
| Memoria usada | ~18 GB (NPU: 15,9 GB) | Streaming desde SSD | No disponible |

## Requisitos de hardware

- NPU Intel Lunar Lake (NPU 5010) o posterior; Panther Lake recomendado. No funciona en Arrow Lake (NPU 3720).
- Memoria: aproximadamente 18 GB en Panther Lake; en equipos con 16 GB (Lunar Lake) los expertos se leen desde SSD bajo demanda.
- Descarga: 16,5 GB.
- No requiere GPU dedicada; la inferencia se ejecuta en NPU con apoyo de CPU (AVX-VNNI) para expertos con poca carga.
- Despliegue mediante la aplicación onw versión 3.18.0 o superior, que expone el modelo como API compatible con OpenAI.
- La primera carga implica compilación de grafos OpenVINO para NPU y es más lenta que las posteriores.
- No se proporcionan datos de latencia ni throughput para GPU; el formato es específico de NPU Intel y no es compatible con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs Cascade-3 30B-A3B-nf4-onw | 30B totales, ~3B activos | No disponible | OpenMDW 1.1 | Hugging Face (formato onw para NPU Intel) |
| Nemotron-Labs Cascade-3 30B-A3B-onw (INT4) | 30B totales, ~3B activos | No disponible | OpenMDW 1.1 | Hugging Face (formato onw para NPU Intel) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales, ~3B activos | No disponible | OpenMDW 1.1 | Hugging Face (pesos originales) |

La diferencia principal entre las tres variantes es el formato y la cuantización: la versión nf4-onw y la INT4-onw comparten los pesos de los expertos y ofrecen precisión y velocidad casi idénticas según el autor; la versión base de NVIDIA es el modelo sin convertir. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo para NPU Intel Lunar Lake o posterior; no funciona en NPU 3720 (Arrow Lake) ni en GPU o CPU sin NPU compatible.
- El formato de pesos es propietario de la aplicación onw; no es directamente cargable en llama.cpp, vLLM, Ollama ni TGI.
- Solo soporta japonés e inglés; no se declaran otros idiomas.
- La longitud de contexto no está especificada en la información disponible.
- La cuantización a 4 bits introduce una divergencia KL de ~0,076 frente a Q8_0, lo que puede afectar a tareas sensibles a la precisión.
- En equipos con 16 GB de RAM, el streaming de expertos desde SSD reduce notablemente la velocidad (8-9 tok/s en Lunar Lake).
- La primera carga requiere compilación de grafos OpenVINO, con mayor latencia inicial.
- La licencia OpenMDW 1.1 es una licencia "other" con términos específicos; es necesario revisar el texto completo en el enlace de licencia antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fiabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-nf4-onw
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Aplicación onw: https://huggingface.co/ryugyosoft/onw
- Versión INT4: https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-onw
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
