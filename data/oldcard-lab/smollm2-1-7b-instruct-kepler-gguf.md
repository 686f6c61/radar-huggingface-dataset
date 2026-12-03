# oldcard-lab/SmolLM2-1.7B-Instruct-Kepler-GGUF

## Resumen

SmolLM2-1.7B-Instruct-Kepler-GGUF es una cuantizacion en formato GGUF del modelo SmolLM2-1.7B-Instruct de Hugging Face, publicada por el usuario oldcard-lab. No se trata de un modelo nuevo ni de un fine-tuning, sino de una conversion especifica orientada a hardware antiguo: tarjetas graficas NVIDIA con arquitectura Kepler y CUDA 10.2, como la GTX 650 Ti (1 GB) o la GTX 680 (2 GB). El autor emplea una matriz de importancia (imatrix) para la cuantizacion Q3_K_S y reserva Q4_K para los embeddings de tokens y la cabeza de salida, con el objetivo de mantener la calidad en un tamano de fichero de aproximadamente 750 MB.

El modelo base SmolLM2-1.7B-Instruct es un transformer decoder-only de 1.711.376.384 parametros, entrenado por Hugging Face, con licencia Apache 2.0 y orientado a generacion de texto conversacional. Esta cuantizacion hereda esas capacidades pero las empaqueta para que puedan ejecutarse en GPUs que no reciben soporte en las builds modernas de llama.cpp, cubriendo un nicho de hardware legacy que de otro modo quedaria fuera del ecosistema de inferencia local.

La relevancia de esta ficha es acotada: no aporta mejoras de rendimiento respecto al modelo original, sino que resuelve el problema de despliegue en Kepler. Es util para quienes mantienen equipos antiguos o entornos con CUDA 10.2 y necesitan un modelo conversacional pequeno que quepa en 1-2 GB de VRAM. No se dispone de informacion sobre benchmarks propios ni sobre idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de uso emplea `-c 512`) |
| Tipos de cuantizacion | Q3_K_S con imatrix para el cuerpo; Q4_K para embeddings y cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `SmolLM2-1.7B-Instruct-Q3_K_S-hq4.gguf`, 750.867.296 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B-Instruct, un transformer decoder-only de 1.700 millones de parametros entrenado por Hugging Face. Esta publicacion no reentrena ni modifica los pesos en sentido funcional: aplica cuantizacion GGUF con una matriz de importancia (imatrix) para el cuerpo del modelo en Q3_K_S, y mantiene Q4_K en los tensores de embeddings de tokens y en la cabeza de salida (output head). Segun la model card, el GGUF publico omite la ruta de calibracion local, pero todos los payloads de tensores y el resto de metadatos fueron verificados contra el fichero de prueba original, cuyo SHA-256 era `f085827a6fc883f27888e8d7824c9f68bf53ba7d93d180c71e47ca14ff8d9021`. El fichero publicado tiene SHA-256 `dc2fdf4fea46cf97fb458f25c9ac26cd0e49bbe5703b95638e9a4dadc524be6c`.

El input GGUF exacto procede de bartowski (`SmolLM2-1.7B-Instruct-f16.gguf`, commit `f3498eeda2ee7d61611e09dd7c33425cb39a9557`). No se detallan en la informacion disponible los datos de entrenamiento originales, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica de esta publicacion es de despliegue, no de modelado: una build de llama.cpp compatible con CUDA 10.2 y perfiles de memoria especificos para tarjetas Kepler de 1 y 2 GB.

## Capacidades

- Generacion de texto conversacional, heredada de SmolLM2-1.7B-Instruct.
- Instrucciones y respuestas multi-turno (el modelo base es instruct).
- Razonamiento basico y generacion de codigo a nivel de modelo pequeno; no se documentan capacidades especificas en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Inferencia local en CPU o GPU mediante llama.cpp, con soporte de CUDA 10.2 para Kepler.

## Casos de uso

- Inferencia local en GPUs Kepler: ejecutar un modelo conversacional en una GTX 650 Ti (1 GB) o GTX 680 (2 GB) usando la build de llama.cpp enlazada por el autor, con los perfiles de memoria documentados.
- Prototipado y pruebas en equipos antiguos: validar pipelines de generacion de texto en estaciones de trabajo con CUDA 10.2 sin necesidad de actualizar hardware.
- Asistentes de texto offline: desplegar un chatbot ligero en entornos sin conectividad, donde el fichero de 750 MB cabe en almacenamiento y memoria reducidos.
- Educacion e investigacion sobre cuantizacion: estudiar el efecto de Q3_K_S con imatrix y Q4_K en embeddings frente al modelo f16 original, usando los SHA-256 publicados para verificar integridad.
- Generacion de texto en sistemas embebidos o de bajos recursos: el tamano reducido permite integrarlo en flujos donde un modelo de 1.7B en f16 no cabria.
- Pruebas de humo de toolchains de llama.cpp: el autor proporciona un comando `llama-cli` concreto (`-ngl 99 -fa off -c 512 -ub 64 -n 32 --temp 0`) para validar la generacion tras compilar.
- Reproduccion de benchmarks en hardware legacy: comparar rendimiento en GTX 680 y GTX 650 Ti bajo Linux y Windows 11 siguiendo los resultados publicados en el repositorio del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza resultados de rendimiento de la build de llama.cpp (throughput, perfiles de memoria) en el repositorio GitHub del autor, pero no incluye metricas de calidad tipo MMLU, HumanEval o GSM8K para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 750 MB para el fichero GGUF; cabe en 1 GB con los perfiles de memoria probados.
- GPU validadas por el autor: GTX 650 Ti (1 GB) en Linux con los ajustes del ejemplo; GTX 680 (2 GB) en Linux y Windows 11 con ajustes por defecto y sin perfiles de memoria.
- En Windows 11 sobre la GTX 650 Ti, el modelo solo cabe con perfiles de memoria especificos, algunos de los cuales reparten la carga entre dos procesos en la misma tarjeta.
- GPU recomendadas: Kepler (GTX 650 Ti, GTX 680) como objetivo; cualquier GPU moderna con mas VRAM puede ejecutarlo con holgura.
- Opciones de despliegue: llama.cpp con la build CUDA 10.2 del autor (`oldcard-lab/llama-cuda102`); compatible con endpoints segun los tags de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor remite a `docs/RESULTS.md` para cifras concretas.
- Parametros de ejecucion de referencia: `-ngl 99 -fa off -c 512 -ub 64 -n 32 --temp 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| oldcard-lab/SmolLM2-1.7B-Instruct-Kepler-GGUF | 1,71 B | no disponible | Q3_K_S + Q4_K (imatrix) | Apache 2.0 | GPU Kepler / CUDA 10.2 |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1,71 B | no disponible | safetensors (f16/bf16) | Apache 2.0 | Modelo base instruct |
| bartowski/SmolLM2-1.7B-Instruct-GGUF | 1,71 B | no disponible | multiples (Q2 a Q8, f16) | Apache 2.0 | Cuantizacion GGUF general |
| SmolLM2-360M-Instruct | 0,36 B | no disponible | safetensors / GGUF | Apache 2.0 | Version mas pequena de la familia |

La comparativa se limita a variantes de la misma familia porque la informacion disponible no incluye datos de rendimiento que permitan contrastar con modelos de otros autores. La diferencia clave de esta publicacion frente a las alternativas es el soporte explicito de CUDA 10.2 y los perfiles de memoria para Kepler.

## Limitaciones y advertencias

- La cuantizacion Q3_K_S introduce perdida de calidad respecto al modelo f16; no se publican metricas que cuantifiquen esa degradacion.
- El modelo base tiene 1,7 B de parametros: su capacidad de razonamiento, codigo y matematicas es limitada en comparacion con modelos de mayor tamano.
- No se documentan los idiomas soportados; no debe asumirse un buen rendimiento en castellano sin evaluacion previa.
- Riesgo de alucinacion inherente a modelos pequenos; no se han publicado evaluaciones de fidelidad para esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; conviene revisar la model card de HuggingFaceTB/SmolLM2-1.7B-Instruct.
- El soporte esta atado a una build concreta de llama.cpp para CUDA 10.2; las builds oficiales modernas pueden no funcionar en Kepler.
- En Windows 11 sobre 1 GB de VRAM se requieren perfiles de memoria especificos, algunos con dos procesos, lo que complica el despliegue en produccion.
- El GGUF publico omite la ruta de calibracion local; la verificacion se basa en los SHA-256 publicados, que deben comprobarse antes de usar.
- No hay informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad para esta publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/oldcard-lab/SmolLM2-1.7B-Instruct-Kepler-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- GGUF de entrada (bartowski): https://huggingface.co/bartowski/SmolLM2-1.7B-Instruct-GGUF/blob/f3498eeda2ee7d61611e09dd7c33425cb39a9557/SmolLM2-1.7B-Instruct-f16.gguf
- Repositorio de build y pruebas: https://github.com/oldcard-lab/llama-cuda102
- Resultados de benchmarks: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md
- Perfiles de Windows: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/WINDOWS-PROFILES.md
- GTX 680 en Linux: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-linux-2026-12-02
- GTX 680 en Windows 11: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-windows-11-2026-12-02
