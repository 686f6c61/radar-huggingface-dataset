# Xylolabs/gemma-4-E4B-it-DEEPX

## Resumen

Gemma-4-E4B-it-DEEPX es una compilación cuantizada del modelo multimodal Gemma 4 E4B instruct de Google, publicada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime` y el formato `dxnn` de la librería `dxrt`. Incluye un decodificador de texto cuantizado a 6 bits (W6) y encoders de visión y audio cuantizados a 8 bits, lo que permite desplegar un modelo image-text-to-text en hardware de borde en lugar de en GPU de servidor.

El repositorio ocupa 16,9 GB, con una descarga indicada de 12,94 GB (12,31 GB para el componente de texto). En pruebas del autor sobre una DX-M1 con 128 tokens de entrada y 128 de salida, el primer token tarda 915,1 ms con `--prefill` y la generación posterior ronda los 103,4 ms por token, es decir, unos 9,7 tokens por segundo con un consumo de memoria NPU de 3,34 GiB.

Su relevancia es acotada pero clara: demuestra que un modelo multimodal de la familia Gemma 4 puede ejecutarse en una NPU de borde con aceleración por grafos y con una divergencia KL de 0,0173 frente a PyTorch FP32, manteniendo una licencia Apache 2.0. Es un proyecto de la comunidad, no afiliado ni respaldado por DEEPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base transformer multimodal de la familia Gemma 4; compilado a grafos dxnn para NPU DX-M1) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card (el ejemplo de ejecución usa `--ctx 512`) |
| Tipos de cuantizacion | Decodificador de texto en 6 bits (W6 de Xylolabs, variante GPTQ/BFP); encoders de visión y audio en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos `dxnn` para el runtime `dxrt` / `dx-open-runtime`; tokenizer en JSON dentro del pack |
| Entrada / salida | image-text-to-text (texto, imagen y audio) |
| Memoria NPU en inferencia | 3,34 GiB con grafos de tres núcleos y `--prefill` |
| Runtime mínimo | dx-open-runtime v0.7.3 |
| Hardware objetivo | DEEPX DX-M1 (NPU de borde) |
| Librería | dxrt |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base; únicamente describe el proceso de compilación y cuantización realizado por Xylolabs sobre `google/gemma-4-E4B-it`. El artefacto resultante se organiza en un pack con tokenizer, grafos de inference y directorios adicionales como `vision-shared/`, y separa el decodificador de texto (6 bits) de los encoders de visión y audio (8 bits).

Las innovaciones técnicas destacables son de despliegue más que de modelado: grafos que leen el prompt en bloques de 16 tokens (`--prefill`), reparto de los grafos feed-forward entre los tres núcleos de la DX-M1, decodificación especulativa no disponible y cuantización W6 con métricas de fidelidad publicadas frente a PyTorch FP32. No se mencionan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo instruct, heredada del modelo base Gemma 4 E4B it.
- Procesamiento multimodal de imagen y texto: pipeline `image-text-to-text` con encoder de visión de 8 bits, imágenes cuadradas y `max_soft_tokens=280`.
- Codificación de audio mediante encoder de 8 bits, con inserción de embeddings en el prompt mediante `--embeds` y tokens de empalme `258880` (visión) y `258881` (audio).
- Ejecución en NPU de borde con grafos compilados, sin dependencia de GPU.
- Prefill en bloques de 16 tokens para reducir la latencia del primer token.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia multimodal en dispositivos de borde: cámaras o terminales industriales equipados con DX-M1 que necesitan describir escenas o responder preguntas sobre imágenes sin conexión a la nube, aprovechando el encoder de visión de 8 bits y los 280 tokens visuales máximos.
- Asistentes de voz locales: el encoder de audio de 8 bits, combinado con el empalme mediante `--splice-token 258881`, permite transcribir o razonar sobre audio capturado en el dispositivo antes de generar una respuesta de texto.
- Automatización de kioscos y puntos de atención: con un esquema de prompt corto (el ejemplo usa 512 tokens de contexto) y ~9,7 tokens/s, encaja en turnos interactivos breves donde la latencia mediana por token de 103 ms es aceptable.
- Control de calidad en línea de producción: inspección visual con etiquetado o descripción generada localmente, evitando enviar imágenes fuera de planta, con el modelo y los grafos descargados una sola vez (12,94 GB).
- Prototipado de pipelines VLM sin GPU: investigadores que quieran evaluar un Gemma 4 E4B cuantizado sobre hardware NPU con el runtime `dx-open-runtime` como alternativa a llama.cpp o vLLM.
- Procesamiento por lotes en campo: análisis de imágenes y notas de audio en equipos con memoria NPU limitada (3,34 GiB), donde no cabe una implementación FP16 en GPU.

## Benchmarks y rendimiento

Rendimiento de inferencia publicado por el autor (medianas de cuatro ejecuciones en una DX-M1, 128 tokens de entrada y 128 de salida):

| Configuración | Primer token | Por token | Memoria NPU |
|---|---:|---:|---:|
| Tres núcleos, `--prefill` | 915,1 ms | 103,39 ms | 3,34 GiB |
| Anterior, `--prefill` | 1.027,4 ms | 107,48 ms | 3,28 GiB |
| Anterior, token a token | 12.139,1 ms | 107,5 a 108,2 ms | 3,27 GiB |

El autor indica que la primera variante equivale a 9,7 tokens por segundo (frente a 9,2–9,3 antes) y que la referencia publicada por DEEPX es de 1.093 ms al primer token.

Calidad de la cuantización (menor divergencia KL respecto a PyTorch FP32 es mejor):

| Cuantización | WikiText-2 KL | Top-1 | Top-5 | Respuestas |
|---|---:|---:|---:|---:|
| Xylolabs W6 | 0,0173 | 93,8 % | 100,0 % | 31/33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1, con 3,27–3,34 GiB de memoria NPU según el conjunto de grafos.
- GPU: no aplica; los artefactos son grafos `dxnn` para NPU, no pesos para GPU ni GGUF.
- Sistema operativo: Ubuntu 26.04 x86-64 con el controlador `dxm1-open` y CPU con AVX2/FMA.
- Software: `dx-open-runtime` v0.7.3, `uv` 0.14.0 para descargar el repositorio con `hf download`.
- Despliegue: mediante el binario `dx_open_vlm` del runtime (por ejemplo, `--ctx 512 --max-new 128 --prefill --fast --spin-us 2000 --fast-math --threads 4`). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 16,9 GB de repo; 12,94 GB de descarga (12,31 GB del componente de texto).
- Latencia: 915,1 ms hasta el primer token tras un prompt de 128 tokens; 103,4 ms por token en decodificación, aproximadamente 9,7 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-DEEPX | No disponible | No disponible | KL 0,0173 en WikiText-2; 9,7 tok/s en DX-M1 | Apache 2.0 | Hugging Face (Xylolabs) |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | No disponible | Apache 2.0 (según el modelo derivado) | Hugging Face |
| Otras cuantizaciones de Gemma 4 E4B para borde | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |
| Referencia DEEPX publicada | No disponible | No disponible | 1.093 ms al primer token | No disponible | No disponible |

## Limitaciones y advertencias

- Proyecto de la comunidad: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; "DEEPX" y "DX-M1" son marcas de DEEPX.
- Dependencia fuerte de hardware y software: requiere una NPU DX-M1, Ubuntu 26.04 x86-64, `dxm1-open` y `dx-open-runtime` v0.7.3; no hay pesos portables a GPU ni a CPU.
- La cuantización a 6 bits introduce divergencia frente al modelo en FP32 (KL 0,0173 en WikiText-2, Top-1 93,8 %), y el 2 de 33 casos de evaluación no se respondió correctamente.
- La model card no documenta la ventana de contexto real del modelo; el ejemplo de ejecución se limita a `--ctx 512`, lo que restringe conversaciones y prompts largos.
- El procesamiento de imagen exige imágenes cuadradas y un máximo de 280 tokens visuales.
- No se documentan sesgos, idiomas soportados, riesgo de alucinación ni evaluación de seguridad; deben asumirse los del modelo base Gemma 4 E4B it, no verificados aquí.
- Licencia Apache 2.0 heredada del modelo original, con aviso legal adicional en `NOTICE`; conviene revisarlo antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like: no hay evidencia de uso en producción ni de validación independiente.
- La descarga debe hacerse en una carpeta vacía: el changelog advierte de cambios de grafos entre el 26 y el 27 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-DEEPX
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks y condiciones de prueba: ./BENCHMARKS.md (dentro del repositorio)
- Licencia y aviso legal: ./LICENSE y ./NOTICE (dentro del repositorio)
