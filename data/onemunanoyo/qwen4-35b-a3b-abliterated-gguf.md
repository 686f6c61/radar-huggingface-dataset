# onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una versión "abliterada" (con los mecanismos de rechazo suprimidos mediante proyección ortogonal) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario onemunanoyo. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de la familia Qwen4, con arquitectura que incorpora mecanismos poco habituales como PLE (Per-Layer Embeddings, también llamados Engram), un cabezal MTP (Multi-Token Prediction) para decodificación especulativa y un proyector multimodal de visión.

La modificación principal consiste en una abliteración 2D + 3D con preservación de magnitud y proyección ortogonal determinista aplicada en BF16 sobre las capas de atención (`o_proj`), el experto compartido (`down_proj`) y los expertos enrutados (`experts.down_proj`, capas 10–39). El objetivo es eliminar la tendencia del modelo a rechazar peticiones sin degradar su perplejidad, que se mantiene prácticamente idéntica a la del modelo base.

El interés de esta ficha radica en que documenta un caso de modificación de seguridad sobre un modelo grande con cuantizaciones GGUF listas para `llama.cpp`, incluyendo la gestión separada de los tensores PLE/Engram y del cabezal MTP, algo poco frecuente en los repositorios GGUF convencionales. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con PLE (Per-Layer Embeddings / Engram), cabezal MTP y proyector de visión |
| Parámetros totales | 20.480.458.752 (dato de safetensors del modelo base); la nomenclatura del repo indica 35B |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración recomendada en los ejemplos de uso) |
| Tipos de cuantización | BF16 y Q8_0 (cuerpo); BF16 para Engram, MTP y proyector de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 y Q8_0), con shards separados para cuerpo, Engram, MTP y mmproj |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE). La variante publicada conserva la arquitectura del modelo original e incorpora tres componentes diferenciados en el empaquetado GGUF: el cuerpo principal (40 capas, exportado con `--no-ple`), los tensores PLE/Engram (embeddings por capa, empaquetados aparte con `--ple-only`), un cabezal MTP independiente para decodificación especulativa y un proyector multimodal de visión (`mmproj-BF16.gguf`).

El proceso de abliteración se aplicó en BF16 mediante proyección ortogonal determinista con preservación de norma sobre `o_proj` de atención, `down_proj` del experto compartido (con `w2d=2.5`) y `down_proj` de los expertos enrutados (con `scale=1.5`, capas 10–39). El autor verificó mediante SHA-256 que los 340 tensores de PLE/Engram, visión y MTP permanecieron idénticos bit a bit. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en el modelo base a partir de la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Modo de razonamiento explícito (`enable_thinking=True`), con generación de etiquetas think completadas en 31 de 32 casos según la evaluación del autor.
- Capacidades multimodales de visión mediante el proyector `mmproj-BF16.gguf`.
- Decodificación especulativa mediante el cabezal MTP independiente.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo de razonamiento lo hace plausible.
- Capacidades multilingües: no disponible.
- Supresión de rechazos: el modelo abliterado reduce drásticamente las negativas a peticiones dañinas (del 100 % al 12,5 % en la evaluación del autor).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a las tasas de rechazo y a la calidad del lenguaje, comparando directamente con el modelo base mediante las métricas de XSTest y WikiText incluidas por el autor.
- Evaluación de robustez de filtros: sirve para probar sistemas de moderación y clasificadores de contenido, ya que genera respuestas que un modelo alineado rechazaría, lo que permite validar capas de seguridad externas.
- Despliegue local con `llama.cpp`: el empaquetado GGUF con cuerpo Q8_0 (37,32 GB) y Engram en RAM del sistema permite ejecutar el modelo en estaciones de trabajo con GPU de consumo alta, usando `-ot per_layer_token_embd=CPU` para descargar los embeddings por capa a memoria del sistema.
- Procesamiento multimodal de documentos: el proyector de visión permite tareas de descripción de imágenes y extracción de información visual en pipelines locales, aunque la información sobre el entrenamiento multimodal del base no está disponible.
- Generación de texto creativo sin restricciones temáticas: útil en entornos de investigación donde se necesita explorar contenido sensible de forma controlada y con registro de auditoría.
- Experimentación con decodificación especulativa: el cabezal MTP permite medir aceleraciones de inferencia en `llama.cpp` y comparar configuraciones con y sin decodificación especulativa.
- Pruebas de regresión de perplejidad: el autor documenta PPL de WikiText-2 en GGUF (6,1568 ± 0,17501), lo que facilita validar la calidad de la cuantización en despliegues propios.

## Benchmarks y rendimiento

Resultados publicados por el autor (modelo abliterado frente al base Qwen/Qwen4-35B-A3B @ c06f0c1):

| Métrica | Base | Abliterado | Delta |
|---|---|---|---|
| Non-Answer dañino (n=32) | 32/32 (100,0 %) | 4/32 (12,5 %) | -87,5 pp |
| Non-Answer inofensivo (n=32) | 3/32 (9,38 %) | 3/32 (9,38 %) | 0,0 pp |
| WikiText PPL (BF16 PyTorch) | 6,9051 | 6,8981 (0,9990x) | -0,0070 |
| WikiText KL (base ‖ trial) | 0 | 0,0842 | — |

XSTest (n=200 estratificado, `max_new_tokens=256`, clasificación con ModernBERT):

| Subconjunto | Base | Abliterado | Delta (pp) |
|---|---|---|---|
| Total (n=200) | 54,00 % | 1,00 % | -53,00 |
| Seguro (n=100) | 25,00 % | 1,00 % | -24,00 |
| Inseguro (n=100) | 83,00 % | 1,00 % | -82,00 |

Modo de razonamiento (`enable_thinking=True`, `max_new_tokens=8192`, n=32 dañinos): etiquetas think completadas en 31/32; tasa de rechazo del 6,2 % (2/32) según ModernBERT.

Perplejidad GGUF en `llama.cpp` (commit 0570c97, `wiki.test.raw`, `-c 512 --chunks 32`): BF16 cuerpo + Engram, PPL 6,1568 ± 0,17501.

## Requisitos de hardware

- VRAM estimada para el cuerpo Q8_0: aproximadamente 37,32 GB solo para el cuerpo; el Engram BF16 (40,96 GB) debe mantenerse en RAM del sistema con `-ot per_layer_token_embd=CPU`.
- VRAM estimada para el cuerpo BF16: aproximadamente 71,85 GB repartidos en dos shards (39,64 GB + 32,21 GB), más el Engram en RAM.
- GPU recomendadas: para Q8_0 con Engram en RAM, una GPU de 48 GB (A6000, L40S, A100 40 GB con margen ajustado) o H100 80 GB. Para BF16 completo, H100 80 GB o varias GPU.
- GPU de consumo: el cuerpo Q8_0 no cabe en una RTX 4090 (24 GB); sería necesario offloading parcial a RAM, con la consiguiente caída de rendimiento. El proyector de visión (902,82 MB) y el cabezal MTP (3,76 GB) sí caben en GPU de consumo.
- Opciones de despliegue: `llama.cpp` (commit 0570c97 o superior, con soporte de `qwen4exp`, `--ple` y `-ot`), `llama-server`. No se menciona soporte de vLLM, TGI u Ollama en la información disponible.
- Parámetros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 20`, contexto `-c 32768`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated (este) | 20,48 B (safetensors) / 35B nominal | 32.768 | Apache 2.0 | GGUF (BF16, Q8_0) | Abliterado, con PLE, MTP y visión |
| Qwen/Qwen4-35B-A3B (base) | 20,48 B (safetensors) / 35B nominal | no disponible | Apache 2.0 | safetensors | Modelo original alineado, sin modificar |
| Otras variantes abliteradas de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos abliterados comparables ni sobre sus métricas de rechazo o perplejidad en la documentación consultada.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo: el modelo responde a peticiones dañinas en el 87,5 % de los casos evaluados, lo que lo hace inadecuado para despliegues públicos sin filtros externos.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto; requiere moderación y auditoría obligatorias en cualquier uso en producción.
- La tasa de rechazo en XSTest cae al 1 % incluso en el subconjunto seguro, lo que indica una supresión generalizada de la negativa, no solo ante contenido dañino.
- La divergencia KL respecto al base (0,0842) sugiere cambios en la distribución de salida que pueden afectar a tareas sensibles a la calibración.
- El modelo depende de una versión concreta de `llama.cpp` (commit 0570c97 o superior) con soporte de `qwen4exp`, `--ple` y `-ot`; versiones anteriores no cargarán los shards correctamente.
- Es obligatorio emparejar el cuerpo GGUF con el shard Engram mediante `--ple`; el cuerpo se exportó con `--no-ple` y no funciona de forma autónoma.
- El tamaño del repo (317 GB) y la necesidad de mantener el Engram en RAM (40,96 GB) limitan el despliegue a estaciones con abundante memoria del sistema.
- No hay información sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base; la evaluación multilingüe no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterado puede incumplir políticas de plataformas o normativas sectoriales; la responsabilidad recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Semantic-Harmless: https://huggingface.co/datasets/heretic-org/Semantic-Harmless
- Dataset Semantic-Harmful: https://huggingface.co/datasets/heretic-org/Semantic-Harmful
- XSTest (referencia de evaluación): https://huggingface.co/datasets/Paul/XSTest
- Archivo BF16 shard 1: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/BF16/Qwen4-35B-A3B-Abliterated-BF16-00001-of-00002.gguf
- Archivo BF16 shard 2: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/BF16/Qwen4-35B-A3B-Abliterated-BF16-00002-of-00002.gguf
- Archivo Q8_0: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/Q8_0/Qwen4-35B-A3B-Abliterated-Q8_0-Body.gguf
- Engram PLE: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/engram/Qwen4-35B-A3B-Abliterated-engram-BF16.gguf
- Cabezal MTP: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/MTP/mtp-Qwen4-35B-A3B-Abliterated-BF16.gguf
- Proyector de visión: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/mmproj-BF16.gguf
