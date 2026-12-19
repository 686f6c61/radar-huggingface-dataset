# omko-ai/Qwen4-35B-A3B-PTL-GGUF

## Resumen

Qwen4-35B-A3B-PTL-GGUF es un paquete de despliegue publicado por omko-ai que permite ejecutar el modelo Qwen4-35B-A3B (un modelo de mezcla de expertos de 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por Qwen) sobre la GPU integrada Arc B390 de los procesadores Intel Core Ultra serie 3 (Panther Lake) mediante llama.cpp con parches propios y Vulkan.

El repositorio no contiene pesos del modelo: distribuye un wheel de Python (`omko`), un binario de llama.cpp parcheado y una receta de cuantizacion ("Omko Fit v1"), y descarga el archivo GGUF cuantizado a 2 bits (IQ2_XS, 24,5 GB) desde el repositorio hermano `omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF`. Su relevancia radica en que aplica decodificacion especulativa con la cabeza de draft propia del modelo para acelerar la inferencia en hardware de consumo Intel, alcanzando segun el autor alrededor de 1,6 veces la velocidad de llama.cpp estandar con el mismo driver.

La ficha se centra en el paquete tal como esta documentado; los datos de arquitectura, entrenamiento y benchmarks del modelo base no se detallan en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun la descripcion del autor; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | No disponible en la ficha; el autor mide rendimiento hasta 16.384 tokens y reporta 27,3 GB de memoria en uso con contexto de 16.384 tokens |
| Tipos de cuantizacion | GGUF IQ2_XS (2 bits, archivo de 24,5 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | OOML (licencia propia de omko-ai, `license: other` con nombre `ooml`) |
| Formato de pesos | GGUF (el repositorio no incluye pesos; los descarga desde el GGUF hermano) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Runtime | llama.cpp parcheado con Vulkan sobre Linux (Ubuntu 24.04 / 26.04) |
| Hardware objetivo | Intel Core Ultra serie 3 (Panther Lake), GPU Arc B390 |
| Requisito de driver | Mesa 26.2 o superior (el arranque instala Mesa 26.3.1 en el espacio de usuario si es necesario) |
| Tamano del repositorio | 0,0 GB (sin pesos) |
| Descargas / likes | 142 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, segun el autor, un modelo de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. No se proporcionan en la informacion disponible detalles sobre el numero de expertos, la arquitectura de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica del paquete es de inferencia, no de entrenamiento: el runtime parcheado de llama.cpp utiliza la cabeza de draft propia del modelo para decodificacion especulativa sobre Vulkan en la GPU Arc B390. El autor reporta que esta activada por defecto y que, con el modelo cargado a 16.384 tokens de contexto, se ocupan 27,3 GB de memoria en un equipo con 32 GB. La receta de cuantizacion empleada se denomina "Omko Fit v1" y produce el archivo IQ2_XS de 24,5 GB; la exactitud de ese archivo se publica en la pagina del GGUF hermano, medida sin los parches.

## Capacidades

- Generacion de texto en modo chat mediante una API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Razonamiento y generacion de codigo: capacidades propias del modelo base Qwen4-35B-A3B, aunque no se documentan en detalle en la informacion disponible.
- Decodificacion especulativa con la cabeza de draft del propio modelo, activada por defecto en el runtime parcheado.
- Entrada de texto; la entrada de imagen no se probo con esta build segun el autor.
- Soporte multilingue: no disponible.
- Tool calling, function calling y uso como agente: no documentado en la informacion disponible.

## Casos de uso

- Asistente local en portatiles con Intel Panther Lake: el paquete permite levantar un servidor compatible con OpenAI en un equipo con 32 GB de memoria y GPU integrada Arc B390, sin GPU dedicada, gracias al archivo IQ2_XS de 24,5 GB y al runtime Vulkan.
- Integracion con agentes y aplicaciones existentes: al exponer una API compatible con OpenAI en el puerto 8080, cualquier cliente que hable ese protocolo puede conectarse sin cambios de codigo.
- Evaluacion de rendimiento en hardware Intel: el comando `omko bench` mide la velocidad de decodificacion y permite comparar builds parcheadas frente a llama.cpp estandar en el mismo driver.
- Diagnostico de compatibilidad de equipos: `omko doctor` revisa driver, limite de potencia del procesador y memoria, y orienta sobre que corregir antes de desplegar.
- Despliegue en entornos con restricciones de administrador: la instalacion de Mesa 26.3.1 se hace en el espacio de usuario sin privilegios de administrador, lo que facilita su uso en equipos corporativos bloqueados; `omko device remove` elimina esa instalacion.
- Experimentacion con cuantizacion agresiva a 2 bits: el archivo IQ2_XS permite estudiar el compromiso entre tamano (24,5 GB), velocidad (hasta 45,38 tok/s en el caso medido) y exactitud en un modelo MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a la pagina del GGUF hermano para la exactitud del archivo, medida sin los parches.

Si se publican mediciones de velocidad de decodificacion (un stream, 128 tokens generados por punto, la mas lenta de tres ejecuciones tras un calentamiento, Core Ultra X7 358H con 32 GB, limite de potencia de 110 W):

| Entorno | Build | Inicio de chat (tok/s) | 8.192 tokens de contexto (tok/s) | Media 256-16.384 tokens (tok/s) |
|---|---|---|---|---|
| Ubuntu 24.04, Mesa 26.3.1 | llama.cpp estandar | 29,37 | 26,51 | 27,65 |
| Ubuntu 24.04, Mesa 26.3.1 | llama.cpp parcheado | 48,94 | 42,70 | 45,38 |
| Ubuntu 26.04, Mesa 26.2.4 | llama.cpp estandar | 26,63 | 24,50 | 25,35 |
| Ubuntu 26.04, Mesa 26.2.4 | llama.cpp parcheado | 42,24 | 38,06 | 39,61 |

Con un limite de potencia de 55 W, que el autor ha encontrado en algunas maquinas, la build parcheada rinde aproximadamente 33 tok/s.

## Requisitos de hardware

- Memoria: 27,3 GB en uso con el modelo cargado a 16.384 tokens de contexto, sobre un equipo con 32 GB (quedan 3,5 GB libres). El archivo GGUF pesa 24,5 GB.
- GPU objetivo: Arc B390 integrada en Intel Core Ultra serie 3 (Panther Lake); no se documenta soporte para otras GPU.
- GPU de consumo: si, en equipos Intel Panther Lake con 32 GB de memoria; no se indica compatibilidad con GPU NVIDIA o AMD.
- Driver: Mesa 26.2 o superior; el arranque instala Mesa 26.3.1 en el espacio de usuario si el sistema tiene una version anterior.
- Sistema operativo: Linux (medido en Ubuntu 24.04 y Ubuntu 26.04).
- Despliegue: runtime `omko` (wheel `omko-0.6.8`), servidor `llama-server-ptl-x64` de llama.cpp parcheado con Vulkan; requiere `pipx`, la CLI de Hugging Face y las librerias `libgomp1` y `libvulkan1`.
- Latencia y throughput: entre 39,61 y 45,38 tok/s de media segun la version de Ubuntu y el driver, con la build parcheada; 25,35-27,65 tok/s con llama.cpp estandar.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa cuantitativa fiable con alternativas. La comparativa disponible se limita al runtime:

| Aspecto | llama.cpp estandar | llama.cpp con parches omko |
|---|---|---|
| Decodificacion especulativa | No | Si, con la cabeza de draft del modelo |
| Velocidad media (Ubuntu 24.04, Mesa 26.3.1) | 27,65 tok/s | 45,38 tok/s |
| Velocidad media (Ubuntu 26.04, Mesa 26.2.4) | 25,35 tok/s | 39,61 tok/s |
| Archivo de modelo | IQ2_XS de 24,5 GB | IQ2_XS de 24,5 GB (el mismo) |

Modelos comparables de la misma categoria (MoE de aproximadamente 35B con 3B activos): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo el wheel, el runtime parcheado y la receta; el modelo se descarga desde otro repositorio (24,5 GB) en el primer arranque.
- La cuantizacion a 2 bits (IQ2_XS) implica una perdida de exactitud potencialmente significativa frente al modelo original; el autor publica la exactitud en otra pagina y no en esta.
- La licencia OOML es una licencia propia (`license: other`); no se detallan en la informacion disponible las condiciones de uso comercial, por lo que debe revisarse el archivo LICENSE antes de usarlo en produccion.
- El soporte esta limitado a GPU Intel Arc B390 en Panther Lake con Vulkan y Linux; no se documenta funcionamiento en otras GPU ni en Windows o macOS.
- La entrada de imagen no se probo con esta build, pese a que el modelo base podria admitirla.
- La medicion de velocidad corresponde a un unico stream y a un hardware concreto (Core Ultra X7 358H, 32 GB, limite de 110 W); con el limite de 55 W el rendimiento baja a unos 33 tok/s.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar un comportamiento multilingue concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-PTL-GGUF
- GGUF con los pesos cuantizados: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp (repositorio upstream): https://github.com/ggml-org/llama.cpp
