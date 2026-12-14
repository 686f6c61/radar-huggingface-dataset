# QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-F8_E4M3

## Resumen

DaisyRose-27B-Heretic-v2-MTP-Basalt-F8_E4M3 es un empaquetado de inferencia (formato `.basalt`) del modelo denso DaisyRose-27B-Heretic-v2-MTP, un finetune en BF16 desarrollado por kelsey1337 sobre una arquitectura Qwen3.5 (`qwen35`). El pack lo publica QBANIN y contiene los pesos cuantizados en FP8 (F8_E4M3) para las matrices MLP, Q8_0 (int8) para las matrices de atención, y mantiene en BF16 los embeddings y los parámetros alpha/beta del módulo GDN. El tamaño del pack es de aproximadamente 30 GB.

El modelo combina tres componentes: un tronco denso de 27 000 millones de parámetros, una cabeza MTP (multi-token prediction) identificada como `blk.64` y tensores de visión (mmproj), por lo que el pack es multimodal. La innovación práctica del formato es que el motor Basalt, optimizado para GPUs Blackwell (sm_120), carga las matrices densas en F8_E4M3 y aprovecha los tensor cores FP8 (e4m3×e4m3 → f32), que según la model card son aproximadamente el doble de rápidos que int8 en esa arquitectura.

Es relevante ahora porque ejemplifica una tendencia de despliegue: empaquetados de un solo fichero, cuantización mixta por tipo de matriz y motores de inferencia especializados por generación de hardware. No es un checkpoint estándar de Hugging Face y no se carga con `transformers` pese a la etiqueta de librería; requiere el motor Basalt y una GPU Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (basada en Qwen3.5), transformer denso + cabeza MTP (blk.64) + visión (mmproj) |
| Parametros totales | 27B (denso) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F8_E4M3 (FP8, block-scaled) en matrices MLP/FFN; Q8_0 (int8) en matrices de atención; BF16 en embeddings y alpha/beta de GDN |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack de un solo fichero para el motor Basalt); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B construido sobre la familia Qwen3.5, según la etiqueta `qwen35` de la model card. Incluye una cabeza de predicción multi-token (MTP) en el bloque 64, mecanismo que permite predecir varios tokens por paso y suele emplearse para decodificación especulativa o aceleración de generación, y un proyector de visión (mmproj) que habilita entrada de imágenes. La mención de parámetros alpha/beta de GDN sugiere la presencia de módulos de atención lineal de tipo gated delta network en la arquitectura base.

El proceso de conversión partió del finetune BF16 `kelsey1337/DaisyRose-27B-Heretic-v2-MTP` y se realizó con el conversor de Basalt (`convert.py --checkpoint ... --head f8`). Las matrices MLP se cuantizaron de BF16 a F8_E4M3 con escalado por bloques, las de atención se mantuvieron en Q8_0 y los embeddings y parámetros GDN en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el finetune original.

## Capacidades

- Generación de texto y razonamiento sobre un tronco denso de 27B parámetros.
- Procesamiento de imágenes gracias a los tensores de visión (mmproj) incluidos en el pack.
- Predicción multi-token mediante la cabeza MTP, orientada a acelerar la decodificación.
- Inferencia cuantizada en FP8 con tensor cores Blackwell (e4m3), con atención en int8.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal en estaciones con GPU Blackwell: el pack se carga directamente con `basalt run` y permite servir un modelo de 27B con visión en un único fichero de ~30 GB, simplificando el aprovisionamiento.
- Aceleración de generación con MTP: en aplicaciones de chat o autocompletado donde la latencia por token es crítica, la cabeza MTP permite decodificación especulativa y reduce el tiempo hasta la respuesta completa.
- Procesamiento de documentos con imagen: al incluir proyector de visión, el modelo puede recibir capturas, diagramas o páginas escaneadas junto a texto para tareas de extracción y resumen.
- Evaluación comparativa de cuantizaciones: al existir packs Q8_0, NVFP4 y F8_E4M3 del mismo modelo, sirve para medir el compromiso entre calidad, tamaño (~30 GB frente a ~20,5 GB en FP4) y velocidad en sm_120.
- Prototipado de pipelines de razonamiento largo: un tronco denso de 27B es adecuado para tareas de análisis y generación de código en entornos de desarrollo con hardware de gama alta.
- Investigación sobre cuantización mixta: la combinación FP8 en FFN, int8 en atención y BF16 en embeddings permite estudiar el impacto de cada precisión por tipo de matriz en la calidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente afirma que F8_E4M3 es aproximadamente 2 veces más rápido que int8 en sm_120 gracias a los tensor cores FP8, sin cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: el pack ocupa ~30 GB en disco; para inferencia se necesita una GPU con al menos 32 GB de memoria para cargar los pesos, más margen para caché KV y activaciones.
- GPU recomendadas: exclusivamente GPUs Blackwell (sm_120), como la RTX 5090; el motor Basalt está optimizado para esa arquitectura.
- GPU de consumo: sí, cabe en una RTX 5090 (32 GB) siempre que el contexto y el lote sean moderados; no es compatible con GPUs Ampere o Ada según la model card.
- Opciones de despliegue: motor Basalt (`basalt run`); no es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato `.basalt`.
- Latencia y throughput: no disponibles; solo se indica la ventaja relativa de FP8 frente a int8 en sm_120.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-Heretic-v2-MTP-Basalt-F8_E4M3 | 27B denso | no disponible | `.basalt` (FP8/int8/BF16 mixto) | Apache 2.0 | Requiere GPU Blackwell y motor Basalt |
| DaisyRose-27B-Heretic-v2-MTP-Basalt-Q8_0 | 27B denso | no disponible | `.basalt` (int8) | Apache 2.0 | ~30,4 GB, misma familia |
| DaisyRose-27B-Heretic-v2-MTP-Basalt-NVFP4 | 27B denso | no disponible | `.basalt` (FP4) | Apache 2.0 | ~20,5 GB, el más rápido en Blackwell según la model card |
| kelsey1337/DaisyRose-27B-Heretic-v2-MTP | 27B denso | no disponible | BF16 (checkpoint) | no disponible | Modelo base del que derivan los packs |

## Limitaciones y advertencias

- El formato `.basalt` no es un checkpoint estándar: no se carga con `transformers`, vLLM ni llama.cpp, a pesar de la etiqueta `transformers` del repositorio.
- Dependencia de hardware: requiere una GPU Blackwell (sm_120); no funciona en generaciones anteriores.
- La cuantización FP8 en MLP e int8 en atención puede degradar la calidad respecto al finetune BF16 original; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo base.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validación comunitaria del pack.
- Aunque la licencia declarada es Apache 2.0, conviene verificar la licencia del modelo base y de los datos de entrenamiento antes de un uso comercial.
- La fecha de creación del repositorio (2026-12-13) y la referencia a una arquitectura Qwen3.5 deben contrastarse con la documentación oficial del modelo base.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-F8_E4M3
- Modelo base: https://huggingface.co/kelsey1337/DaisyRose-27B-Heretic-v2-MTP
- Variante Q8_0: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-Q8_0
- Variante NVFP4: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-NVFP4
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt: https://github.com/jesdga95/basalt/tree/main/docs
