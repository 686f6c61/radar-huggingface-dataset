# StrategicTechAI/madlad400-3b-mt-ct2-int8

## Resumen

MADLAD-400 3B MT es un modelo de traducción automática multilingüe desarrollado por Google, basado en la arquitectura T5 y entrenado para traducir entre aproximadamente 400 idiomas sin necesidad de especificar el idioma de origen. Este repositorio concreto, publicado por StrategicTechAI, contiene una conversión del modelo original a formato CTranslate2 con cuantización int8, reduciendo el tamaño de los pesos de unos 11 GB a aproximadamente 2,8 GB.

La relevancia de esta versión radica en que permite ejecutar un modelo de traducción de 3.000 millones de parámetros en CPU o en GPU NVIDIA sin necesidad de PyTorch, con un consumo de memoria de unos 3,5 GB en GPU (lote de 8) o 2,9 GB en RAM, y con una velocidad de entre 6,5 y 7,9 frases por segundo en GPU frente a 2,4-3,1 del modelo original en bfloat16. La calidad se mantiene muy cercana al original, con una pérdida media de 0,2 a 0,3 puntos COMET-22.

El modelo se distribuye bajo licencia Apache-2.0, la misma del modelo base de Google, y está pensado para despliegues de traducción en producción donde el coste computacional y la huella de memoria sean críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 (MADLAD-400) |
| Parametros totales | 3B (aproximadamente 3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card recomienda entradas de pocas frases, menos de ~500 piezas) |
| Tipos de cuantizacion | int8 (pesos int8; compute_type int8_float16 en GPU, int8 en CPU) |
| Idiomas soportados | Multilingüe, aproximadamente 400 idiomas; tags listados: en, ja, pt, es, fr, de, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (int8), con tokenizador SentencePiece (spiece.model) y tokenizer.json |

## Arquitectura y entrenamiento

El modelo base MADLAD-400 3B MT de Google emplea una arquitectura Transformer encoder-decoder de tipo T5, entrenada sobre datos web multilingües auditados (MADLAD-400, arXiv:2309.04662). El modelo original está entrenado para traducción multilingüe con etiquetas de idioma destino en el formato `<2xx>` (código ISO 639-1), sin requerir la identificación explícita del idioma fuente.

Esta versión de StrategicTechAI no ha sido reentrenada: es una conversión directa del modelo original a CTranslate2 con cuantización int8, realizada con la herramienta `ctranslate2.converters.transformers` (CTranslate2 4.7.1, Transformers 4.57.6, PyTorch 2.8.0). No se han publicado detalles adicionales sobre el proceso de entrenamiento del modelo base en la información disponible (número exacto de tokens, composición del dataset, uso de RLHF/DPO), más allá de la referencia al paper de MADLAD-400.

## Capacidades

- Traducción automática multilingüe entre aproximadamente 400 idiomas, con etiqueta de idioma destino `<2xx>` y sin necesidad de indicar el idioma origen.
- Traducción en ambos sentidos entre inglés y japonés, portugués, español, francés, alemán, chino y coreano (14 direcciones evaluadas).
- Decodificación greedy (`beam_size=1`) como configuración por defecto, coincidiendo con el comportamiento del modelo original.
- Procesamiento por lotes (`translate_batch`) para throughput elevado.
- Ejecución en CPU o GPU NVIDIA sin dependencia de PyTorch.
- No se mencionan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Traducción de noticias en tiempo real: el modelo procesa frases de noticias a 6,5-7,9 frases por segundo en GPU con int8, lo que permite alimentar pipelines de traducción de medios con latencia baja y sin infraestructura de GPU de gama alta.
- Localización de documentación técnica: con soporte para más de 400 idiomas y etiquetas `<2xx>`, se puede traducir documentación de producto a múltiples idiomas destino dividiendo el texto por frases (entradas menores de ~500 piezas).
- Subtitulado y transcripción multilingüe: la model card evalúa el modelo sobre transcripciones de Whisper medium (FLEURS), por lo que es adecuado para traducir transcripciones de audio en pipelines de subtitulado.
- Atención al cliente multilingüe: integrado en un servicio backend CTranslate2, traduce mensajes entrantes y salientes en conversaciones con usuarios de distintos idiomas sin requerir detección previa del idioma origen.
- Traducción en dispositivos con recursos limitados: al ejecutarse en CPU con ~2,9 GB de RAM y ~2 frases por segundo, es viable en servidores sin GPU o en entornos edge para volúmenes moderados.
- Procesamiento por lotes de corpus: con `translate_batch` y lotes de 8, se pueden traducir grandes volúmenes de texto (por ejemplo, datasets de evaluación o contenidos de e-commerce) con un coste de memoria de ~3,5 GB en GPU.
- Traducción de contenido generado por usuarios en plataformas: el modelo admite entradas cortas y decodificación greedy, adecuado para moderación o publicación multilingüe en foros y redes.

## Benchmarks y rendimiento

Resultados de la Translation Scorecard (COMET-22 / chrF++ / spBLEU) en 14 direcciones entre inglés y japonés, portugués, español, francés, alemán, chino y coreano, decodificación greedy, lote de 8:

| Test set | Metrica | Original (bf16) | Este modelo (int8) | Frases/s, original → int8 |
|---|---|---|---|---|
| NTREX-128 | COMET-22 / chrF++ / spBLEU | 85,7 / 52,1 / 36,1 | 85,5 / 51,8 / 35,6 | 2,4 → 6,9 |
| FLORES+ devtest | COMET-22 / chrF++ / spBLEU | 88,1 / 55,2 / 39,9 | 87,8 / 54,8 / 39,3 | 3,1 → 7,9 |
| FLEURS (transcripciones Whisper medium) | COMET-22 / chrF++ / spBLEU | 85,2 / 51,7 / 34,6 | 85,0 / 51,5 / 34,2 | 3,1 → 7,3 |

La caída media de calidad es de 0,2 a 0,3 puntos COMET-22, con un máximo de 0,9 puntos en una sola dirección, dentro del ruido del test según el autor.

## Requisitos de hardware

- VRAM estimada: ~3,5 GB en GPU con lote de 8 y `compute_type="int8_float16"`.
- RAM en CPU: ~2,9 GB con cuantización int8.
- GPU recomendadas: cualquier NVIDIA con al menos 4 GB de VRAM; mediciones realizadas en una NVIDIA RTX 3500 Ada laptop GPU (12 GB). No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: CTranslate2 (librería nativa del formato); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~6,5-7,9 frases/s en GPU (lote de 8, texto de noticias) y ~2 frases/s en CPU; el original en bfloat16 con Transformers rinde 2,4-3,1 frases/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (COMET-22, FLORES+ devtest) | Licencia | Formato |
|---|---|---|---|---|---|
| StrategicTechAI/madlad400-3b-mt-ct2-int8 | 3B | No disponible | 87,8 (media 14 direcciones) | Apache-2.0 | CTranslate2 int8 |
| google/madlad400-3b-mt (original) | 3B | No disponible | 88,1 (media 14 direcciones) | Apache-2.0 | Safetensors / Transformers |
| Otros modelos de traducción de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo original muestra una pérdida de 0,3 puntos COMET-22 en FLORES+ devtest a cambio de una reducción de tamaño de 11 GB a ~2,8 GB y una mejora de throughput de 2,5x a 3x. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo base fue entrenado con datos web; la model card original de Google debe consultarse para usos previstos y limitaciones. No se detallan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se han publicado datos específicos sobre alucinación en traducción para este modelo.
- Limitaciones de contexto: la model card recomienda mantener las entradas en pocas frases (menos de ~500 piezas) y dividir textos largos por frases; no se especifica una longitud máxima de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base de Google.
- Caveats para producción: la cuantización int8 introduce una pérdida media de 0,2-0,3 puntos COMET-22 (máximo 0,9 en una dirección); el formato CTranslate2 requiere usar la librería CTranslate2 y no es directamente compatible con frameworks como vLLM o TGI.
- El repositorio tiene muy pocas descargas (36) y ningún like, lo que indica un uso comunitario limitado y poca validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StrategicTechAI/madlad400-3b-mt-ct2-int8
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Paper MADLAD-400 (arXiv:2309.04662): https://arxiv.org/abs/2309.04662
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
- StrategicTech.AI: https://www.strategictech.ai
