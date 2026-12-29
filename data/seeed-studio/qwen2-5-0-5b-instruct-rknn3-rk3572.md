# Seeed-Studio/Qwen2.5-0.5B-Instruct-RKNN3-RK3572

## Resumen

Seeed-Studio/Qwen2.5-0.5B-Instruct-RKNN3-RK3572 es una conversion del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen al formato RKNN3 de Rockchip, orientada a la inferencia sobre la NPU del SoC RK3572. El paquete contiene el grafo RKNN, el blob de pesos cuantizado, la tabla de embeddings y el tokenizador en formato GGUF, todo lo necesario para ejecutar generacion de texto en placa sin GPU.

El modelo resuelve el problema de desplegar un LLM conversacional de 0,5B parametros en dispositivos edge con aceleracion NPU, algo relevante para aplicaciones embebidas, robots y terminales industriales donde no hay acceso a aceleradores convencionales. La cuantizacion W6A16 con tamano de grupo 32 reduce el peso en memoria a unos 310 MiB de pesos mas 260 MiB de embeddings, manteniendo el modelo dentro de las capacidades de RAM de la placa.

Es relevante ahora porque Seeed Studio esta publicando artefactos validados en placa para la familia RK3572/RK3588 dentro de su iniciativa reComputer AI Lab. Esta version concreta para RK3572 aun no esta registrada en el catalogo de `rknn-docker`, por lo que la integracion se hace manualmente con los cuatro ficheros del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5, conversion a RKNN3) |
| Parametros totales | 0,5B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | W6A16, group size 32 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | RKNN3 graph (.rknn) + weight blob (.weight) + embedding (.embed.bin) + tokenizer (.tokenizer.gguf) |

Ficheros incluidos (tamano de repositorio: 0,6 GB):

| Componente | Cuantizacion / formato | Tamano | Fichero |
|---|---:|---:|---|
| Grafo | RKNN3 graph, W6A16 / grupo 32 | 5,3 MiB (5.523.464 B) | Qwen2.5-0.5B-Instruct-rk3572.rknn |
| Pesos | Weight blob emparejado | 307,1 MiB (322.001.920 B) | Qwen2.5-0.5B-Instruct-rk3572.weight |
| Embeddings | Tabla de embeddings | 259,7 MiB (272.269.312 B) | Qwen2.5-0.5B-Instruct.embed.bin |
| Tokenizer | Tokenizer GGUF | 5,7 MiB (5.931.661 B) | Qwen2.5-0.5B-Instruct.tokenizer.gguf |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 500 millones de parametros de la familia Qwen2.5 de Alibaba. Seeed Studio no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del corpus ni si hubo RLHF/DPO; esa informacion corresponde al modelo base Qwen/Qwen2.5-0.5B-Instruct y no se encuentra en la model card de esta conversion.

La innovacion tecnica de esta release es la conversion al formato RKNN3 con cuantizacion W6A16 y tamano de grupo 32. La conversion se realizo con RKNN3 Toolkit 1.1.0 y se valido en placa con el rumtime RKNN3 runtime 1.1.0 y el driver RKNPU 1.0.3 sobre RK3572, usando un unico nucleo NPU. El paquete no incluye codificador de vision ni imagen Docker, por lo que no hay pipeline de vision asociado. La revision upstream del checkpoint de Qwen no se registro durante la conversion.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Conversacion multi-turno.
- Instrucciones en ingles y chino.
- Salida solo texto: la model card indica text → text; no hay vision ni audio.
- No hay informacion sobre tool calling, function calling, agentes ni modo de razonamiento interno (pensamiento) en la documentacion proporcionada.
- No se menciona soporte de multi-step reasoning ni capacidades de codigo o matematicas especificas mas alla de lo habitual en Qwen2.5-0.5B-Instruct.

## Casos de uso

- Asistente conversacional embebido en terminales industriales: el modelo se ejecuta en la NPU del RK3572 y responde en texto sin conexion a la nube, adecuado para interfaces de control locales con limitaciones de red.
- Robotica y dispositivos de bajo consumo: al pesar alrededor de 570 MiB en total entre pesos y embeddings, se puede integrar en placas con RAM acotada para dialogo basico con el usuario.
- Dispositivos IoT con consola de voz textualizada por ASR previo: el modelo recibe texto transcrito y genera respuestas en ingles o chino, lo que encaja en sistemas bilingues de domotica.
- Prototipado de interacciones conversacionales en entornos de prueba Seeed: la existencia de artefactos validados en placa permite arrancar un banco de pruebas sin construir la conversion.
- Educacion y laboratorios con hardware Rockchip: util como caso practico de despliegue de un LLM en NPU para estudiantes que estudian inferencia edge.
- Filtros y resumenes locales en texto de usuario: por tamano y latencia reducida en NPU, sirve para aplicar resumenes o respuestas cortas a mensajes antes de reenviarlos a un servicio en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta MMLU, HumanEval, GSM8K ni metricas de latencia o throughput.

## Requisitos de hardware

- Hardware objetivo: Rockchip RK3572 con NPU, un unico nucleo NPU.
- No es una release para GPU NVIDIA ni AMD; el formato RKNN3 solo se ejecuta en el rumtime Rockchip.
- Memoria en dispositivo: los artefactos suman aproximadamente 570 MiB entre grafo, pesos, embeddings y tokenizador; verificar con el runtime la RAM total necesaria, ya que Seeed advierte que el tamano de fichero no es RAM total en ejecucion.
- Software necesario: RKNN3 Toolkit 1.1.0 para conversion, RKNN3 runtime 1.1.0 y RKNPU driver 1.0.3 para la ejecucion en placa.
- Despliegue: no hay imagen Docker ni comando `rknn-docker` registrado aun para este modelo; el uso implica copiar los cuatro ficheros en un mismo directorio y cargarlos desde el rumtime RKNN3.
- No cabe en GPU consumer porque no es un formato de inferencia GPU; se descarta uso con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Plataforma | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|---|
| Seeed-Studio/Qwen2.5-0.5B-Instruct-RKNN3-RK3572 | 0,5B | RKNN3 + weight + embed + GGUF tokenizer | RK3572 NPU | no disponible | Apache-2.0 | Hugging Face, sin catalogo Docker |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | safetensors | GPU/CPU (PyTorch) | no disponible en la ficha | Apache-2.0 | Hugging Face, ampliamente disponible |
| Qwen2.5-0.5B-Instruct-RKNN3 (otros targets RK3588) | 0,5B | RKNN3 | RK3588 NPU | no disponible | Apache-2.0 | reComputer AI Lab / catalogo rknn-docker segun la model card |

No se dispone de datos de rendimiento para comparar numericamente frente a otras conversiones ni frente al checkpoint original.

## Limitaciones y advertencias

- Solo admite entrada y salida de texto; no hay codificador de vision ni capacidades multimodales.
- Idiomas soportados documentados: ingles y chino; no se garantiza un comportamiento solido en castellano.
- El modelo base es de 0,5B parametros, por lo que la calidad conversacional y el razonamiento son limitados frente a modelos de mayor tamano; no se han publicado benchmarks.
- Riesgo de alucinacion: no se documenta mitigacion especifica en esta conversion.
- La revision upstream del checkpoint de Qwen no quedo registrada en el trabajo de conversion.
- No hay imagen Docker ni comando de despliegue en `rknn-docker`; el registro en el catalogo esta pendiente segun la model card.
- Los cuatro ficheros deben permanecer juntos con sus nombres originales; renombrar `*.rknn`, `*.weight`, `*.embed.bin` o `*.tokenizer.gguf` rompe el cargador.
- Restriccion de plataforma: solo funciona en RK3572 con RKNN3 runtime 1.1.0 y driver RKNPU 1.0.3; no es portable a GPU ni a otros SoC sin nueva conversion.
- Licencia Apache-2.0 permite uso comercial siempre que se respeten sus condiciones de atribucion y avisos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; la adopcion es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Seeed-Studio/Qwen2.5-0.5B-Instruct-RKNN3-RK3572
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Toolkit de conversion Rockchip RKNN: https://github.com/airockchip/rknn-toolkit2
- reComputer AI Lab (modelos y guias de despliegue): https://sensecraft.seeed.cc/ai-lab/en/models
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
