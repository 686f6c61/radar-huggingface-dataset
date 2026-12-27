# Xylolabs/MiniCPM5-2B-DEEPX

## Resumen

MiniCPM5-2B-DEEPX es una cuantizacion en grafos DXNN de 6 y 8 bits del modelo openbmb/MiniCPM5-2B, publicada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El repositorio contiene 143 grafos de decodificacion y 168 grafos de prompt que leen 16 tokens por llamada; el host se encarga de las embeddings, las normas, la atencion, el muestreo y, en la capa 7 y en los grafos de prompt, de las 8 mayores entradas `down` de cada token.

El modelo base tiene 2.000 millones de parametros, una tabla RoPE que cubre 8.192 posiciones y se distribuye bajo licencia Apache 2.0. La relevancia de esta variante radica en que permite desplegar un LLM de 2B en hardware de borde con aceleracion NPU dedicada, manteniendo una fidelidad alta respecto al modelo original en FP32: KL de 0.0082 y top-1 del 94.6% en WikiText-2 token a token.

El paquete ocupa 5,2 GB, de los cuales 1,6 GB corresponden al host (`pack/`). El modelo en la NPU consume 3,08 GiB de memoria y los 311 grafos tardan 2,1 s en cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B), cuantizado en grafos DXNN para NPU DX-M1 |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 posiciones (tabla RoPE) |
| Tipos de cuantizacion | W6 y W8 (grafos DXNN de 6 y 8 bits) |
| Idiomas soportados | no disponible (se referencian EN/KO en las pruebas de respuesta) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (libreria dxrt); tokenizer en `pack/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `openbmb/MiniCPM5-2B` (revision `42433e90dad9`). Los pesos originales se han convertido a grafos DXNN de 6 y 8 bits para la NPU DX-M1: 143 grafos de decodificacion y 168 grafos de prompt con lectura de 16 tokens por llamada. La ejecucion divide el trabajo entre la NPU, que ejecuta las matrices proyectadas, y el host, que calcula embeddings, normalizaciones, atencion, muestreo y, en la capa 7 y en los grafos de prompt, las 8 mayores entradas `down` de cada token.

El mantenimiento del repositorio se ha revisado: el 24 de diciembre de 2026 se reemplazaron 316 archivos y la KL de WikiText-2 bajo de 0.0178 a 0.0082. No se ha publicado informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO; el autor del modelo base es openbmb y no se aportan detalles adicionales en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base MiniCPM5-2B.
- Razonamiento con modo de pensamiento ("thinking on" y "thinking off" en las pruebas publicadas).
- Soporte multilingue limitado: las pruebas de respuesta se realizan en ingles y coreano (EN/KO); la lista completa de idiomas no esta disponible.
- Ejecucion en NPU DEEPX DX-M1 con runtime dx-open-runtime y driver dxm1-open (Linux).
- Prefill por grafos de prompt con lectura de 16 tokens por llamada.
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.
- No se documenta soporte de vision, audio ni otras modalidades.

## Casos de uso

- Despliegue en dispositivos de borde con NPU DEEPX DX-M1: el modelo se ejecuta en la NPU con 3,08 GiB de memoria y un runtime de bajo nivel, adecuado para hardware embebido con Linux y PCIe.
- Asistente local de baja latencia: con 17,9 tok/s de decodificacion y 974 ms hasta el primer token en prompts de 128 tokens, encaja en interfaces de chat locales para un usuario.
- Generacion de texto en kioscos o terminales industriales: el paquete de 5,2 GB se puede descargar completo y el runtime Rust compilado pesa poco; util para entornos sin GPU.
- Prototipado de cuantizacion W6/W8 sobre NPU: sirve como referencia para evaluar el impacto de la cuantizacion respecto a FP32 (25/33 frente a 25/33 en thinking off, 6/7 frente a 5/7 en thinking on).
- Evaluacion de fidelidad de grafos DXNN: las metricas de KL y top-1 publicadas permiten validar pipelines de conversion sobre WikiText-2 y datos de chat.
- Investigacion academica sobre despliegue de LLMs en aceleradores de borde: el codigo de runtime es abierto (Apache 2.0) y reproducible con las instrucciones del propio autor.

## Benchmarks y rendimiento

Condiciones: DX-M1 M.2 en PCIe 3.0 x4, segun `BENCHMARKS.md`.

| Metrica | Valor |
|---|---:|
| Decodificacion | 17,9 tok/s (55,8 ms/token) |
| Primer token, prompt de 128 tokens | 974 ms |
| WikiText-2 KL / top-1, token a token (4.088 filas) | 0,0082 / 94,6% |
| WikiText-2 KL / top-1, grafos de prompt | 0,0045 / 96,1% |
| Chat KL / top-1, token a token (301 filas) | 0,0136 / 97,0% |
| Chat KL / top-1, grafos de prompt | 0,0101 / 98,0% |
| Comprobacion de respuestas, thinking off (33 items, EN/KO) | 25/33 (FP32: 25/33, ninguno perdido) |
| Comprobacion de respuestas, thinking on (7 items, EN/KO) | 6/7 (FP32: 5/7, ninguno perdido) |
| Memoria en NPU | 3,08 GiB (311 grafos, carga de 2,1 s) |
| Descarga | 5,2 GB, 1,6 GB para host (`pack/`) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1, con driver dxm1-open (Linux) y runtime dx-open-runtime v0.5.0.
- Memoria en la NPU necesaria: 3,08 GiB para los 311 grafos.
- No se documentan requisitos de VRAM ni de GPU porque el modelo no se ejecuta en GPU.
- No es ejecutable directamente en GPU de consumo sin reconvertir el modelo; el formato DXNN es especifico de la NPU DX-M1.
- Opciones de despliegue: `dx_open_llm` (binario Rust de dx-open-runtime), compilado con `cargo build --release`. El modelo es compatible con la descarga via `hf download`.
- Latencia y throughput medidos: 55,8 ms por token (17,9 tok/s) en decodificacion, 974 ms hasta el primer token con prompt de 128 tokens, carga de grafos de 2,1 s.
- El proceso de inferencia usa tambien CPU del host para embeddings, atencion y muestreo; se recomienda hardware con varios hilos (en el ejemplo, `--threads 6`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Destino |
|---|---:|---:|---|---|---|
| MiniCPM5-2B-DEEPX | 2B | 8.192 | Grafos DXNN W6/W8 | Apache 2.0 | NPU DX-M1 |
| openbmb/MiniCPM5-2B | 2B | no disponible | Pesos PyTorch/FP | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones GGUF/Ollama de MiniCPM5-2B | 2B | no disponible | GGUF | Apache 2.0 | CPU/GPU |

La comparativa con modelos de la misma categoria no esta disponible mas alla del propio modelo base.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en NPU DEEPX DX-M1 con driver dxm1-open y runtime dx-open-runtime; no es portable a GPU ni a CPU sin reconversion.
- La cuantizacion a 6 y 8 bits introduce perdida de fidelidad respecto a FP32, con KL de 0,0082 a 0,0136 segun el conjunto de datos.
- El repositorio ha sufrido reemplazos recientes de archivos (24 de diciembre de 2026, 316 archivos); las descargas antiguas pueden dar resultados distintos.
- La lista de idiomas no se publica; las pruebas solo cubren ingles y coreano. El rendimiento en castellano no esta medido.
- No hay informacion sobre tool calling, function calling ni capacidades de agente; no debe asumirse su soporte en produccion.
- Riesgo de alucinacion estandar de un modelo de 2B, sin datos publicados especificos de tasas de alucinacion.
- El ejemplo de ejecucion requiere `pip install 'tokenizers<1'` para la tokenizacion en Python.
- Aunque la licencia es Apache 2.0, el proyecto no esta afiliado a DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a dicha empresa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-DEEPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Benchmarks: `BENCHMARKS.md` en el repositorio
- Repositorio auxiliar: https://github.com/XylolabsInc/tensix-bfp-gptq
