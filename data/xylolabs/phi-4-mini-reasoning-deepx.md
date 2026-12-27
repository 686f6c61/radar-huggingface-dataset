# Xylolabs/Phi-4-mini-reasoning-DEEPX

## Resumen

Phi-4-mini-reasoning-DEEPX es un paquete de grafos cuantizados a 8 bits del modelo microsoft/Phi-4-mini-reasoning, preparado por Xylolabs para su ejecución en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime (librería dxrt). No es un modelo entrenado desde cero: es una reempaquetado de inferencia que traduce los pesos del modelo original a 115 grafos DXNN residentes en la DRAM de la NPU.

El modelo base, Phi-4-mini-reasoning, es un transformer ligero de la familia Phi-4 de Microsoft, afinado sobre datos sintéticos densos en razonamiento y especializado en matemáticas de varios pasos, con soporte declarado de hasta 128K tokens de contexto. Esta variante DEEPX conserva la licencia MIT del original y está pensada para despliegues en el borde (edge) con NPUs de bajo consumo.

Su relevancia radica en que demuestra una ruta de despliegue de un modelo de razonamiento en hardware dedicado con 3.60 GiB de memoria de NPU, a costa de delegar en la CPU parte de la computación (embeddings, normalizaciones, atención, muestreo y, en las capas 1 y 3, los 8 mayores inputs de `down` por token). El rendimiento medido es de 9.8 tok/s en decodificación, adecuado para escenarios con restricciones de latencia y memoria más que para servicios de alto throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-mini-reasoning); inferencia empaquetada como 115 grafos DXNN de 8 bits para NPU DX-M1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; la configuración de ejemplo del paquete usa `--ctx 2176` |
| Tipos de cuantizacion | 8 bits (grafos DXNN); pack del host en formato propio |
| Idiomas soportados | no disponibles (la model card del paquete menciona pruebas en inglés y coreano; el coreano produce respuestas en chino o mixtas) |
| Licencia | MIT (heredada de microsoft/Phi-4-mini-reasoning) |
| Formato de pesos | Grafos DXNN + pack del host (`pack/tokenizer.json`, `graphs/`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no incluye información sobre el entrenamiento del modelo base más allá de lo que indica la model card heredada: Phi-4-mini-reasoning se construyó sobre datos sintéticos de alta calidad con foco en razonamiento denso y se afinó para matemáticas avanzadas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La innovación de esta variante es de despliegue, no de arquitectura: Xylolabs compila el modelo en 115 grafos DXNN de 8 bits que permanecen residentes en 3.60 GiB de DRAM de la NPU DX-M1 (con 2.3 s de carga). La NPU ejecuta las capas del transformer, mientras que el host (x86-64 con AVX2/FMA) calcula embeddings, normalizaciones, atención, muestreo y, de forma selectiva en las capas 1 y 3, los 8 mayores inputs de `down` de cada token. El proyecto emplea BFP/GPTQ según el repositorio tensix-bfp-gptq referenciado. El changelog del 2026-12-24 indica una mejora de KL de 0.2174 a 0.0513 a cambio de una decodificación algo más lenta (91.2 a 102.4 ms/token).

## Capacidades

- Generación de texto con razonamiento de varios pasos, orientada a matemáticas, problemas verbales, cálculo simbólico y generación de pruebas formales.
- Modo de razonamiento con etiquetas think, activable o desactivable en la generación.
- Mantenimiento de contexto a lo largo de múltiples pasos analíticos.
- Inferencia en NPU de borde mediante dx-open-runtime, con soporte de `--fast`, `--fast-math`, control de hilos y spin.
- Conformidad KL/top-1 medida frente al modelo FP32 en WikiText-2 (0.0513 / 90.1 %) y en un conjunto de chat (0.1061 / 92.8 %).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni uso de agentes.

## Casos de uso

- Resolución de problemas matemáticos de varios pasos en dispositivos de borde: el modelo está afinado específicamente para razonamiento matemático y puede ejecutarse en una NPU DX-M1 de 4 GiB, lo que permite integrarlo en equipos embebidos sin GPU.
- Asistencia en pruebas formales y cálculo simbólico: la ventana de contexto del modelo base (hasta 128K tokens) permite mantener el enunciado, las definiciones y los pasos intermedios en una misma conversación, aunque la configuración de ejemplo limita el contexto a 2176 tokens.
- Tutores o asistentes de matemáticas en entornos con presupuesto de memoria muy ajustado: el paquete ocupa 3.60 GiB de NPU, por lo que encaja en tarjetas de 4 GiB y deja el resto del cómputo al host x86-64.
- Prototipado de pipelines de razonamiento en edge con latencia tolerada: con 9.8 tok/s de decodificación y 11.1 s hasta el primer token con un prompt de 128 tokens, es adecuado para consultas interactivas no críticas en tiempo real.
- Evaluación de cuantización a 8 bits en NPU: los datos de KL/top-1 publicados permiten comparar la fidelidad de la cuantización frente al modelo FP32 antes de adoptar el hardware.
- Despliegue en entornos educativos o de investigación sin acceso a GPU: el quickstart con uv y curl permite levantar el runtime en Ubuntu 26.04 x86-64 con AVX2/FMA en pocos pasos.

## Benchmarks y rendimiento

Datos publicados en la model card del paquete (DX-M1 M.2):

| Metrica | Valor |
|---|---:|
| Decodificacion | 9.8 tok/s (102.4 ms/tok) |
| Primer token, prompt de 128 tokens | 11.1 s |
| WikiText-2 KL / top-1 (4,088 filas) | 0.0513 / 90.1% |
| Chat KL / top-1 (373 filas) | 0.1061 / 92.8% |
| Comprobacion de respuestas, thinking on (7 items, EN/KO) | 4/7 (FP32: 3/7) |
| Memoria de NPU | 3.60 GiB (115 grafos, 2.3 s de carga) |
| Descarga | 6.7 GB (2.9 GB para el host, `pack/`) |

No se han publicado en la información disponible resultados de benchmarks estándar del modelo base (MMLU, HumanEval, GSM8K) para esta variante.

## Requisitos de hardware

- NPU DEEPX DX-M1 con 4 GiB de DRAM como mínimo: los 115 grafos ocupan 3.60 GiB residentes, sin espacio para un segundo modelo en una tarjeta de 4 GiB.
- Host x86-64 con Ubuntu 26.04, AVX2/FMA y curl; en la configuración de ejemplo se usan 6 hilos (`--threads 6`).
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en CPU convencional sin adaptar los pesos: los artefactos son grafos DXNN propietarios del runtime dxrt.
- Despliegue mediante dx-open-runtime v0.7.2 (instalación con script `install.sh`), utilidades `hf` de huggingface-hub y el binario `dx_open_llm`.
- Latencia y throughput medidos: 102.4 ms por token en decodificación y 11.1 s hasta el primer token con un prompt de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / destino |
|---|---|---|---|---|
| Phi-4-mini-reasoning-DEEPX | no disponible (base mini) | 128K en base; 2176 en ejemplo | MIT | Grafos DXNN 8 bits para NPU DX-M1 |
| microsoft/Phi-4-mini-reasoning | no disponible en la información | 128K | MIT | Pesos originales (FP32/BF16, no confirmado en la información) |
| microsoft/Phi-4-mini-instruct | no disponible en la información | no disponible | no disponible en la información | Pesos y ONNX |

No se dispone en la información proporcionada de comparativas con otros packs cuantizados para NPU de modelos de razonamiento de tamaño similar.

## Limitaciones y advertencias

- El modelo base está diseñado y probado solo para razonamiento matemático; no se ha evaluado para otros usos downstream.
- El KL de cuantización es superior al de otros packs de 8 bits de Xylolabs porque las salidas del modelo son muy agudas y amplifican el error.
- Las preguntas en coreano suelen producir respuestas en chino o en idioma mixto, también en FP32; los idiomas soportados no están documentados.
- El contexto efectivo de la configuración de ejemplo es de 2176 tokens, muy inferior a los 128K del modelo base.
- La decodificación es lenta (9.8 tok/s) y el primer token tarda 11.1 s con 128 tokens de prompt; no es apta para aplicaciones en tiempo real estricto.
- Requiere hardware DEEPX DX-M1 y el runtime dxrt; no hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- El paquete fue reemplazado el 2026-12-24; si se había descargado antes, hay que volver a descargarlo en una carpeta vacía.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-DEEPX
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning/tree/0e3b1e2d02ee478a3743abe3f629e9c0cb722e0a
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper (Phi-4-mini-reasoning): https://arxiv.org/abs/2504.21233
- Blog de Microsoft: https://aka.ms/phi4-mini-reasoning/blog
- Artículo para desarrolladores: https://techcommunity.microsoft.com/blog/azuredevcommunityblog/make-phi-4-mini-reasoning-more-powerful-with-industry-reasoning-on-edge-devices/4409764
- Informe técnico: https://aka.ms/phi4-mini-reasoning/techreport
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Phi Portal: https://azure.microsoft.com/en-us/products/phi
- Demo en Azure: https://aka.ms/phi4-mini-reasoning/azure
