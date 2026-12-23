# omko-ai/Qwen4-35B-A3B-PTL-GGUF

## Resumen

Qwen4-35B-A3B-PTL-GGUF es un paquete de despliegue optimizado para hardware Intel Panther Lake (Core Ultra serie 3 con GPU Arc B390) que permite ejecutar el modelo Qwen/Qwen4-35B-A3B, un Mixture-of-Experts de 35.000 millones de parametros totales con 3.000 millones activos por token, en llama.cpp con parches propios del autor (omko-ai). El repositorio no contiene pesos: distribuye un wheel de Python (`omko`), un runtime de llama.cpp parcheado y un enlace al GGUF cuantizado a 2 bits (formato IQ2_XS, 24,5 GB) alojado en otro repositorio del mismo autor.

El interes principal es de rendimiento en hardware integrado: con decodificacion especulativa mediante la cabeza de draft propia del modelo, el autor reporta 45,38 tok/s de media frente a 27,65 tok/s de llama.cpp sin parches en Ubuntu 24.04 con Mesa 26.3.1, aproximadamente 1,6 veces mas rapido, con un pico de 27,3 GB de memoria ocupada a 16.384 tokens de contexto. Es una ficha relevante para quienes quieren evaluar inferencia local de un MoE grande en GPU integrada Intel sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), modelo base Qwen/Qwen4-35B-A3B (detalles internos de capas no disponibles) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 16.384 tokens en las pruebas del autor (contexto maximo nativo no disponible) |
| Tipos de cuantizacion | IQ2_XS (2 bits), archivo de 24,5 GB |
| Idiomas soportados | No disponible |
| Licencia | OOML (licencia propia del autor, `license: other` en Hugging Face) |
| Formato de pesos | GGUF (pesos alojados en el repositorio omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF; este repo no contiene pesos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token a un nivel comparable a un modelo denso de 3B. La cuantizacion IQ2_XS reduce el peso a 24,5 GB, un tamano que encaja en los 32 GB de memoria compartida del Core Ultra X7 358H probado por el autor.

El repo anade un runtime de llama.cpp parcheado que implementa decodificacion especulativa usando la cabeza de draft propia del modelo (activada por defecto), junto con el instalador `omko` (version 0.6.8) para Linux con Vulkan. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO. La receta de despliegue se denomina "Omko Fit v1".

## Capacidades

- Generacion de texto en modo chat con API compatible con OpenAI (`http://127.0.0.1:8080/v1`).
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4-35B-A3B; sin benchmarks publicados en este repo).
- Decodificacion especulativa mediante la cabeza de draft del propio modelo, activada por defecto.
- Entrada de texto; la entrada de imagen no fue probada con esta build.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no documentado en este repo (depende del modelo base).

## Casos de uso

- Inferencia local en portatiles con Intel Core Ultra serie 3 (Panther Lake): el paquete instala el runtime y el modelo con un solo comando (`omko serve`) y usa la GPU Arc B390 via Vulkan, sin necesidad de GPU dedicada.
- Prototipado de agentes y aplicaciones con API OpenAI-compatible: el servidor expone `/v1`, de modo que frameworks existentes pueden conectarse cambiando la URL base.
- Asistentes de codigo en local para desarrolladores con equipos Intel: el modelo MoE de 35B con 3B activos ofrece calidad de modelo grande a velocidad de modelo pequeno en hardware integrado.
- Evaluacion de cuantizaciones agresivas (2 bits, IQ2_XS): util para medir la perdida de calidad frente al modelo en precision completa en tareas de chat y generacion.
- Benchmarking de rendimiento en GPU integrada: `omko bench` mide la velocidad de decodificacion para comparar configuraciones de energia (110 W frente a 55 W) y drivers (Mesa 26.3.1 frente a 26.2.4).
- Despliegue en entornos Linux sin permisos de administrador: el instalador descarga Mesa 26.3.1 en espacio de usuario cuando el sistema tiene una version anterior.
- Conversaciones con contexto medio (hasta 16K tokens): las pruebas muestran 42,70 tok/s a 8.192 tokens de contexto con los parches, frente a 26,51 tok/s sin ellos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a la pagina del GGUF para datos de precision.

Rendimiento de decodificacion (un stream, 128 tokens generados por punto, el mas lento de tres arranques tras un calentamiento, Core Ultra X7 358H con 32 GB, limite de potencia 110 W):

| Entorno | Build | Inicio de chat (tok/s) | 8.192 tokens de contexto (tok/s) | Media 256-16.384 tokens (tok/s) |
|---|---|---|---|---|
| Ubuntu 24.04, Mesa 26.3.1 | llama.cpp estandar | 29,37 | 26,51 | 27,65 |
| Ubuntu 24.04, Mesa 26.3.1 | llama.cpp con parches | 48,94 | 42,70 | 45,38 |
| Ubuntu 26.04, Mesa 26.2.4 | llama.cpp estandar | 26,63 | 24,50 | 25,35 |
| Ubuntu 26.04, Mesa 26.2.4 | llama.cpp con parches | 42,24 | 38,06 | 39,61 |

Con limite de potencia de 55 W, la build parcheada rinde aproximadamente 33 tok/s.

## Requisitos de hardware

- Memoria: 27,3 GB en uso en el pico con el modelo cargado a 16.384 tokens de contexto, dejando 3,5 GB libres en un equipo de 32 GB.
- Hardware objetivo: GPU Arc B390 de Intel Core Ultra serie 3 (Panther Lake); el autor lo probo en un Core Ultra X7 358H con 32 GB de RAM.
- GPU dedicadas (A100, H100, RTX 4090, etc.): no se reportan pruebas; el paquete esta orientado a GPU integrada Intel con Vulkan.
- Sistema operativo y driver: Linux (Ubuntu 24.04 o 26.04) con Vulkan; requiere Mesa 26.2 o superior (el instalador descarga Mesa 26.3.1 en espacio de usuario si es necesario).
- Dependencias: `pipx`, Hugging Face CLI, `libgomp1`, `libvulkan1`.
- Despliegue: runtime llama.cpp parcheado con `llama-server` en `runtime/llama-server-ptl-x64.tar.gz`; API compatible con OpenAI en el puerto 8080 por defecto.
- Throughput: 45,38 tok/s de media en Ubuntu 24.04 con Mesa 26.3.1 (110 W); 39,61 tok/s en Ubuntu 26.04 con Mesa 26.2.4; aproximadamente 33 tok/s a 55 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PTL-GGUF (este) | 35B MoE, 3B activos | Hasta 16K probados | 45,38 tok/s (Arc B390, parcheado) | OOML | Hugging Face (este repo) |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, 3B activos | No disponible | No disponible | No disponible | Hugging Face |
| Qwen4-35B-A3B-llama_cpp-GGUF | 35B MoE, 3B activos | No disponible | Mismo archivo IQ2_XS, sin parches | OOML | Hugging Face |

No se dispone de datos de rendimiento de modelos de la misma categoria en el mismo hardware para una comparativa numerica.

## Limitaciones y advertencias

- La licencia OOML es una licencia propia del autor (`license: other`); hay que revisar `LICENSE` antes de cualquier uso comercial.
- Este repositorio no contiene pesos: la descarga real del GGUF (24,5 GB) se hace desde otro repositorio del mismo autor en el primer arranque.
- La cuantizacion a 2 bits (IQ2_XS) implica perdida de precision frente al modelo base; el autor no publica datos de calidad en este repo.
- El paquete esta orientado exclusivamente a GPU Intel Panther Lake con Vulkan en Linux; no hay soporte documentado para CUDA, ROCm, macOS ni Windows.
- Requiere Mesa 26.2 o superior; con versiones anteriores el instalador descarga una version en espacio de usuario.
- La entrada de imagen no fue probada con esta build.
- El rendimiento depende fuertemente del limite de potencia: de 110 W a 55 W la velocidad cae de aproximadamente 45 a 33 tok/s.
- No se documentan sesgos, idiomas soportados ni comportamiento de alucinacion; deben evaluarse con el modelo base.
- El repositorio tiene 158 descargas y 0 likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-PTL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF con los pesos: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp: https://github.com/ggml-org/llama.cpp
