# Sunbird/Sunflower-Qwen3.8-27B-GGUF

## Resumen

Sunflower-Qwen3.8-27B-GGUF es la version cuantizada en formato GGUF de Sunflower-Qwen3.8-27B, un modelo de texto abierto desarrollado por Sunbird para traduccion entre ingles y 67 lenguas africanas, ademas de ingles y frances. Se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse en llama.cpp y runtimes compatibles, sin incluir el codificador de vision del modelo base (es un modelo solo de texto).

El modelo base emplea la arquitectura Qwen3.8, descrita por el autor como un modelo hibrido de atencion, con 26.895.998.464 parametros totales (aproximadamente 27B). Su proposito principal es la traduccion: el autor lo presenta como el modelo abierto mas fuerte que ha probado en esta tarea y a la altura de Gemini 3.1 Pro al traducir hacia lenguas africanas. Conserva ademas las capacidades generales del modelo base: seguimiento de instrucciones, razonamiento con pensamiento adaptativo y uso de herramientas.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados listos para produccion (Q4_K_M, Q6_K y Q8_0) con una matriz de importancia (imatrix) calculada sobre unos 570.000 tokens de datos propios del modelo, lo que permite desplegar un modelo de 27B en hardware de consumo con perdidas de perplejidad minimas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8, hibrido de atencion (segun el autor) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; matriz de importancia (imatrix) |
| Idiomas soportados | 69 en total: ingles, frances y 67 lenguas africanas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8, que el autor describe como un modelo hibrido de atencion. La ficha GGUF no detalla la composicion interna de capas ni el numero de tokens de entrenamiento, por lo que esos datos no estan disponibles en la informacion proporcionada. Si se indica que el modelo conserva del base el seguimiento de instrucciones, el razonamiento con pensamiento adaptativo (el modelo decide por prompt cuanto pensar) y el uso de herramientas, y que el codificador de vision no se incluye en esta version.

Las cuantizaciones se generaron con llama.cpp (commit `c873d17`, diciembre de 2026). Q4_K_M y Q6_K usan una matriz de importancia calculada sobre aproximadamente 570.000 tokens de datos held-out del propio Sunflower en formato chat, que incluyen traducciones e instrucciones en sus lenguas africanas, trazas de razonamiento y llamadas a herramientas. La perplejidad se midio sobre 2.148 frases held-out del conjunto de test SALT-68 en todas sus lenguas: referencia bf16 de 24,99; Q4_K_M 25,30; Q6_K 24,97; Q8_0 24,97 (margen de ±0,39).

## Capacidades

- Traduccion entre ingles y 67 lenguas africanas, mas frances. El autor la califica como la mejor en pesos abiertos para esta tarea.
- Generacion de texto conversacional, con plantilla de chat embebida en los ficheros GGUF.
- Seguimiento de instrucciones.
- Razonamiento con pensamiento adaptativo: el modelo decide por prompt cuanto pensar; se recomienda desactivar el pensamiento para traduccion (misma calidad y mas rapido) y dejarlo activado para tareas de razonamiento.
- Uso de herramientas (tool calling), segun indica el autor al describir los datos de la imatrix.
- Capacidades multilingues limitadas al conjunto declarado de 69 idiomas.
- No incluye vision ni audio.

## Casos de uso

- Traduccion automatica hacia lenguas africanas: con decodificacion greedy y pensamiento desactivado (`--temp 0 --reasoning-budget 0`), el modelo traduce frases del ingles a 29 lenguas con calidad buena (chrF medio de 50 o superior en SALT-68) y a 20 lenguas con calidad moderada (chrF entre 35 y 50).
- Localizacion de contenidos para mercados africanos: traduccion de documentacion, interfaces y material educativo a idiomas como zulu, suajili, xhosa, hausa o yoruba, con la ventaja de una licencia Apache 2.0 sin restricciones de uso comercial.
- Servicio de traduccion autoalojado: con `llama-server` y la API compatible con OpenAI, se puede desplegar un endpoint de traduccion en infraestructura propia, por ejemplo con `-c 16384` y `--jinja` para el formato de chat.
- Asistentes conversacionales en lenguas africanas: el modelo mantiene conversacion multi-turno gracias a la plantilla de chat embebida, adecuado para atencion al usuario en comunidades linguisticas con poca cobertura de modelos comerciales.
- Tareas de razonamiento y uso de herramientas: con el pensamiento activado, el modelo conserva las capacidades del base para instrucciones complejas y llamadas a funciones, aunque el autor advierte que es mas debil que el modelo de 27B completo en comprension, matematicas y uso de herramientas la variante de 9B, no esta.
- Procesamiento de texto en entornos con recursos limitados: la cuantizacion Q4_K_M (16,7 GB) permite ejecutar el modelo en una GPU de consumo con 24 GB o en memoria de sistema, a cambio de un aumento de perplejidad del 1,3 %.
- Evaluacion e investigacion en PLN africano: el modelo y sus cuantizaciones sirven como linea base reproducible para experimentos de traduccion y comprension en las 67 lenguas cubiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible, salvo las metricas de traduccion y perplejidad del autor:

| Metrica | Resultado |
|---|---|
| Traduccion SALT-68, chrF medio, 29 lenguas | 50 o superior (calidad buena) |
| Traduccion SALT-68, chrF medio, 20 lenguas | entre 35 y 50 (calidad moderada) |
| Traduccion SALT-68, chrF medio, 18 lenguas | por debajo de 35 (calidad basica) |
| Perplejidad bf16 (referencia) | 24,99 |
| Perplejidad Q4_K_M | 25,30 (+1,3 %) |
| Perplejidad Q6_K | 24,97 (sin perdida medible) |
| Perplejidad Q8_0 | 24,97 (sin perdida medible) |

El autor afirma que el modelo base esta a la altura de Gemini 3.1 Pro al traducir hacia lenguas africanas, pero no se aportan cifras comparativas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,7 GB para Q4_K_M, 22,1 GB para Q6_K y 28,6 GB para Q8_0 (tamanos de fichero; el uso real de memoria es algo mayor por el contexto y las estructuras de ejecucion).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, Q4_K_M cabe en GPUs de consumo con 24 GB (por ejemplo, RTX 4090) y Q8_0 requiere GPUs de 32 GB o superiores, o bien descarga parcial a CPU con `-ngl`.
- Cabe en GPU de consumo: si, Q4_K_M en tarjetas de 24 GB; Q6_K y Q8_0 requieren GPUs profesionales o inferencia mixta GPU/CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI y `--jinja`), y runtimes compatibles con GGUF. Se necesita una version reciente de llama.cpp porque la arquitectura Qwen3.8 hibrida falla al cargar en versiones antiguas.
- Latencia y throughput estimados: no disponible.
- Nota practica del autor: usar `-ngl 99` para descargar todas las capas en GPU; para traduccion, decodificacion greedy y pensamiento desactivado; para generacion abierta, temperatura alrededor de 0,7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sunflower-Qwen3.8-27B-GGUF | 26,9B | no disponible | Traduccion a 67 lenguas africanas | Apache 2.0 | GGUF en Hugging Face |
| Sunflower-Qwen3.5-9B-GGUF | no disponible (9B por nombre) | no disponible | Traduccion a lenguas africanas | Apache 2.0 | GGUF en Hugging Face |
| Sunflower-Qwen3.8-27B (base) | 26,9B | no disponible | Traduccion y capacidades generales, con vision | Apache 2.0 | safetensors en Hugging Face |
| Gemini 3.1 Pro | no disponible | no disponible | Modelo propietario general | propietaria | API de Google |

El autor indica que la variante de 9B esta a aproximadamente un punto de diferencia en traduccion respecto al modelo de 27B, pero es mas debil en comprension, matematicas y uso de herramientas. El modelo de 27B en precision completa incluye codificador de vision, que esta version GGUF no incluye.

## Limitaciones y advertencias

- Calidad de traduccion desigual: 18 de las 67 lenguas africanas estan en nivel basico (chrF por debajo de 35), incluidas alur, kakwa, dagbani, karamojong, berber, ma'di, fulani, dinka, kalenjin y kanuri. El autor recomienda que un hablante nativo revise la salida en esas lenguas antes de confiar en ella.
- Solo texto: no incluye el codificador de vision del modelo base.
- Compatibilidad de runtime: la arquitectura Qwen3.8 hibrida requiere una version reciente de llama.cpp; versiones antiguas y runtimes que las empaquetan fallaran al cargar los ficheros.
- Riesgo de alucinacion: no se aportan datos especificos; como modelo generativo de texto, aplica el riesgo habitual, agravado en lenguas con menos datos de entrenamiento.
- Sesgos conocidos: no disponible.
- Contexto: la longitud de contexto del modelo no se especifica en la ficha; el ejemplo de servidor usa 16.384 tokens.
- Licencia: Apache 2.0, permite uso comercial sin restricciones adicionales conocidas.
- La cuantizacion Q4_K_M introduce un aumento de perplejidad del 1,3 %; para maxima fidelidad se recomienda Q6_K o los pesos safetensors del repositorio principal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Sunbird/Sunflower-Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Sunbird/Sunflower-Qwen3.8-27B
- Variante de 9B en GGUF: https://huggingface.co/Sunbird/Sunflower-Qwen3.5-9B-GGUF
- Los resultados de busqueda web no aportan enlaces relevantes al modelo: las coincidencias se refieren a Mozilla Sunbird (calendario) y a Sunbird DCIM, productos sin relacion con este modelo.
