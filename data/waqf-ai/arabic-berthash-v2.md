# Waqf-AI/arabic-berthash-v2

## Resumen

ArabicBertHash v2 es un codificador (encoder) de lenguaje en arabe para modelado de lenguaje enmascarado (masked language modeling), desarrollado por Waqf-AI. Con 49,41 millones de parametros totales, de los cuales 16,25 millones corresponden al codificador, el modelo combina una representacion compacta de tokens aprendida con un transformer de seis capas. Su innovacion principal reside en sustituir la tabla de embeddings densa por un codigo aprendido de 8 dimensiones por token, proyectado a un espacio oculto de 512 dimensiones, lo que reduce el modulo de embedding de entrada a 516K parametros, aproximadamente 63,5 veces menos que una tabla densa equivalente de 64.001 x 512.

El modelo emplea una arquitectura transformer bidireccional con 6 capas, tamano oculto de 512, 8 cabezas de atencion de 64 dimensiones cada una, normalizacion RMSNorm (incluida la normalizacion de Q/K), codificacion posicional RoPE con theta 10.000 y capas feed-forward SwiGLU con tamano intermedio de 1.024. El vocabulario es de 64.001 tokens, con una ventana de entrada recomendada de 1.024 tokens, aunque la configuracion admite hasta 2.048 posiciones.

Es relevante porque explora una via poco habitual para reducir el coste de los embeddings en modelos de lenguaje, manteniendo una cabeza MLM de vocabulario completo. El checkpoint esta publicado en FP32 safetensors (unos 198 MB), con licencia Apache-2.0 y solo para arabe. Su pipeline declarado es fill-mask, y requiere `trust_remote_code=True` por usar codigo personalizado de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (BERT-style) con codigos de token aprendidos de 8 dimensiones y proyeccion compartida a 512 |
| Parametros totales | 49.413.906 |
| Parametros activos | No aplica (no es MoE) |
| Parametros del codificador | 16.253.712 |
| Parametros de la cabeza MLM | 33.160.194 |
| Parametros del modulo de embedding de entrada | 516.112 |
| Capas / tamano oculto / cabezas | 6 / 512 / 8 (64 dimensiones por cabeza) |
| Longitud de contexto | 1.024 tokens recomendados; configuracion admite 2.048 posiciones (calidad no evaluada mas alla de 1.024) |
| Tipos de cuantizacion | No disponible (solo se publican pesos FP32 safetensors) |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors FP32 (aproximadamente 198 MB) |
| Vocabulario | 64.001 tokens (64K base + [MASK]) |
| Normalizacion | RMSNorm, incluida normalizacion de Q/K |
| Feed-forward | SwiGLU, tamano intermedio 1.024 |
| Codificacion posicional | RoPE, theta 10.000 |
| Dropout de entrenamiento | 0,1 (hidden y attention) |
| Cabeza MLM | Transformacion estilo BERT, normalizacion y decodificador de vocabulario no atado (untied) |
| Libreria | Transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder bidireccional de seis capas con tamano oculto 512 y 8 cabezas de atencion de 64 dimensiones. La peculiaridad estructural es la representacion de tokens: cada token del vocabulario tiene un codigo aprendido de 8 dimensiones (tabla de 64.001 x 8, con 512.008 parametros), que se normaliza con RMSNorm y se expande mediante una proyeccion compartida sin sesgo de 8 a 512 dimensiones. El modulo completo de codigo de token, incluyendo proyeccion y normalizacion, suma 516.112 parametros. Ademas, el modelo incorpora embeddings de tipo de token (2 x 512), RoPE con theta 10.000 para posiciones, RMSNorm en todo el bloque (incluida la normalizacion de Q/K) y capas feed-forward SwiGLU con tamano intermedio 1.024.

La cabeza MLM es de estilo BERT, con transformacion, normalizacion y decodificador de vocabulario no atado, y concentra la mayor parte de los parametros (33,16 millones de los 49,41 totales). El entrenamiento uso ventanas de 1.024 tokens y un corpus que combina Wikipedia en arabe y FineWeb-2, preparado como 51.492.343 ejemplos tokenizados. La model card no detalla el numero total de tokens vistos ni si hubo fases de RLHF o DPO; al tratarse de un encoder MLM, no se documenta alineacion por preferencias. El tokenizador incluido tiene un vocabulario base de 64K mas `[MASK]` (ID 64.000) y no requiere segmentacion externa del arabe.

## Capacidades

- Prediccion de palabras enmascaradas (fill-mask) sobre texto en arabe, con salida de probabilidades por token del vocabulario completo.
- Extraccion de caracteristicas de texto: el codificador devuelve un vector de 512 dimensiones por token, util para pooling y representaciones de frase.
- Generacion de representaciones para clasificacion y recuperacion (retrieval), previo entrenamiento de una cabeza de tarea o proyeccion sobre los datos propios.
- Modelado de lenguaje bidireccional, adecuado para comprension de texto mas que para generacion autoregresiva.
- Capacidades multilingues: limitadas al arabe; no se declara soporte de otras lenguas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo ni de instrucciones).
- Capacidades especiales: representacion compacta de tokens mediante codigos aprendidos de 8 dimensiones; no dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de palabras enmascaradas en arabe: el modelo rellena huecos en frases arabes con probabilidades por token, util para correccion ortografica asistida, autocompletado de plantillas y analisis linguistico.
- Extraccion de caracteristicas para clasificacion de texto arabe: se usa el codificador para obtener vectores de 512 dimensiones por token y se entrena una cabeza de clasificacion (por ejemplo, deteccion de toxicidad o clasificacion de noticias) sobre datos propios.
- Recuperacion de informacion y busqueda semantica en arabe: con pooling de los estados ocultos y una proyeccion entrenada, se generan embeddings de frase para indexar y recuperar documentos en arabe.
- Preentrenamiento base para tareas de comprension del arabe: al ser un encoder MLM compacto (16,25M parametros en el codificador), sirve como inicializacion para ajuste fino en tareas de NLP arabe con recursos limitados.
- Analisis de similitud textual y deduplicacion: los vectores de frase normalizados permiten comparar documentos arabes por similitud coseno en pipelines de curaduria de datos.
- Prototipado e investigacion sobre embeddings compactos: el diseno de codigos de 8 dimensiones con proyeccion compartida es un banco de pruebas para estudiar la reduccion del modulo de embedding en modelos de lenguaje.
- Entornos con restricciones de memoria: al ocupar unos 198 MB en FP32 y tener un codificador de 16,25M parametros, puede ejecutarse en CPU o en GPU de gama baja para experimentos de fill-mask y extraccion de caracteristicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion de retrieval con una proyeccion aprendida, pero no proporciona cifras numericas de MMLU, HumanEval, GSM8K ni de tareas MLM estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 200 MB en FP32 para los pesos (198 MB); con overhead de activaciones y tokenizador, menos de 1 GB para lotes pequenos a 1.024 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es lo bastante pequeno para ejecutarse en GPU de gama baja o incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090), asi como en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (probado con Python 3.13, PyTorch 2.13.0 y Transformers 5.14.1). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al ser un encoder MLM con codigo personalizado, la integracion en esos motores no esta garantizada.
- Latencia y throughput estimados: no disponible.
- Nota: la model card indica `inference: false` en los metadatos, aunque incluye ejemplos de inferencia; conviene revisar el codigo personalizado antes de usarlo en produccion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada. Como referencia estructural, se puede contrastar con encoders BERT de tamanos similares, pero sin cifras de benchmarks no es posible una comparacion cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ArabicBertHash v2 | 49,41M totales (16,25M codificador) | 1.024 recomendados (2.048 configurados) | Apache-2.0 | Hugging Face, requiere `trust_remote_code` |
| BERT-base multilingue | 177M | 512 | Apache-2.0 | Hugging Face |
| AraBERT (variantes base) | ~136M | 512 | Apache-2.0 | Hugging Face |

La comparacion de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta arabe; no se declara ni evalua el rendimiento en otras lenguas.
- Es un encoder MLM, no un modelo generativo ni de instrucciones: no sirve para chat, agentes ni generacion autoregresiva.
- La calidad mas alla de 1.024 tokens no ha sido evaluada, aunque la configuracion admita 2.048 posiciones.
- Las probabilidades softmax de la cabeza MLM no son puntuaciones calibradas de confianza factual; pueden producir predicciones plausibles pero incorrectas.
- Riesgo de sesgos heredados del corpus de entrenamiento (Wikipedia en arabe y FineWeb-2), sin documentacion de mitigacion.
- Requiere `trust_remote_code=True` por el codigo personalizado de Transformers; conviene revisar el codigo y fijar una revision del repositorio para uso reproducible.
- La model card indica `inference: false` en los metadatos, lo que puede afectar a la carga automatica en algunos entornos.
- Para clasificacion o retrieval es necesario entrenar y validar una cabeza de tarea o proyeccion sobre datos propios; el checkpoint solo incluye la cabeza MLM.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda verificar las condiciones de los datasets de origen (FineWeb-2 y Wikipedia) si se redistribuye el modelo o datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Waqf-AI/arabic-berthash-v2
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Ejemplo de inferencia incluido en el repositorio: `example.py`
- Imagen de arquitectura incluida en el repositorio: `assets/model-architecture.svg`
- Banner del modelo: `assets/arabic-berthash-v2-banner.png`
- Requisitos de dependencias: `requirements.txt`
