# prabanta-dev/gemma-4-31B-it-JNS

## Resumen

Gemma-4-31B-it-JNS es una conversion del modelo Gemma 4 31B instruido de Google al formato JNS, el formato propietario del motor de inferencia Janas-LLM, desarrollado por el proyecto Janas (prabanta-dev). El modelo base es un transformer denso de 30,7B parametros, y esta version concreta se ha cuantizado a Q4_K_M (18,33 GB) para su ejecucion en equipos de consumo, incluidos portatiles con CPU x86-64 y GPU integrada.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un empaquetado alternativo: los pesos no se han reentrenado ni podado, sino reescritos en el orden de lectura de Janas-LLM. Segun el autor, la inferencia con este archivo produce los mismos logits que el GGUF original (200 de 200 posiciones, diferencia 0), y en su portatil de referencia (Intel Core Ultra 9 185H, 32 GB de RAM, Debian 13) alcanza 26,6 tok/s de lectura de prompt y 3,9 tok/s de generacion, superando ligeramente a llama.cpp en las mismas condiciones.

El archivo solo puede leerse con Janas-LLM, un motor escrito en C con licencia GPL-3.0-or-later. La licencia del archivo de pesos es Apache 2.0, heredada del modelo original, aunque el autor advierte de que el repositorio de Google no incluye archivo LICENSE y la declaracion procede de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia `gemma4`) |
| Parametros totales | 30,7B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | No disponible (la model card no los enumera; el benchmark cita prosa en italiano) |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato propietario de Janas-LLM; no es GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Gemma 4, con 30,7B parametros, en su variante instruida (`-it`). Al ser denso, cada token generado requiere leer todos los pesos, lo que implica que la memoria debe alojar el modelo completo: 19,2 GB en esta cuantizacion Q4_K_M. El archivo de este repositorio se ha obtenido a partir de `unsloth/gemma-4-31B-it-GGUF` (revision `c1ac76e99d55`, archivo `gemma-4-31B-it-Q4_K_M.gguf`) mediante la herramienta `gguf2jns` de Janas-LLM, que reordena los tensores en el orden de lectura del motor y conserva los metadatos y el tipo de cada tensor elegido por unsloth.

No se ha realizado reentrenamiento, poda ni ajuste adicional. El autor declara que Janas-LLM produce los mismos logits con este archivo JNS que abriendo el GGUF original directamente: 200 de 200 posiciones con diferencia 0. Frente a una referencia en punto flotante de 64 bits sobre 200 tokens de un programa en C, el token mas probable coincide en 180 posiciones con diferencia media de logit de 0,60 para Janas-LLM, y en 172 posiciones con diferencia media de 0,71 para llama.cpp. Entre ambos motores, coinciden 172 de 200 posiciones en el programa en C y 178 en prosa italiana. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en modo conversacional (variante instruida).
- Razonamiento y generacion de codigo (el benchmark del autor emplea un programa en C como referencia).
- Capacidad multilingue: no documentada en la model card, aunque el benchmark menciona prosa en italiano.
- Capacidades de vision: no disponibles en este repositorio; el autor indica explicitamente que el codificador de imagenes (`mmproj`) no se ha convertido, por lo que el modelo es solo de texto.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento explicito (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles sin GPU dedicada: el modelo esta pensado para equipos con 32 GB de RAM y CPU x86-64 con AVX2/FMA/F16C/AVX-VNNI. En el portatil de referencia (Core Ultra 9 185H) se obtienen 26,6 tok/s de lectura y 3,9 tok/s de generacion, suficiente para asistentes interactivos con respuestas cortas.
- Sustitucion de llama.cpp en el mismo hardware: el autor reporta 3,9 tok/s frente a 3,0 tok/s de llama.cpp en generacion, y 26,6 frente a 25,6 tok/s en lectura de prompt, lo que lo hace adecuado cuando se quiere una alternativa de motor con rendimiento ligeramente superior en ese equipo concreto.
- Despliegue en entornos Linux, Windows o macOS de escritorio: Janas-LLM se distribuye en binarios para los tres sistemas, y el modelo se descarga con `janas-get gemma-4-31b` y se usa con `janas-chat gemma-4-31b`, lo que simplifica la puesta en marcha en estaciones de trabajo personales.
- Procesamiento de texto en CPU con GPU integrada: el motor reparte la lectura del prompt entre 12 hilos de CPU y la GPU Vulkan (Mesa), lo que aprovecha portatiles con grafica integrada Intel Arc.
- Evaluacion comparativa de motores de inferencia: al compartir pesos con el GGUF de unsloth, sirve para comparar fidelidad numerica (logits) y rendimiento entre Janas-LLM y llama.cpp sobre el mismo modelo cuantizado.
- Uso en entornos con requisitos de licencia permisiva: el archivo de pesos se distribuye bajo Apache 2.0, lo que facilita su inclusion en proyectos comerciales, siempre que se respete la atribucion a Google y unsloth.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (portatil con Intel Core Ultra 9 185H, 32 GB DDR5-5600, Debian 13, kernel 6.12.122, llama.cpp build `017c3a785`):

| Metrica | Janas-LLM | llama.cpp |
|---|---:|---:|
| Lectura de prompt (1.024 tokens) | 26,6 tok/s | 25,6 tok/s |
| Generacion (16 tokens) | 3,9 tok/s | 3,0 tok/s |
| Coincidencia de token mas probable vs. referencia fp64 (200 posiciones, programa en C) | 180 | 172 |
| Diferencia media de logit vs. referencia fp64 | 0,60 | 0,71 |

Coincidencia entre motores: 172 de 200 posiciones en programa en C y 178 de 200 en prosa italiana. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 19,2 GB para el modelo Q4_K_M completo; el autor lo ejecuta en una maquina de 32 GB de RAM.
- GPU recomendadas: no hay recomendaciones especificas en la informacion disponible; el autor usa la GPU integrada Intel Arc del Core Ultra 9 185H mediante Vulkan (Mesa 26.1.6).
- Cabe en GPU de consumo: si, siempre que se disponga de al menos 19,2 GB de memoria disponible entre RAM y VRAM; el autor lo ejecuta en CPU + GPU integrada, no en GPU dedicada.
- Opciones de despliegue: exclusivamente Janas-LLM (motor en C, GPL-3.0-or-later) o Brebus, la aplicacion de escritorio que lo integra. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato JNS solo lo lee Janas-LLM.
- Latencia y throughput estimados: 26,6 tok/s de lectura de prompt y 3,9 tok/s de generacion en el portatil de referencia; el autor advierte de que las cifras variaran en otras maquinas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| Gemma-4-31B-it-JNS (este) | 30,7B denso | No disponible | JNS (Q4_K_M) | Apache 2.0 | Janas-LLM |
| `unsloth/gemma-4-31B-it-GGUF` | 30,7B denso | No disponible | GGUF (Q4_K_M) | Apache 2.0 | llama.cpp y derivados |
| `google/gemma-4-31B-it` | 30,7B denso | No disponible | Pesos originales | Apache 2.0 (segun model card) | Frameworks estandar (Transformers, etc.) |

La diferencia entre las tres variantes es exclusivamente de formato y motor de ejecucion: los pesos son los mismos. El JNS de este repositorio rinde ligeramente por encima de llama.cpp en el equipo del autor y garantiza fidelidad numerica identica al GGUF de origen dentro de Janas-LLM, pero pierde compatibilidad con el ecosistema GGUF. No hay datos de benchmarks de calidad del modelo base en la informacion disponible para comparar rendimiento mas alla del motor.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo JNS solo se puede leer con Janas-LLM; no funciona con llama.cpp, Ollama, vLLM ni TGI.
- Sin vision: el codificador de imagenes (`mmproj`) no se ha convertido, por lo que el modelo es solo de texto en este repositorio.
- Licencia: el archivo se declara Apache 2.0, pero el autor senala que el repositorio original de Google no incluye archivo LICENSE y la declaracion procede de la model card; conviene verificar los terminos de uso de Gemma 4 antes de un despliegue comercial.
- El motor Janas-LLM esta bajo GPL-3.0-or-later; el autor aclara que esa licencia no se aplica al archivo de pesos, pero si al binario del motor.
- Repositorio no oficial: no esta respaldado por Google ni por unsloth.
- Rendimiento dependiente del hardware: las cifras de throughput son de un portatil concreto con GPU integrada Intel Arc; en otras maquinas pueden diferir sustancialmente.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los inherentes al modelo base Gemma 4 31B instruido.
- Longitud de contexto e idiomas soportados: no disponibles en la informacion proporcionada.
- Fecha de creacion del repositorio: 28 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/gemma-4-31B-it-JNS
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- GGUF de origen: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Motor Janas-LLM: https://github.com/prabanta-dev/janas
- README de Janas: https://github.com/prabanta-dev/janas#readme
- Releases de Janas-LLM: https://github.com/prabanta-dev/janas/releases/latest
- Aplicacion Brebus: https://github.com/prabanta-dev/brebus/releases/latest
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
