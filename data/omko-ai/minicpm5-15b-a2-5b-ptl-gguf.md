# omko-ai/MiniCPM5-15B-A2.5B-PTL-GGUF

## Resumen

MiniCPM5-15B-A2.5B-PTL-GGUF es un paquete de despliegue publicado por omko-ai que permite ejecutar el modelo openbmb/MiniCPM5-15B-A2.5B (un MoE de 15B parametros totales con 2,5B activos por token) sobre la GPU Arc B390 integrada en los procesadores Intel Core Ultra serie 3 (Panther Lake) bajo Linux. El repositorio no contiene pesos: distribuye un wheel de la herramienta `omko`, el codigo fuente parcheado de llama.cpp y un script que compila llama.cpp con kernels Vulkan especificos para la cuantizacion IQ2_S del archivo GGUF de 5,3 GB alojado en otro repositorio del mismo autor.

El valor diferencial es el rendimiento: segun el autor, la decodificacion alcanza 77,1 tok/s frente a los 38,0 tok/s de llama.cpp sin parches en la misma maquina (Core Ultra serie 3, Arc B390, Ubuntu 24.04, Mesa 26, modo de energia equilibrado), es decir, aproximadamente el doble. La calidad se mantiene identica entre ambas builds (90,3 % de mismo token top y KLD medio de 0,085 frente al modelo BF16 original sobre 123.446 tokens).

Es relevante porque demuestra que un MoE de 15B puede correr a velocidad interactiva en GPU integrada de portatil con una cuantizacion de 2 bits, un escenario hasta ahora reservado a GPUs dedicadas. La licencia es OOML (propia del autor), distinta de la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun el modelo base MiniCPM5-15B-A2.5B |
| Parametros totales | 15B |
| Parametros activos | 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (archivo GGUF de 5,3 GB); el repositorio no incluye pesos |
| Idiomas soportados | no disponible (el conjunto de evaluacion mezcla prompts multilingues) |
| Licencia | OOML (licencia propia del autor, `license: other`) |
| Formato de pesos | GGUF (alojado en omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF); este repo solo contiene wheel, fuente parcheada y scripts |

## Arquitectura y entrenamiento

El modelo subyacente es MiniCPM5-15B-A2.5B de openbmb, un transformer con arquitectura de mezcla de expertos: 15B parametros totales y 2,5B activos por token, lo que reduce el coste computacional por token a la sexta parte del total. Este repositorio no entrena ni modifica el modelo: cuantiza a IQ2_S (5,3 GB) y aplica parches a llama.cpp con kernels Vulkan para la ruta de decodificacion de un token especifica de esa cuantizacion.

Los parches se distribuyen como codigo fuente (`runtime/llama-server-source.tar.gz`, sha256 `dcf4240e...`) y se compilan en la maquina del usuario la primera vez que se ejecuta el modelo (llama.cpp b12969, unos 4 minutos). El proceso esta documentado como "Omko Fit v1". No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La evaluacion de calidad compara las builds parcheada y sin parchear contra el BF16 original sobre 123.446 tokens de 60 prompts publicos de chat, codigo, uso de herramientas, matematicas y multilingue, sin que esos prompts se usaran para construir las builds.

## Capacidades

- Generacion de texto en modo texto a texto (`pipeline: text-generation`), con entrada exclusivamente textual.
- Razonamiento, codigo, matematicas y uso de herramientas segun el modelo base, evidenciado por el conjunto de evaluacion (chat, coding, tool-use, math, multilingual).
- Capacidad multilingue segun el modelo base; no se detallan idiomas concretos.
- No se documentan capacidades de vision, audio, agentes multi-paso ni modo de razonamiento extendido en la informacion disponible.
- Aceleracion especifica: kernels Vulkan para la cuantizacion IQ2_S en la ruta de decodificacion de un token sobre Arc B390.

## Casos de uso

- Ejecucion local en portatiles Intel Panther Lake: el modelo corre a 77,1 tok/s en la GPU integrada Arc B390, lo que permite asistentes de texto interactivos sin GPU dedicada ni conexion a la nube.
- Prototipado de aplicaciones con MoE en hardware de consumo: sirve para validar prompts y flujos de generacion con un modelo de 15B (2,5B activos) en un equipo portatil antes de desplegar en servidor.
- Evaluacion de cuantizacion de 2 bits: el repositorio incluye metricas de fidelidad (90,3 % de mismo token top, KLD 0,085) que permiten a investigadores medir el impacto de IQ2_S frente al BF16 original.
- Generacion de codigo asistida en local: con 2,5B parametros activos y 5,3 GB de pesos, cabe en memoria unificada de portatil y responde a velocidad interactiva para autocompletado y explicacion de fragmentos.
- Uso sin conexion en entornos con requisitos de privacidad: al ejecutarse integramente en la maquina del usuario, el texto no sale del equipo, adecuado para documentos internos.
- Benchmarking de kernels Vulkan: los parches y el script de compilacion permiten reproducir la comparativa de 38,0 frente a 77,1 tok/s y medir mejoras en la ruta de decodificacion de un token.

## Benchmarks y rendimiento

| Metrica | llama.cpp sin parches | llama.cpp con parches |
|---|---|---|
| Velocidad de generacion (tok/s) | 38,0 | 77,1 |
| Mismo token top frente a BF16 | 90,3 % | 90,3 % |
| KLD medio frente a BF16 | 0,085 | 0,085 |

Condiciones: un flujo, dos prompts de 128 tokens greedy, peticiones en caliente, Intel Core Ultra serie 3 (Panther Lake) con Arc B390, Ubuntu 24.04, Mesa 26, modo de energia equilibrado. La calidad se midio sobre 123.446 tokens de 60 prompts publicos; KLD calculado sobre los 1.024 tokens mas probables del original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU: Arc B390 integrada en Intel Core Ultra serie 3 (Panther Lake), unico hardware soportado segun el autor.
- Memoria: el archivo GGUF IQ2_S ocupa 5,3 GB; se requiere memoria unificada suficiente para pesos y contexto.
- Sistema operativo: Linux con Mesa 26.3 o superior (el arranque instala Mesa 26.3.1 para el usuario si la del sistema es anterior).
- Dependencias: `cmake`, `g++`, `git`, cabeceras Vulkan, `curl` y acceso a red la primera vez para descargar el codigo de llama.cpp y el compilador de shaders.
- Despliegue: `omko serve omko-ai/MiniCPM5-15B-A2.5B-PTL-GGUF`; compila llama.cpp b12969 con el parche en el primer arranque.
- No hay datos de VRAM para otras GPU, ni de latencia o throughput en hardware distinto al citado.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-PTL-GGUF (este repo) | 15B | 2,5B | no disponible | OOML | GGUF IQ2_S de 5,3 GB en repo del autor; despliegue via omko en Panther Lake |
| MiniCPM5-15B-A2.5B (openbmb) | 15B | 2,5B | no disponible | no disponible | Modelo base BF16 en Hugging Face |
| MiniCPM5-15B-A2.5B-llama_cpp-GGUF (omko-ai) | 15B | 2,5B | no disponible | OOML | GGUF IQ2_S de 5,3 GB; mismas metricas de calidad sin parches |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Hardware restringido: solo funciona en Intel Core Ultra serie 3 (Panther Lake) con Arc B390 bajo Linux; no hay soporte documentado para NVIDIA, AMD ni macOS.
- El repositorio no contiene pesos: depende de descargar el GGUF de otro repositorio y de compilar llama.cpp en la primera ejecucion, lo que exige red y herramientas de compilacion.
- Licencia OOML propia del autor, distinta de la del modelo base; deben revisarse las condiciones de uso comercial en el archivo LICENSE antes de produccion.
- Cuantizacion de 2 bits (IQ2_S): aunque el autor reporta 90,3 % de mismo token top y KLD 0,085, existe deriva de probabilidades frente al BF16 que puede afectar a tareas sensibles.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan evaluaciones de seguridad ni de sesgos.
- Idiomas soportados y longitud de contexto no disponibles; no se garantiza cobertura multilingue concreta.
- Las metricas de velocidad y calidad proceden de un unico conjunto de evaluacion y una unica maquina; KLD depende del texto y no es comparable con valores de otros conjuntos.
- El modelo base puede tener limitaciones adicionales no recogidas en esta ficha.

## Enlaces

- Repositorio: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-PTL-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF con los pesos: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp: https://github.com/ggml-org/llama.cpp
