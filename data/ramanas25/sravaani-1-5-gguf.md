# RamanaS25/sravaani-1.5-gguf

## Resumen

SraVaani 1.5 GGUF es una conversión al formato GGUF del modelo de reconocimiento automático del habla SraVaani 1.5, desarrollado por ARTPARK-IISc y publicado en Hugging Face por el usuario RamanaS25. Se trata de un modelo FastConformer de aproximadamente 458 millones de parámetros con decodificador TDT (Token-and-Duration Transducer), diseñado para transcribir 67 lenguas y dialectos de la India, incluidas las 22 lenguas programadas del país, además de inglés.

El modelo resuelve el problema de la cobertura lingüística en ASR para lenguas índicas de bajos recursos, muchas de las cuales no tienen modelos de reconocimiento de voz abiertos de calidad. La conversión a GGUF permite ejecutarlo con la librería transcribe.cpp (versión 0.4.2 o superior) en hardware modesto, con tamaños de archivo de 540 MB (Q8_0) y 360 MB (Q4_K_M).

Es relevante porque ofrece una alternativa abierta (licencia MIT) para transcripción multilingüe de audio de 16 kHz mono, sin necesidad de configurar el idioma de entrada: el modelo detecta y transcribe automáticamente la lengua hablada. La conversión no modifica los pesos más allá de la cuantización, y el autor reporta una precisión equivalente a la del modelo original en las pruebas realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 458.240.134 (~458 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio local de 256 frames (~20 segundos a cada lado) en transcribe.cpp; el modelo original atiende al archivo completo |
| Tipos de cuantizacion | Q8_0 (540 MB) y Q4_K_M (360 MB); también existen conversiones F32 y F16 no subidas |
| Idiomas soportados | 67 lenguas y dialectos de la India (22 lenguas programadas) e inglés: hi, bn, mr, gu, pa, or, as, ta, te, kn, ml, ur, ne, sa, sd, ks, mai, kok, brx, doi, mni, sat, en |
| Licencia | MIT |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de 17 capas conformer con d_model de 1024, 8 cabezas de atención, d_ff de 4096, kernel de convolución 9, submuestreo con stride de profundidad 8x y 256 canales, xscaling activado, sesgos activados, atención completa y batch norm. El predictor tiene dimensión 640 con 1 capa LSTM, y el joint ReLU tiene dimensión 640. El vocabulario consta de 16.384 piezas SentencePiece con byte fallback más el token blank. Las duraciones del decodificador TDT van de 0 a 4, con un máximo de 10 símbolos por frame. El front end usa 128 bins mel a 16 kHz, ventana de 25 ms, hop de 10 ms, pre-énfasis 0.97 y normalización por característica sin dither.

La conversión se realizó a partir de la exportación FP16 TorchScript de `SraVaani1.5-epoch35.nemo` (revisión `5b421b22c0476987a216619b3705981d294826ad`), descomprimida a pesos con nombres NeMo, ensanchada sin pérdida a FP32 y convertida con el script `convert-parakeet.py` de transcribe.cpp v0.4.2. La cuantización se hizo con `transcribe-quantize`. No se dispone de información detallada sobre el conjunto de datos de entrenamiento, el número de tokens o si se aplicó RLHF/DPO; el autor remite a la model card original para esos datos.

## Capacidades

- Transcripción automática de voz (ASR) para 67 lenguas y dialectos de la India e inglés, sin necesidad de especificar el idioma de entrada.
- Detección automática del idioma hablado: el modelo escribe en la lengua que escucha.
- Escritura de palabras inglesas dentro de discurso índico en alfabeto latino.
- Procesamiento de audio de 16 kHz mono.
- Decodificador TDT con duraciones de 0 a 4 y hasta 10 símbolos por frame, lo que permite alineamiento temporal implícito.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de visión o audio más allá de la transcripción.
- No genera puntuación ni mayúsculas en la salida.

## Casos de uso

- Transcripción de reuniones y entrevistas en lenguas índicas: el modelo puede procesar audio de 16 kHz mono y transcribir automáticamente sin configurar el idioma, lo que simplifica flujos donde los participantes cambian de lengua.
- Subtitulado y accesibilidad en vídeo: con la cuantización Q8_0 (540 MB) se puede integrar en pipelines de generación de subtítulos para contenido en hindi, tamil, bengalí u otras lenguas programadas, con una precisión equivalente al modelo original según las pruebas del autor.
- Atención al cliente en centros de contacto multilingües: permite transcribir llamadas en las que el cliente habla en una lengua índica y el agente en inglés, ya que el modelo escribe palabras inglesas en alfabeto latino dentro del discurso índico.
- Archivado y búsqueda de grabaciones: la transcripción de audio histórico en lenguas de bajos recursos facilita la indexación y búsqueda textual de archivos sonoros.
- Investigación lingüística y sociolingüística: el modelo cubre 67 lenguas y dialectos, incluidas lenguas con poca representación (sánscrito, konkani, bodo, dogri, maithili, manipuri, sánscrito, etc.), lo que lo hace útil para corpus orales.
- Despliegue en dispositivos con recursos limitados: la versión Q4_K_M (360 MB) permite ejecutar ASR en equipos sin GPU dedicada o con VRAM reducida mediante transcribe.cpp.
- Integración en aplicaciones Rust: la crate `transcribe-cpp` permite cargar el modelo con `Model::load` y procesar audio en aplicaciones nativas.

## Benchmarks y rendimiento

El autor de la conversión reporta resultados de comparación entre el modelo original y las versiones cuantizadas sobre 24 clips de prueba (6 enunciados cada uno de hindi, inglés, tamil y bengalí de los conjuntos de desarrollo de FLEURS, CC-BY 4.0). La métrica es WER contra las transcripciones de FLEURS (minúsculas, sin puntuación):

| Modelo | WER | Clips idénticos al original |
|---|---|---|
| Original (FP16/FP32) | 17,9 % | — |
| Q8_0 | 17,9 % | 24 de 24 |
| Q4_K_M | 17,7 % | 17 de 24 |

La model card original reporta un WER de 14,7 % en inglés para el modelo original. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para Q8_0 y 0,4 GB para Q4_K_M, más el overhead de la aplicación.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del modelo, cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1050 o superior, RTX 3060, RTX 4090) y también en CPU.
- Opciones de despliegue: transcribe.cpp 0.4.2 o superior (crate Rust `transcribe-cpp`, función `Model::load`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SraVaani 1.5 GGUF | ~458 M | Ventana local de ~20 s por lado en transcribe.cpp | 67 lenguas índicas + inglés | MIT | GGUF |
| SraVaani 1.5 (original) | ~458 M | Archivo completo | 67 lenguas índicas + inglés | MIT | TorchScript/NeMo |
| Modelos ASR específicos de inglés | No disponible | No disponible | Inglés | No disponible | No disponible |

No se dispone en la información proporcionada de datos comparativos con otros modelos ASR de la misma categoría (como Whisper o modelos índicos específicos) más allá de la observación del autor de que la precisión en inglés está muy por debajo de los modelos específicos de inglés (14,7 % WER en la model card original).

## Limitaciones y advertencias

- La salida no incluye puntuación ni mayúsculas.
- Urdu y cachemir: el modelo original necesita decodificación restringida por idioma (bloqueando tokens de otros alfabetos) para escribirlos en escritura árabe; sin esa restricción, suele escribirlos en devanagari. transcribe.cpp no aplica esa restricción, por lo que se debe esperar devanagari para esas dos lenguas.
- La precisión en inglés es muy inferior a la de modelos específicos de inglés (14,7 % WER en la model card original).
- Grabaciones largas: transcribe.cpp usa atención local (256 frames, unos 20 segundos a cada lado) donde el original atiende al archivo completo; la salida para clips de menos de unos 20 segundos no se ve afectada.
- La conversión es solo de formato: los pesos no cambian salvo por la cuantización; todos los créditos del modelo corresponden a sus autores.
- Licencia MIT: permite uso comercial, pero se debe citar el trabajo de los autores (Pulikodan et al., 2026, arXiv:2608.08235).
- El modelo no acepta configuración de idioma: escribe la lengua que escucha, lo que puede ser problemático en audio con mezcla de lenguas no previstas.
- No se dispone de información sobre sesgos conocidos ni sobre el conjunto de datos de entrenamiento en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RamanaS25/sravaani-1.5-gguf
- Modelo base original: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Paper (arXiv): https://arxiv.org/abs/2608.08235
- Conjuntos de evaluación FLEURS (CC-BY 4.0): no se proporciona enlace directo en la información disponible.
