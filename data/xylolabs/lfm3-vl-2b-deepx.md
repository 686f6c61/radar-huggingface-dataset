# Xylolabs/LFM3-VL-2B-DEEPX

## Resumen

LFM3-VL-2B-DEEPX es una compilacion del decodificador de texto del modelo multimodal LiquidAI/LFM3-VL-2B para la NPU DEEPX DX-M1, publicada por Xylolabs. No es un modelo entrenado desde cero, sino una adaptacion de despliegue: los grafos de decodificacion en 6 bits y los grafos de prompt en INT8 (que procesan el prompt en bloques de 128 tokens) se ejecutan en la NPU, mientras que el host calcula embeddings, normalizaciones, convoluciones cortas, atencion y muestreo. El codificador de vision se distribuye por separado en el repositorio LFM3-VL-2B-Vision-DEEPX.

El modelo base, LiquidAI/LFM3-VL-2B, es un modelo de 2 mil millones de parametros con capacidades de vision y lenguaje orientado a entornos con recursos limitados. Esta variante resulta relevante para desarrolladores que quieran ejecutar un modelo multimodal de 2B sobre hardware de borde con NPU, con un rendimiento medido de 23,5 tokens por segundo en decodificacion y 294,6 ms hasta el primer token sobre una DX-M1 M.2 en PCIe 3.0 x4.

La licencia es la LFM Open License v1.0, heredada del modelo base, e impone condiciones de uso comercial. El proyecto es comunitario e independiente, sin afiliacion con DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LFM3-VL-2B (decodificador de texto compilado a grafos DXNN para NPU DX-M1) |
| Parametros totales | 2B (segun el modelo base; el recuento exacto de esta compilacion no esta disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens en el ejemplo de referencia; maximo no disponible |
| Tipos de cuantizacion | 6 bits para grafos de decodificacion; INT8 para grafos de prompt (bloques de 128 tokens) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other" en la etiqueta de Hugging Face) |
| Formato de pesos | Grafos DXNN para la libreria dxrt, mas pack de tokenizer.json; tamano del repositorio 3,4 GB |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B pertenece a la familia LFM3 de LiquidAI, con un decodificador de texto de 2B y un codificador de vision separado. Esta distribucion no incluye el entrenamiento completo: Xylolabs compila el decodificador para la NPU DX-M1, de modo que las capas costosas en computo se ejecutan en la NPU mientras el host realiza embeddings, normalizaciones, las convoluciones cortas, la atencion y el muestreo. Los grafos de decodificacion usan 6 bits y los de prompt usan INT8 procesando 128 tokens a la vez.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base dentro de la informacion proporcionada. De forma especifica, no se han publicado innovaciones de atencion lineal ni decodificacion especulativa en esta ficha; la innovacion principal de esta variante es el particionado de operaciones entre NPU y host para adaptar un modelo de 2B a una NPU de borde.

## Capacidades

- Generacion de texto con el decodificador LFM3-VL-2B.
- Capacidades multimodales (vision y lenguaje) al combinarse con el codificador de vision LFM3-VL-2B-Vision-DEEPX, distribuido en un repositorio aparte.
- Razonamiento de tipo conversacional, con plantilla de chat (`<|im_start|>`, `<|im_end|>`) y soporte de etiquetas think en la plantilla de prompts.
- Procesamiento por bloques: los grafos de prompt aceptan 128 tokens a la vez y los de decodificacion generan un token por paso.
- Ejecucion sobre NPU DX-M1 con la libreria dxrt y el runtime dx-open-runtime.
- Capacidades de tool calling, agentes, codigo o matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el runtime dx-open-runtime y los grafos DXNN permiten integrar el modelo en un dispositivo con NPU DX-M1, manteniendo la inferencia local sin depender de la nube.
- Sistemas de vision artificial con descripcion en lenguaje natural: combinando los dos repositorios (decodificador y codificador de vision) se puede construir un pipeline de pregunta-respuesta sobre imagenes en un entorno embebido.
- Prototipado de asistentes de voz o texto de baja latencia: los 294,6 ms de TTFT y los 23,5 tok/s medidos permiten conversaciones interactivas con respuestas de hasta 128 tokens en unos 5,4 segundos.
- Evaluacion de modelos multilingues en hardware especifico: al ser una compilacion fiel del modelo base (KL de 0,0323 en WikiText-2 y 91,9% de top-1), sirve para validar el comportamiento de LFM3-VL-2B sobre NPU antes de pasar a produccion.
- Investigacion de cuantizacion en NPU: los grafos de 6 bits y los de INT8 para prompt ofrecen una referencia reproducible con metricas de divergencia KL frente a BF16.
- Automatizacion de tareas de vision en punto de venta o industria: el modelo puede etiquetar imagenes y generar descripciones cortas en un dispositivo con NPU, con requisitos de memoria contenidos (2,61 GiB de grafos).
- Demostraciones educativas de ejecucion de modelos de lenguaje en hardware no GPU: el script de instalacion y el flujo de `dx_open_llm` permiten reproducir la inferencia en un equipo Ubuntu x86-64 con AVX2/FMA.

## Benchmarks y rendimiento

Datos medidos por el autor sobre DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, dxm1-open 3.2.2, firmware 2.8.1 (o 2.7.6 para KL y answer check), con un prompt de 128 tokens de WikiText-2 y 128 tokens de salida greedy, media de 4 ejecuciones:

| Metrica | Valor |
|---|---:|
| Decode | 23,5 tok/s (42,46 ms/tok) |
| TTFT | 294,6 ms |
| Memoria de grafos NPU | 2,61 GiB (90 grafos de decodificacion, 120 de prompt) |
| WikiText-2 KL / top-1 | 0,0323 / 91,9% |
| Chat KL / top-1 | 0,0090 / 98,1% |
| Answer check | 27/33 (BF16: 26/33, sin perdidas) |

El autor indica que las comparaciones con llama.cpp Q4_K_M y con los numeros publicados por DEEPX estan en BENCHMARKS.md del repositorio. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- Uno de los requisitos es una NPU DEEPX DX-M1; el ejemplo usa una DX-M1 M.2 en PCIe 3.0 x4.
- Memoria de grafos NPU: 2,61 GiB repartidos en 90 grafos de decodificacion y 120 de prompt.
- Entorno de referencia: Ubuntu 26.04 x86-64 con dxm1-open, AVX2/FMA y curl; el runtime dx-open-runtime v0.7.4 y el driver dxm1-open 3.2.2.
- No cabe en una GPU de consumo convencional: el modelo esta compilado para DXNN y no se distribuyen pesos en safetensors, GGUF ni otros formatos ejecutables en GPU o CPU por vLLM, llama.cpp o Ollama.
- Despliegue: exclusivamente mediante dxrt y dx-open-runtime, con el comando `dx_open_llm --lfm3 --pack model/pack --graphs model/graphs`.
- Latencia y rendimiento medidos: 23,5 tok/s en decodificacion, 294,6 ms de TTFT y 2,61 GiB de memoria de grafos.
- El codificador de vision requiere descargar ademas el repositorio LFM3-VL-2B-Vision-DEEPX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| LFM3-VL-2B-DEEPX | 2B | 1024 tokens en el ejemplo | 23,5 tok/s, TTFT 294,6 ms en DX-M1 | LFM Open License v1.0 | Grafos DXNN para NPU DX-M1 |
| LiquidAI/LFM3-VL-2B | 2B | no disponible | referencia BF16: 26/33 en answer check | LFM Open License v1.0 | Pesos originales del modelo base |
| llama.cpp Q4_K_M (comparacion citada por el autor) | 2B | no disponible | disponible en BENCHMARKS.md (no detallado) | no disponible | GGUF sobre CPU/GPU |
| DEEPX numeros publicados | no disponible | no disponible | disponible en BENCHMARKS.md (no detallado) | no disponible | NPU DX-M1 |

No se dispone de mas alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una compilacion para un hardware concreto (NPU DX-M1): no es ejecutable en GPU o CPU convencionales sin volver al modelo base.
- Los grafos de decodificacion estan en 6 bits, lo que introduce divergencia frente a BF16 (KL de 0,0323 en WikiText-2), aceptable segun el autor pero medible.
- La longitud de contexto documentada en el ejemplo es de 1024 tokens; el maximo real no esta indicado.
- La licencia LFM Open License v1.0 impone condiciones de uso comercial; hay que revisar LICENSE y NOTICE del repositorio antes de usarlo en produccion.
- El proyecto es comunitario e independiente; no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd. DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado el 2026-12-14, actualizado el 2026-12-31), lo que limita la validacion independiente.
- Se dependen de firmware concretos (2.8.1 y 2.7.6) y versiones concretas de dxm1-open y dx-open-runtime para reproducir los resultados.
- Riesgo de alucinacion y sesgos: no se ha publicado informacion especifica en la model card; al ser un modelo de 2B, el riesgo general de alucinacion se considera no cuantificado en esta ficha.
- Idiomas soportados: no disponible, por lo que no se garantiza un comportamiento multilingue mas alla del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B (revision fijada en la model card: 2c4698d322e04fd09df81e41d9a21dbe88b438ea)
- Codificador de vision: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DEEPX
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm3-vl-2b-deepx/
- XylolabsInc/dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Instalacion de dx-open-runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- UI para instalar uv: https://astral.sh/uv/0.14.0/install.sh
- Repositorio tensix-bfp-gptq (assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
