# Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix

## Resumen

Sophon-Realtime-4B-Flash-Tenstorrent-Tensix es una distribucion de pesos cuantizados del modelo base adventists-ai/Sophon-Realtime-4B-Flash, publicada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent con arquitectura Tensix. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de los pesos originales en BF16 a formatos de coma flotante por bloques (block-floating-point) que las unidades Tensix de Tenstorrent pueden empaquetar de forma nativa sin perdida adicional de cuantizacion. El repositorio incluye la carpeta `bfp8/`, con las capas lineales del decodificador en `bfloat8_b` y las normas y embeddings en `bf16`.

El modelo hereda del base una ventana de contexto y una arquitectura que no se detallan en la informacion disponible; la model card solo confirma que es un modelo de generacion de texto de aproximadamente 4.000 millones de parametros (segun el nombre) y que la cuantizacion se realizo con calibracion Hessian OBS y descenso por coordenadas. La relevancia de esta publicacion es practica: permite desplegar el modelo en hardware Tenstorrent (Grayskull, Wormhole) mediante TT-NN y tt-metal, algo que hasta ahora requeria adaptar manualmente los pesos.

La licencia Apache 2.0 del base se mantiene, lo que facilita el uso comercial. El repositorio ocupa 8,1 GB, de los cuales la carpeta empaquetada `bfp8/` ocupa 4,639 GB. La model card reporta una divergencia media KL de 0,001309 frente a BF16 y un Top-1 del 98,31%, indicadores de que la cuantizacion preserva la distribucion de salida con alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferido del pipeline text-generation; no detallado en la model card) |
| Parametros totales | ~4B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (block-floating-point, grid TT-NN) para capas lineales; `bf16` para normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 con matrices cuantizadas bit-exactas al grid `ttnn.bfloat8_b` / `ttnn.bfloat4_b`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only orientado a generacion de texto en tiempo real (el sufijo "Realtime" sugiere baja latencia, aunque la model card no aporta detalles sobre el entrenamiento, el numero de tokens ni la composicion del dataset). Esta distribucion no reentrena el modelo: aplica una cuantizacion post-entrenamiento con calibracion Hessian OBS (Optimal Brain Surgeon) combinada con descenso por coordenadas, un metodo que minimiza el error de reconstruccion capa a capa. El resultado son matrices cuantizadas que caen exactamente sobre la rejilla de `ttnn.bfloat8_b`, de modo que TT-NN las empaqueta sin una segunda ronda de cuantizacion.

La innovacion tecnica principal es la alineacion bit-exacta con el formato de bloque de Tensix. Los formatos `bfloat8_b` y `bfloat4_b` de Tenstorrent comparten exponente por bloque, lo que reduce el coste de memoria y aprovecha las unidades matriciales del acelerador. La model card menciona que la calibracion se realizo con Hessian OBS y descenso por coordenadas, y que la carpeta `bfp8/` alcanza una KL media de 0,001309 y un Top-1 del 98,31% respecto al modelo en BF16.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y conversacion multi-turno, segun las capacidades heredadas del base (no detalladas en la model card).
- Ejecucion en hardware Tenstorrent mediante TT-NN y tt-metal.
- Compatibilidad con `transformers` para carga directa de los safetensors.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` con TT-NN para servir generacion de texto en Grayskull o Wormhole, aprovechando que los pesos ya estan alineados al grid `bfloat8_b` y no requieren conversion en el arranque.
- Inferencia de baja latencia en entornos edge con hardware Tenstorrent: el formato de bloque reduce el ancho de banda de memoria frente a BF16, lo que resulta adecuado para aplicaciones interactivas donde el tiempo por token es critico.
- Prototipado con `transformers`: cargar los safetensors directamente en una GPU convencional para validar el comportamiento del modelo antes de migrar a Tenstorrent, comparando la salida con el base en BF16.
- Evaluacion de calidad de cuantizacion: usar la KL media y el Top-1 reportados como referencia para comparar otras estrategias de cuantizacion sobre el mismo base.
- Generacion de texto en pipelines de investigacion: integrar el modelo en flujos de experimentacion que ya usan `transformers`, sin necesidad de reescribir el codigo de carga.
- Servicio de chat o asistencia en hardware de bajo consumo: si el caso de uso tolera la perdida minima de calidad (KL ~0,0013), el modelo puede servir respuestas conversacionales en aceleradores Tensix con menor huella de memoria que la version BF16.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo reporta metricas de fidelidad de la cuantizacion frente al base en BF16:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,001309 |
| Top-1 frente a BF16 | 98,31% |
| Tamano empaquetado (`bfp8/`) | 4,639 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la carpeta `bfp8/` ocupa 4,639 GB empaquetada; en GPU convencional con `transformers` hay que sumar overhead de activaciones y cache KV, por lo que se recomienda al menos 8-10 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 3090/4090 (24 GB) o A100/H100 para mayor contexto y throughput; el modelo cabe en GPUs de consumo de gama alta.
- Aceleradores objetivo: Tenstorrent Grayskull y Wormhole con soporte TT-NN (`ttnn.bfloat8_b` / `ttnn.bfloat4_b`).
- Opciones de despliegue: TT-NN y tt-metal mediante `tensix-bfp-gptq` y `tensix-runner`; `transformers` para carga directa de safetensors. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-Tenstorrent-Tensix | ~4B | no disponible | `bfloat8_b` (BFP) | Apache 2.0 | Tenstorrent Tensix / GPU |
| adventists-ai/Sophon-Realtime-4B-Flash (base) | ~4B | no disponible | BF16 | Apache 2.0 (heredada) | GPU |
| Otros modelos ~4B cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el propio modelo base en BF16.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia media KL de 0,001309 y un Top-1 del 98,31%; aunque pequena, no es nula y puede afectar a tareas sensibles a la precision.
- La model card no documenta sesgos, composicion del dataset ni evaluaciones de seguridad del modelo base.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar su comportamiento en escenarios multilingues o de contexto largo.
- El modelo esta pensado para hardware Tenstorrent; fuera de ese ecosistema la ventaja del formato de bloque se pierde y se comporta como una cuantizacion a 8 bits convencional.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el comportamiento tipico de un modelo de ~4B.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de las herramientas `tensix-bfp-gptq` y `tensix-runner`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
