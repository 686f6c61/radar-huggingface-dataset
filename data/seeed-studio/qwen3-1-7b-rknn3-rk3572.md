# Seeed-Studio/Qwen3-1.7B-RKNN3-RK3572

## Resumen

Seeed-Studio/Qwen3-1.7B-RKNN3-RK3572 es una conversion del modelo Qwen3-1.7B de Qwen (Alibaba Cloud) a formato RKNN3, optimizada para ejecutarse en la NPU del SoC Rockchip RK3572. No se trata de un modelo nuevo, sino de un artefacto de despliegue que empaqueta el grafo compilado, los pesos cuantizados, la tabla de embeddings, el tokenizador en formato GGUF y la configuracion del modelo en cinco ficheros que el runtime de RKNN3 espera encontrar juntos.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de lenguaje de 1.700 millones de parametros directamente en hardware embebido con NPU, sin necesidad de GPU ni de servidores externos. La cuantizacion W6A16 con tamano de grupo 32 reduce el peso total a aproximadamente 1,6 GiB repartidos entre grafo, pesos y embeddings, lo que encaja en las capacidades de memoria de una placa RK3572.

La licencia Apache-2.0 del modelo base se mantiene, y el repositorio se publico el 29 de diciembre de 2026 con un tamano total de 1,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-1.7B, convertido a grafo RKNN3) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W6A16, tamano de grupo 32 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | RKNN3 (grafo .rknn, blob .weight, .embed.bin, tokenizador .gguf, configuracion .pkl) |

Otros detalles tecnicos relevantes del artefacto:

| Componente | Formato | Tamano |
|---|---|---|
| Grafo | RKNN3, W6A16 / grupo 32 | 15,7 MiB |
| Pesos | Blob de pesos emparejado | 1,00 GiB |
| Embeddings | Tabla de embeddings | 593,5 MiB |
| Tokenizador | GGUF | 5,7 MiB |
| Configuracion | Pickle | 5,7 KiB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros publicado por Qwen. La informacion proporcionada no detalla la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, mecanismos especificos) ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos quedan como no disponibles.

La conversion a RKNN3 se realizo con RKNN Toolkit 1.1.0, aplicando cuantizacion W6A16 con tamano de grupo 32. El artefacto resultante se valido en placa con RKNN3 runtime 1.1.0 y controlador RKNPU 1.0.3 sobre un RK3572, dirigido a un unico nucleo NPU. El paquete no incluye imagen Docker ni encoder de vision. La revision exacta del snapshot del checkpoint original no quedo registrada en el trabajo de conversion.

## Capacidades

- Generacion de texto a partir de texto (entrada texto, salida texto).
- Conversacion multi-turno, segun la etiqueta `conversational` del repositorio.
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion en NPU de Rockchip RK3572 con RKNN3.
- No dispone de modulo de vision (el paquete no incluye encoder visual).
- No se documentan capacidades de tool calling, agentes o modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes de voz o texto en dispositivos de borde basados en RK3572: el modelo se ejecuta en la NPU local, sin conexion a la nube, permitiendo conversaciones en ingles y chino en un dispositivo con restricciones de energia.
- Kioscos interactivos y paneles industriales: con 1.7B de parametros cuantizados a W6A16 en una huella de unos 1,6 GiB, el modelo cabe en placas embebidas y puede ofrecer respuestas generativas locales a consultas de operador.
- Prototipado de aplicaciones de IA en hardware Rockchip: Seeed Studio valida y distribuye este paquete como artefacto de referencia para medir el rendimiento real de Qwen3 en NPU RK3572.
- Clasificacion y resumen de texto en dispositivos domesticos conectados, donde la latencia de red y la privacidad de los datos desaconsejan enviar contenido a servidores remotos.
- Integracion en pipelines de automatizacion del hogar o de fabulas de dispositivos IoT que requieran generacion de texto basica y respuestas en chino o ingles.
- Evaluacion comparativa de cuantizacion W6A16 frente a otras precisiones en placas RK3572, usando el tokenizador y la configuracion incluidos en el propio repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo principal: Rockchip RK3572 con NPU y un solo nucleo NPU asignado.
- Memoria necesaria para los pesos: aproximadamente 1,61 GiB sumando grafo (15,7 MiB), pesos (1,00 GiB), embeddings (593,5 MiB), tokenizador y configuracion. Como indica el autor, el tamano de los ficheros no equivale a la RAM total en tiempo de ejecucion.
- Runtime validado: RKNN3 runtime 1.1.0 con RKNPU driver 1.0.3.
- Se recomienda ejecutar en la placa de desarrollo o producto basada en RK3572; no se indica compatibilidad con GPU NVIDIA ni con placas de escritorio.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este artefacto. El autor indica que aun no hay registro en el catalogo de modelos de `rknn-docker` ni comando de despliegue especifico para este modelo.
- No se proporcionan cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seeed-Studio/Qwen3-1.7B-RKNN3-RK3572 | 1.7B | No disponible | RKNN3 | Apache-2.0 | Hugging Face (presente ficha) |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | safetensors (formato original del modelo) | Apache-2.0 | Hugging Face |
| Otros despliegues de Qwen3-1.7B en Rockchip (p. ej. RK3576/RK3588) | 1.7B | No disponible | RKNN / RKNN3 | Apache-2.0 | Catalogo de reComputer AI Lab |

La comparativa se limita a la familia Qwen3-1.7B, ya que no se dispone de datos sobre otros modelos comparables en el mismo tamano y plataforma en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto esta restringido al SoC RK3572 y a RKNN3 runtime 1.1.0 con driver RKNPU 1.0.3; no es directamente portable a otras plataformas sin reconversion.
- No se ha publicado informacion sobre sesgos, alucinacion ni calidad de generacion del artefacto cuantizado W6A16; la cuantizacion a 6 bits puede degradar la precision respecto al checkpoint original.
- Los idiomas soportados son unicamente ingles y chino; no se declara castellano ni otros idiomas.
- El paquete no incluye modulo de vision ni soporte de tool calling o agentes documentado.
- No existe imagen Docker publicada ni comando de despliegue en el catalogo `rknn-docker`; el usuario debe gestionar manualmente el loader de RKNN3.
- El renombrado de los ficheros (`*.rknn`, `*.weight`, `*.embed.bin`, `*.tokenizer.gguf`, `*.config.pkl`) rompe el cargador; todos deben permanecer juntos en el mismo directorio.
- La revision del snapshot del checkpoint original no quedo registrada, por lo que no se puede verificar reproduccion exacta frente a Qwen/Qwen3-1.7B.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribucion y los avisos legales.

## Enlaces

- Hugging Face: https://huggingface.co/Seeed-Studio/Qwen3-1.7B-RKNN3-RK3572
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Rockchip RKNN Toolkit2: https://github.com/airockchip/rknn-toolkit2
- reComputer AI Lab (modelos y guias de despliegue): https://sensecraft.seeed.cc/ai-lab/en/models
