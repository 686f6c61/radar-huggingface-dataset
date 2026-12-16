# omko-ai/Qwen4-35B-A3B-PTL-GGUF

## Resumen

Qwen4-35B-A3B-PTL-GGUF es un paquete de despliegue publicado por omko-ai que permite ejecutar el modelo Qwen4-35B-A3B (un mixture-of-experts de 35.000 millones de parametros totales y 3.000 millones activos por token) sobre la GPU integrada Arc B390 de los procesadores Intel Core Ultra serie 3 (Panther Lake) mediante llama.cpp con parches propios y el backend Vulkan. El repositorio no contiene pesos: distribuye un wheel de Python (`omko`), un binario de `llama-server` parcheado y un script que descarga el fichero GGUF cuantizado en IQ2_XS (24,5 GB) desde el repositorio hermano `omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF`.

El valor diferencial es el rendimiento: con el borrador especulativo del propio modelo (draft head) y los parches de omko, la decodificacion alcanza 45,38 tok/s de media frente a 27,65 tok/s de llama.cpp sin parchear en Ubuntu 24.04 con Mesa 26.3.1, aproximadamente 1,6 veces mas rapido sobre el mismo driver. En Ubuntu 26.04 con su driver nativo (Mesa 26.2.4) la media es de 39,61 frente a 25,35 tok/s.

Es relevante porque demuestra inferencia de un MoE de 35B con cuantizacion de 2 bits a velocidad interactiva en hardware de consumo integrado (Core Ultra X7 358H, 32 GB de memoria), sin GPU dedicada, lo que abre el despliegue local de modelos de esta clase en portatiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (modelo base Qwen4-35B-A3B); el paquete usa llama.cpp con Vulkan |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 16.384 tokens probados en el paquete (contexto maximo del modelo base: no disponible) |
| Tipos de cuantizacion | IQ2_XS (fichero de 24,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | OOML (license: other, license_name: ooml) |
| Formato de pesos | GGUF (los pesos se descargan del repo `omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF`; este repo no contiene pesos) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos por token. El paquete PTL-GGUF no reentrena ni modifica los pesos: aplica una cuantizacion IQ2_XS de 24,5 GB y los ejecuta con una build parcheada de llama.cpp sobre el backend Vulkan, orientada a la GPU Arc B390 de Panther Lake.

La innovacion tecnica del paquete es la decodificacion especulativa mediante el draft head propio del modelo, activada por defecto, junto con parches de runtime que elevan el throughput de decodificacion alrededor de un 60 % respecto a llama.cpp estandar sobre el mismo driver. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo chat mediante una API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (capacidades especificas del base no detalladas en la informacion disponible).
- Decodificacion especulativa con draft head propio del modelo, activada por defecto.
- Entrada de texto; la entrada de imagen no fue probada con esta build.
- Contexto de 16.384 tokens verificado en ejecucion (27,3 GB de memoria en uso con esa ventana).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil con GPU integrada: ejecutar un MoE de 35B en un Core Ultra X7 358H con 32 GB de RAM a 40-45 tok/s permite usar el modelo como asistente de chat interactivo sin GPU dedicada ni conexion a la nube.
- Backend compatible con OpenAI para agentes: el servidor expone `/v1`, de modo que frameworks de agentes (LangChain, AutoGen, clientes OpenAI) pueden apuntar a `127.0.0.1:8080` sin cambios de codigo.
- Prototipado offline en entornos sin acceso a internet: una vez descargado el GGUF de 24,5 GB, el servidor arranca sin red y reutiliza la cache local en inicios posteriores.
- Evaluacion de cuantizacion de 2 bits en produccion: el fichero IQ2_XS permite medir la perdida de calidad frente al modelo base antes de decidir un despliegue mayor; la precision se documenta en la pagina del GGUF de origen.
- Benchmarking de rendimiento en hardware Intel: `omko bench` y `omko doctor` permiten medir tok/s y diagnosticar driver, limite de potencia y memoria antes de desplegar.
- Despliegue en equipos con limite de potencia ajustado: con el limite de 55 W (frecuente en algunos portatiles) la build parcheada rinde unos 33 tok/s, suficiente para uso interactivo.
- Servidor de inferencia para aplicaciones internas de un equipo pequeno: la API local con contexto de 16.384 tokens cubre resumenes, clasificacion y generacion de codigo en un unico nodo.

## Benchmarks y rendimiento

Rendimiento de decodificacion (un stream, mismo fichero y mismo driver Vulkan, 128 tokens generados por punto, el mas lento de tres arranques tras un warm-up, Core Ultra X7 358H, 32 GB, limite de potencia 110 W):

| Entorno | Build | Inicio de chat (tok/s) | Contexto 8.192 (tok/s) | Media 256-16.384 (tok/s) |
|---|---|---|---|---|
| Ubuntu 24.04, Mesa 26.3.1 | llama.cpp estandar | 29,37 | 26,51 | 27,65 |
| Ubuntu 24.04, Mesa 26.3.1 | llama.cpp con parches omko | 48,94 | 42,70 | 45,38 |
| Ubuntu 26.04, Mesa 26.2.4 | llama.cpp estandar | 26,63 | 24,50 | 25,35 |
| Ubuntu 26.04, Mesa 26.2.4 | llama.cpp con parches omko | 42,24 | 38,06 | 39,61 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la model card remite a la pagina del GGUF de origen para la precision del fichero, medida sin estos parches.

## Requisitos de hardware

- VRAM/memoria: el fichero IQ2_XS ocupa 24,5 GB; con el modelo cargado a 16.384 tokens de contexto se usan 27,3 GB de memoria, quedando 3,5 GB libres en un equipo de 32 GB.
- GPU recomendada: GPU integrada Arc B390 de Intel Core Ultra serie 3 (Panther Lake). No hay datos de ejecucion en A100, H100 ni RTX 4090.
- GPU de consumo: el paquete esta orientado a GPU integrada Intel; no se documenta compatibilidad con GPU NVIDIA o AMD.
- Entorno: Linux (Ubuntu 26.04 recomendado con su driver nativo; Ubuntu 24.04 instala Mesa 26.3.1 en el espacio del usuario sin privilegios de administrador), Vulkan, `libgomp1` y `libvulkan1`, `pipx` y Hugging Face CLI.
- Despliegue: runtime propio `omko serve` (llama.cpp parcheado con Vulkan) con API compatible con OpenAI; no se documentan vLLM, Ollama ni TGI.
- Potencia: 45,38 tok/s de media con limite de 110 W; unos 33 tok/s con limite de 55 W.
- Latencia y throughput adicionales: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PTL-GGUF | 35B totales / 3B activos | 16.384 probados | 39,6-45,4 tok/s en Arc B390 con parches | OOML | Hugging Face (omko-ai) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (Qwen) |
| omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF | 35B totales / 3B activos | no disponible | precision documentada sin parches | no disponible | Hugging Face (omko-ai) |

No se dispone de datos de rendimiento de terceros (por ejemplo, llama.cpp estandar sin parches se incluye como referencia en la tabla de benchmarks: 25,35-27,65 tok/s de media).

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo distribuye el wheel `omko`, el runtime parcheado y la receta; la descarga de 24,5 GB se hace en el primer arranque desde otro repositorio.
- La cuantizacion IQ2_XS (2 bits) implica perdida de precision frente al modelo base; la magnitud no se detalla en esta ficha.
- La entrada de imagen no se probo con esta build.
- Idiomas soportados no disponibles en la informacion proporcionada.
- La licencia OOML es una licencia personalizada (`license: other`); deben revisarse sus terminos antes de uso comercial.
- El rendimiento medido corresponde a un unico hardware (Core Ultra X7 358H, Arc B390, 32 GB) y a un unico stream; no hay datos de concurrencia ni de otros equipos.
- El limite de potencia del procesador afecta al rendimiento (33 tok/s a 55 W frente a 45 tok/s a 110 W).
- El paquete instala un driver Mesa mas nuevo en el espacio del usuario en Ubuntu 24.04; puede afectar a otras aplicaciones Vulkan del sistema.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- La build parcheada de llama.cpp es especifica de esta plataforma; no se garantiza compatibilidad con otras GPU o sistemas operativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-PTL-GGUF
- GGUF de origen (pesos y precision): https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp: https://github.com/ggml-org/llama.cpp
