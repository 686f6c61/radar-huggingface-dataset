# Younicorn/opus-mt_tiny_fra-eng-CT2

## Resumen

`opus-mt_tiny_fra-eng-CT2` es una conversión a CTranslate2 del modelo de traducción automática `Helsinki-NLP/opus-mt_tiny_fra-eng`, publicada por el usuario Younicorn. Se trata de un modelo de traducción neuronal francés-inglés de la familia OPUS-MT de Helsinki-NLP, en su variante "tiny", optimizado para inferencia de baja latencia y bajo consumo de memoria mediante el formato CTranslate2.

El repositorio incluye dos carpetas con precisiones distintas (`float16/` e `int8_float16/`) que permiten elegir el tipo de cómputo en el momento de la carga. El modelo base está entrenado para traducción directa francés a inglés y la conversión mantiene la calidad de traducción prácticamente intacta (58,77 vs. 58,58 chrF en WMT fr-en) con un tamaño de apenas 38 MB o 21 MB según la precisión.

Su relevancia radica en que ofrece una alternativa muy ligera y desplegable en CPU o GPU consumer para pipelines de traducción a gran escala, con licencia Apache 2.0 y sin dependencias de frameworks pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia OPUS-MT, variante tiny) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPU) |
| Idiomas soportados | Frances a ingles (fr-en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo deriva de `Helsinki-NLP/opus-mt_tiny_fra-eng`, un modelo de traducción automática neuronal basado en la arquitectura Transformer encoder-decoder de la familia OPUS-MT. La variante "tiny" reduce el número de capas y dimensiones respecto a los modelos OPUS-MT estándar para priorizar velocidad y tamaño reducido en detrimento de cierta capacidad.

El repositorio no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a CTranslate2 es una optimización de inferencia que no modifica los pesos del modelo original más allá de la cuantización; el autor indica que la calidad se mantiene (chrF de 58,77 en float16 y 58,58 en int8_float16 sobre WMT fr-en).

## Capacidades

- Traducción automática directa de francés a inglés.
- Inferencia optimizada mediante CTranslate2, con soporte para ejecución en CPU y GPU CUDA.
- Selección de precisión en tiempo de carga: el directorio `float16/` admite float16, bfloat16, int8 y float32; el directorio `int8_float16/` admite los tipos int8.
- Ejecución en CPU Intel con tipo int16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del par fr-en.

## Casos de uso

- Traducción por lotes de documentación técnica: el modelo puede procesar grandes volúmenes de texto francés a inglés en pipelines offline con CTranslate2, aprovechando su tamaño reducido (21-38 MB) para ejecutarse en CPU sin GPU dedicada.
- Servicio de traducción de baja latencia en producción: con 175,8 frases/s en GPU (RTX 4070 Ti), es adecuado para APIs de traducción en tiempo real donde la latencia importa más que la calidad máxima.
- Normalización de datos multilingües en entrenamiento de modelos: puede traducir corpus franceses a inglés como paso previo de limpieza o unificación de idioma en datasets.
- Traducción integrada en aplicaciones de escritorio o móviles: su huella de memoria (281-345 MB en carga ligera) permite empaquetarlo en aplicaciones locales sin dependencias de servicios en la nube.
- Procesamiento de correos y tickets de soporte en francés: traducción automática de comunicaciones de clientes francófonos a inglés para su enrutamiento o análisis posterior.
- Traducción de contenido web en servidores sin GPU: la carpeta `int8_float16/` (21 MB) y el soporte de CPU con int16 lo hacen viable en entornos de bajo recursos.

## Benchmarks y rendimiento

| Metrica | float16 | int8_float16 |
|---|---|---|
| Calidad (WMT fr-en, chrF) | 58,77 | 58,58 |
| Velocidad (GPU, RTX 4070 Ti) | 175,8 frases/s | 166,3 frases/s |
| Memoria en carga ligera | 281 MB | 345 MB |
| Tamano en disco | 38 MB | 21 MB |

Los datos proceden de la model card del autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 281 MB (float16) o 345 MB (int8_float16) en carga ligera; lotes mayores incrementan el consumo.
- GPU recomendadas: cualquier GPU CUDA con al menos 1 GB de VRAM; probado en RTX 4070 Ti (12 GB).
- Cabe en cualquier GPU consumer, incluidas integradas con soporte CUDA, y en CPU.
- Opciones de despliegue: CTranslate2 (librería nativa), con soporte para CUDA y CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 175,8 frases/s (float16) y 166,3 frases/s (int8_float16) en GPU RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad fr-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt_tiny_fra-eng-CT2 | no disponible | no disponible | 58,77 chrF (float16) | Apache 2.0 | Hugging Face (CTranslate2) |
| Helsinki-NLP/opus-mt_tiny_fra-eng | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (transformers) |
| Helsinki-NLP/opus-mt-fr-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (transformers) |

La comparativa se limita a los modelos de la misma familia OPUS-MT; no se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce de francés a inglés; no soporta otros pares de idiomas ni direccionalidad inversa.
- La variante "tiny" sacrifica calidad frente a los modelos OPUS-MT estándar; puede producir traducciones menos precisas en textos técnicos o con vocabulario especializado.
- Riesgo de alucinación en segmentos ambiguos o fuera de dominio, inherente a los modelos de traducción neuronal.
- No se documentan sesgos específicos, pero los modelos OPUS-MT pueden reflejar sesgos presentes en los corpus de entrenamiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- El repositorio tiene 41 descargas y 0 likes, lo que sugiere poca validación comunitaria; se recomienda evaluar en el dominio concreto antes de producción.
- No se especifica la longitud máxima de secuencia soportada; textos muy largos pueden requerir segmentación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_fra-eng-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_fra-eng
- CTranslate2: https://github.com/OpenNMT/CTranslate2
