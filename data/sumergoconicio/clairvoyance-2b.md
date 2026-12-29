# sumergoconicio/Clairvoyance-2b

## Resumen

Clairvoyance-2b es un modelo multimodal de 2,04B parámetros desarrollado por el usuario sumergoconicio, resultado de un finetune sobre LiquidAI/LFM3-VL-2B. Combina el backbone de lenguaje y visión de LFM3-VL-2B con el encoder de audio Conformer de LiquidAI/LFM3-Omni-2B, habilitando entradas de texto, imagen, vídeo y voz con salida únicamente de texto. El principal valor diferencial es la capacidad omnimodal en un checkpoint compacto orientado a dispositivos edge.

Una parte importante del proyecto Clairvoyance es la distribución de LoRAs desmontables de "deriva cero": sobre los pesos base congelados se pueden acoplar adaptadores específicos (decisiones tipadas, extracción de entidades, OCR con bounding boxes, limpieza de transcripción en inglés) para convertir un único modelo en un proveedor de inferencia multipropósito, manteniendo el comportamiento original cuando el adaptador se retira.

Su relevancia actual radica en que ofrece razonamiento, visión y ASR en un solo modelo de 2B parámetros desplegable en GPU de consumo y en herramientas de inferencia popular (llama.cpp, ONNX Runtime, MLX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3) con encoder de audio Conformer de 17 capas |
| Parametros totales | 2.039,01M (~2,04B): 1.728,80M lenguaje + 189,10M visión + 115,34M audio + 5,77M proyector de audio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos raíz en safetensors), F16, Q8_0 (GGUF), Q8F16 (ONNX) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (BF16), GGUF (F16, Q8_0), ONNX (Q8F16), MLX |

## Arquitectura y entrenamiento

Clairvoyance-2b congela al bit el backbone de lenguaje de LiquidAI/LFM3-VL-2B (1.728,80M parámetros) y la torre de visión más su proyector multimoda (189,10M parámetros). Añade el encoder de audio Conformer de 17 capas de LiquidAI/LFM3-Omni-2B (115,34M parámetros), omitiendo su decodificador de voz. El único componente entrenado es el proyector MLP de audio (6 tensores, 5,77M parámetros, un 0,28 % del total), entrenado durante 2 épocas en FP32 con datos de `facebook/voxpopuli`.

El modelo acepta texto, imagen, vídeo y audio a 16 kHz, y produce salida de texto con modo de razonamiento opcional mediante etiquetas think. Los pesos de texto, razonamiento y visión mantienen divergencia de logits de 0,0 respecto al modelo base en pruebas con PyTorch BF16 y llama.cpp Q8_0, lo que garantiza paridad de comportamiento en esas modalidades.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento opcional (etiquetas think).
- Comprensión de imagen y vídeo heredada íntegramente de LFM3-VL-2B.
- Reconocimiento automático de habla (ASR) en inglés gracias al encoder Conformer injertado.
- Conversaciones multi-turno.
- Capacidad any-to-any en la entrada (texto, imagen, vídeo, audio) con salida de texto.
- LoRAs desmontables opcionales que añaden: decisiones multimodales calibradas (`typed-decisions`), extracción de entidades y PII sin alucinación (`entity-extraction`), OCR con bounding boxes 0..1000 (`ocr-bbox`) y limpieza de transcripción ASR en inglés (`english-transcription`).
- Soporte de ejemplos de uso documentados en el repositorio para los LoRAs; no se indica soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Transcripción de reuniones y dictado: el modelo procesa voz a 16 kHz y devuelve texto; útil como endpoint compacto de ASR en entornos edge o sin acceso a modelos mayores.
- Atención al cliente multimodal: un único modelo responde a texto e imágenes enviadas por el usuario sin orquestar varios modelos.
- OCR documental con layout: con el LoRA `ocr-bbox` se obtiene Markdown estructurado con tablas y coordenadas, apropiado para digitalización de facturas y formularios.
- Extracción de entidades y PII en pipelines de datos: con `entity-extraction` se consiguen spans estructurados de una sola pasada sin generación libre, reduciendo riesgo de alucinación.
- Triaje y clasificación de mensajes: con `typed-decisions` se obtienen decisiones calibradas (elección, abstención, puntuación) útiles para enrutamiento de soporte.
- Análisis de vídeo en dispositivos con poca VRAM: al ser un modelo de 2B puede analizar capturas o clips cortos en GPU de consumo.
- Evaluación o prototipado con múltiples modalidades sin cambiar de modelo base: el comportamiento original se recupera retirando los LoRAs.

## Benchmarks y rendimiento

| Cohorte / Prueba | Splice sin alinear | Clairvoyance-2b (v1) | Línea base LFM3-Omni-2B Q8_0 |
|---|---|---|---|
| VoxPopuli `en_accented/test` (100 hablantes, Q8_0) | 119,55 % WER | 15,62 % WER | 15,34 % WER |
| VoxPopuli `en/test` (100 clips, Q8_0) | 153,13 % WER | 12,61 % WER | 6,82 % WER |
| Transcripción de entidades OOD (100 clips, Q8_0) | 55,12 % WER | 21,97 % WER | 7,22 % WER |
| Suite combinada de 300 clips (llama.cpp Q8_0) | 111,47 % WER | 16,52 % WER (285/300 mejor) | 10,26 % WER |
| NLL held-out `test` (2.141 clips, 58.896 tokens) | 1,8105 (66,58 % acc) | 0,4921 (88,37 % acc) | no disponible |

En texto e imagen, la divergencia de logits reportada es de 0,0 respecto a LFM3-VL-2B. No hay datos publicados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible; la referencia arXiv 2612.00514 figura en los metadatos pero su contenido no se proporciona.

## Requisitos de hardware

- VRAM: no se proporciona estimación explícita. Con 2,04B parámetros, en BF16 el peso bruto ronda los 4-5 GB; en Q8_0 se reduce a aproximadamente la mitad; en F16, ~4 GB. El tamaño del repositorio (20,5 GB) incluye múltiples formatos y LoRAs, no corresponde al uso en inferencia.
- GPU recomendadas: no especificadas. Por tamaño, cabría cómodamente en GPU de consumo con 8 GB o más (RTX 3060, 3070, 4060, 4070, 4090) y en GPU de datacenter (A100, H100) para batching.
- Compatibilidad con consumer GPU: sí, plausible en cualquier GPU con al menos 8 GB en cuantizaciones reducidas; no hay confirmación oficial en la documentación.
- Despliegue: transformers, llama.cpp, ONNX Runtime y MLX; no se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clairvoyance-2b | ~2,04B | no disponible | lfm1.0 | Hugging Face (sumergoconicio) |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | no disponible | Hugging Face |
| LiquidAI/LFM3-Omni-2B | no disponible | no disponible | no disponible | Hugging Face |

En transcripción, Clairvoyance-2b queda por debajo de LFM3-Omni-2B en `en/test` (12,61 % frente a 6,82 % WER) y en entidades OOD, y aproximadamente a la par en acento L2 (15,62 % frente a 15,34 %). En texto e imagen la paridad con LFM3-VL-2B es bit-exacta.

## Limitaciones y advertencias

- El Conformer de audio está congelado y solo se entrenó el proyector: la calidad ASR queda por detrás del modelo base de audio en inglés estándar.
- El proyecto reporta que entrenó solo con pares de transcripción pura; el comportamiento sobre preguntas habladas depende del backbone y no está validado con métricas específicas.
- No hay datos de sesgo documentados en la información disponible.
- Riesgo de alucinación inherente a modelos generativos; los LoRAs de extracción están orientados precisamente a mitigarlo, pero fuera de ellos no hay garantía explícita.
- La licencia lfm1.0 es "other": debe revisarse el archivo LICENSE para uso comercial antes de producción. No hay resumen de términos en la información proporcionada.
- El etiquetado de lenguas cubre 16 idiomas, pero el proyecto solo valida ASR en inglés; el rendimiento en otros idiomas de audio no está documentado.
- El recuento de parámetros figura como "sin verificar" en la información de Hugging Face, aunque la model card desglosa los componentes.
- No hay soporte confirmado de tool calling ni de function calling, pese a estar orientado a despliegue conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumergoconicio/Clairvoyance-2b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo fuente del encoder de audio: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset de audio: https://huggingface.co/datasets/facebook/voxpopuli
- Artículo arXiv referenciado en metadatos: arXiv:2612.00514 (contenido no consultado)
- LoRAs documentados en el repositorio: `loras/typed-decisions`, `loras/entity-extraction`, `loras/ocr-bbox`, `loras/english-transcription` (rutas dentro del repositorio del modelo)
