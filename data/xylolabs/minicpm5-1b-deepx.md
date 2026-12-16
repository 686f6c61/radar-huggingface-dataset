# Xylolabs/MiniCPM5-1B-DEEPX

## Resumen

MiniCPM5-1B-DEEPX es una distribucion cuantizada del modelo openbmb/MiniCPM5-1B preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1. El paquete incluye grafos DXNN de 4 y 6 bits (los tags del repositorio indican w4 y w6) junto con grafos INT8 para el prefill, de modo que la NPU ejecuta todas las proyecciones lineales y la cabeza LM, mientras que el host se encarga de embeddings, normalizaciones, RoPE, atencion sobre la cache KV y muestreo. Se distribuye bajo licencia Apache 2.0, heredada del modelo base.

El interes de esta ficha es que muestra el estado del arte de la inferencia en hardware de borde especializado: un modelo de 1.000 millones de parametros ejecutado integramente sobre una NPU M.2 de bajo consumo, con 44,5 tokens por segundo en decodificacion y 352 ms hasta el primer token en las mediciones publicadas por el autor. El repositorio ocupa 2,5 GB e incluye el runtime necesario (dx-open-runtime) y el tokenizador empaquetado.

No se trata de un modelo nuevo ni de un fine-tuning, sino de un artefacto de despliegue: los pesos originales de MiniCPM5-1B se han convertido a grafos DXNN especificos para el chip DX-M1. Por tanto, la arquitectura y las capacidades subyacentes corresponden al modelo base de OpenBMB, y las cifras de calidad se expresan como divergencia frente a la version FP32 del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openbmb/MiniCPM5-1B); inferencia hibrida NPU/host con grafos DXNN |
| Parametros totales | Aproximadamente 1.000 millones (modelo base MiniCPM5-1B; el artefacto no desglosa el conteo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Tabla RoPE de 8.192 posiciones; el ejemplo de uso emplea `--ctx 1024` y la prueba con modo thinking se ejecuto con `--ctx 4352` |
| Tipos de cuantizacion | Grafos DXNN de 4 y 6 bits para decodificacion; grafos INT8 para prefill (`prefill_s16/`); escalas en `pack/balanced_prefill.f32` |
| Idiomas soportados | No disponible en la model card del artefacto (heredados del modelo base) |
| Licencia | Apache 2.0 (heredada de openbmb/MiniCPM5-1B) |
| Formato de pesos | Grafos DXNN propietarios (formato `dxrt`) mas `pack/tokenizer.json`; no se distribuyen safetensors ni GGUF |

Otros datos del repositorio: ID `Xylolabs/MiniCPM5-1B-DEEPX`, libreria `dxrt`, tamano del repo 2,5 GB, modelo base `openbmb/MiniCPM5-1B` (revision `ac83f813ba7d`), creado el 14 de diciembre de 2026 y actualizado el 16 de diciembre de 2026.

## Arquitectura y entrenamiento

El artefacto no entrena ningun modelo: parte de openbmb/MiniCPM5-1B en la revision `ac83f813ba7d` y lo compila a grafos DXNN para la NPU DEEPX DX-M1. La particion de computo es explicita en la model card: la NPU ejecuta todas las proyecciones y la cabeza LM, con el bloque feed-forward de cada capa como un unico grafo, y procesa el prompt en lotes de 16 tokens a traves de grafos INT8; el host calcula embeddings, normalizaciones, RoPE, atencion sobre la cache KV y muestreo. Esta division es relevante porque implica que la atencion y el muestreo no se aceleran en la NPU y dominan parte de la latencia por token.

La cuantizacion combina grafos de 4 y 6 bits para decodificacion con grafos INT8 para prefill, con escalas almacenadas en `pack/balanced_prefill.f32`. El repositorio ocupa 2,5 GB y los grafos cargados en la tarjeta suman 1,10 GiB (88 grafos de decodificacion y 96 de prompt). No se documentan en la informacion disponible los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni innovaciones como decodificacion especulativa; el unico mecanismo de aceleracion descrito es el prefill por lotes de 16 tokens con grafos INT8 y la ejecucion de cada bloque feed-forward como grafo unico.

## Capacidades

- Generacion de texto autoregresiva a partir de IDs de token, con decodificacion greedy en los benchmarks publicados.
- Modo thinking: la model card menciona pruebas con "thinking on" (4/7 aciertos en la comprobacion con el modo activado, frente a 5/7 en BF16), lo que indica que el modelo base soporta etiquetas think.
- Razonamiento y respuesta a preguntas: la "answer check" reporta 20/33 aciertos frente a 21/33 en BF16.
- Ejecucion en NPU de borde: todas las proyecciones y la cabeza LM corren en la DX-M1, con prefill en lotes de 16 tokens.
- Contexto gestionado por el host: cache KV y RoPE en CPU, con tabla RoPE de 8.192 posiciones.
- Capacidades multilingues, tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada para este artefacto (dependen del modelo base, no documentado aqui).

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en 1,10 GiB de grafos en una tarjeta DX-M1 M.2 y alcanza 44,5 tokens/s, lo que permite un asistente conversacional en un equipo sin GPU dedicada, con el host gestionando la cache KV.
- Clasificacion y extraccion de informacion en tiempo real: con 352 ms hasta el primer token y 128 tokens de salida en unos 2,9 segundos, es adecuado para tareas de extraccion estructurada sobre texto corto en flujos de camara o sensores.
- Razonamiento ligero con modo thinking: la model card documenta pruebas con las etiquetas think activadas y contexto de 4.352 posiciones, util para preguntas de varios pasos en entornos con presupuesto de computo muy limitado.
- Procesamiento por lotes en el extremo: el prefill en lotes de 16 tokens a traves de grafos INT8 reduce el coste de prompts largos, adecuado para resumir o etiquetar documentos en un servidor de borde con varias tarjetas DX-M1.
- Evaluacion comparativa de cuantizacion: al publicar KL y top-1 frente a FP32 (0,0761/82,6% en WikiText-2 y 0,0747/90,9% en chat), sirve como referencia para medir el impacto de la cuantizacion en NPU frente a llama.cpp Q4_K_M o builds INT8.
- Prototipado de pipelines NPU/host: el repositorio separa explicitamente que hace la NPU (proyecciones y LM head) y que hace el host (embeddings, normas, RoPE, atencion, muestreo), lo que facilita portar el esquema a otros modelos de 1B en la misma plataforma.
- Integracion en CI de modelos: el uso documentado con `dx_open_llm`, `--ids prompt.ids` y salida a fichero permite ejecutar comprobaciones de regresion de calidad (answer check, KL) de forma automatizada.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`: prompt de 128 tokens de WikiText-2 por los grafos de prompt, seguido de 128 tokens greedy, media de 5 ejecuciones iniciadas a 70 °C o menos. KL se evalua sobre los tokens posteriores al prompt.

| Metrica | Valor |
|---|---:|
| Decodificacion | 44,5 tokens/s (22,46 ms por token) |
| Tiempo hasta el primer token | 352 ms |
| Grafos en la tarjeta | 1,10 GiB (88 de decodificacion, 96 de prompt) |
| WikiText-2 KL / top-1 frente a FP32 (tras el prompt) | 0,0761 / 82,6% |
| Chat KL / top-1 frente a FP32 (tras el prompt) | 0,0747 / 90,9% |
| Answer check | 20/33 (BF16: 21/33); thinking on 4/7 (BF16: 5/7) |

La model card indica que las comparaciones con llama.cpp `Q4_K_M`, con el build INT8 y con las cifras publicadas por DEEPX, asi como el desglose de tiempo de host, estan en `BENCHMARKS.md`, pero esos datos no se incluyen en la informacion proporcionada. No hay resultados de MMLU, HumanEval, GSM8K ni similares en el material disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 en formato M.2 (PCIe Gen3 x4). Los grafos cargados ocupan 1,10 GiB en la tarjeta.
- Host: Linux con el driver `dxm1-open` cargado; el ejemplo se midio con un Ryzen 5 9600X y `--threads 6`.
- VRAM/RAM: no se publica una cifra de RAM del host; el repositorio completo ocupa 2,5 GB en disco y el runtime se compila con Cargo (`cargo build --release`).
- GPU: no aplica; el artefacto esta compilado para DXNN y no se distribuyen pesos en safetensors ni GGUF para GPU o CPU generica.
- Despliegue: `dx_open_llm` de dx-open-runtime (checkout `496a7ac`) con `--pack`, `--graphs`, `--prefill`, `--prefill-dir`, `--ctx`, `--max-new`, `--threads`, `--fast` y `--spin-us`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 22,46 ms por token en decodificacion (44,5 tokens/s) y 352 ms hasta el primer token, con prompt de 128 tokens y 128 tokens de salida.
- Consumo y temperatura: las pruebas se realizaron con arranque a 70 °C o menos; no se publican cifras de vatios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| MiniCPM5-1B-DEEPX | ~1B (base MiniCPM5-1B) | RoPE hasta 8.192 posiciones | Grafos DXNN para DX-M1 (dxrt) | 44,5 tok/s en DX-M1; KL 0,0761 en WikiText-2 | Apache 2.0 |
| openbmb/MiniCPM5-1B (base) | ~1B | No disponible en esta ficha | Pesos del modelo base (no detallado aqui) | Referencia FP32/BF16 usada en la propia model card (answer check 21/33 en BF16) | Apache 2.0 |
| llama.cpp `Q4_K_M` del mismo base | ~1B | No disponible | GGUF, CPU/GPU generica | Citado como comparativa en `BENCHMARKS.md`, cifras no disponibles | Apache 2.0 (del base) |
| Build INT8 del mismo base | ~1B | No disponible | No disponible | Citado como comparativa en `BENCHMARKS.md`, cifras no disponibles | Apache 2.0 (del base) |

La comparativa con modelos de otros fabricantes (por ejemplo, familias de 1B de otros autores) no esta disponible en la informacion proporcionada; la unica comparacion documentada es frente a variantes del mismo modelo base y frente a cifras publicadas por DEEPX.

## Limitaciones y advertencias

- Dependencia total del hardware DEEPX DX-M1 y del driver `dxm1-open`: el artefacto no es portable a GPU ni a CPU generica sin reconversion.
- La atencion, las normalizaciones, RoPE, embeddings y el muestreo se ejecutan en el host, por lo que el rendimiento depende de la CPU y de los hilos configurados (`--threads 6` en el ejemplo).
- Perdida de calidad medible frente a FP32: KL de 0,0761 y top-1 del 82,6% en WikiText-2, y 20/33 en la answer check frente a 21/33 en BF16; en modo thinking, 4/7 frente a 5/7 en BF16.
- La tabla RoPE cubre 8.192 posiciones; el ejemplo de uso fija `--ctx 1024` y la prueba con thinking uso `--ctx 4352`, de modo que contextos mayores no estan verificados.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos de este artefacto; deben evaluarse sobre el modelo base.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es el 14 de diciembre de 2026, por lo que no hay evidencia de uso en produccion.
- Licencia Apache 2.0 heredada del modelo base; se debe revisar `NOTICE` para atribuciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-DEEPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B (revision `ac83f813ba7da263c51a9f3ec37c2072597e54af`)
- Runtime: https://github.com/XylolabsInc/dx-open-runtime (checkout `496a7ac`)
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de herramientas de cuantizacion (referenciado en los assets del README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face (no se incluye su contenido en la informacion disponible)
- Licencia y avisos: `LICENSE` y `NOTICE` dentro del repositorio de Hugging Face
