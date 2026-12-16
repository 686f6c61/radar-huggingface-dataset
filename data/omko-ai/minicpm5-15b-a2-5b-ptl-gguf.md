# omko-ai/MiniCPM5-15B-A2.5B-PTL-GGUF

## Resumen

MiniCPM5-15B-A2.5B-PTL-GGUF es un paquete de distribucion de `omko-ai` que permite ejecutar el modelo base `openbmb/MiniCPM5-15B-A2.5B` en la GPU Arc B390 integrada en los procesadores Intel Core Ultra serie 3 (Panther Lake) bajo Linux. El modelo base es un transformer de mezcla de expertos (MoE) de 15.000 millones de parametros totales con 2,5 mil millones activos por token, orientado a generacion de texto.

El repositorio no contiene pesos: distribuye un wheel de Python (`omko`), el codigo fuente del parche de llama.cpp (b12969) con kernels Vulkan especificos para la cuantizacion IQ2_S del archivo de 5,3 GB, y un script que compila llama.cpp en la maquina del usuario. El interes tecnico esta en el rendimiento: 77,1 tok/s de decodificacion frente a 38,0 tok/s de llama.cpp sin parchear en el mismo equipo, aproximadamente 2,0 veces mas rapido, con calidad identica (90,3 % de coincidencia en el token de mayor probabilidad y KLD medio de 0,085 frente al BF16 original).

El repositorio se creo el 15 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha, por lo que debe considerarse un artefacto experimental de nicho, no un paquete listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); detalles internos del base no disponibles en la informacion proporcionada |
| Parametros totales | 15B (modelo base) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (2 bits, archivo de 5,3 GB); el repositorio no incluye los pesos |
| Idiomas soportados | no disponible en la metadata del repo; el conjunto de evaluacion menciona prompts multilingues |
| Licencia | OOML (`license: other`, `license_name: ooml`); los parches de llama.cpp bajo licencia de llama.cpp |
| Formato de pesos | GGUF (referenciado externamente; este repo solo distribuye wheel, parche y script) |

## Arquitectura y entrenamiento

El modelo base `openbmb/MiniCPM5-15B-A2.5B` es una arquitectura MoE con 15B parametros totales y 2,5B activos por token. La informacion disponible no detalla numero de expertos, funcion de enrutamiento, dimensiones de atencion, datos de entrenamiento, numero de tokens vistos ni si hubo etapas de RLHF o DPO; todos esos datos deben consultarse en la model card del modelo base.

La innovacion de este repositorio es de inferencia, no de entrenamiento: implementa kernels Vulkan para la cuantizacion IQ2_S en la ruta de decodificacion de un token dentro de llama.cpp, apuntando a la GPU Arc B390 de Panther Lake. El parche se compila desde fuente en la propia maquina (unos 5 minutos la primera vez) y se mantiene en la cache de `omko`. La medicion de calidad se realizo sobre 123.446 tokens generados por el modelo BF16 original a partir de 60 prompts de conjuntos publicos de chat, codigo, uso de herramientas, matematicas y multilingue, sin que esos prompts se emplearan para construir los builds.

## Capacidades

- Generacion de texto autoregresiva en un unico flujo (un stream); el repositorio no documenta capacidades adicionales del modelo base.
- Razonamiento, codigo, matematicas y uso de herramientas se infieren de la composicion del conjunto de evaluacion (prompts de chat, coding, tool-use, math y multilingue), aunque la model card no las detalla de forma explicita.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los prompts de evaluacion incluyen datos multilingues, pero no se publica la lista de idiomas.
- API compatible con OpenAI en `http://127.0.0.1:8080/v1`, lo que permite conectar agentes o aplicaciones cliente.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles Intel Panther Lake: el paquete esta disenado para ejecutar un MoE de 15B en la GPU integrada Arc B390 con un archivo de 5,3 GB, lo que permite trabajar sin GPU dedicada y con un consumo propio de un portatil.
- Prototipado de agentes en local: el servidor expone una API compatible con OpenAI, de modo que un agente o una aplicacion puede conectarse a `127.0.0.1:8080/v1` sin cambios de codigo respecto a un backend remoto.
- Evaluacion de cuantizacion de 2 bits: el repositorio publica metricas de fidelidad (90,3 % de coincidencia en el token top y KLD de 0,085 sobre 123.446 tokens), utiles para decidir si IQ2_S es aceptable en una tarea concreta antes de desplegar.
- Benchmarking de kernels Vulkan en iGPU: `omko bench` mide la velocidad de decodificacion y permite comparar el parche frente a llama.cpp estandar (77,1 frente a 38,0 tok/s) en el mismo equipo.
- Generacion de texto asistida en entornos con requisitos de privacidad: al ejecutarse integramente en local, los prompts no salen de la maquina, lo que encaja en casos con datos sensibles.
- Experimentacion con modelos MoE de 15B en Linux: sirve como banco de pruebas para estudiar el equilibrio entre parametros activos (2,5B) y latencia en hardware de gama integrada.

## Benchmarks y rendimiento

| Metrica | llama.cpp estandar | llama.cpp con parche omko |
|---|---|---|
| Velocidad de generacion (tok/s) | 38,0 | 77,1 |
| Coincidencia en token top frente a BF16 | 90,3 % | 90,3 % |
| KLD medio frente a BF16 | 0,085 | 0,085 |

Condiciones de medida: Intel Core Ultra serie 3 (Panther Lake) con GPU Arc B390, Ubuntu 24.04 con Mesa 26, modo de energia equilibrado, dos prompts de 128 tokens en decodificacion greedy, un flujo y peticiones en caliente. La calidad se midio sobre 123.446 tokens y 60 prompts; el KLD se calcula sobre los 1.024 tokens mas probables del modelo original y solo es comparable dentro de la misma columna.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo IQ2_S ocupa 5,3 GB, por lo que se necesita al menos esa cantidad de memoria de GPU o memoria compartida disponible para el modelo.
- GPU objetivo: Arc B390 integrada en Intel Core Ultra serie 3 (Panther Lake). No se documenta compatibilidad con otras GPU.
- GPU consumer dedicadas (RTX 4090, etc.): no disponible; el parche es especifico de Vulkan para Panther Lake y no se han publicado pruebas en otras tarjetas.
- Sistema operativo: Linux con Mesa 26 o superior (Ubuntu 26.04 lo incluye). No se menciona soporte en Windows.
- Dependencias: `cmake`, `g++`, `git`, cabeceras de Vulkan (`libvulkan-dev`), `libgomp1`, `curl` y acceso a red para descargar el codigo de llama.cpp y el compilador de shaders la primera vez.
- Despliegue: `omko serve` compila llama.cpp b12969 con el parche y descarga los pesos desde `omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF`; la API queda en `http://127.0.0.1:8080/v1` (`--port` cambia el puerto). No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: 77,1 tok/s de decodificacion en un flujo con el parche, 38,0 tok/s sin el; no se publica latencia de prefill ni throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-PTL-GGUF (este repo) | 15B totales, 2,5B activos | no disponible | 77,1 tok/s en Arc B390 con parche; 90,3 % de coincidencia top y KLD 0,085 frente a BF16 | OOML | Hugging Face, solo wheel y parche; pesos en otro repo |
| openbmb/MiniCPM5-15B-A2.5B (modelo base) | 15B totales, 2,5B activos | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF | 15B totales, 2,5B activos | no disponible | mismas metricas de calidad que este repo, sin parche | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo: solo el wheel `omko`, el parche de llama.cpp y un script de compilacion. La descarga de 5,3 GB se hace en tiempo de ejecucion desde otro repositorio.
- Dependencia estricta de hardware y sistema: Intel Core Ultra serie 3 (Panther Lake), Linux y Mesa 26 o superior. No hay soporte documentado para Windows, macOS, GPU NVIDIA ni AMD.
- La primera ejecucion compila llama.cpp desde fuente (unos 5 minutos) y requiere acceso a red para descargar el codigo de llama.cpp y el compilador de shaders.
- La cuantizacion IQ2_S de 2 bits introduce deriva numerica: 9,7 % de tokens con un top distinto al BF16 y KLD medio de 0,085. Es aceptable para muchos usos, pero conviene validarla en tareas sensibles a la precision.
- Las metricas de calidad se midieron sin el parche; el parche solo afecta a la velocidad de decodificacion, segun el autor.
- Licencia OOML con `license: other`: deben revisarse las condiciones exactas en el archivo LICENSE antes de cualquier uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se publican datos sobre sesgos, riesgo de alucinacion, longitud de contexto efectiva ni idiomas soportados.
- El modelo base es un MoE de 15B con 2,5B activos; el rendimiento en tareas complejas dependera del modelo base y de la cuantizacion, no del parche de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-PTL-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio de pesos GGUF del autor: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
