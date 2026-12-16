# Xylolabs/Qwen3.5-0.8B-DEEPX

## Resumen

Qwen3.5-0.8B-DEEPX es una conversión del decodificador de texto del modelo Qwen/Qwen3.5-0.8B (revisión `2fc06364715b`) a grafos DXNN ejecutables sobre la NPU DEEPX DX-M1. El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, sin afiliación con DEEPX Co., Ltd., y se distribuye bajo licencia Apache 2.0 heredada del modelo base. El problema que resuelve es la ejecución local de un LLM de 0,8B parámetros sobre aceleradores de borde con cuantización agresiva (6 bits en las capas feed-forward, 4 bits en la cabeza LM, INT8 en atención y proyecciones DeltaNet), algo que los formatos estándar como GGUF no cubren en esta plataforma.

El paquete no es un checkpoint en safetensors ni GGUF, sino un conjunto de grafos DXNN (104 de decodificación y dos juegos de prompt, de 128 y 16 filas) más el tokenizador, empaquetados en un repositorio de 2,6 GB. La inferencia se realiza con `dx_open_vlm`, el runtime abierto de Xylolabs (`dx-open-runtime`), que ejecuta en la NPU las capas pesadas mientras el host calcula embeddings, normalizaciones, la recurrencia DeltaNet, la atención y el muestreo. En una tarjeta DX-M1 M.2 sobre PCIe Gen3 x4 alcanza 45 tokens por segundo en decodificación y 315 ms hasta el primer token con un prompt de 128 tokens, con una fidelidad de 91,9 % top-1 frente a FP32 en WikiText-2.

Su relevancia radica en que demuestra que un modelo con atención híbrida (DeltaNet más atención clásica) puede trocearse entre host y NPU de borde con pérdida de calidad moderada (KL de 0,0201), y en que publica métricas reproducibles de latencia, memoria en tarjeta y comparación frente a `llama.cpp Q4_K_M`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (atención lineal) y atención clásica; decodificador de texto de Qwen3.5-0.8B convertido a grafos DXNN |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de uso del runtime emplea `--ctx 1024` |
| Tipos de cuantizacion | 6 bits en grafos feed-forward, 4 bits en la cabeza LM, INT8 en atención y proyecciones DeltaNet |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-0.8B) |
| Formato de pesos | Grafos DXNN (formato propietario de DEEPX) empaquetados con `pack/` y `graphs/`; no safetensors ni GGUF |
| Libreria | dxrt |
| Tamano del repositorio | 2,6 GB |
| Memoria en tarjeta | 1,42 GiB (104 grafos de decode, 72 + 96 de prompt) |
| Modelo base | Qwen/Qwen3.5-0.8B (revision `2fc06364715b`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida en la que conviven capas DeltaNet (atención lineal con estado recurrente) y capas de atención clásica, lo que reduce el coste de contexto largo respecto a un transformer puramente cuadrático. Esta conversión no reentrena pesos: parte del checkpoint oficial y los cuantiza y compila a grafos DXNN para la NPU DX-M1. La partición de cómputo es explícita: la NPU ejecuta las proyecciones y capas feed-forward en 6 bits, la cabeza LM en 4 bits y la atención y proyecciones DeltaNet en INT8; el host asume embeddings, normas, la recurrencia DeltaNet completa, la atención y el muestreo.

El detalle técnico más destacable es la doble granularidad de prefill: hay dos juegos de grafos de prompt, uno que procesa 128 tokens por llamada y otro de 16 tokens, y el runtime elige entre ellos según el tamaño del fragmento restante (umbral configurable con `--prefill-split-rows`, por defecto 64). Sin `--prefill`, el prompt se procesa token a token por los grafos de decodificación, lo que cuesta unos 2,3 s para 128 tokens frente a los 315 ms con prefill. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva en decodificación greedy (el ejemplo del runtime usa 128 tokens nuevos).
- Razonamiento en modo extendido: la model card reporta una prueba con las etiquetas think activadas (2/7 aciertos frente a 0/7 del BF16).
- Procesamiento de prompts largos mediante prefill por lotes de 128 tokens y grafos de 16 tokens para restos.
- Ejecución sobre NPU de borde DEEPX DX-M1 con el runtime abierto `dx_open_vlm`.
- Control de contexto hasta al menos 1024 tokens en el ejemplo oficial (`--ctx 1024`).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en 1,42 GiB de memoria de tarjeta DX-M1 y decodifica a 45 tokens/s, lo que permite un chatbot de baja latencia en hardware embebido sin GPU dedicada.
- Clasificación y extracción de información en flujos de documentos: con 315 ms de TTFT para 128 tokens, se pueden procesar fragmentos cortos de texto en pipelines por lotes sobre NPU.
- Prototipado de inferencia híbrida host-NPU: sirve como referencia reproducible para medir el reparto de cómputo entre CPU y acelerador en modelos con capas DeltaNet.
- Evaluación de cuantización agresiva (6 bits FFN, 4 bits LM head): los valores de KL (0,0201 en WikiText-2 y 0,0174 en chat) permiten comparar el impacto de la cuantización frente a FP32 y BF16.
- Despliegue en entornos con restricciones de consumo y temperatura: las mediciones se tomaron en rondas que arrancan a 70 °C o menos, un régimen típico de dispositivos pasivos.
- Investigación en atención lineal: al ejecutar la recurrencia DeltaNet en el host y las proyecciones en la NPU, el paquete facilita experimentar con variantes de atención lineal sin recompilar los grafos pesados.
- Pruebas de regresión de runtimes: la model card documenta compatibilidad por commit (`f9a0909`, `16948c9`) y permite validar cambios del runtime contra métricas fijas de KL y top-1.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, con prompt de 128 tokens de WikiText-2, 128 tokens greedy de salida y media de 5 ejecuciones:

| Metrica | Valor |
|---|---:|
| Decode | 45,0 tokens/s (22,24 ms por token) |
| Time to first token, prompt de 128 tokens | 315 ms |
| Time to first token, prompt de chat de 25 tokens | 115 ms |
| Grafos en tarjeta | 1,42 GiB (104 decode, 72 + 96 prompt) |
| WikiText-2 KL / top-1 vs FP32, tras el prompt | 0,0201 / 91,9 % |
| Chat KL / top-1 vs FP32, tras el prompt | 0,0174 / 96,8 % |
| Answer check | 20/33 (BF16: 22/33, ninguno perdido); 2/7 con thinking activado (BF16: 0/7) |
| Prefill sin `--prefill` (128 tokens, token a token) | ~2,3 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 con enlace PCIe Gen3 x4; los grafos ocupan 1,42 GiB de memoria de tarjeta.
- Host Linux x86-64 con el driver `dxm1-open` cargado y el runtime `dx_open_vlm` compilado desde `dx-open-runtime` en el commit `f9a0909` o posterior.
- Host de referencia en las mediciones: Ryzen 5 9600X con 4 hilos (`--threads 4`).
- No cabe en GPU de consumo: el formato de pesos es DXNN y requiere la NPU DX-M1, no CUDA ni ROCm.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI; el único runtime documentado es `dx_open_vlm`.
- Throughput: 45,0 tokens/s en decodificación; TTFT de 315 ms con prompt de 128 tokens y 115 ms con prompt de chat de 25 tokens.
- El repositorio ocupa 2,6 GB en disco, aunque la carga en tarjeta es de 1,42 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-DEEPX | 0,8B | no disponible (ejemplo con 1024) | 45,0 tok/s en DX-M1; KL 0,0201 vs FP32 | Apache 2.0 | NPU DEEPX DX-M1 |
| Qwen/Qwen3.5-0.8B (FP32/BF16) | 0,8B | no disponible | Referencia de calidad: 22/33 en answer check con BF16 | Apache 2.0 | GPU/CPU genérica |
| llama.cpp `Q4_K_M` del mismo base | 0,8B | no disponible | Comparativa incluida en BENCHMARKS.md del repositorio; cifras no disponibles en la información proporcionada | Apache 2.0 | CPU/GPU genérica |

La comparación directa con `llama.cpp Q4_K_M` y con las cifras publicadas por DEEPX se remite a `BENCHMARKS.md`, cuyo contenido no está incluido en la información disponible.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial: la model card declara explícitamente que no está afiliada, respaldada ni patrocinada por DEEPX Co., Ltd.
- Solo se convierte el decodificador de texto; no hay soporte documentado de visión, audio ni multimodalidad.
- La cuantización a 6 bits en FFN y 4 bits en la cabeza LM introduce degradación medible: 91,9 % de top-1 frente a FP32 en WikiText-2 y 20/33 en answer check frente a 22/33 en BF16.
- El modo thinking reduce el acierto en la prueba publicada (2/7 frente a 0/7 en BF16), por lo que no debe asumirse que mejore la calidad en esta cuantización.
- Dependencia estricta de versión: el runtime debe ser `f9a0909` o posterior para usar ambos juegos de prompt; versiones anteriores solo admiten uno (128 filas desde `16948c9`, 16 filas antes).
- El contexto máximo real no está documentado; el ejemplo usa 1024 tokens y no se garantiza un comportamiento correcto por encima.
- Sin `--prefill`, el coste de prompt se dispara a ~2,3 s por 128 tokens, lo que invalida su uso interactivo en ese modo.
- La licencia Apache 2.0 se hereda del modelo base; deben revisarse las obligaciones de atribución y el archivo NOTICE del repositorio antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver DX-M1: https://github.com/XylolabsInc/dx-open-driver
- Repositorio del proyecto de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio del modelo)
- Licencia: LICENSE y NOTICE (incluidos en el repositorio del modelo)
