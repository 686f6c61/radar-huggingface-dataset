# Xylolabs/Qwen3.5-2B-DEEPX

## Resumen

Qwen3.5-2B-DEEPX es una redistribución del modelo base Qwen/Qwen3.5-2B (2 000 millones de parámetros, modalidad imagen-texto) preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`. No se trata de un modelo nuevo, sino de un paquete de grafos DXNN cuantizados que traslada la carga de cómputo del transformer (proyecciones, feed-forward, LM head y encoder de visión) a la NPU, dejando en el host las capas que no se descargan a la NPU (embeddings, normalizaciones, recurrencia DeltaNet, atención y muestreo).

El paquete incluye grafos de feed-forward y LM head en 6 bits, proyecciones de atención y DeltaNet en INT8, grafos de prefill de 16 tokens y un encoder de visión de 99 grafos a resolución 448x448 en INT8 (323 MiB). El repositorio ocupa 4,3 GB y emplea la librería `dxrt`.

Su relevancia es de nicho: permite ejecutar un modelo visión-lenguaje de 2B privado y local sobre hardware NPU de bajo consumo (DX-M1 en formato M.2 PCIe 3.0 x4) con una licencia Apache 2.0 heredada del modelo base, algo poco habitual en el ecosistema edge-NPU. El paquete es reciente (creado el 14 de diciembre de 2026) y no tiene descargas ni valoraciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con DeltaNet (base Qwen3.5-2B), empaquetado en grafos DXNN para NPU DX-M1 |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No especificada por el autor; los ejemplos usan `--ctx 512` y `--ctx 1024` |
| Tipos de cuantizacion | Feed-forward y LM head en 6 bits; proyecciones de atencion y DeltaNet en INT8; encoder de vision en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Grafos DXNN (libreria `dxrt`), carpeta `pack/` con tokenizer; no safetensors ni GGUF |
| Repositorio | 4,3 GB |
| Runtime | `dx-open-runtime` (v0.7.2 documentado), firmware DX-M1 2.8.1 |
| Modulo de vision | 99 grafos `448x448` INT8, 323 MiB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-2B (commit `15852e8c1636`) no se modifica en pesos conceptuales: el paquete de Xylolabs es una cuantizacion y compilacion para la NPU DEEPX DX-M1. Las capas densas (feed-forward y LM head) se convierten a 6 bits y las proyecciones de atencion y DeltaNet a INT8; el encoder de vision se despliega como 99 grafos independientes a `448x448`. El host, mediante `dx_open_vlm` de `dx-open-runtime`, ejecuta las embeddings, las normas, la recurrencia DeltaNet, la atencion y el muestreo. La inferencia se descompone en 104 grafos de decode y 96 de prompt segun el autor (2,72 GiB de grafos en NPU).

No se publican datos de entrenamiento, composición del dataset, ni procesos de RLHF/DPO en la información disponible; al ser un paquete de cuantizacion, esos datos corresponderían al modelo base Qwen3.5-2B y no se detallan en esta ficha. La cuantizacion se documenta como BFP-GPTQ en el repositorio `XylolabsInc/tensix-bfp-gptq` referenciado por los assets de la model card. El prefill se presenta en grafos de 16 tokens y existe un modo `--fast` con `--spin-us 2000` para reducir latencia de sincronizacion NPU-host.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline `image-text-to-text` heredado del modelo base).
- Procesamiento de imagenes mediante el encoder de vision (`vision/`, 99 grafos, `448x448`) conectado al LLM con `--embeds` y `--splice-token 248056`.
- Inferencia en decodificacion autoregresiva (greedy en los benchmarks presentados) con prefill por grafos de 16 tokens.
- Ejecucion eficiente de LLM en NPU DX-M1 con el resto de operaciones en host (ejecucion hibrida NPU+CPU).
- Soporte multilingue: no disponible.
- Tool calling y function calling: no documentado por el autor en esta ficha (depende del modelo base Qwen3.5-2B).
- Modo thinking y etiquetas think: no documentado para este paquete.
- Capacidades de audio o agentes multi-paso explicitamente soportadas: no disponibles a partir de la informacion proporcionada.

## Casos de uso

- Inferencia local de un VLM de 2B en dispositivos embebidos o edge con NPU DX-M1: permite ejecutar un modelo imagen-texto sin depender de la nube en hardware de bajo consumo (PCIe 3.0 x4, M.2).
- Clasificacion y descripcion automatica de imagenes en plantas industriales o camaras: el encoder de vision (99 grafos, 190 ms en NPU) procesa lotes de imagenes `448x448` y el LLM genera etiquetas o descripciones cortas con prompt de 512-1024 tokens.
- Asistente de texto corto en entornos aislados: con 2B y contexto de 512-1024, es adecuado para preguntas cortas y generacion de 128 tokens, con decodificacion alrededor de 21 tok/s.
- Extraccion estructurada de informacion desde capturas o documentos escaneados: combinando prefill de imagen con splicing de embeddings y generacion de JSON corto.
- Pruebas de cuantizacion 6 bits con BFP-GPTQ en entornos de investigacion: el paquete sirve como referencia reproducible para evaluar perdida de calidad (KL 0,0102 en WikiText-2 y 94,8 % top-1 frente a BF16).
- Prototipos de agentes con prompt corto en el borde: al soportar ejecucion hibrida NPU+host, permite iterar rapido en workflows de "captura -> descripcion -> respuesta corta".
- Educacion y demos offline de modelos VLM: con instalacion via `uv` y `hf download`, la barrera de entrada es baja para workshops en aula sin GPU.

## Benchmarks y rendimiento

Datos publicados por el autor (DX-M1 M.2 PCIe 3.0 x4, Ryzen 5 9600X, `dxm1-open 3.2.2`, <= 70 °C; 128-tok WikiText-2 + 128 greedy tokens, media de 2 ejecuciones, 2026-12-23, `--ctx 512`, firmware 2.8.1 salvo indicacion):

| Metrica | Valor |
|---|---:|
| Decode | 21,3 tok/s (47,01 ms/tok) |
| TTFT (`dx-open-runtime` v0.7.0, mediana de 4 ejecuciones) | 747 ms |
| Grafos NPU (104 decode + 96 prompt) | 2,72 GiB |
| WikiText-2 KL / top-1 | 0,0102 / 94,8 % |
| Chat KL / top-1 | 0,0077 / 96,8 % |
| Answer check | 21/33 (BF16: 21/33) |
| Encoder de vision `448x448` (99 grafos) | 190 ms NPU / 1,27 s wall, cos 0,962-0,970 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2 PCIe 3.0 x4) con firmware 2.8.1 y `dxm1-open`; la mayor parte del transformer y todo el encoder de vision se ejecutan en la NPU (2,72 GiB de grafos de decode/prompt y 323 MiB de vision).
- CPU host x86-64 con AVX2 y FMA; benchmarks publicados sobre Ryzen 5 9600X.
- Sistema operativo validado en la documentacion: Ubuntu 26.04 x86-64.
- Host ejecuta embeddings, normas, DeltaNet, atencion y muestreo, por lo que necesita CPU moderada y RAM para el runtime `dx-open-runtime`.
- Repositorio de 4,3 GB a descargar; espacio en disco adicional para `out` y grafos.
- No ejecutable en GPU consumer (RTX 4090, etc.) sin recompilacion: los grafos DXNN son especificos de la NPU DX-M1.
- Despliegue documentado: `dx-open-runtime` v0.7.2 con `dx_open_vlm --pack model/pack --graphs model/graphs`; no hay soporte documentado de vLLM, llama.cpp, Ollama o TGI en esta ficha.
- Latencia/throughput: 21,3 tok/s decode, TTFT 747 ms y 190 ms para el encoder de vision en NPU (hardware de referencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Encaje |
|---|---|---|---|---|---|
| Qwen3.5-2B (base) | 2B | no disponible en esta ficha | imagen-texto | Apache-2.0 | Referencia BF16; requiere GPU/CPU con cuantizacion estandar |
| Qwen3.5-2B-DEEPX | 2B | no especificado (ejemplos 512-1024) | imagen-texto en NPU DX-M1 | Apache-2.0 | Cuantizado 6 bits/INT8 para DX-M1 |
| Modelos GGUF Qwen3.5-2B (comunidad) | 2B | segun runtime | texto | Apache-2.0 (heredada) | Ejecutables en CPU y GPU consumer, no usan NPU DX-M1 |
| Alternativas VLM edge de 1-2B (p.ej. Qwen2-VL-2B) | 1-2B | no disponible en esta ficha | imagen-texto | Apache-2.0 en variantes abiertas | No tienen grafos DXNN para DX-M1 |

No se dispone de comparativas de rendimiento publicadas por el autor frente a modelos fuera del ecosistema DX-M1; el documento `BENCHMARKS.md` del repo cubre el reparto host/NPU de este paquete.

## Limitaciones y advertencias

- El paquete es especifico de hardware: los grafos DXNN solo se ejecutan en NPU DEEPX DX-M1 con `dx-open-runtime` y firmware compatibles.
- El modelo es de 2B y la cuantizacion es de 6 bits en feed-forward y LM head; el KL WikiText-2 de 0,0102 indica alguna degradacion frente a BF16, aunque el answer check 21/33 coincide con BF16.
- Sesgos: no disponibles en esta ficha; dependen del modelo base Qwen3.5-2B (no documentados aqui).
- Riesgo de alucinacion propio de modelos de 2B en generacion abierta, sin datos publicados del autor.
- Idiomas soportados: no disponibles; los ejemplos del autor estan en ingles (`"The capital of France is"`).
- Longitud de contexto: no especificada; los ejemplos usan 512 y 1024 tokens, no debe asumirse que el contexto del modelo base este disponible completo en este paquete.
- No esta soportado por vLLM, llama.cpp, Ollama o TGI segun la documentacion proporcionada; el despliegue queda atado a `dx-open-runtime`.
- Licencia Apache-2.0 heredada del modelo base: uso comercial permitido, pero deberia revisarse `NOTICE` del repo por atribuciones y avisos.
- Proyecto comunitario no afiliado a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El paquete es muy reciente y sin descargas ni validaciones de la comunidad documentadas; se recomienda validar antes de uso en produccion.
- Dependencia de versiones: los benchmarks citan firmware 2.8.1, `dx-open-runtime` v0.5.0/v0.7.0/v0.7.2 y `tokenizers<1`, lo que sugiere cuidado con incompatibilidades entre versiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime/tree/v0.7.2
- Suite de herramientas: https://github.com/XylolabsInc/dx-open-suite
- Repositorio de cuantizacion BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia del model zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-deepx/
- Documento de benchmarks del repo: https://huggingface.co/Xylolabs/Qwen3.5-2B-DEEPX/blob/main/BENCHMARKS.md (referido asi en la ficha)
- Aviso legal/atribuciones: https://huggingface.co/Xylolabs/Qwen3.5-2B-DEEPX/blob/main/NOTICE (referido asi en la ficha)
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-2B-DEEPX/blob/main/LICENSE (referido asi en la ficha)
