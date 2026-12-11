# omko-ai/Qwen4-35B-A3B-PTL-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por Alibaba Qwen. Este repositorio concreto, publicado por omko-ai, no contiene los pesos del modelo, sino un paquete de distribucion (rueda de Python `omko` y un runtime de llama.cpp parcheado) que ejecuta una cuantizacion de 2 bits del modelo sobre la GPU integrada Arc B390 de los procesadores Intel Core Ultra serie 3 (Panther Lake).

La relevancia de esta publicacion es de ingenieria: demuestra que un MoE de 35B puede decodificar a velocidades utilizables en hardware integrado de portatil. Segun la model card, el runtime parcheado alcanza 45,38 tok/s de media frente a 27,65 tok/s de llama.cpp estandar en Ubuntu 24.04 con Mesa 26.3.1, es decir, aproximadamente 1,6 veces mas rapido sobre el mismo driver Vulkan. El archivo GGUF IQ2_XS ocupa 24,5 GB y se sirve desde otro repositorio del mismo autor.

El paquete expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1` y esta pensado para agentes y aplicaciones locales en Linux. La licencia es OOML (licencia propia del autor, no la del modelo base), lo que condiciona su uso comercial y de redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el modelo base Qwen4-35B-A3B; detalles de capas y atencion no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 16.384 tokens (contexto cargado en la medicion del runtime); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ2_XS (2 bits), archivo de 24,5 GB; otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | OOML (licencia propia, `license: other`); el modelo base Qwen4-35B-A3B tiene su propia licencia |
| Formato de pesos | GGUF (el repo no contiene pesos; el archivo se descarga desde `omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF`) |
| Runtime | llama.cpp parcheado con Vulkan, sobre Linux |
| Entrada | Texto (la entrada de imagen no se probo con esta build) |
| API | Compatible con OpenAI en `/v1` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional por token a cambio de mantener la capacidad de un modelo grande. La model card de este repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card oficial de Qwen/Qwen4-35B-A3B, que no forma parte de la informacion disponible.

La innovacion tecnica destacable de esta publicacion es el runtime: llama.cpp con parches propios que realizan decodificacion especulativa usando la propia cabeza de draft (draft head) del modelo, activada por defecto. El paquete incluye la rueda `omko-0.5.1`, un binario `runtime/llama-server-ptl-x64.tar.gz` y una utilidad `omko doctor` que comprueba driver, limite de potencia del procesador y memoria. En Ubuntu 24.04 el primer arranque instala Mesa 26.3.1 en el espacio del usuario, sin privilegios de administrador.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, aunque no se documenta explicitamente en este repositorio.
- Tool calling / function calling: no documentado en esta model card; depende de la plantilla de chat del modelo base.
- Razonamiento multi-paso y uso como agente: el paquete esta disenado para que un agente o aplicacion se conecte a la API local compatible con OpenAI.
- Capacidades multilingues: no disponibles.
- Vision: la entrada de imagen no se probo con esta build.
- Decodificacion especulativa con la cabeza de draft del propio modelo, activada por defecto.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Asistente de codigo en portatil: con 35B totales y solo 3B activos, el modelo cabe en 24,5 GB de disco y se ejecuta sobre la GPU integrada, lo que permite autocompletado y explicacion de codigo sin conexion a la nube.
- Agente local con API compatible con OpenAI: cualquier framework que hable el protocolo de OpenAI puede apuntar a `http://127.0.0.1:8080/v1` y usar el modelo como backend de razonamiento multi-paso.
- Procesamiento de documentos largos: con 16.384 tokens de contexto cargados y velocidades de 42-43 tok/s a esa profundidad, es viable resumir o extraer informacion de documentos de decenas de paginas en local.
- Prototipado y evaluacion de modelos MoE: el paquete permite medir rendimiento real de un MoE de 35B en hardware consumer con `omko bench`, util para decidir despliegues.
- Privacidad y cumplimiento: al ejecutarse integramente en local, es adecuado para datos sensibles que no pueden salir de la maquina, como borradores legales o historiales internos.
- Desarrollo de aplicaciones de escritorio con IA: la API local y el binario de servidor facilitan integrar generacion de texto en herramientas de escritorio Linux sin dependencias cloud.
- Educacion e investigacion: permite estudiar el comportamiento de un MoE grande con cuantizacion agresiva de 2 bits y comparar velocidades entre builds de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a la pagina del GGUF original para la precision del archivo, medida sin los parches. Los unicos datos numericos son de velocidad de decodificacion, un unico stream, 128 tokens generados por punto, el mas lento de tres arranques tras un calentamiento, sobre Core Ultra X7 358H con 32 GB de memoria y limite de potencia de 110 W:

| Entorno | Build | Inicio de chat (tok/s) | 8.192 tokens de contexto (tok/s) | Media 256-16.384 tokens (tok/s) |
|---|---|---|---|---|
| Ubuntu 24.04, Mesa 26.3.1 | llama.cpp estandar | 29,37 | 26,51 | 27,65 |
| Ubuntu 24.04, Mesa 26.3.1 | llama.cpp con parches | 48,94 | 42,70 | 45,38 |
| Ubuntu 26.04, Mesa 26.2.4 | llama.cpp estandar | 26,63 | 24,50 | 25,35 |
| Ubuntu 26.04, Mesa 26.2.4 | llama.cpp con parches | 42,24 | 38,06 | 39,61 |

Con el limite de potencia del procesador a 55 W, la build parcheada rinde alrededor de 33 tok/s.

## Requisitos de hardware

- VRAM/memoria: con el modelo cargado a 16.384 tokens de contexto se usan 27,3 GB de memoria, quedando 3,5 GB libres; el sistema medido tenia 32 GB.
- GPU objetivo: Intel Arc B390 integrada en Intel Core Ultra serie 3 (Panther Lake); el runtime usa Vulkan.
- No esta pensado para GPU discretas NVIDIA o AMD: el paquete y los parches son especificos de Panther Lake.
- Cabe en un portatil consumer con 32 GB de memoria; no requiere GPU dedicada.
- Despliegue: `omko serve` (servidor con API OpenAI), `omko bench` (medicion) y `omko doctor` (diagnostico); por debajo usa llama.cpp parcheado con Vulkan.
- Sistema operativo: Ubuntu 26.04 recomendado; Ubuntu 24.04 requiere la instalacion de Mesa 26.3.1 en el espacio del usuario.
- Dependencias: `pipx`, Hugging Face CLI, `libgomp1` y `libvulkan1`.
- Latencia y throughput: 39-45 tok/s de media segun distribucion y driver; alrededor de 33 tok/s con limite de potencia de 55 W.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento en hardware integrado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete PTL) | 35B / 3B | 16.384 tokens cargados | 39,6-45,4 tok/s en Arc B390 | OOML (runtime); modelo base con licencia propia | Hugging Face, paquete `omko` |
| Qwen4-35B-A3B con llama.cpp estandar | 35B / 3B | 16.384 tokens cargados | 25,4-27,7 tok/s en Arc B390 | Licencia del modelo base | llama.cpp upstream |
| Otros MoE de ~30-35B con 3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al efecto de los parches sobre el mismo modelo y hardware.

## Limitaciones y advertencias

- La cuantizacion IQ2_XS de 2 bits degrada la precision respecto al modelo base; la model card no publica las metricas de esa perdida en este repositorio.
- La licencia OOML es propia del autor y distinta de la del modelo base; hay que revisar `LICENSE` antes de cualquier uso comercial o redistribucion.
- El repositorio no contiene los pesos: depende de la descarga de 24,5 GB desde otro repositorio del mismo autor, lo que anade un punto de fallo y de confianza.
- El rendimiento depende del limite de potencia del procesador, que varia entre instalaciones de la misma maquina (hasta un 27 % menos a 55 W).
- Solo se ha validado en Linux con Vulkan y GPU Intel Panther Lake; no hay soporte documentado para otras plataformas.
- La entrada de imagen no se probo con esta build; no se debe asumir capacidad multimodal.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion en la informacion disponible.
- El contexto maximo real del modelo base no se documenta aqui; las mediciones solo cubren hasta 16.384 tokens.
- El proyecto tiene 74 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-PTL-GGUF
- GGUF original con los pesos: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
