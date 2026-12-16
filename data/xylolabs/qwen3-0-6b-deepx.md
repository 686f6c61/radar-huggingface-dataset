# Xylolabs/Qwen3-0.6B-DEEPX

## Resumen

Qwen3-0.6B-DEEPX es un empaquetado en formato DXNN v9 (INT8) del modelo base Qwen/Qwen3-0.6B, publicado por Xylolabs para ejecutarse sobre aceleradores NPU DEEPX DX-M1 mediante el runtime de codigo abierto `dx-open-runtime`. No es un modelo entrenado desde cero, sino una cuantizacion y compilacion especifica de hardware del Qwen3-0.6B original: los 243 grafos de decodificacion y prefill por lotes se ejecutan en la NPU, mientras que embeddings, normalizaciones, RoPE, atencion y muestreo permanecen en el host.

El objetivo es habilitar inferencia local de un LLM de 0,6 mil millones de parametros en hardware de borde con NPU dedicada (tarjeta DX-M1 en formato M.2), un nicho donde la mayoria de los modelos solo disponen de variantes GGUF para CPU o CUDA. La relevancia actual radica en que demuestra un flujo completo de despliegue INT8 con metricas publicadas frente a FP32 (KL y top-1 en WikiText-2 y en conversacion), ademas de una revision tecnica documentada que corrige el recorte de valores en las proyecciones down de las capas 22 a 27.

La ficha se centra en el artefacto tal como se distribuye (pesos DXNN, runtime Rust, tokenizer JSON), no en las capacidades del Qwen3-0.6B original, que se asumen heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B), compilada a grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 0,6 mil millones (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 (DXNN v9), con escalado por fila en el runtime; se compara frente a FP32 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (coincide con Qwen/Qwen3-0.6B) |
| Formato de pesos | DXNN v9 (pack + grafos de decode y prefill por lotes), tokenizer en `pack/tokenizer.json`; no se distribuye en safetensors ni GGUF |
| Huella de pesos | 0,56 GiB en decode / 0,97 GiB con prefill `S = 16` |
| Tamano del repositorio | 1,4 GB |
| Libreria / runtime | `dxrt`, con `dx_open_llm` de `dx-open-runtime` (Rust) |
| Hardware objetivo | DEEPX DX-M1 (M.2, PCIe Gen3 x4, firmware 2.7.6) |
| Modelo base | Qwen/Qwen3-0.6B (commit `c1899de289a0`) |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una cuantizacion INT8 y compilacion del Qwen3-0.6B original a grafos DXNN v9. La model card indica que los 243 grafos (decode y prefill por lotes) se ejecutan integramente en la NPU DX-M1, mientras que las operaciones de embeddings, normas, RoPE, atencion y muestreo se mantienen en el host. El runtime `dx_open_llm` (Rust) orquesta la ejecucion y aplica escalado por fila a las entradas de 8 bits.

Una innovacion destacable es la revision del 16 de diciembre de 2026: las proyecciones down de las capas 22 a 27 recibian entradas de 8 bits en un rango de +-0,95 mientras el runtime escalaba cada fila a +-1, lo que recortaba los valores mas grandes de cada fila. Los 12 grafos afectados (decode y prefill) se recompilaron para usar el rango completo con cero en la rejilla de 8 bits. Con el mismo runtime y flags, el KL de chat tras el prompt cayo un 36 % (de 0,0270 a 0,0173) y la comprobacion de respuestas paso de 21/33 a 22/33; en WikiText-2 el KL bajo un 3 % (de 0,0149 a 0,0145) mientras el top-1 perdio 0,3 puntos (de 93,2 % a 92,9 %). Este detalle es relevante para evaluar la calidad real de la cuantizacion y muestra que el autor publica correcciones con metricas antes/despues.

No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), ni detalles de la atencion o del tokenizer mas alla de la referencia al Qwen3-0.6B.

## Capacidades

- Generacion de texto autoregresiva en decodificacion greedy (el benchmark usa 128 tokens de salida greedy).
- Prefill por lotes con `S = 16` (grafos de prefill batched) para reducir el TTFT en prompts de 128 tokens.
- Ejecucion hibrida NPU/host: las capas lineales principales corren en la NPU DX-M1 y el resto de operaciones en CPU.
- Soporte de contexto configurable en tiempo de ejecucion (`--ctx 512` en el ejemplo de uso).
- Compatibilidad con cuantizacion INT8 con escalado por fila y comparacion documentada frente a FP32 y BF16.
- Capacidades heredadas del Qwen3-0.6B (razonamiento, codigo, matematicas, multilingue, tool calling, modo thinking) no estan verificadas ni documentadas en esta model card; deben asumirse solo en la medida en que el modelo base las soporte y la cuantizacion las preserve.
- No se documenta soporte de vision, audio ni otras modalidades.

## Casos de uso

- Inferencia local en dispositivos de borde con NPU DX-M1: el pack esta disenado para tarjetas M.2 con PCIe Gen3 x4, lo que permite ejecutar un LLM de 0,6B en equipos embebidos o mini-PC sin GPU, con una huella de pesos de 0,56 GiB en decode.
- Asistentes de texto de baja latencia en aplicaciones industriales: con 39,44 tokens/s de decodificacion y 318,2 ms de TTFT para 128 tokens, es adecuado para respuestas cortas en paneles de control o terminales locales.
- Clasificacion y resumen de documentos cortos en el borde: el contexto configurable (512 tokens en el ejemplo) y la calidad medida frente a FP32 (top-1 del 93,32 % en WikiText-2) permiten tareas de extraccion y resumen en entornos sin conexion.
- Prototipado de pipelines NPU/host: el runtime `dx_open_runtime` y los grafos DXNN permiten a desarrolladores integrar el modelo en aplicaciones Rust y medir el reparto de carga entre NPU y CPU.
- Evaluacion de cuantizacion INT8: el pack incluye metricas KL y top-1 frente a FP32 y BF16, util como referencia para validar tecnicas de cuantizacion en hardware de borde.
- Chat de corta duracion en dispositivos empotrados: la comprobacion de 33 respuestas greedy (22/33, frente a 21/33 en BF16) indica que el modelo conserva calidad conversacional basica tras la cuantizacion, aunque con margen de mejora.
- Integracion en sistemas de automatizacion con requisitos de privacidad: al ejecutarse completamente en local sobre NPU, evita el envio de datos a la nube en escenarios con datos sensibles.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con Rust `dx_open_llm` sobre `dxm1-open 3.1.0`, prompt de 128 tokens y 128 tokens de salida greedy (mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---:|
| Huella de pesos | 0,56 GiB decode / 0,97 GiB con prefill `S = 16` |
| TTFT de prefill por lotes (128 tokens) | 318,2 ms |
| Velocidad de decodificacion | 39,44 tokens/s (25,36 ms TPOT) |
| WikiText-2 KL / top-1 frente a FP32 (4.088 filas) | 0,01499 / 93,32 % |
| KL / top-1 de chat en 8 prompts frente a FP32 (312 filas) | 0,03602 / 92,95 % |
| Comprobacion de 33 respuestas greedy | 22/33 (BF16: 21/33) |

Tras la revision del 16-12-2026 de las proyecciones down de las capas 22 a 27: el KL de chat tras el prompt cayo un 36 % (0,0270 a 0,0173), la comprobacion de respuestas paso de 21/33 a 22/33, el KL de WikiText-2 tras el prompt bajo un 3 % (0,0149 a 0,0145) y el top-1 de WikiText-2 perdio 0,3 puntos (93,2 % a 92,9 %).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en tarjeta M.2 con PCIe Gen3 x4, firmware 2.7.6 (probado).
- Huella de pesos en memoria: 0,56 GiB en decode; 0,97 GiB con prefill `S = 16`.
- Host de referencia: Ryzen 5 9600X con 6 hilos (`--threads 6` en el ejemplo de uso).
- GPU: no aplica; el pack esta compilado para NPU DX-M1, no para CUDA ni ROCm.
- Cabe en GPU de consumo: no disponible (no es el hardware objetivo).
- Opciones de despliegue: Rust `dx_open_llm` de `dx-open-runtime` (commit `c0595df` o posterior), con `--fast` y `--fast-math`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 318,2 ms para 128 tokens de prompt y 39,44 tokens/s de decodificacion (25,36 ms TPOT) en la configuracion de referencia.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para este artefacto frente a otras variantes cuantizadas de Qwen3-0.6B (por ejemplo, GGUF o AWQ) ni frente a otros packs para NPU de borde. La unica comparacion interna disponible es frente a FP32 y BF16 del propio modelo base, recogida en la seccion de benchmarks.

| Criterio | Qwen3-0.6B-DEEPX | Qwen3-0.6B (FP32/BF16) | Otras cuantizaciones (GGUF/AWQ) |
|---|---|---|---|
| Parametros | 0,6B | 0,6B | 0,6B |
| Contexto | no disponible (ejemplo con 512) | segun modelo base | segun modelo base |
| Hardware | NPU DX-M1 | CPU/GPU | CPU/GPU |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Disponibilidad | pack DXNN v9 | safetensors | GGUF/AWQ |

## Limitaciones y advertencias

- El artefacto solo es ejecutable en NPU DEEPX DX-M1 con el runtime `dx-open-runtime`; no es portable a GPU ni a CPU sin recompilar.
- La cuantizacion INT8 introduce degradacion medible: KL de 0,01499 en WikiText-2 y 0,03602 en chat frente a FP32, con top-1 de 93,32 % y 92,95 % respectivamente.
- La revision del 16-12-2026 corrige un recorte de valores en las capas 22 a 27; versiones anteriores del pack tienen peor calidad (KL de chat 0,0270 frente a 0,0173).
- La comprobacion de respuestas greedy es 22/33, lo que indica que un tercio de las respuestas evaluadas no coinciden con la referencia; no es un modelo fiable para tareas de alta precision sin verificacion.
- No se documentan idiomas soportados ni sesgos conocidos en la model card.
- El contexto maximo no se especifica; el ejemplo de uso fija 512 tokens, por lo que no debe asumirse la ventana completa del Qwen3-0.6B.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX Co., Ltd.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento de las condiciones del modelo base Qwen3-0.6B debe verificarse en su propia model card.
- No se documenta soporte de tool calling, agentes ni modo thinking en este pack; las capacidades del modelo base pueden no preservarse tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-DEEPX
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Runtime `dx-open-runtime`: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio `tensix-bfp-gptq` (activos y referencia del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos comparativos entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, no se proporciona URL directa)
- Licencia: LICENSE (incluido en el repositorio de Hugging Face)
- Aviso de marcas: NOTICE (incluido en el repositorio de Hugging Face)
