# Xylolabs/MiniCPM5-2B-DX-M1

## Resumen

MiniCPM5-2B-DX-M1 es una compilación cuantizada del modelo openbmb/MiniCPM5-2B para la NPU DEEPX DX-M1, publicada por Xylolabs. No es un reentrenamiento, sino un empaquetado en grafos DXNN ejecutables sobre el runtime dx-open-runtime, con pesos cuantizados en esquemas de 6 y 8 bits (w6/w8) orientados a aceleradores de borde. El repo ocupa 5,2 GB e incluye grafos de prefill por filas de prompt (64 filas) junto a los grafos de decodificación.

El propósito es llevar un modelo de 2.000 millones de parámetros a inferencia local sobre una NPU de consumo energético reducido, evitando GPU dedicada. Los benchmarks del autor reportan 537,0 ms hasta el primer token y 55,94 ms/token en decodificación con 128 tokens de prompt y 128 de salida, usando 3,10 GiB de memoria de NPU.

Su relevancia actual radica en que demuestra un flujo reproducible de compilación de modelos base para el ecosistema DX-M1 (tags dxrt, dxnn, edge-npu) y mantiene la licencia Apache 2.0 heredada del modelo original, lo que permite uso comercial sin restricciones adicionales del compilador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (grafos DXNN compilados para NPU DEEPX DX-M1, PEFT/quantization sobre MiniCPM5-2B) |
| Parametros totales | ~2B (según nombre del modelo base, openbmb/MiniCPM5-2B) |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 posiciones (según RoPE fuera de los grafos; ctx de --prefill usado 1.024 en el quickstart) |
| Tipos de cuantizacion | w6 y w8 (pesos cuantizados, no especificado el esquema exacto por capa) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Grafos DXNN / dxrt (no safetensors ni GGUF), con tokenizer.json y pack/ en el repo |

Datos adicionales del repo: tamaño total 5,2 GB, incluyendo ~1,6 GB de ficheros de host. Librería declarada: dxrt. Tags: deepx, dx-m1, dxnn, minicpm, w6, w8, edge-npu.

## Arquitectura y entrenamiento

El modelo base, openbmb/MiniCPM5-2B, es un transformer de ~2B parámetros generado por OpenBMB. La variante DX-M1 no entrena ni afina el modelo: recompila el grafo en operadores DXNN ejecutables en la NPU DEEPX DX-M1 y cuantiza pesos a 6 y 8 bits. El repositorio contiene grafos de prompt (64 filas por chunk) además de grafos de decodificación, lo que permite procesar prompts largos en paralelo en la NPU. El contexto efectivo está limitado por el plano RoPE a 8.192 posiciones; la ventana real depende de la memoria de NPU y del `--ctx` usado en tiempo de ejecución.

No hay información sobre composición del dataset de entrenamiento, tokens consumidos, RLHF/DPO ni ninguna innovación específica del modelo base por parte de Xylolabs. La model card menciona la existencia de "etiquetas think" en el formato de chat (prompt con `<|im_start|>` y marcadores de razonamiento), y que el modo thinking se puede desactivar, pero no detalla el proceso de alineamiento del modelo base.

## Capacidades

- Generación de texto autoregresiva estándar (chat y continuación).
- Modo de razonamiento (thinking) opcional; el autor reporta 25/33 respuestas correctas con thinking off frente a 6/7 con thinking on en una prueba interna sin publicar el detalle del conjunto.
- Formato de prompt chat con `<|im_start|>` / `<|im_end|>` y bloque de razonamiento.
- Ejecución en NPU DEEPX DX-M1 a través de dx-open-runtime (instalación por script bash, versión v0.7.4).
- Prefill por bloques de 64 filas de prompt (prompt graphs) para reducir el coste en prompts medios.
- No se documenta soporte de tool calling, agentes, visión, audio ni otras modalidades. El pipeline declarado en Hugging Face no está disponible.

## Casos de uso

- Inferencia edge en dispositivos embebidos con DX-M1: el pack permite ejecutar un modelo de 2B en una NPU de bajo consumo, con 3,10 GiB de memoria de NPU, sin GPU dedicada; útil en kioscos, cámaras inteligentes o terminales industriales.
- Asistentes de chat locales en entornos sin conectividad: el quickstart con `dx_open_llm` levanta un servidor de inferencia offline en Ubuntu 26.04 x86-64 con solo `curl`, `uv` y el runtime.
- Evaluación de compiladores DXNN para desarrolladores: el repo sirve como referencia de cómo Xylolabs empaqueta grafos de prefill/decode en DX-M1 y cómo cuantiza pesos a w6/w8, útil para replicar el flujo con otros modelos openbmb.
- Prototipos de razonamiento corto con trazas de pensamiento: los grafos soportan etiquetas think y se puede alternar thinking on/off; adecuado para validar cadenas de razonamiento controladas en dominios acotados.
- Pipelines batch de generación de texto corto en el borde: la producción por gráfico de 64 filas de prompt reduce el coste por token de entrada, útil para tareas de resumen o clasificación por lotes.
- Sustitución de endpoints en la nube en escenarios con requisitos de soberanía del dato: la licencia Apache 2.0 permite ejecución local sin restricciones de redistribución ni envíos a terceros.
- Docencia y benchmarking de aceleradores: los datos publicados (537 ms al primer token, 55,94 ms/token) permiten comparar DX-M1 frente a CPU y GPU con una carga reproducible (128/128 tokens).

## Benchmarks y rendimiento

Datos publicados por el autor (DX-M1, dx-open-runtime v0.7.4, 28 de diciembre de 2026; 128 tokens de prompt y 128 de salida):

| Prompt rows | First token (ms) | Decode (ms/token) | NPU memory |
|---|---|---|---|
| 64 | 537,0 | 55,94 | 3,10 GiB |

Otras referencias del autor:

| Referencia | Resultado | Notas |
|---|---|---|
| DEEPX v0.4.3 alpha (Intel Core Ultra 7 265K) | 527 ms hasta primer token | Datos del foro community.deepx.ai |
| Changelog v0.7.4 | 633,6 → 537,0 ms al primer token | Mejora respecto a versión anterior |

Precisión en rutas de evaluación internas:

| Ruta | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 |
|---|---:|---:|---:|---:|
| Token a token | 0,00819 | 94,59 % | 0,0136 | 97,01 % |
| Prompt graphs | 0,00445 | 96,09 % | 0,0101 | 98,01 % |

Pruebas de respuestas greedy (sin detalle de conjunto): 25/33 con thinking off (FP32: 25/33) y 6/7 con thinking on (FP32: 5/7). No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- NPU DESTINO: DEEPX DX-M1 (obligatoria; el pack son grafos DXNN, no ejecutables en GPU/CPU con llama.cpp o vLLM).
- Memoria de NPU estimada: 3,10 GiB para el pack de 64 filas de prompt (dato del autor).
- Sistema de host: Ubuntu 26.04 x86-64, con AVX2/FMA en CPU (requisito del runtime dx-open-runtime).
- Descarga: 5,2 GB totales, incluyendo 1,6 GB de ficheros de host.
- Opciones de despliegue: dx-open-runtime v0.7.4 + `dx_open_llm` (CLI de referencia). No consta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, al ser un formato propietario DXNN.
- Throughput estimado: ~17,9 tokens/segundo en decodificación (1 / 55,94 ms) y 537 ms hasta primer token en las condiciones del benchmark (128/128 tokens).
- No cabe en GPU consumer estándar (RTX 4090, etc.) con este formato; para ejecutar MiniCPM5-2B en GPU sería necesario el modelo base sin cuantizacion DX y otro runtime.

## Comparativa con modelos similares

| Modelo | Paramètres | Contexto | Cuantización | Licencia | Ejecución |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-DX-M1 | ~2B | 8.192 (RoPE) | w6/w8 DXNN | Apache-2.0 | NPU DX-M1 (dx-open-runtime) |
| openbmb/MiniCPM5-2B | ~2B | No disponible | FP16/BF16 | Apache-2.0 | GPU/CPU (transformers, vLLM, llama.cpp) |
| Otros packs DX-M1 del mismo autor | No disponible | No disponible | w6/w8 | Apache-2.0 | NPU DX-M1 |

La comparativa más significativa es contra su propio modelo base: DX-M1 aporta ejecución en NPU de bajo consumo con coste de cuantización medido en KL (0,00445 en WikiText-2 en la ruta de prompt graphs), pero pierde portabilidad y queda atado al runtime dx-open-runtime y a la NPU DEEPX. No se dispone de datos para comparar contra otros modelos de 2B compilados para aceleradores de borde (p. ej., packs para Hailo o Jetson) en la información disponible.

## Limitaciones y advertencias

- Formato propietario DXNN: solo se ejecuta con dx-open-runtime sobre DEEPX DX-M1. No es portable a GPU consumer ni a herramientas estándar (llama.cpp, vLLM, TGI, Ollama).
- Requisito de host concreto: Ubuntu 26.04 x86-64 + AVX2/FMA + curl en la guía del autor; otros sistemas no están soportados.
- Cuantización agresiva (w6/w8) con degradación documentada: WikiText-2 KL 0,00819 en ruta token a token frente a 0,00445 en prompt graphs; el autor también muestra márgenes distintos frente a FP32 en pruebas greedy.
- Expectativas acotadas por tamaño: un modelo de ~2B tiene menor capacidad de razonamiento y sigue sujeto a alucinaciones; la prueba interna de 33 preguntas no es una evaluación de referencia.
- Ventana de contexto real limitada por `--ctx` en runtime (1.024 en el quickstart) aunque RoPE alcance 8.192; con prompts largos puede consumirse la memoria de NPU.
- Idiomas: la model card no declara idiomas soportados; no se puede asumir cobertura multilingüe más allá del modelo base.
- Licencia heredada (Apache-2.0) sin clausulas adicionales, pero el autor aclara que es un proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd. Los nombres DEEPX y DX-M1 son marcas registradas del fabricante.
- Changelog reciente con 316 ficheros reemplazados el 24/12/2026 y grafos de prompt actualizados el 27/12/2026: descargas antiguas pueden no ser reproducibles, hay que bajar en carpeta vacía y verificar versión del runtime (v0.7.4).
- Cero descargas y cero likes en el momento de la consulta: el pack es muy reciente y no hay evidencia externa de estabilidad en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/MiniCPM5-2B-DX-M1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Licencia del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Runtime (repositorio): https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación (v0.7.4): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Repo de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de benchmarks del autor: BENCHMARKS.md (referenciado dentro del repo)
- Benchmark de DEEPX: https://community.deepx.ai/t/88
- Instalador de uv: https://astral.sh/uv/0.14.0/install.sh
