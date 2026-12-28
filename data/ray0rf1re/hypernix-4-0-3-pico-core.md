# ray0rf1re/hyperNix.4.0.3-pico-core

## Resumen

hyperNix.4.0.3-pico-core es un modelo de lenguaje base de 3,53 millones de parámetros (3.530.900 pesos) desarrollado por el usuario ray0rf1re bajo la arquitectura propietaria hypernix0x-v3. Se trata de un modelo de investigacion de escala extremadamente pequena, entrenado integramente en una unica GTX 1080 de 8 GB, lo que lo convierte en una demostracion de entrenamiento de bajo coste mas que en una herramienta de produccion.

El modelo resuelve la generacion de texto en ingles con un vocabulario de solo 6.147 tokens y una longitud maxima de secuencia de 1.664 tokens. Su relevancia actual es limitada pero documental: muestra un pipeline completo y reproducible (checkpoint inicial, datos, hiperparametros, curva de perdida) para quien quiera estudiar entrenamiento de transformers pequenos desde cero. No es un modelo de chat ni tiene ajuste de instrucciones.

La model card no publica resultados de benchmarks y remite explicitamente al futuro modelo de chat 4.0.3 Pico para las metricas comparativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de atencion (hypernix0x-v3) con ventana y chunks; 4 capas, 4 cabezas de atencion, 2 cabezas KV, dimension de cabeza 48 |
| Parametros totales | 3.530.900 (3,53 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.664 tokens (ventana 512, chunk 64, 8 slots de dimension 64) |
| Tipos de cuantizacion | No disponible (el autor reporta inferencia zero-shot en float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC-1.0 (personalizada, declarada como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura hypernix0x-v3 usa 4 capas con anchura de 192, 4 cabezas de atencion y 2 cabezas KV, anchura de feed-forward de 704, y un mecanismo de ventana/chunk (512/64) con 8 slots de dimension 64. El vocabulario es de 6.147 tokens con embeddings atados (tied embeddings), una eleccion coherente para un modelo tan pequeno que reduce el espacio de parametros y adapta el tokenizer al corpus. La longitud maxima de secuencia es de 1.664 tokens.

El entrenamiento parte del checkpoint `hyperNix.4.0.3-pico-init` (no de pesos aleatorios) y consumio 443.023.360 tokens nuevos en 4.160 pasos de 106.496 tokens cada uno, durante 21,5 horas en una GTX 1080 (aproximadamente 5.700 tokens/s). El optimizador fue AdamW (betas 0.9/0.95, weight decay 0.1, grad clip 1.0) con 400 pasos de warmup hasta 8e-4, fase de plateau y decaimiento coseno en los ultimos 832 pasos hasta 8e-5. La perdida en validacion bajo de 4.011 a 3.105 y no se omitio ningun paso. Como control de estabilidad, se limita la norma de las filas del embedding a 4 veces la norma mediana al inicio y tras cada paso.

La composicion del corpus es mixta: fineweb_edu (255.012.992 tokens), cosmopedia_v2 (125.006.336 tokens), wikipedia (45.002.880 tokens) y finemath (18.001.152 tokens). No se menciona uso de RLHF ni DPO; es un modelo puramente base.

## Capacidades

- Generacion de texto en ingles sin instrucciones (modelo base, no chat).
- Continuacion de prompts cortos con temperatura y top-p configurables mediante la API de generacion de PyTorch.
- Vocabulario reducido de 6.147 tokens, adecuado para corpus en ingles de dominio general y textos educativos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni capacidades multimodales.
- No hay modo de razonamiento explicito ni etiquetas think.
- Sin ajuste de seguridad (safety tuning) segun indica el propio autor.

## Casos de uso

- Experimentacion didactica en entrenamiento de LLMs: el modelo permite reproducir un pipeline completo (preentrenamiento, hiperparametros, curva de perdida) en hardware de 8 GB, util para cursos y articulos metodologicos.
- Investigacion sobre tokenizers de bajo vocabulario: con 6.147 tokens, sirve para estudiar el compromiso entre cobertura de idioma y longitud de secuencia en contextos de 1.664 tokens.
- Prototipado de pipelines de inference con Hugging Face y la libreria hypernix: permite validar el flujo de carga, tokenizacion y generacion antes de escalar a modelos mayores.
- Analisis de estabilidad de embeddings: la restriccion de normas de fila a 4 veces la mediana hace interesante su uso como caso de estudio de regularizacion.
- Generacion de texto de baja calidad para pruebas de carga y benchmark de frameworks de serving (vLLM, llama.cpp, Ollama, TGI) cuando no se requiere calidad semantica, solo parametros y latencia.
- Comparativa de arquitecturas pequenas con checkpoints propios: util como baseline de referencia por su bajo numero de parametros (3,53 M) frente a modelos de decenas o cientos de millones.
- Docencia sobre limitaciones de modelos base: la model card incluye un ejemplo sin editar con texto incoherente, util para ilustrar el efecto del tamano de modelo y del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas se publicaran tras completar el modelo de chat 4.0.3 Pico y que ArithMark-4 se evalua solo mediante mantenedores del Open SLM Leaderboard.

## Requisitos de hardware

- Inferencia en float32: 3,53 M de parametros son unos 14 MB de pesos; cabe en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: ninguna especifica. El autor uso una GTX 1080 (8 GB) para el entrenamiento; para inferencia basta una GTX 1050 Ti, una RTX 3050 o incluso una iGPU reciente, aunque no hay datos de latencia.
- Cabe en GPU consumer: si, en practicamente todas, incluidas soluciones integradas.
- Opciones de despliegue: la model card solo documenta la libreria Python `hypernix[wrap]==0.73.3` (`from_pretrained`, `generate`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput estimados: no disponibles. Como referencia de entrenamiento, el modelo proceso 5.700 tokens/s en la GTX 1080, pero no hay mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyperNix.4.0.3-pico-core | 3,53 M | 1.664 | en | MITNC-1.0 (other) | Hugging Face, libreria hypernix |
| SmolLM2-135M | 135 M | 8.192 | en | Apache 2.0 | Hugging Face, transformers |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingue | Apache 2.0 | Hugging Face, transformers |
| TinyStories (33M) | 33 M | 512 | en | MIT | Hugging Face, transformers |

La comparativa es cualitativa: no hay benchmarks publicados del modelo hyperNix, por lo que no se puede ordenar por rendimiento. En terminos de tamano es 38 veces menor que SmolLM2-135M y 140 veces menor que Qwen2.5-0.5B; su contexto es tambien el mas corto de la tabla.

## Limitaciones y advertencias

- Modelo base, no ajustado al chat: las respuestas a preguntas directas no son fiables ni siguen formato de asistente.
- El propio autor advierte: "A tiny research model. Expect wrong facts, incoherent text, broken code and bad arithmetic."
- El ejemplo sin editar de la model card produce texto incoherente ante un prompt simple, lo que evidencia la baja calidad de la generacion actual.
- Sin safety tuning: puede generar contenido sesgado, ofensivo o inapropiado sin filtros.
- Contexto muy limitado (1.664 tokens) y vocabulario de 6.147 tokens: insuficiente para tareas de razonamiento, codigo o multi-turno largo.
- Solo ingles: no hay soporte documentado de otros idiomas.
- Licencia MITNC-1.0: los terminos exactos no estan detallados en la informacion disponible; ademas, los datasets de entrenamiento conservan sus propios terminos, lo que anade incertidumbre sobre uso comercial.
- Repo de 0,0 GB y solo 22 descargas, sin likes ni issues: senal de proyecto personal en fase temprana, sin garantia de mantenimiento.
- Dependencia de la libreria hypernix 0.73.3, no estandar; la integracion con ecosistemas convencionales (vLLM, llama.cpp) no esta documentada.
- No hay datos de benchmarks, latencia ni cuantizacion; no recomendable para evaluaciones comparativas serias hasta que se publiquen resultados.

## Enlaces

- Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.3-pico-core
- Repositorio de la libreria HyperNix: https://github.com/trail-b1az3r/HyperNix-pip
- Resultado de busqueda web sin relacion con el modelo (descartado): https://www.thescore.com/nhl/news/3693813/canadiens-larkin-slafkovsky-out-4-6-weeks
