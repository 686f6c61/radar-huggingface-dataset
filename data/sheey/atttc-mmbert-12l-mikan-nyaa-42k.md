# sheey/atttc-mmbert-12l-mikan-nyaa-42k

## Resumen

`atttc-mmbert-12l-mikan-nyaa-42k` es un modelo de clasificación de tokens (NER) en la tarea de análisis de títulos de torrents de anime, orientado a las fuentes Mikan y Nyaa. Lo publica el usuario `sheey` en Hugging Face bajo licencia MIT y se deriva de `jhu-clsp/mmBERT-small` mediante poda de vocabulario, poda estructurada de profundidad y destilación de conocimiento desde un profesor `mmBERT-base` con vocabulario podado. El resultado es un backbone ModernBERT de 12 capas con 30,60 millones de parámetros y un tokenizador BPE de 19.328 tokens, con un paquete total de 30,3 MB en formato ONNX cuantizado a INT8 dinámico (QUInt8) más el tokenizador.

El modelo resuelve la extracción estructurada de entidades (nombre de serie, episodio, grupo de fansub, resolución, códec, subtítulos, etc.) a partir de títulos crudos de torrents de anime, un dominio con ruido ortográfico, mezcla de idiomas (chino, inglés y japonés) y convenciones de nomenclatura muy específicas. Su relevancia práctica está en que consigue un rendimiento superior al de su alternativa DistilBERT (97/100 frente a 91/100 en el benchmark duro de 100 títulos) con un paquete 4,35 veces más pequeño, lo que facilita el despliegue en CPU y en servicios escritos en Go.

La model card destaca además una fidelidad de ida y vuelta BIO del 100,0000% (41.747/41.747) y cero tokens `[UNK]` gracias a un pre-tokenizador que aísla espacios, dígitos, puntuación y caracteres CJK/kana con respaldo de bytes UTF-8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-small) podado a 12 capas; RoPE + GeGLU + atención alterna global/local |
| Parámetros totales | 30.596.773 (30,60 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 dinámico (QUInt8) en ONNX; checkpoint FP32 en safetensors |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja) |
| Licencia | MIT |
| Formato de pesos | `model-int8.onnx` (opset 17, IR 8, cabeza clasificadora en FP32), `model.safetensors`, `tokenizer.json` |

Detalles adicionales de arquitectura: `d_model=384`, `intermediate=1152`, `heads=6`, capas conservadas `[0, 2, 3, 6, 8, 9, 12, 14, 15, 18, 20, 21]`. Vocabulario podado de 256.000 tokens (Gemma-2 BPE original de mmBERT) a 19.328 tokens, con `<pad>=0` y segmentación exacta de embeddings preentrenados.

## Arquitectura y entrenamiento

El backbone es un transformer encoder ModernBERT derivado de `jhu-clsp/mmBERT-small`. Se aplicó una poda estructurada de profundidad que reduce la red a 12 capas de las originales, conservando las capas `[0, 2, 3, 6, 8, 9, 12, 14, 15, 18, 20, 21]`. La arquitectura mantiene RoPE, activación GeGLU y atención alterna entre global y local. El tokenizador es un BPE de Rust (`tokenizers`, compatible con `daulet/tokenizers`) con vocabulario podado a 19.328 tokens y un pre-tokenizador que aísla espacios, dígitos, puntuación y CJK/kana, con respaldo de bytes UTF-8 que elimina los tokens `[UNK]` y los problemas de fusión de límites de WordPiece (como `2nd`/`4th`/`EAC32`).

El entrenamiento se realizó por destilación de conocimiento desde un profesor `jhu-clsp/mmBERT-base` con vocabulario podado (22 capas x 768, 125,8 M de parámetros, F1 FP32 de validación 0,99624 y 97/100 en Benchmark-100). La función de pérdida combina `0.3 * CE + 0.6 * T^2 * KL(T=2.0) + 0.1 * (1 - cos(Proj(H_s), H_t))`. El conjunto de entrenamiento tiene 41.647 muestras reales y sintéticas verificadas con `muse-ember-1.1`, con solapamiento estrictamente nulo respecto a `benchmark_100`.

## Capacidades

- Clasificación de tokens (NER) sobre títulos de torrents de anime de Mikan y Nyaa, con etiquetado BIO.
- Extracción de entidades propias del dominio: título de serie, número de episodio, grupo de fansub, resolución, códec de vídeo/audio, tipo de subtítulo y etiquetas de versión.
- Soporte multilingüe para chino, inglés y japonés en el mismo texto (títulos que mezclan los tres idiomas).
- Robustez ante ruido ortográfico y convenciones de nomenclatura de fansub, con fidelidad BIO de ida y vuelta del 100,0000%.
- Inferencia en CPU mediante ONNX Runtime con cuantización INT8 dinámica.
- Integración con servicios en Go mediante el tokenizador de Rust (`daulet/tokenizers`).
- No dispone de generación de texto, tool calling, modo de razonamiento ni capacidades de visión o audio: es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Indexación y catalogación de torrents de anime: el modelo etiqueta cada token del título y permite poblar una base de datos estructurada con serie, episodio, fansub y calidad sin expresiones regulares frágiles; es adecuado porque el dominio de títulos es muy ruidoso y el modelo está entrenado específicamente sobre él.
- Automatización de descargas en clientes tipo qBittorrent o Transmission: al recibir un `.torrent` o un enlace magnet, se ejecuta la inferencia en CPU (9,22 ms por título en latencia 1x) para decidir carpeta destino, renombrado y reglas de organización.
- Construcción de feeds personalizados y notificaciones: un scraper de Nyaa o Mikan puede clasificar cada título nuevo en lotes de 8 (7,74 ms por lote en CPU) y filtrar por serie o grupo de fansub antes de notificar al usuario.
- Servicio backend en Go de bajo consumo: el paquete de 30,3 MB (29,7 MB de ONNX + 0,64 MB de tokenizador) y la compatibilidad con `daulet/tokenizers` permiten incrustar el modelo en un binario o contenedor pequeño sin dependencias de Python.
- Limpieza y normalización de bibliotecas existentes: procesar títulos ya descargados para detectar duplicados, episodios faltantes o errores de etiquetado y proponer renombrados consistentes.
- Extracción de metadatos para motores de búsqueda especializados: generar campos estructurados indexables (resolución, códec, subtítulos) que habilitan búsquedas facetadas sobre un catálogo de torrents.
- Validación de pipelines de datos: usar el benchmark de 100 títulos como prueba de regresión en CI para detectar degradaciones tras cambios en el tokenizador o en el preprocesado.

## Benchmarks y rendimiento

Resultados publicados en la model card (ONNX INT8 en CPU, tokenizador de Rust):

| Modelo | Parámetros | Paquete (ONNX + tok) | F1 INT8 validación (Acc) | Benchmark-100 (Exact / Span F1 / CharAcc) | Tests Go 8 | Latencia CPU (1x / Batch-8) |
|---|---|---|---|---|---|---|
| `atttc-distilbert-mikan-nyaa-42k` (v4) | 135,0 M | 131,8 MB (129,0 + 2,78) | 0,99380 (0,9973) | 91/100 / 98,86% / 99,73% | 8/8 | 8,36 ms / 7,87 ms |
| `atttc-mmbert-12l-mikan-nyaa-42k` | 30,6 M | 30,3 MB (29,7 + 0,64) | 0,99575 (0,9979) | 97/100 / 99,73% / 99,92% | 8/8 | 9,22 ms / 7,74 ms |

Según la model card, el modelo logra un 31% menos de error de validación y un 76% menos de error de Span F1 en el benchmark duro de 100 títulos con fuga cero respecto a la alternativa DistilBERT. El profesor `mmBERT-base` con vocabulario podado obtiene F1 FP32 de validación 0,99624 y 97/100 en Benchmark-100.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 30,6 M de parámetros en FP32 el peso ocupa unos 122 MB y en INT8 unos 30 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU (ONNX Runtime), por lo que cualquier GPU consumer (por ejemplo RTX 4090) es sobrada y no es el objetivo de despliegue.
- Cabe en cualquier GPU consumer y también en CPU sin aceleración, dado el tamaño del paquete (30,3 MB).
- Opciones de despliegue: ONNX Runtime (recomendado, con el archivo `model-int8.onnx`), PyTorch/Transformers con el checkpoint `model.safetensors`, y tokenizador de Rust (`tokenizers` / `daulet/tokenizers`) para servicios en Go. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación de tokens.
- Latencia y throughput: 9,22 ms por título en inferencia 1x y 7,74 ms por lote de 8 en CPU con ONNX INT8, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento Benchmark-100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sheey/atttc-mmbert-12l-mikan-nyaa-42k` | 30,6 M | No disponible | 97/100 exacto, Span F1 99,73% | MIT | Hugging Face (ONNX INT8 + safetensors) |
| `sheey/atttc-distilbert-mikan-nyaa-42k` (v4) | 135,0 M | No disponible | 91/100 exacto, Span F1 98,86% | No disponible en la información | Hugging Face (referenciado en la model card) |
| `jhu-clsp/mmBERT-small` (base) | No disponible en la información | No disponible | No disponible | No disponible en la información | Hugging Face (modelo base) |
| `jhu-clsp/mmBERT-base` (profesor, vocabulario podado) | 125,8 M | No disponible | 97/100 exacto | No disponible en la información | Uso interno como profesor en la destilación |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está entrenado exclusivamente para títulos de torrents de anime de Mikan y Nyaa; su uso fuera de ese dominio no está evaluado y previsiblemente degradará.
- Riesgo de alucinación de etiquetas: al ser un NER, puede asignar entidades incorrectas en títulos atípicos o con convenciones de fansub no vistas durante el entrenamiento; el benchmark de 100 títulos muestra 97/100 exactos, es decir, 3 títulos con algún error.
- Idiomas: solo se declaran chino, inglés y japonés; otros idiomas no están soportados.
- Longitud de contexto: no disponible en la información proporcionada; los títulos de torrents son cadenas cortas, por lo que el modelo no está pensado para documentos largos.
- Licencia MIT: permite uso comercial y modificación con atribución; no obstante, la licencia del modelo base `jhu-clsp/mmBERT-small` no se detalla en la información disponible y conviene verificarla antes de un despliegue comercial.
- El paquete ONNX incluido está cuantizado a INT8 dinámico; si se necesita precisión FP32 hay que usar el checkpoint `model.safetensors` y convertir o exportar de nuevo.
- La model card no documenta sesgos específicos ni evaluación de robustez fuera del benchmark propio; no hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a esta tarea.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria todavía inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/sheey/atttc-mmbert-12l-mikan-nyaa-42k
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo alternativo citado: `sheey/atttc-distilbert-mikan-nyaa-42k` (referenciado en la model card; URL no proporcionada en la información disponible)
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la búsqueda web proporcionada.
