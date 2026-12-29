# UnimeType/Transliteration-4B-GGUF

## Resumen

UnimeType Transliteration-4B-GGUF es un modelo de 4.200 millones de parametros derivado de Qwen/Qwen3.5-4B, ajustado por UnimeType para tareas de transliteracion: convertir texto escrito en sistemas romanizados (Pinyin, Romaji, Hinglish, Arabizi, hindi romanizado) a su sistema de escritura nativo (chino, japones, devanagari, arabe). El modelo esta disenado para procesar mensajes de varios idiomas y preservar en el resultado los literales protegidos: palabras inglesas, URL, fragmentos de codigo, numeros y puntuacion.

Se distribuye en formato GGUF cuantizado a Q8_0, con un unico archivo orientado a inferencia local en llama.cpp. El autor lo mantiene publico por compatibilidad retrospectiva, pero lo marca como version superada (superseded) por lanzamientos posteriores de la misma familia (3.0, 3.4 y 3.5, en variantes de 0.8B a 9B). Su relevancia practica radica en que es un modelo pequeno (4B) que corre en portatiles y estaciones con memoria unificada, aportando una capa de conversion determinista con temperatura 0 y modo de razonamiento desactivado.

Los metadatos del Hub indican 4.205.751.296 parametros, repo de 9,0 GB, licencia Apache 2.0, 332 descargas y fecha de creacion 6 de septiembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo derivado de Qwen/Qwen3.5-4B (detalles de capas y atencion no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible en la informacion del modelo; en el ejemplo de ejecucion de llama.cpp se usa `-c 16384` |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits); el autor apunta a variantes Safetensors y MLX 6-bit en otros repos |
| Idiomas soportados | en, zh, ja, hi, ar (etiquetados en el Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; tambien Safetensors y MLX 6-bit en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta para una tarea especifica de transliteracion ("Convert"). La model card describe explicitamente que debe usarse con temperatura 0, con el razonamiento desactivado (`--reasoning off` y `enable_thinking:false` como argumento de plantilla de chat) y con una instruccion que indique un unico idioma destino y solicite solo el texto convertido. El autor aclara que el modelo es de conversion, no de traduccion, pulido ni explicacion.

No se publican en la informacion disponible detalles del dataset de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO) ni innovaciones de arquitectura propias sobre la base Qwen3.5-4B. El autor indica que los resultados de evaluacion corresponden a la ejecucion de su pipeline de produccion de Convert (con prompts propios y enrutado local en 20 casos), y advierte que no constituyen un benchmark ciego independiente.

## Capacidades

- Transliteracion de Pinyin a chino simplificado, Romaji a japones, hindi romanizado/Hinglish a devanagari y Arabizi a arabe (segun los tags y ejemplos de la card).
- Preservacion de literales protegidos: palabras en ingles, URL, fragmentos de codigo, numeros, secuencias de puntuacion y saltos de linea.
- Generacion de texto conversacional (tag "conversational" y pipeline text-generation).
- Compatible con endpoints estilo OpenAI (`/v1/chat/completions`) via llama-server.
- Modo de razonamiento desactivable mediante argumento de plantilla (`enable_thinking`).
- Salida determinista con temperatura 0, adecuada para pipelines que sustituyen texto en lugar de reescribirlo.
- No dispone de vision, audio ni capacidades multimodales en la informacion disponible.

## Casos de uso

- Teclados y metodos de entrada (IME) locales: el modelo convierte en tiempo de edicion Pinyin o Romaji al sistema de escritura nativo, con un tamano de 4B y Q8_0 que cabe en portatil; el autor distribuye un teclado propio y una demostracion en Spaces.
- Normalizacion de mensajes de chat multilingues: en conversaciones en las que los usuarios mezclan ingles, URLs y codigo dentro de texto romanizado, el modelo devuelve la transliteracion preservando esos literales, algo util para moderacion o indexacion.
- Busquedas en texto no romanizado: convertir consultas antes de pasarlas a un buscador o indice en chino, japones, hindi o arabe sin cambiar los terminos tecnicos en ingles ni las URL.
- Limpieza de formularios y formularios web: trasladar los datos introducidos en sistema romanizado al alfabeto nativo antes de almacenarlos, manteniendo intactos numeros y etiquetas de codigo.
- Canalizacion en aplicaciones de accesibilidad: convertir texto romanizado a modo de lectura en el idioma nativo con llama.cpp en dispositivo, usando el ejemplo de servidor local OpenAI-compatible documentado por el autor.
- Integracion en pipelines automatizados de preprocesado de datos: dado que el autor recomienda temperatura 0 y salida de texto convertido unicamente, el modelo se puede encadenar con un validador de literales protegidos (URL, codigo, numeros) para auditar la salida.
- Prototipos de conversion offline en Apple Silicon: el autor documenta ejecucion con llama.cpp Metal en un M5 Pro con 48 GB, util cuando no se quiere enviar datos a un servicio en la nube.

## Benchmarks y rendimiento

Resultados observados por el autor con Q8_0 y el entorno de produccion (Apple silicon, 6 de septiembre de 2026). El propio autor advierte de que son resultados de pipeline (con enrutado local en 20 casos), no de modelo aislado ni benchmark ciego independiente:

| Comprobacion del pipeline de produccion | Resultado |
|---|---:|
| Suite fija de conversion, salida exacta aceptada | 101 / 127 |
| Suite de contexto conversacional, acuerdo exacto con referencia valida | 14 / 71 |
| Comprobaciones de estructura de contexto y conteo de literales protegidos | 74 / 76 |
| Conteo y orden de literales protegidos, casos elegibles | 31 / 32 |
| Preservacion de palabras latinas, casos elegibles de suite fija | 47 / 48 |
| Preservacion de URL, casos de contexto | 16 / 16 |
| Preservacion de fragmentos de codigo, casos de contexto | 16 / 16 |
| Preservacion de literales numericos, casos de contexto | 16 / 16 |
| Preservacion de secuencias de puntuacion, casos de contexto | 15 / 16 |

Caveats declarados por el autor: cinco referencias invalidas se excluyen del acuerdo de contexto; las referencias de contexto son generadas por modelo y no revisadas por hablantes nativos; el orden de alias no quedo fijado entre procesos, por lo que las puntuaciones no establecen una mejora controlada sobre MLX; y las pruebas de preservacion comparan conteos y orden de literales.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q8_0 y 4,2B parametros, en torno a 4,5–5 GB de pesos mas overhead de contexto; no se ha declarado una cifra minima por parte del autor.
- El autor solo valido la ejecucion en llama.cpp nativo con Metal sobre un Apple M5 Pro con 48 GB de memoria unificada.
- GPU recomendadas: no disponibles. El autor indica que CUDA (NVIDIA), ROCm (AMD), iOS, Android y LM Studio no estan verificados para este archivo.
- Cabe en GPU de consumo: no hay validacion publicada; por tamano y cuantizacion Q8_0 es compatible con GPU consumer con al menos 8 GB, pero no consta que este probado.
- Opciones de despliegue: llama.cpp / llama-server (unico camino verificado), con endpoint OpenAI-compatible; otros formatos disponibles en repos separados (Safetensors para vLLM/TGI, MLX 6-bit para Apple MLX). vLLM, TGI, Ollama y LM Studio no constan como verificados para este archivo.
- Latencia y throughput: no disponibles. El autor no hace ninguna afirmacion de velocidad ni de memoria minima para este archivo (la cifra de 197 ms que se menciona en el aviso corresponde a otra variante, 3.5-zh-4B).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Estado |
|---|---|---|---|---|---|
| UnimeType/Transliteration-4B-GGUF (este) | 4,2B | No disponible | 101/127 en suite fija de conversion | Apache 2.0 | Version retenida como superada |
| UnimeType/Transliteration-3.4-4B-GGUF | 4B (familia) | No disponible | 74,0% segun la card, 12 idiomas, 0 danados | Apache 2.0 | Recomendada por el autor |
| UnimeType/Transliteration-3.5-zh-4B-GGUF | 4B | No disponible | 197 ms (rapido), chino + ingles | Apache 2.0 | Recomendada por el autor |
| UnimeType/Transliteration-3.5-zh-9B-GGUF | 9B | No disponible | El autor la describe como flagship y dice que supera a DeepSeek V4.1 Flash en nube | Apache 2.0 | Recomendada por el autor |
| UnimeType/Transliteration-2.0-4B-GGUF | 4B | No disponible | 88,4% de precision estricta en 4 idiomas | Apache 2.0 | Version anterior |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada. Las cifras entre filas proceden de metricas declaradas por el autor con definiciones que no son directamente equivalentes entre si.

## Limitaciones y advertencias

- Version superada: la propia card recomienda migrar a 3.4-4B (12 idiomas), 3.5-zh-4B o 3.5-zh-9B para un modelo actualizado.
- La transliteracion no garantiza la preservacion de literales protegidos; el autor pide revisar el resultado antes de sustituir el texto original.
- El modelo es de conversion, no de traduccion, pulido ni explicacion.
- Las comprobaciones de contexto usan referencias generadas por modelo, sin revision de hablantes nativos, y las suites no constituyen un benchmark ciego independiente.
- No se documentan sesgos; no hay informacion sobre sesgos sociales o idiomaticos.
- Riesgo de alucinacion: el autor no lo cuantifica; el uso de temperatura 0 y de salida restrictiva reduce la variabilidad pero no garantiza exactitud.
- Cobertura de idiomas limitada a los cinco etiquetados (en, zh, ja, hi, ar) y a las transcripciones romanizadas citadas.
- La licencia Apache 2.0 permite uso comercial; no constan clausulas adicionales restrictivas.
- En produccion, el autor avisa de que el archivo solo se ha validado en Metal/Apple Silicon; CUDA, ROCm y movil no estan verificados, y no se hace ninguna afirmacion de velocidad ni de memoria minima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version recomendada (12 idiomas): https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Variante rapida chino + ingles (4B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Variante flagship chino + ingles (9B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Coleccion 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Version anterior 2.0: https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF
- Version ultraligera 0.8B: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Pesos Safetensors: https://huggingface.co/UnimeType/Transliteration-4B-Safetensors
- Pesos MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4B
- Demo interactiva (Space): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicacion de teclado: https://unimetype.com/download
- Convertidor Pinyin a chino: https://unimetype.com/tools/pinyin-to-chinese
- Convertidor Romaji a japones: https://unimetype.com/tools/romaji-to-hiragana
- Convertidor Hinglish a hindi: https://unimetype.com/tools/english-to-hindi
- Convertidor translit a cirilico: https://unimetype.com/tools/translit-to-cyrillic
