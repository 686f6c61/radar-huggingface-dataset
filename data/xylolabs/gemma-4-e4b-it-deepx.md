# Xylolabs/gemma-4-E4B-it-DEEPX

## Resumen

`Xylolabs/gemma-4-E4B-it-DEEPX` es una cuantizacion a 6 bits en formato DXNN del decodificador de texto de `google/gemma-4-E4B-it`, preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`. No es un modelo nuevo: es un artefacto de despliegue orientado a inferencia en hardware de borde (edge NPU), con 243 grafos de decodificacion, incluidos 42 bloques feed-forward GeGLU fusionados de dos planos, que ocupan 3,27 GiB de DRAM de la NPU.

El interes practico reside en que permite ejecutar un modelo de la familia Gemma 4 de 4B parametros efectivos sobre una tarjeta M.2 de bajo consumo (DX-M1 por PCIe 3.0 x4), con un rendimiento medido de 8,57 tokens por segundo en decodificacion y una fidelidad numerica alta frente a PyTorch FP32 (KL de 0,0203 y top-1 del 93,8% sobre WikiText-2). Es relevante ahora porque demuestra que la cuantizacion especifica para aceleradores NPU propietarios ya alcanza calidad cercana a FP32 en modelos instructivos modernos.

La build incluye solo el decodificador de texto: los codificadores de vision y audio del modelo base no estan presentes, por lo que las capacidades multimodales de Gemma 4 no estan disponibles en este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (modelo base Gemma 4 E4B instruct); grafos DXNN fusionados para NPU |
| Parametros totales | no disponible (modelo base de 4B efectivos, segun nomenclatura E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens en la configuracion de ejemplo del runtime (contexto maximo del modelo base no disponible) |
| Tipos de cuantizacion | 6 bits (DXNN graphs); embeddings por capa en BF16 (`pack/ple.bf16`) |
| Idiomas soportados | no disponible (evaluacion de respuestas en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN graphs + pack (tokenizer.json, ffn.txt, ple.bf16) para dx-open-runtime |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento del decodificador de `google/gemma-4-E4B-it` (commit `4ecc2ba63bca`). La arquitectura subyacente es un transformer decoder con bloques feed-forward GeGLU; el paquete convierte el modelo en 243 grafos DXNN, de los cuales 42 son bloques feed-forward GeGLU fusionados de dos planos. Los embeddings por capa se mantienen en BF16, lo que sugiere que el modelo base emplea per-layer embeddings (PLE), una tecnica habitual en la familia Gemma para reducir el coste de parametros sin perder capacidad.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card de Google y no se reproducen aqui. La innovacion tecnica del paquete es la propia cuantizacion a 6 bits con grafos fusionados para NPU, que logra una huella de 3,27 GiB y una fidelidad numerica alta (KL 0,0203, top-1 93,8%, top-5 100,0% frente a FP32). El runtime `dx_open_vlm` carga los grafos fusionados y los embeddings por capa, y genera tokens a partir de IDs proporcionados en `prompt.ids`.

## Capacidades

- Generacion de texto autoregresiva en modo instruct (modelo base `-it`).
- Razonamiento y respuesta a preguntas en conversaciones cortas: 8/8 en prompts cortos de chat y 31/33 en una prueba de respuestas en ingles y coreano, sin perdida frente a FP32.
- Soporte multilingue limitado a lo que ofrezca el modelo base; la evaluacion publicada cubre ingles y coreano.
- Inferencia en NPU de borde con baja huella de memoria (3,27 GiB) y decodificacion a 8,57 tokens por segundo.
- No incluye vision ni audio: los codificadores correspondientes no estan en esta build.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en 3,27 GiB de DRAM de una NPU DX-M1 y permite generar respuestas de chat cortas (8/8 en prompts cortos) sin depender de la nube, ideal para dispositivos con restricciones de consumo y privacidad.
- Clasificacion y extraccion de informacion en flujos industriales: con 512 tokens de contexto y una fidelidad top-1 del 93,8% frente a FP32, es adecuado para tareas de etiquetado, resumen corto o extraccion de campos en entornos de fabrica o automocion.
- Procesamiento de texto en ingles y coreano: la evaluacion de 31/33 respuestas correctas en ambos idiomas respalda su uso en atencion al cliente o interfaces de voz para mercados coreano-parlantes.
- Prototipado de pipelines de IA en NPU: el runtime abierto `dx-open-runtime` y el driver `dxm1-open` permiten integrar el modelo en aplicaciones C/Rust sobre Linux, util para validar despliegues antes de pasar a produccion.
- Inferencia offline en kioscos o terminales: con 8,57 tokens por segundo y baja latencia por token (116,7 ms), es viable para interacciones de una o dos frases en terminales sin conectividad.
- Evaluacion comparativa de cuantizacion: el paquete incluye metricas de KL y top-1 frente a FP32, lo que lo convierte en una referencia practica para medir el impacto de la cuantizacion a 6 bits en modelos Gemma 4.

## Benchmarks y rendimiento

Datos medidos por el autor en una DX-M1 M.2 (PCIe 3.0 x4), host Ryzen 5 9600X y `dxm1-open 3.2.2`, con prompt de 128 tokens de WikiText-2 y 128 tokens greedy (mediana de 5 ejecuciones a 70 °C o menos):

| Metrica | Valor |
|---|---|
| Decodificacion (`--fast --spin-us 2000`) | 8,57 tok/s (116,7 ms/tok) |
| Decodificacion (spin por defecto) | 8,49 tok/s (117,8 ms/tok) |
| Huella en NPU | 3,27 GiB (243 grafos) |
| WikiText-2 KL / top-1 / top-5 | 0,0203 / 93,8% / 100,0% |
| Prueba de respuestas (33 items, EN/KO) | 31/33 (FP32: 31/33, sin perdida) |
| Prompts cortos de chat | 8/8 |

Las metricas KL y top-1 se comparan contra PyTorch FP32 con etiquetas BOS y softcap final de logits de 30,0 sobre 6 ventanas de WikiText-2 (512 tokens de prompt + 32 de continuacion). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM de NPU: 3,27 GiB para los 243 grafos DXNN; el pack adicional (embeddings BF16, tokenizer) ocupa parte del repositorio de 10,5 GB.
- Hardware objetivo: tarjeta DEEPX DX-M1 en formato M.2 con enlace PCIe 3.0 x4.
- No cabe en GPU consumer: el formato DXNN es especifico de la NPU DX-M1 y no se ejecuta en CUDA ni en ROCm.
- Host de referencia: Ryzen 5 9600X con Linux; el runtime `dx_open_vlm` se compila con Cargo (Rust) y requiere el driver `dxm1-open`.
- Despliegue: `dx-open-runtime` (commit `5b10eb5b` o posterior) con el binario `dx_open_vlm`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 116,7 ms por token y 8,57 tok/s en decodificacion con `--fast --spin-us 2000`; 117,8 ms por token y 8,49 tok/s con spin por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-it-DEEPX` | 4B efectivos (base Gemma 4 E4B) | 512 tokens en config de ejemplo | 8,57 tok/s en DX-M1; KL 0,0203 vs FP32 | Apache 2.0 | Hugging Face, runtime abierto |
| `google/gemma-4-E4B-it` | 4B efectivos | no disponible | no disponible en esta informacion | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Gemma 4 E4B (GGUF, AWQ, etc.) | 4B efectivos | depende del runtime | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de rendimiento de alternativas en la misma NPU. La ventaja diferencial de esta build es la ejecucion nativa en DX-M1 con una fidelidad numerica documentada; su desventaja es la dependencia de un runtime y un formato propietarios.

## Limitaciones y advertencias

- Solo incluye el decodificador de texto: no hay codificadores de vision ni audio, por lo que las capacidades multimodales del modelo base no estan disponibles.
- El contexto de ejemplo es de 512 tokens; el contexto maximo real del modelo base no se documenta en esta ficha.
- El formato DXNN y el runtime `dx_open_vlm` son especificos de la NPU DEEPX DX-M1; no hay portabilidad a GPU ni a CPU documentada.
- La evaluacion de idiomas se limita a ingles y coreano (33 items); el comportamiento en castellano no esta verificado.
- La cuantizacion a 6 bits introduce una degradacion medible frente a FP32 (KL 0,0203, top-1 93,8%), aceptable para chat corto pero no verificada en tareas de razonamiento largo o codigo.
- Riesgo de alucinacion inherente a modelos de 4B en modo instruct; no se documentan salvaguardas adicionales.
- La licencia Apache 2.0 proviene del modelo base; el uso comercial esta permitido, pero debe respetarse el NOTICE y la atribucion a Google.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-DEEPX
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion disponible)
