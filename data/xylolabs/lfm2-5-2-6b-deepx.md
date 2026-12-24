# Xylolabs/LFM2.5-2.6B-DEEPX

## Resumen

LFM2.5-2.6B-DEEPX es un empaquetado cuantizado en 8 bits del modelo LiquidAI/LFM2.5-2.6B, publicado por Xylolabs para su ejecución sobre aceleradores DEEPX DX-M1 (NPU de borde) mediante el formato DXNN v9 y el runtime `dx-open-runtime`. No es un modelo entrenado desde cero, sino una conversión del checkpoint oficial de LiquidAI (commit `7141b56cd465`) a un formato ejecutable en hardware de inferencia en el borde con memoria muy limitada (2,55 GiB de NPU con grafos de prompt).

El objetivo es llevar un modelo de 2,6B parámetros a dispositivos con NPU de bajo consumo (módulos M.2 DX-M1) manteniendo una fidelidad alta frente al modelo original en FP32: KL de 0,0090 sobre WikiText-2 y 95,7% de coincidencia top-1, y KL de 0,0068 con 96,1% top-1 en un conjunto de chat de 308 filas. El modelo base pertenece a la familia LFM2.5 de LiquidAI, orientada a modelos compactos para despliegue en dispositivos.

Es relevante ahora porque muestra la viabilidad de ejecutar LLMs de ~2,6B en NPUs dedicadas de borde con cuantización INT8 y un runtime propio en Rust, con throughput de 13,3 tokens/s y primer token a 1,20 s para un prompt de 128 tokens, lo que abre la puerta a asistentes locales en hardware embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2.5-2.6B); no se detalla arquitectura interna en la ficha |
| Parametros totales | 2.6B (2.600 millones, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada por el empaquetado; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 (W8), formato DXNN v9 |
| Idiomas soportados | no disponibles (el conjunto de chat de evaluación incluye casos en ingles y coreano) |
| Licencia | lfm1.0 (upstream); cambios de empaquetado en NOTICE |
| Formato de pesos | DXNN v9 (pack + grafos + `prefill_s16`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-2.6B, un transformer compacto de la familia LFM2.5 de LiquidAI. La contribución de Xylolabs es la cuantización a 8 bits y el empaquetado en DXNN v9, un formato binario propio para la NPU DEEPX DX-M1, junto con grafos de prefill y un runtime en Rust (`dx-open-runtime`, `dx_open_llm` v0.5.0). El repositorio ocupa 12,2 GB e incluye el pack de pesos, los grafos, el tokenizador y los recursos de prefill (`prefill_s16`).

No se documentan en la información disponible detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO). La evaluación del empaquetado se realizó con firmware 2.8.1 de DX-M1, `dxm1-open 3.2.2` y `dx_open_llm` v0.5.0, con 128 tokens de entrada, 128 tokens greedy de salida y mediana de 6 ejecuciones iniciadas entre 56 y 70 °C.

## Capacidades

- Generación de texto autoregresiva en inglés (y parcialmente multilingüe, con casos de evaluación en coreano).
- Razonamiento con etiquetas think: el modelo puede entrar en modo de razonamiento, como indica que dos respuestas fallidas alcanzan el límite de 160 tokens "mientras siguen razonando".
- Instrucciones y chat: la model card indica aplicar la plantilla de chat del modelo antes de codificar.
- Ejecución en NPU DEEPX DX-M1 con grafos de prompt y prefill independiente.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Asistentes locales en dispositivos de borde: el empaquetado permite ejecutar un LLM de 2,6B en un módulo M.2 DX-M1 con 2,55 GiB de NPU, adecuado para asistentes offline en hardware embebido.
- Generación de respuestas en tiempo real con contexto corto (512 tokens): con 13,3 tok/s y 1,20 s hasta el primer token, es viable para aplicaciones interactivas de baja latencia en telecomunicaciones o terminales industriales.
- Chat de instrucciones en dominios acotados: la fidelidad de 96,1% top-1 en el conjunto de chat sugiere que respuestas de estilo instructivo son reproducibles frente a FP32.
- Traducción o resumen de documentos cortos en inglés dentro de un dispositivo de bajo consumo, aprovechando las etiquetas think para cadenas de razonamiento cuando sea necesario.
- Evaluación de cuantización y benchmarking de hardware: el repositorio incluye `BENCHMARKS.md` y `MANIFEST.json` con métricas de fidelidad (KL/top-1) que sirven para validar pipelines de compilación de modelos sobre DX-M1.
- Desarrollo de prototipos con `dx-open-runtime`: el runtime en Rust y los ejemplos de uso permiten integrar el modelo en un flujo de compilación reproducible (`cargo build --release --locked`).
- Investigación en cuantización de modelos pequeños: caso de estudio para medir pérdida de calidad (KL 0,0090 en WikiText-2) al pasar a INT8 sobre hardware no-GPU.

## Benchmarks y rendimiento

Evaluación sobre DEEPX DX-M1 M.2 (firmware 2.8.1, `dxm1-open 3.2.2`, `dx_open_llm` v0.5.0), 128 tokens de entrada y 128 tokens greedy de salida, mediana de 6 ejecuciones a 56–70 °C:

| Metrica | W8 |
|---|---|
| Decode | 13,3 tok/s (75,20 ms) |
| Primer token, prompt de 128 tokens | 1,20 s |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0090 / 95,7% |
| Chat KL / top-1 (308 filas) | 0,0068 / 96,1% |
| Respuestas (FP32: 24/33) | 22/33, dos perdidas |
| Memoria NPU con grafos de prompt | 2,55 GiB |

Las dos respuestas perdidas, `en-instr-letters` y `ko-fact-hangul`, alcanzan el límite de 160 tokens mientras siguen razonando. El runtime propio de DEEPX decodifica más rápido según sus cifras (66,7 ms por token). No se proporcionan resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2, con firmware 2.8.1.
- Memoria de NPU: 2,55 GiB con grafos de prompt.
- Repositorio: 12,2 GB (pack, grafos, tokenizer y prefill).
- No se documenta ejecución en GPU convencional (A100, H100, RTX 4090) ni en GPU de consumo: el formato DXNN v9 y el runtime son específicos de DX-M1.
- Opciones de despliegue: `hf download Xylolabs/LFM2.5-2.6B-DEEPX` + `dx-open-runtime` v0.5.0 compilado en Rust con `dx_open_llm`.
- Rendimiento: 13,3 tok/s de decode, 1,20 s de primer token; el runtime de DEEPX alcanza 66,7 ms/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en DX-M1 | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-2.6B-DEEPX | 2,6B | no disponible (ejemplo con 512) | 13,3 tok/s, KL 0,0090 | lfm1.0 | DXNN v9 (INT8) |
| LiquidAI/LFM2.5-2.6B | 2,6B | no disponible | FP32, 24/33 respuestas en el conjunto de evaluación | lfm1.0 | safetensors (upstream) |
| No se identifican otros empaquetados DXNN de la misma categoría en la información disponible. | — | — | — | — | — |

## Limitaciones y advertencias

- Solo ejecutable en DEEPX DX-M1; no es portable a GPU, CPU ni otros NPU sin recompilación.
- Pérdida de dos respuestas frente a FP32 (`en-instr-letters`, `ko-fact-hangul`) por alcanzar el límite de 160 tokens durante el razonamiento.
- El contexto de ejemplo es de 512 tokens; no se documenta la longitud máxima soportada por el empaquetado.
- La licencia `lfm1.0` es distinta de una licencia permisiva estándar: es necesario revisar el archivo LICENSE upstream y NOTICE para condiciones de uso comercial.
- La información sobre idiomas soportados no está disponible formalmente; la evaluación incluye casos en inglés y coreano.
- El proyecto es comunitario y no está afiliado a DEEPX Co., Ltd. (según la propia ficha). DX-M1 es marca registrada de DEEPX.
- El modelo base tiene 2,6B parámetros y no está adaptado para tareas que requieran conocimiento factual extenso o contexto largo; el formato de ejemplo limita a 512 tokens.
- Riesgo de alucinación propio de modelos de este tamaño, no mitigado por la cuantización.

## Enlaces

- [Hugging Face: Xylolabs/LFM2.5-2.6B-DEEPX](https://huggingface.co/Xylolabs/LFM2.5-2.6B-DEEPX)
- [Modelo base: LiquidAI/LFM2.5-2.6B](https://huggingface.co/LiquidAI/LFM2.5-2.6B)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/lfm2.5-2.6b-deepx/)
- [XylolabsInc/dx-open-suite](https://github.com/XylolabsInc/dx-open-suite)
- [XylolabsInc/dx-open-runtime](https://github.com/XylolabsInc/dx-open-runtime)
- [XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
