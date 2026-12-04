# Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Este repositorio contiene los pesos de `google/gemma-4-31B-it-qat-q4_0-unquantized` cuantizados específicamente para las NPU Tensix de Tenstorrent, distribuyendo cada formato de cuantización en su propia carpeta. El trabajo lo firma Xylolabs y emplea su herramienta `tensix-bfp-gptq` para generar formatos de bloque en coma flotante (block floating point) nativos del hardware Tensix: `bfloat4_b` y `bfloat8_b`. El modelo base es un Gemma 4 de 31B parámetros en variante instruct, entrenado con cuantización consciente (QAT) y publicado por Google bajo licencia Apache 2.0.

La relevancia de esta ficha es doble. Por un lado, es un ejemplo práctico de portado de un modelo multimodal (image-text-to-text) a aceleradores no-GPU, un nicho donde escasean los checkpoints listos para usar. Por otro lado, el autor publica métricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) para cada formato, lo que permite evaluar el compromiso entre tamaño y degradación de calidad antes de desplegar.

El repositorio ocupa 124 GB e incluye dos carpetas operativas (`bfp4-gateup/` y `bfp8/`), además de scripts auxiliares para empaquetar y verificar las matrices en el runtime `ttnn`. La model card no detalla la arquitectura interna del modelo base ni datos de entrenamiento propios; esta ficha se limita a lo que la información proporcionada permite afirmar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 31B (según el identificador del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4-GateUp (MLP gate/up en `bfloat4_b`, attention y MLP down en `bfloat8_b`, resto bf16); BFP8 (attention y MLP en `bfloat8_b`, resto bf16); referencia Q4_0 de llama.cpp |
| Idiomas soportados | no disponible (las métricas KL se calculan sobre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` e índice de shards), más scripts `pack_tensix.py` y `verify_grid.py` |

## Arquitectura y entrenamiento

El modelo base es `gemma-4-31B-it-qat-q4_0-unquantized`, un checkpoint instruct de la familia Gemma 4 de Google, entrenado con cuantización consciente (QAT) para el formato Q4_0. La información disponible no especifica la arquitectura interna (número de capas, tipo de atención, dimensión de las cabezas), el volumen de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. El pipeline declarado es `image-text-to-text`, lo que confirma capacidades multimodales de entrada de imagen y salida de texto.

La contribución de Xylolabs no es el entrenamiento, sino la conversión de pesos a formatos de bloque en coma flotante propios de Tensix. El formato BFP4-GateUp aplica `bfloat4_b` a las proyecciones gate y up del MLP (las de mayor volumen de parámetros) y `bfloat8_b` a la atención y a la proyección down, manteniendo en bf16 la cabeza de lenguaje, los embeddings, las normalizaciones y el codificador de visión. El formato BFP8 aplica `bfloat8_b` a atención y MLP completos. Los scripts permiten empaquetar una matriz concreta en `ttnn` y verificar el round-trip bit a bit contra el tensor original.

## Capacidades

- Generación de texto conversacional en formato instruct, con plantilla de chat aplicada mediante `apply_chat_template`.
- Procesamiento de entradas de imagen junto con texto (pipeline `image-text-to-text`), lo que habilita tareas de descripción, respuesta a preguntas visuales y extracción de información de documentos.
- Generación de código y razonamiento de propósito general, heredados del modelo base Gemma 4 instruct; no hay evaluación específica publicada en este repositorio.
- Soporte multilingüe: la model card solo documenta evaluación sobre inglés y coreano; el conjunto real de idiomas no está declarado.
- Ejecución en NPU Tensix mediante `ttnn` con dtypes `bfloat4_b` y `bfloat8_b`, y ejecución en GPU/CPU mediante `transformers` con `dtype="bfloat16"`.
- No se documenta soporte de tool calling, modo thinking, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Un equipo con NPU Tensix puede cargar `bfp8/` para obtener una fidelidad del 98,67 % de acuerdo top-1 con BF16 ocupando 33,9 GB, o `bfp4-gateup/` para bajar a 27 GB aceptando un acuerdo del 94,97 %.
- Servicio de preguntas y respuestas sobre imágenes en entornos con restricciones de GPU: al ser un modelo image-text-to-text, puede montarse como endpoint de VQA sobre documentación técnica o capturas de pantalla, aprovechando el soporte nativo del acelerador.
- Prototipado con `transformers` antes de portar: el código de ejemplo permite cargar la carpeta `bfp4-gateup/` en bf16 con `device_map="auto"` y validar el comportamiento conversacional en GPU convencional antes de invertir en el despliegue Tensix.
- Verificación de pipelines de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` sirven como base para auditar que una matriz empaquetada se reconstruye exactamente igual, útil en equipos que validan conversiones propias.
- Investigación sobre formatos de bloque: las métricas KL y de acuerdo top-1 por formato permiten estudiar empíricamente cuánto degrada `bfloat4_b` frente a `bfloat8_b` en un modelo de 31B, con un punto de referencia Q4_0 de llama.cpp.
- Inferencia en clústeres con presupuesto de memoria ajustado: la diferencia de 6,9 GB entre `bfp4-gateup/` (27,0 GB) y `bfp8/` (33,9 GB) puede decidir si el modelo cabe en un número dado de dispositivos.
- Base para ajuste fino o evaluación comparativa: al estar en safetensors y cargarse con `AutoModelForCausalLM`, puede integrarse en arneses de evaluación estándar para medir tareas downstream sobre el checkpoint cuantizado.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a BF16 sobre 8.048 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con plantilla de chat:

| Formato | Tamaño empaquetado (GB) | KL media vs BF16 | Acuerdo top-1 vs BF16 (%) |
|---|---|---|---|
| `bfp4-gateup/` | 27,002 | 0,02360 | 94,97 |
| `bfp8/` | 33,938 | 0,00174 | 98,67 |
| BF16 (base) | 61,39 | 0 | 100 |
| Q4_0 (llama.cpp, referencia) | 17,651 | 0,01920 | 95,33 |

El Q4_0 de referencia se generó con llama.cpp v0.9.0 (`cd959bae`) sin matriz de importancia, con sha256 `141db4794deefb1b40be410f297e53ac17a0742b879edbe98c591210c68b47cd`. No se han publicado resultados en benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 27,0 GB para `bfp4-gateup/` y 33,9 GB para `bfp8/` en pesos empaquetados; el checkpoint BF16 completo ocupa 61,39 GB. Hay que sumar la memoria de activaciones y caché KV, no cuantificada en la información disponible.
- Hardware objetivo: NPU Tenstorrent Tensix, con runtime `ttnn` y `tt-metal`; el repositorio incluye código de empaquetado específico para ese backend.
- GPU convencional: el ejemplo con `transformers` carga en `bfloat16` con `device_map="auto"`, lo que exige al menos ~62 GB de memoria agregada para el checkpoint completo; no se documenta una ruta de carga directa de los tensores `bfloat4_b` en GPU.
- Consumer GPU: no se especifica soporte. Un modelo de 31B en bf16 no cabe en una RTX 4090 de 24 GB sin cuantización adicional; la información disponible no confirma una ruta de ejecución en GPU de consumo.
- Opciones de despliegue: `transformers` (validado en la model card), `ttnn` sobre Tensix, y Q4_0 vía llama.cpp como referencia comparativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Xylolabs) | 31B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 0 descargas |
| `google/gemma-4-31B-it-qat-q4_0-unquantized` | 31B | no disponible | BF16 / Q4_0, GPU y CPU | Apache 2.0 | Hugging Face (modelo base) |
| Q4_0 de llama.cpp (referencia del autor) | 31B | no disponible | Q4_0, 17,65 GB | Apache 2.0 (heredada) | Generado localmente con llama.cpp |

La comparación con otras familias de modelos del mismo tamaño no está disponible en la información proporcionada, ya que no se aportan datos de benchmarks de tareas que permitan situar este checkpoint frente a alternativas.

## Limitaciones y advertencias

- Es un artefacto de cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones del checkpoint Gemma 4 instruct de Google, que no se documentan en este repositorio.
- Riesgo de alucinación no evaluado: las métricas publicadas miden fidelidad frente a BF16, no veracidad ni calidad factual.
- La evaluación de fidelidad cubre solo inglés y coreano sobre 8.048 posiciones; el comportamiento en otros idiomas, en código o en tareas multimodales no está medido.
- `bfp4-gateup/` degrada más que Q4_0 en acuerdo top-1 (94,97 % frente a 95,33 %) y en KL (0,02360 frente a 0,01920), aunque ocupa 27,0 GB frente a 17,65 GB; la elección entre ambos depende del backend, no solo de la calidad.
- Los formatos `bfloat4_b` y `bfloat8_b` son específicos de Tensix; fuera de ese hardware la ruta práctica es cargar en bf16, con el coste de memoria correspondiente.
- La licencia Apache 2.0 se declara siguiendo la model card del modelo base, pero el repositorio original de Google no incluye fichero LICENSE; el autor aporta el texto estándar y un NOTICE con los cambios. Conviene revisar los términos del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las actualizaciones son muy recientes (27 a 29 de noviembre de 2026); no hay evidencia de uso en producción.
- No se documentan límites de contexto, soporte de tool calling ni modo de razonamiento, por lo que no deben asumirse en un diseño de sistema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Código de cuantización (`tensix-bfp-gptq`, commit 5c52065): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/5c52065fffec88021a0703a1bfe5266e4c674711
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper citado (Gemma 4 Technical Report, arXiv 2607.02770): https://arxiv.org/abs/2607.02770
