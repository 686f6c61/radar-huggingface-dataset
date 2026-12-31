# prabanta-dev/LFM2.5-2.6B-JNS

## Resumen

LFM2.5-2.6B-JNS es una conversion de los pesos cuantizados de LiquidAI/LFM2.5-2.6B al formato JNS (Janas Neural Storage), el formato propio del motor de inferencia Janas-LLM, escrito en C y orientado a equipos de consumo con o sin GPU. El modelo original lo desarrolla Liquid AI y se distribuye en este repositorio como un unico fichero de 1,67 GB derivado del GGUF Q4_K_M oficial, sin reentrenamiento ni poda.

La relevancia de esta publicacion es acotada pero concreta: demuestra que el formato JNS puede ejecutar un transformer de 2,6 mil millones de parametros con cuantizacion Q4_K_M preservando la fidelidad de logits frente a llama.cpp, con coincidencia del token mas probable en 291 de 300 posiciones en CPU token a token y en 249 de 256 posiciones por bloques de 64 tanto en CPU, GPU Arc como en la NPU AI Boost de un Intel Core Ultra 9 185H.

Se trata, por tanto, de un artefacto de interoperabilidad de formatos mas que de un modelo nuevo: el objetivo es validar el motor Janas-LLM sobre la arquitectura `lfm2`, con soporte previsto a partir de la siguiente release de Janas y Brebus (posterior a 2026-12-28). No hay datos publicados de rendimiento ni de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2 (identificador `lfm2`), modelo base LiquidAI/LFM2.5-2.6B |
| Parametros totales | 2,6 B (segun nombre del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | JNS (formato propietario de Janas-LLM); origen: GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-2.6B de Liquid AI, preentrenado originalmente por dicha compania; este repositorio no incluye informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La arquitectura registrada en la metadata es `lfm2` y el pipeline declarado es `text-generation`.

El trabajo realizado sobre el modelo base es exclusivamente de conversion de formato: el fichero `lfm2.5-2.6b-q4km.jns` (1,67 GB, SHA-256 `d77a623d1da25ead03321476511f75794ce27d039f7201ff50d9634928917f46`) se obtiene con la herramienta `gguf2jns` de Janas-LLM a partir del `LFM2.5-2.6B-Q4_K_M.gguf` distribuido por LiquidAI (revision `e7caca5d`). Los pesos se reordenan segun la disposicion que espera el motor Janas y se conserva la metadata, sin reentrenamiento ni poda.

La validacion publicada se centra en la equivalencia numerica frente a llama.cpp: sobre una conversacion de 300 tokens generada por el propio modelo, el token mas probable coincide en 291 posiciones; por bloques de 64 tokens coincide en 249 de 256 tanto en CPU, como en la GPU Arc y en la NPU (esta ultima con las 30 de 30 capas en FP16). Las discrepancias se describen como empates, con los dos tokens mas probables de llama.cpp a menos de 0,22 de logit de distancia. La suma de logits de GPU coincide byte a byte con la de CPU en el paso completo. El tokenizador reproduce los tokens de llama.cpp en 622 de 622 casos y el renderizado de la plantilla de chat coincide en 36 de 36 conversaciones con el resultado de Jinja2 en Python.

## Capacidades

- Generacion de texto autoregresiva, con razonamiento encadenado: la plantilla de chat abre la fase de razonamiento de forma automatica, por lo que el modelo siempre razona antes de responder.
- Tool calling en notacion propia del modelo: las llamadas se emitidas como una lista de llamadas en sintaxis tipo Python.
- Razonamiento multi-paso implicito en la fase de pensamiento de la plantilla.
- Ejecucion en CPU, GPU (Arc) y NPU (AI Boost) segun las pruebas publicadas en el propio repositorio.
- Compatibilidad de tokenizacion con llama.cpp verificada en textos con nueve sistemas de escritura, emoji, runs de espacios, marcas combinantes, joiners y contracciones.
- Capacidades multilingues: no disponible (no se declaran idiomas ni se publican pruebas de idioma).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Integracion en el motor Janas-LLM para equipos sin GPU: el unico fichero JNS de 1,67 GB se carga en el runtime en C y permite ejecutar un modelo de 2,6 B en CPU, algo alineado con el etiquetado `cpu-inference` del repositorio.
- Validacion de formatos de cuantizacion frente a llama.cpp: util como caso de prueba de regresion para motores propios, dado el protocolo publicado de comparacion de logits sobre conversaciones de 300 tokens y bloques de 64.
- Despliegue en portatiles con NPU: el repositorio documenta la ejecucion con las 30 capas en FP16 en la NPU AI Boost de un Core Ultra 9 185H y la ejecucion combinada GPU+NPU, por lo que encaja en portatiles con esta plataforma.
- Prototipos de agentes con tool calling: la emision de listas de llamadas en sintaxis Python y el modo de razonamiento obligatorio lo hacen adecuado para pruebas de flujos con llamadas a herramientas en entornos locales.
- Investigacion comparativa de interoperabilidad de formatos: como artefacto de referencia para medir fidelidad numerica entre motores de inferencia sobre los mismos pesos cuantizados.
- Entornos de evaluacion sin acceso a los ficheros de Liquid AI: el fichero SHA-256 fijado en el repositorio permite reproducir resultados con un hash conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica tabla publicada mide equivalencia de tokens frente a llama.cpp, no calidad del modelo:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Token mas probable igual que llama.cpp |
|---|---:|
| CPU, token a token | 291 de 300 |
| CPU, bloques de 64 | 249 de 256 |
| GPU, bloques de 64 | 249 de 256 |
| GPU, paso completo | logits identicos byte a byte a los de CPU |
| NPU, 30 de 30 capas completas (FP16), bloques de 64 | 249 de 256 |
| GPU y NPU combinadas, bloques de 64 | 249 de 256 |

Verificado el 31 de diciembre de 2026 con `llm_eval` frente a los logits de llama.cpp (commit `4ce0974e7`) usando el mismo fichero GGUF. No se han medido cifras de velocidad ni latencia.

## Requisitos de hardware

- VRAM/tamano en disco: 1,67 GB para el unico fichero JNS Q4_K_M; en memoria debe restarse la sobrecarga del runtime, no cuantificada.
- GPU recomendadas: no se publican. Las pruebas documentadas usan la GPU integrada Intel Arc del Core Ultra 9 185H y la NPU AI Boost; no hay pruebas declaradas para A100, H100 ni RTX 4090.
- Consumer GPU: no se confirma compatibilidad con GPU NVIDIA; el soporte documentado es para GPU Intel Arc y NPU Intel.
- Opciones de despliegue: exclusivamente Janas-LLM dentro del proyecto Janas; el repositorio indica de forma explicita que los ficheros JNS solo los lee Janas-LLM y que no son compatibles con la release actual de Janas y Brebus (2026-12-28) ni anteriores, siendo necesaria una build de la rama `develop`.
- Latencia y throughput: no disponibles; el autor indica expresamente que no se han medido cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato disponible | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-JNS (este) | 2,6 B | no disponible | JNS (Q4_K_M) | LFM Open License v1.0 | Solo Janas-LLM (rama `develop`) |
| LiquidAI/LFM2.5-2.6B (original) | 2,6 B | no disponible | Safetensors, segun el repo enlazado | LFM Open License v1.0 | vLLM, TGI, Transformers |
| LiquidAI/LFM2.5-2.6B-GGUF | 2,6 B | no disponible | GGUF (Q4_K_M y otras) | LFM Open License v1.0 | llama.cpp, Ollama, LM Studio, Janas-LLM |

## Limitaciones y advertencias

- Licencia: LFM Open License v1.0, no Apache 2.0. Permite uso, modificacion y redistribucion con copia de la licencia y aviso de cambios, pero el uso comercial solo se concede a quienes facturen menos de 10 millones de USD anuales (seccion 5). Conviene revisar el fichero `LICENSE` antes de cualquier despliegue en produccion.
- Oblicuidad de formato: los ficheros solo los lee Janas-LLM, motor con licencia GPL-3.0-or-later (la licencia del motor no se aplica a los ficheros), y no son compatibles con la release publica de Janas/Brebus del 2026-12-28 ni anteriores.
- Riesgo de alucinacion: no evaluado en la informacion disponible; no hay puntuaciones de fidelidad, MMLU ni pruebas de alucinacion.
- Sesgos: no disponibles; no hay analisis de sesgo publicado.
- Idiomas: no se declaran idiomas soportados; la unica verificacion lingüistica es la de tokenizacion, no de calidad generativa multilingue.
- Razonamiento obligatorio: la plantilla abre siempre la fase de razonamiento y anade tokens y latencia a cada respuesta; no se documenta forma de desactivarlo.
- Artefacto no reentrenado: cualquier limitacion del modelo base LFM2.5-2.6B se hereda integramente; esta publicacion no mejora capacidades, solo cambia el contenedor de pesos.
- Ausencia de mediciones de velocidad: las cifras publicadas son de equivalencia de tokens, no de rendimiento; no deben interpretarse como garantia de throughput.
- Repositorio sin datos de adopcion (0 descargas, 0 likes en el momento de la consulta) y sin informacion de contexto maximo, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/prabanta-dev/LFM2.5-2.6B-JNS
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- GGUF oficial: https://huggingface.co/LiquidAI/LFM2.5-2.6B-GGUF
- Motor Janas (rama `develop`): https://github.com/prabanta-dev/janas/tree/develop
- Repositorio Janas: https://github.com/prabanta-dev/janas
- Licencia del modelo: fichero `LICENSE` en el repositorio del modelo base
