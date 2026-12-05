# OpenFormosa/barbet-1b-structured-sft

## Resumen

Barbet 1B Structured SFT es un ajuste fino supervisado (SFT) de un modelo de lenguaje de aproximadamente 1.118 millones de parametros, desarrollado por OpenFormosa a partir del modelo base Barbet 1B. Su proposito no es el chat generalista, sino actuar como "columna vertebral textual" para sistemas de reconocimiento automatico del habla (ASR), sintesis de voz (TTS), OCR y traduccion automatica (MT): procesa candidatos, decide lecturas, extrae campos y pos-edita resultados en formatos estructurados muy concretos.

El modelo parte de una arquitectura hibrida de 29 capas que combina atencion y capas Mamba, con un limite de contexto configurado de 1.048.576 tokens. El entrenamiento se realizo sobre las 980.000 muestras de entrenamiento del dataset `voidful/barbet-sft` durante una epoca completa, con 1.490.165.039 tokens de entrada, de los cuales 225.601.357 corresponden a respuestas del asistente que participan en la loss.

Es relevante ahora porque demuestra un patron habitual en modelos pequenos especializados: mejoras drasticas en la tarea para la que se entrena (NLL de 1,69 a 0,0029 en ASR) a costa de un deterioro medible en capacidades generales (codigo -27,4% en BPB, matematicas -16,2%). La model card es inusualmente honesta sobre estas limitaciones, lo que lo convierte en un caso de estudio util para quien disene pipelines de datos sinteticos y SFT estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido atencion/Mamba, 29 capas |
| Parametros totales | 1.118.799.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens configurados; muestra de entrenamiento mas larga: 168.442 tokens |
| Tipos de cuantizacion | no disponible (pesos BF16, con 336 parametros Mamba en FP32) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (pesos SFT, codigo y documentacion; componentes de terceros y dataset completo con sus propias condiciones) |
| Formato de pesos | safetensors, con codigo personalizado (`trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base Barbet 1B: 29 capas que mezclan mecanismos de atencion con capas Mamba, lo que permite manejar secuencias muy largas con un coste de memoria menor que un transformer denso equivalente. Los pesos se cargan en BF16, salvo 336 parametros de las capas Mamba que deben mantenerse en FP32; la model card advierte explicitamente de no aplicar `.half()` ni `.bfloat16()` al modelo completo, sino usar el cargador `load_barbet` incluido en el repositorio.

El SFT se ejecuto sobre las 980.000 muestras de entrenamiento del dataset `voidful/barbet-sft` (revision fijada), con validacion y test excluidos de la actualizacion de parametros y sin solapamiento de grupos de origen ni prompts entre splits. El dataset es sintetico y determinista, y cubre 51 familias de tareas con cuatro formatos de salida estructurada. El entrenamiento uso 8 GPU H200 NVL, pesos maestros en FP32 con estados AdamW, autocast BF16, learning rate pico de 1e-5, 3% de warmup, decaimiento coseno hasta el 10% del pico y batch efectivo de 128 muestras. Se anadio una plantilla de chat nueva usando marcadores de rol ya presentes en el tokenizer (`<|system|>`, `<|user_channel|>`, `<|assistant_channel|>`, cierre `</s>`), sin modificar el vocabulario.

## Capacidades

- Generacion de texto estructurado en formatos JSON-like definidos por el dataset, con campos como `decision`, `evidence`, `confidence_target` y `quality_score`.
- Procesamiento de candidatos ASR: seleccion y correccion de transcripciones alternativas.
- Tareas TTS: determinacion de lectura y juicio de contenido para texto que se convertira en voz.
- Procesamiento de candidatos OCR: seleccion y correccion de texto reconocido en imagen.
- Traduccion: juicio de candidatos de traduccion y posedicion.
- Extraccion de campos y numeros en documentos largos (hasta 8K y 128K tokens en las pruebas del autor, con resultados limitados).
- Seguimiento de instrucciones solo en el formato de peticion estructurado del dataset; sin capacidad fiable de instrucciones libres.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a chino e ingles; el rendimiento en japones/coreano y multilingue general se degrada ligeramente.
- Modo thinking, vision o audio: no disponible (el modelo es solo texto; audio e imagen requieren codificadores/decodificadores externos).

## Casos de uso

- Posedicion de traduccion automatica: el modelo recibe el texto origen, una o varias propuestas de traduccion y debe emitir una decision estructurada con evidencia; encaja en pipelines donde ya existe un motor MT y se necesita un filtro o corrector ligero de 1B parametros.
- Seleccion de hipotesis ASR: dado un conjunto de transcripciones candidatas y metadatos, el modelo elige la mejor y devuelve el campo `decision` con justificacion; util para sistemas de reconocimiento de voz con multiples decodificadores.
- Normalizacion de texto para TTS: decidir como debe leerse un texto (numeros, abreviaturas, simbolos) y emitir la lectura en el formato esperado por el sintetizador, reduciendo errores de pronunciacion.
- Limpieza de salida OCR: filtrar y corregir candidatos de reconocimiento optico antes de indexar documentos, con salida estructurada que incluye confianza sintetica.
- Generacion de datos de entrenamiento para modelos mayores: usar el modelo como anotador de bajo coste en tareas estructuradas, aprovechando su alta tasa de formato parseable (100% en las pruebas del autor) para producir pares de instruccion-respuesta.
- Evaluacion de pipelines de datos sinteticos: servir como referencia para medir cuanto se degrada un modelo pequeno al especializarlo, comparando BPB antes y despues del SFT en codigo, matematicas y multilingue.
- Extraccion controlada de campos en documentos largos: en escenarios con plantillas fijas y texto repetitivo, el modelo muestra NLL bajo en respuestas a 8K tokens, aunque la exactitud estricta es baja; adecuado solo con verificacion posterior.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor sobre el split de test fijo (1.020 muestras de NLL y 408 generaciones greedy, limite de 2.048 tokens):

| Categoria | Base NLL | SFT NLL | Base canonical exact | SFT canonical exact | SFT formato parseable |
|---|---:|---:|---:|---:|---:|
| ASR | 1,6994 | 0,0029 | 0,0% | 56,2% | 100,0% |
| TTS | 1,6405 | 0,0027 | 0,0% | 59,4% | 100,0% |
| OCR | 1,6231 | 0,0026 | 0,0% | 60,0% | 100,0% |
| MT | 1,5686 | 0,0024 | 0,0% | 40,6% | 100,0% |

Coincidencia de campos individuales (`decision` y `evidence`):

| Categoria | Base decision | SFT decision | Base evidence | SFT evidence |
|---|---:|---:|---:|---:|
| ASR | 0/48 (0,0%) | 48/48 (100,0%) | 0/48 (0,0%) | 48/48 (100,0%) |
| TTS | 0/32 (0,0%) | 32/32 (100,0%) | 0/32 (0,0%) | 32/32 (100,0%) |
| OCR | 0/40 (0,0%) | 40/40 (100,0%) | 0/40 (0,0%) | 40/40 (100,0%) |
| MT | 0/32 (0,0%) | 32/32 (100,0%) | 0/32 (0,0%) | 32/32 (100,0%) |

Capacidad de texto general (holdout de 6.955 muestras, BPB, menor es mejor):

| Categoria | Base BPB | SFT BPB | Variacion relativa |
|---|---:|---:|---:|
| zh_tw_zh | 1,1399 | 1,1756 | +3,13% |
| math | 0,6890 | 0,8007 | +16,21% |
| ja_ko | 0,9680 | 0,9833 | +1,58% |
| english_general | 0,8615 | 0,8727 | +1,30% |
| code | 0,7154 | 0,9111 | +27,36% |
| multilingual | 1,1374 | 1,1679 | +2,69% |

Prueba de 16 instrucciones libres nuevas (coincidencia literal): 0/16 tanto en base como en SFT. Prueba de extraccion de numeros en contexto largo: 0/4 exact en 8.192 y 131.072 tokens para ambos modelos, con NLL de respuesta de 0,0046 (SFT, 8K) y 2,1821 (SFT, 128K).

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.118 millones de parametros en BF16, los pesos ocupan aproximadamente 2,2 GB; sumando overhead de activaciones y cache, se puede inferir en GPUs con 8 GB o mas.
- GPU recomendadas: H200 NVL para entrenamiento (8 unidades); para inferencia basta una RTX 3090, RTX 4090, A10, L4 o similar.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 6-8 GB de VRAM.
- Opciones de despliegue: el modelo requiere codigo personalizado (`trust_remote_code`) y un cargador especifico (`load_barbet`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La inferencia de referencia usa PyTorch 2.11.0 con extensiones nativas compiladas sin aislamiento de build.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Barbet 1B Structured SFT | 1.118.799.096 | 1.048.576 (configurado) | SFT estructurado para ASR/TTS/OCR/MT | Apache-2.0 | Hugging Face (pesos SFT) |
| Barbet 1B base | no disponible | 1.048.576 | Modelo base hibrido atencion/Mamba | no disponible | Acceso controlado |
| Qwen2.5-1.5B-Instruct | ~1.500 millones | 32.768 | Chat generalista e instrucciones | Apache-2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1.700 millones | 8.192 | Chat generalista ligero | Apache-2.0 | Hugging Face |

La comparacion con modelos generalistas es solo orientativa: Barbet Structured SFT no compite en chat libre ni en codigo, sino en tareas estructuradas concretas. No se dispone de benchmarks cruzados con estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad de instrucciones libres practicamente nula: 0/16 en la prueba del autor; los fallos consisten en repetir el enunciado o continuar con texto irrelevante.
- Deterioro en capacidades generales tras el SFT: codigo -27,36% en BPB y matematicas -16,21%; no debe usarse como modelo generalista.
- El campo `confidence_target` proviene de una prior sintetica y no esta calibrado como probabilidad real de acierto.
- La exactitud estricta (canonical exact) es moderada incluso en la tarea objetivo (40,6%-60,0%), aunque la coincidencia de campos individuales sea del 100%; en 189 casos la unica diferencia fue `confidence_target` y en 5 casos tambien `quality_score` y el motivo de revision manual.
- El dataset de entrenamiento es sintetico y determinista; los tipos de tarea y el fraseo pueden ser muy similares entre splits, lo que limita la generalizacion a datos reales.
- La capacidad de contexto largo no esta demostrada: en 128K solo acerto la pregunta cercana al final y con continuacion sobrante; el resultado de 1M del modelo base no se traslada a esta version.
- Solo texto: no procesa audio ni imagenes directamente; requiere codificadores y decodificadores externos entrenados con datos propios.
- Idiomas limitados a chino e ingles; el rendimiento en japones/coreano y multilingue se degrada.
- Licencia Apache-2.0 para pesos SFT, codigo y documentacion, pero los componentes de terceros y el dataset completo mantienen sus propias condiciones; revisar `LICENSE` y `NOTICE.md` antes de uso comercial.
- Requiere cargar los pesos con el cargador incluido y mantener los parametros Mamba en FP32; un casting global a BF16 o FP16 puede romper la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/OpenFormosa/barbet-1b-structured-sft
- Model card en ingles: https://huggingface.co/OpenFormosa/barbet-1b-structured-sft/blob/main/README.en.md
- Repositorio GitHub: https://github.com/voidful/barbet-structured-sft
- Sitio de documentacion: https://voidful.github.io/barbet-structured-sft/zh.html
- Documentacion de inferencia: https://github.com/voidful/barbet-structured-sft/blob/main/docs/usage.md
- Codigo de entrenamiento: https://github.com/voidful/barbet-structured-sft/tree/main/training
- Dataset de SFT: https://huggingface.co/datasets/voidful/barbet-sft
- Modelo base (acceso controlado): https://huggingface.co/OpenFormosa/barbet-1b-base/tree/pre-sft-20260916
