# Nori103/Qwen4-35B-A3B-ja-clean-lora-v11

## Resumen

Qwen4-35B-A3B-ja-clean-lora-v11 es un adaptador LoRA de rango 16 (46 MB) desarrollado por el usuario Nori103 sobre el modelo base satost112/Qwen4-35B-A3B-ja-clean, una variante en japones de Qwen4-35B-A3B. Su proposito concreto es reducir la aparicion de palabras en ingles dentro de respuestas en japones, manteniendo las capacidades de razonamiento, traduccion y manipulacion de caracteres del modelo base. El adaptador se publica en formato PEFT (safetensors) y en GGUF para su uso con llama.cpp.

El modelo base es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos (segun la nomenclatura A3B), y el adaptador se entrena sobre los pesos de ja-clean en lugar de sobre los pesos oficiales de Qwen. La relevancia practica reside en que aborda un problema muy especifico de los modelos multilingues: la contaminacion lexica del japones con terminos en ingles, que degrada la calidad percibida en produccion y puede resolverse con un adaptador pequeno sin reentrenar el modelo completo.

El adaptador se distribuye bajo la licencia compuesta apache-2.0-and-qwen-community-license-1.0, heredada del modelo base, y soporta cuatro idiomas: japones, ingles, chino y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 35B en el modelo base; adaptador LoRA de 46 MB (rango 16) |
| Parametros activos | 3B en el modelo base (MoE A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el adaptador se publica como GGUF; el base tiene variantes GGUF, incluida UD-Q4_K_XL) |
| Idiomas soportados | ja, en, zh, ko |
| Licencia | apache-2.0-and-qwen-community-license-1.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) y GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer MoE con proyecciones de atencion estandar y linear-attention, mas un experto compartido. La LoRA tiene rango 16, alpha 32 y dropout 0.05, y afecta a las proyecciones `q/k/v/o_proj`, `key/value/out_proj` y `gate/up/down_proj` del experto compartido. Durante el entrenamiento los expertos enrutados se mantuvieron congelados en INT4 y las proyecciones densas en BF16, sobre dos GPUs de consumo (RTX 5060 Ti 16 GB y RTX 3060 12 GB).

El entrenamiento partio de un adaptador anterior (s218, 870 ejemplos sobre pesos oficiales) inicializado sobre los pesos de ja-clean y se ejecuto durante 12 pasos efectivos, con parada anticipada en el paso 24 por una comprobacion de perdida multilingue en held-out. La funcion de perdida combina entropia cruzada sobre el objetivo, destilacion hacia los top-20 tokens de ja-clean + s218 y un termino de unlikelihood (peso 0.5) aplicado al token exacto donde se cuela una palabra en ingles o un caracter solo chino. El conjunto de entrenamiento suma 1.141 ejemplos, de los cuales 392 corresponden a respuestas donde una guarda tuvo que revertir una palabra en ingles o un caracter chino, 308 a retencion multilingue, 131 a prosa japonesa y habilidades basicas, 119 a tareas de caracteres, 100 a respuestas japonesas sin rollback y 91 a copia exacta de texto chino o coreano.

## Capacidades

- Generacion de texto en japones con menor contaminacion lexica en ingles que el modelo base.
- Razonamiento (con modo thinking activable) y resolucion de problemas de logica.
- Traduccion bidireccional entre japones y otros idiomas (en, zh, ko).
- Manipulacion de caracteres: conteo, enesimo caracter, kana, tareas de escritura con bandas de longitud.
- Copia exacta de texto en chino y coreano (frases cortas tipo rotulo).
- Generacion de prosa japonesa en registros variados (correo comercial, ensayo, explicacion, reescritura de registro, refranes, argumentacion).
- Capacidades de vision heredadas del modelo base (preguntas sobre imagenes, aunque el adaptador no las mejora).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en japones: el adaptador reduce la aparicion de palabras en ingles en respuestas generadas, lo que evita respuestas que mezclan terminos tecnicos en latin con japones y mejora la naturalidad percibida por el usuario final.
- Generacion de correo comercial y documentacion corporativa en japones: el modelo mantiene registros formales y bandas de longitud solicitadas, con una tasa de fuga lexica de 25/300 sin guarda y 8/300 con guarda.
- Traduccion automatica japones-ingles y japones-chino/coreano: el adaptador conserva la retencion multilingue (308 ejemplos de entrenamiento dedicados) y puede usarse en pipelines de traduccion donde la salida japonesa debe estar libre de anglicismos.
- Procesamiento de rotulos y recibos: la capacidad de copia exacta de texto chino y coreano permite extraer y reproducir cadenas cortas de imagenes o documentos sin alterar caracteres.
- Tareas de manipulacion de caracteres para edicion editorial: conteo de caracteres, extraccion del enesimo caracter y generacion de texto con restricciones de longitud (bandas de 50 caracteres, por ejemplo).
- Razonamiento asistido con modo thinking: el modelo mantiene el rendimiento en el conjunto hard 10 (10/10, 9/10 y 10/10 en tres ejecuciones) con el adaptador activo, adecuado para tareas de analisis que requieren cadena de pensamiento.
- Despliegue en llama.cpp con `--lora`: el adaptador GGUF se carga sobre el GGUF del base, lo que permite servir el modelo en entornos con GPUs de consumo sin reentrenar.

## Benchmarks y rendimiento

Los datos proceden de una compilacion local del motor Strata (LoRA en tiempo de ejecucion sobre un GGUF UD-Q4_K_XL de ja-clean), en un PC con RTX 5060 Ti 16 GB y RTX 3060 12 GB. No se han medido con llama.cpp ni con transformers.

Sin guarda de decodificacion:

| Metrica | ja-clean | + v11 |
|---|---|---|
| Respuestas con palabra en ingles /300 | 40 | 25 |
| Escritura japonesa /60 | 52 | 54 |
| pfgen-bench | 0.757 ± 0.024 (5 ejecuciones) | 0.750 ± 0.006 (5 ejecuciones) |

Con guarda de decodificacion (sesgo de logit por token y rollback):

| Metrica | ja-clean | + v11 |
|---|---|---|
| Respuestas con palabra en ingles /300 | 24 | 8 |
| Escritura japonesa /60 | 56 | 54 |
| Caracteres 50 (3 ejecuciones) | 37.3 | 39.3 |
| Hard 10 | 10 | 10 / 9 / 10 |
| Imagen /8 | 6 | 6 |
| pfgen-bench | 0.745 ± 0.021 (5 ejecuciones) | 0.748 ± 0.014 (15 ejecuciones) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es un MoE de 35B con 3B activos y el autor lo ejecuto en un UD-Q4_K_XL GGUF sobre dos GPUs de consumo (16 GB + 12 GB).
- GPUs recomendadas: RTX 5060 Ti 16 GB y RTX 3060 12 GB (configuracion usada por el autor); para el modelo base completo en BF16 se requeririan GPUs de datacenter como A100 o H100, aunque no se proporcionan cifras.
- Cabe en GPU de consumo: si, en configuracion multi-GPU con cuantizacion Q4_K_XL segun la experiencia del autor.
- Opciones de despliegue: llama.cpp (`llama-server -m <ja-clean GGUF> --lora Qwen4-35B-A3B-ja-clean-lora-v11.gguf`), PEFT con transformers sobre el modelo base, y el motor Strata (compilacion local).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean-lora-v11 | 35B MoE (3B activos) + LoRA 46 MB | no disponible | 25/300 fugas sin guarda; 8/300 con guarda | apache-2.0-and-qwen-community-license-1.0 | Hugging Face |
| satost112/Qwen4-35B-A3B-ja-clean | 35B MoE (3B activos) | no disponible | 40/300 fugas sin guarda; 24/300 con guarda | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B MoE (3B activos) | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face |

## Limitaciones y advertencias

- Sin guarda de decodificacion, siguen apareciendo palabras en ingles en aproximadamente una de cada doce respuestas (25/300).
- Con guarda, la puntuacion de escritura japonesa es ligeramente inferior a la de ja-clean solo (54 frente a 56), principalmente por ensayos que no alcanzan la longitud solicitada.
- El adaptador no mejora las preguntas sobre imagenes (6/8 con o sin el).
- Las mediciones se realizaron con una compilacion local de Strata y no se han verificado con llama.cpp ni con transformers; el autor indica que el GGUF se genero con `convert_lora_to_gguf.py` y que un adaptador anterior carga con `--lora`.
- La guarda de decodificacion utilizada en las mediciones no esta en las versiones publicadas de Strata.
- La licencia es compuesta (apache-2.0 y Qwen Community License 1.0), por lo que las restricciones de uso comercial del modelo base se heredan.
- El adaptador esta entrenado sobre los pesos de ja-clean, no sobre los pesos oficiales de Qwen, por lo que debe aplicarse sobre ese modelo base concreto.
- No se han publicado datos de contexto maximo, tool calling ni despliegue en vLLM/TGI/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nori103/Qwen4-35B-A3B-ja-clean-lora-v11
- Modelo base: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- GGUF del base: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean-GGUF
- Proyecto qwen4-ja-clean: https://github.com/skill-bridge/qwen4-ja-clean
- Motor Strata: https://github.com/Niko1221/Strata
- Issue de Strata sobre la guarda de decodificacion: https://github.com/Niko1221/Strata/issues/8378
