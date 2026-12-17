# Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8

## Resumen

Granite-3.3-8b-instruct-Tensix-BFP8 es una cuantizacion del modelo instructivo ibm-granite/granite-3.3-8b-instruct de IBM, publicada por Xylolabs y adaptada especificamente para aceleradores NPU de Tenstorrent (familias Wormhole y Blackhole) mediante el formato de bloque bfloat8_b (BFP8) de Tensix. No es un modelo nuevo: es una redistribucion de pesos cuantizados que conserva la arquitectura y el comportamiento del modelo base de 8.000 millones de parametros, pero empaquetada en tiles Tensix para su carga directa con el runtime tensix-runner.

El paquete ocupa 9,277 GB en su carpeta `bfp8-packed/`, con atencion y MLP en bfloat8_b y el resto de capas en bf16. La divergencia respecto al modelo original en BF16 es muy baja: KL media de 0,00262 medida sobre 15.840 posiciones de texto en ingles y coreano, dentro del limite de 1,5 veces la referencia Q4_K_M establecido por el autor.

Su relevancia es de nicho pero concreta: permite ejecutar un modelo instructivo de 8B en hardware Tenstorrent sin pasar por el stack de CUDA, con metricas publicadas de 4.133 tok/s en prefill pp512 y 26,6 tok/s en decodificacion tg128 sobre un Blackhole p300c (TT-QuietBox 2) a 65,2 W. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de granite-3.3-8b-instruct; no se detalla en la model card) |
| Parametros totales | 8B (segun el nombre y el modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, bf16 en el resto), empaquetado en tiles Tensix |
| Idiomas soportados | No disponibles en la model card; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`) en `bfp8-packed/`; convertible a BF16 con `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint instructivo granite-3.3-8b-instruct de IBM. La cuantizacion aplica el formato de bloque bfloat8_b de Tensix a las capas de atencion y MLP, manteniendo el resto de pesos en bf16, y almacena el resultado como bytes de tile TT-NN. Segun la model card, los valores empaquetados son identicos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0).

No se proporciona informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas adicionales. La unica innovacion destacable de esta publicacion es el propio pipeline de cuantizacion y empaquetado para Tensix, implementado en el repositorio tensix-bfp-gptq, junto con la herramienta de ejecucion tensix-runner.

## Capacidades

- Generacion de texto instructiva, heredada del modelo base granite-3.3-8b-instruct.
- Razonamiento y respuesta a instrucciones en formato conversacional (la evaluacion KL incluye el template de chat).
- Capacidades multilingues parciales: la evaluacion de fidelidad cubre ingles y coreano; el resto de idiomas no esta documentado.
- Ejecucion en aceleradores Tenstorrent Wormhole y Blackhole mediante tensix-runner (version `e4361257` o superior).
- Decodificacion greedy verificada: la salida greedy-32 coincide con la de transformers.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido para esta cuantizacion.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un modelo instructivo de 8B en TT-QuietBox 2 (Blackhole p300c) usando tensix-runner, sin dependencia de CUDA, con 26,6 tok/s de decodificacion a 65,2 W.
- Servicio de chat de baja latencia en edge: el primer token con prompt de 512 tokens llega en 123,9 ms, adecuado para asistentes interactivos en entornos con restricciones de consumo energetico.
- Procesamiento por lotes en NPU: el prefill de 4.133 tok/s en pp512 permite clasificar, resumir o extraer informacion de documentos largos en pipelines offline sobre Blackhole.
- Evaluacion comparativa de cuantizacion: usar la KL media de 0,00262 frente a BF16 como referencia para validar otras tecnicas de cuantizacion en el mismo hardware.
- Integracion en flujos de investigacion sobre compiladores y runtimes: el formato de tiles Tensix y las herramientas tensix-bfp-gptq sirven para estudiar empaquetado y desempaquetado de pesos en arquitecturas no-GPU.
- Despliegue en entornos con presupuesto termico limitado: 65,2 W en decodificacion a profundidad 4096 (26,3 tok/s) lo hace apto para equipos compactos o racks de baja potencia.
- Generacion de texto multilingue ingles-coreano: la evaluacion de fidelidad cubre ambos idiomas, por lo que es una opcion razonable para aplicaciones en esos dos idiomas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decodificacion trazada sin MTP, tensix-runner `f46e7e1`, TT-NN 0.83.0):

| Metrica | Valor |
|---|---|
| Prefill pp512 | 4.133 tok/s |
| Primer token con prompt de 512 tokens | 123,9 ms |
| Decodificacion tg128 | 26,6 tok/s |
| Decodificacion a profundidad 4096 | 26,3 tok/s |
| Potencia en decodificacion | 65,2 W |
| KL media a BF16 | 0,00262 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica de fidelidad es la KL media frente a BF16 sobre 15.840 posiciones de WikiText-2 y Wikipedia en coreano, con limite de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para NPU Tenstorrent, no para GPU. El paquete empaquetado ocupa 9,277 GB en disco.
- GPU recomendadas: ninguna; no se documenta ejecucion en GPU con estos pesos. Para GPU habria que usar el modelo base o desempaquetar a BF16 (requiere el repositorio tensix-bfp-gptq).
- Compatibilidad consumer GPU: no disponible; el formato de tiles Tensix no es cargable por llama.cpp, Ollama ni vLLM.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole; los benchmarks se midieron en Blackhole p300c (TT-QuietBox 2).
- Opciones de despliegue: tensix-runner (`e4361257` o superior) sobre TT-NN 0.83.0; descarga con `hf download` incluyendo `bfp8-packed/*`.
- Latencia y throughput: 123,9 ms hasta el primer token con 512 tokens de prompt, 26,6 tok/s en decodificacion tg128 y 26,3 tok/s a profundidad 4096, con 65,2 W de consumo en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs granite-3.3-8b-instruct-Tensix-BFP8 | 8B | No disponible | Tiles Tensix BFP8 | NPU Tenstorrent Wormhole/Blackhole | Apache 2.0 |
| ibm-granite/granite-3.3-8b-instruct | 8B | No disponible en esta ficha | Safetensors BF16 | GPU/CPU | Apache 2.0 |
| Cuantizaciones GGUF Q4_K_M del mismo base | 8B | No disponible | GGUF | CPU/GPU consumer | Apache 2.0 |

La diferencia clave frente al modelo base y a las cuantizaciones GGUF es el hardware objetivo: esta version solo se ejecuta en NPU Tenstorrent con tensix-runner. La fidelidad medida (KL 0,00262) se compara en la propia model card con la referencia Q4_K_M, pero no se publican numeros de esa referencia en la informacion disponible. No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias

- Dependencia total del ecosistema Tenstorrent: los pesos en tiles Tensix no se cargan con transformers, vLLM, llama.cpp ni Ollama; requieren tensix-runner `e4361257` o superior y TT-NN 0.83.0.
- Requiere desempaquetar a BF16 con tensix-bfp-gptq si se quiere usar en otro entorno, lo que anade un paso de conversion y espacio en disco.
- Al ser una cuantizacion PTQ, hereda el riesgo de alucinacion y los sesgos del modelo base granite-3.3-8b-instruct; no se documentan evaluaciones de seguridad ni de sesgo en esta publicacion.
- La evaluacion de fidelidad cubre solo ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- La longitud de contexto no se indica en la model card; no debe asumirse la del modelo base sin verificarla.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se listan en el fichero NOTICE, que conviene revisar antes de redistribuir.
- El recuento de parametros de 8B procede del nombre y del modelo base; el repositorio indica que el recuento no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion y desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8/blob/main/BENCHMARKS.md
