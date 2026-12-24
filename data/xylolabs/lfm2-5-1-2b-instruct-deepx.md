# Xylolabs/LFM2.5-1.2B-Instruct-DEEPX

## Resumen

LFM2.5-1.2B-Instruct-DEEPX es un paquete de pesos cuantizados en INT8 derivado de LiquidAI/LFM2.5-1.2B-Instruct, publicado por Xylolabs el 14 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de una conversión del modelo base de 1.200 millones de parámetros a formato DXNN v9 para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`.

El paquete resuelve un problema muy concreto: llevar un modelo de lenguaje instructivo de tamano compacto a aceleradores de inferencia en el borde (edge NPU) con un consumo de memoria de 1,10 GiB y 27,91 tokens por segundo en decodificacion. Su relevancia actual radica en que permite ejecutar inferencia de un LLM en un modulo M.2 de bajo consumo, algo habitualmente reservado a GPU o CPU con modelos muy reducidos.

El repositorio ocupa 3,0 GB e incluye el paquete (`pack`), los grafos de ejecucion (`graphs`), grafos de prefill para secuencia 16 (`prefill_s16`), tokenizador, ficheros de benchmark y manifiesto. La licencia heredada del modelo base es LFM 1.0, con avisos adicionales de empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se hereda del modelo base LFM2.5, sin detallar en la informacion proporcionada) |
| Parametros totales | 1,2 mil millones (segun el identificador del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | DXNN v9 (paquete `pack` + grafos) para NPU DEEPX DX-M1; no se distribuyen safetensors ni GGUF |
| Modelo base | LiquidAI/LFM2.5-1.2B-Instruct (revision `b9d816ab510f`) |
| Runtime | dx-open-runtime v0.5.0 (`dx_open_llm`, escrito en Rust) |
| Tamano del repositorio | 3,0 GB |
| Hardware objetivo | DEEPX DX-M1 (modulo M.2) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base LFM2.5-1.2B-Instruct de Liquid AI, del que no se proporcionan detalles de composicion, numero de tokens de entrenamiento ni proceso de alineacion en la informacion disponible. Xylolabs no entrena el modelo: realiza una cuantizacion a INT8 y un empaquetado en formato DXNN v9, con grafos de decodificacion que comparten pesos y grafos de prefill especificos para prompt de longitud 16 (`S = 16`).

El proceso de empaquetado se apoya en el runtime `dx-open-runtime` y en herramientas propias del autor (repositorio `tensix-bfp-gptq`, que sugiere tecnicas de cuantizacion post-entrenamiento especificas, aunque su descripcion tecnica no esta detallada en la model card). El paquete incluye el tokenizador en `pack/tokenizer.json` y los grafos en `graphs` y `prefill_s16`. No se documenta decodificacion especulativa ni otras optimizaciones de atencion mas alla de los grafos precompilados para la NPU.

## Capacidades

- Generacion de texto autoregresiva en modo instructivo, heredada del modelo base.
- Respuesta a instrucciones mediante plantilla de chat del modelo base (la model card indica aplicar la plantilla antes de codificar).
- Ejecucion en NPU de borde DX-M1 con 1,10 GiB de memoria de NPU.
- Prefill acelerado con grafos especificos para prompts de 16 tokens y decodificacion con grafos que comparten pesos.
- Modo de decodificacion codiciosa (greedy) documentado en los benchmarks con ventanas de 128 tokens de entrada y 128 de salida.
- Herramientas de linea de comandos del runtime: `--prefill`, `--prefill-dir`, `--ctx`, `--max-new`, `--fast`, `--fast-math`, `--threads` y `--output`.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de texto en dispositivos de borde sin GPU: el paquete se ejecuta sobre una NPU DX-M1 con 1,10 GiB de memoria, lo que permite desplegar un LLM de 1,2 B en equipos con presupuesto termico y energetico limitado mediante `dx_open_llm`.
- Asistentes locales embebidos en equipos industriales: con 27,91 tokens por segundo y un TTFT de 418,7 ms en ventanas de 512 tokens, resulta adecuado para tareas de asistencia textual o resumen interactivo a baja latencia en kioscos y paneles.
- Clasificacion y etiquetado de textos en pipelines locales: aplicar la plantilla de chat y pedir una etiqueta concreta, ejecutando el modelo en la NPU para liberar la CPU del sistema anfitrion.
- Prototipado de aplicaciones sobre DEEPX con `dx-open-suite`: el paquete sirve como referencia funcional para validar el flujo completo de descarga, compilacion del runtime, generacion de `prompt.ids` y ejecucion con grafos de prefill S=16.
- Evaluacion comparativa de cuantizacion: los ficheros `BENCHMARKS.md` y `MANIFEST.json` permiten reproducir metricas de divergencia KL frente a baselines en WikiText-2 y en un corpus de chat.
- Extraccion de informacion y QA en documentos breves: con `--ctx 512` y hasta 128 tokens nuevos, el modelo puede responder preguntas sobre fragmentos cortos enviados desde la CPU en sistemas sin acceso a la nube.

## Benchmarks y rendimiento

Las cifras publicadas corresponden a una DEEPX DX-M1 M.2 con `dxm1-open 3.2.2`, firmware 2.8.1, `dx-open-runtime` v0.5.0, 128 tokens de entrada y 128 de salida en decodificacion greedy (media de 4 ejecuciones). Las metricas de KL y de comprobacion de respuestas se midieron con firmware 2.7.6, sin registrar la version del runtime.

| Metrica | Valor |
|---|---|
| Memoria NPU | 1,10 GiB con grafos de prompt `S = 16`; ficheros de grafo: 2,06 GiB |
| TTFT | 418,7 ms |
| Velocidad de decodificacion | 27,91 tok/s (35,83 ms/tok) |
| KL en WikiText-2 | 0,01501 (93,2 %) |
| KL en chat | 0,05048 (95,4 %) |
| Comprobacion de respuestas | 23/33 |

No se han publicado resultados de benchmarks de evaluacion estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: 1,10 GiB de memoria de NPU con grafos `S = 16`; se requieren aproximadamente 2,06 GiB de espacio para los ficheros de grafo y 3,0 GB para el repositorio completo.
- Hardware objetivo: DEEPX DX-M1 en formato M.2, con firmware 2.8.1 y `dxm1-open 3.2.2` validados en los benchmarks.
- No es ejecutable en GPU consumer (RTX 4090 y similares) ni en CPU convencional con el runtime documentado: el paquete es DXNN v9 especifico de la NPU DX-M1.
- Despliegue mediante `dx_open_llm` de `dx-open-runtime` v0.5.0, compilado con Cargo (`cargo build --release --locked`). El ejemplo de uso recomienda `--threads 6`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: TTFT de 418,7 ms y 27,91 tok/s en decodificacion.
- El tokenizador se usa con la libreria Python `tokenizers<1` para generar `prompt.ids`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-DEEPX (este) | 1,2 B | No disponible (ejemplo con 512) | NPU DEEPX DX-M1, INT8 | lfm1.0 | 27,91 tok/s, TTFT 418,7 ms |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2 B | No disponible | GPU/CPU, formatos originales | lfm1.0 | Referencia de origen; sin datos de benchmark en esta ficha |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos comparables publicados en la informacion proporcionada para el resto de alternativas; la unica comparacion posible es con el modelo base del que deriva.

## Limitaciones y advertencias

- Dependencia exclusiva de hardware: el paquete solo corre sobre NPU DEEPX DX-M1 con `dx-open-runtime`; no hay pesos en safetensors ni GGUF para usar en GPU o CPU.
- Divergencia respecto al modelo base: la cuantizacion INT8 introduce degradacion medida en KL (0,01501 en WikiText-2 y 0,05048 en chat) y una tasa de acierto de 23/33 en la comprobacion de respuestas, que conviene validar en el caso de uso concreto.
- Ventana de contexto reducida en el ejemplo de uso (`--ctx 512`); no se documenta la longitud maxima soportada.
- Riesgo de alucinacion inherente a un modelo de 1,2 B; los grafos de prefill estan especializados para `S = 16`, por lo que prompts mas largos pueden degradar la latencia.
- Licencia LFM 1.0 con `license: other`: es necesario revisar el fichero `LICENSE` del repositorio para conocer las restricciones de uso comercial e interno. Existe un `NOTICE` adicional para los cambios de empaquetado.
- Idiomas soportados no disponibles: no se garantiza un comportamiento multilingual.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd., cuyos nombres son marcas registradas.
- Sin validacion en produccion por parte del autor del paquete: las metricas se midieron con firmware 2.7.6/2.8.1 y runtime v0.5.0, y versiones distintas pueden alterar los resultados.
- Repositorio recien publicado (0 descargas, 0 likes) y actualizado el 23 de diciembre de 2026, por lo que el soporte y el mantenimiento no estan contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct (revision `b9d816ab510f`)
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-instruct-deepx/
- Repositorio de la suite de herramientas: https://github.com/XylolabsInc/dx-open-suite
- Runtime de ejecucion: https://github.com/XylolabsInc/dx-open-runtime (version v0.5.0)
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: BENCHMARKS.md en el repositorio del modelo (no disponible como URL en la informacion proporcionada)
- Manifiesto: MANIFEST.json en el repositorio del modelo (no disponible como URL en la informacion proporcionada)
