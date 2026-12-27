# Xylolabs/MiniCPM5-1B-DX-M1

## Resumen

MiniCPM5-1B-DX-M1 es una conversión del modelo MiniCPM5-1B de OpenBMB a grafos DXNN ejecutables sobre la NPU DEEPX DX-M1, publicada por Xylolabs. No es un modelo entrenado desde cero, sino una cuantización (etiquetas w6/w8) orientada a hardware de borde, distribuida con el runtime dxrt y el stack dx-open-runtime. El repositorio reúne grafos de prompt y de decodificación listos para ejecutar inferencia en NPU, junto con el tokenizador y los ficheros de host necesarios.

El interés principal está en el despliegue: el paquete ocupa 2,1 GB (0,8 GB de ficheros de host) y, según la model card, requiere 1,11 GiB de memoria de NPU para ejecutar prompts de 16 o 64 filas. Las cifras publicadas sitúan la latencia del primer token en 411,54 ms (16 filas) o 263,23 ms (64 filas), con una decodificación de aproximadamente 24,6 ms por token en un PC con Intel Core Ultra 7 265K.

La versión del 27 de diciembre de 2026 sustituye los grafos anteriores por grafos de prompt de 64 filas. La precisión respecto al modelo de referencia se documenta con KL sobre WikiText-2 (0,00598 con grafos de prompt) y con un conjunto de respuestas greedy (22/33 con «thinking» desactivado y 4/7 con «thinking» activado, frente a 20/33 y 4/7 en FP32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de MiniCPM5-1B); grafo DXNN para NPU DX-M1 |
| Parametros totales | 1B (modelo base); no disponible el desglose tras cuantizacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 posiciones (RoPE) |
| Tipos de cuantizacion | W6, W8 (etiquetas w6, w8); pesos empaquetados en grafos DXNN |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 (heredada de openbmb/MiniCPM5-1B) |
| Formato de pesos | Grafos DXNN (formato propio de dxrt); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

MiniCPM5-1B-DX-M1 no se entrena: es una cuantización y compilación a grafos DXNN del modelo base openbmb/MiniCPM5-1B, con pesos en precisión W6/W8 adaptados a la NPU DEEPX DX-M1. El paquete incluye grafos separados para prefill (prompt) y decodificación, con grafos de 64 filas para el prompt, además del tokenizador (`pack/tokenizer.json`) y ficheros auxiliares de host. La model card indica que el repositorio ocupa 2,1 GB, de los cuales 0,8 GB corresponden a ficheros de host.

La inferencia se ejecuta con la herramienta `dx_open_llm` del runtime dx-open-runtime (v0.7.2 en el ejemplo), que carga el pack y los grafos y expone parámetros como `--ctx`, `--max-new`, `--fast`, `--fast-math`, `--threads` y `--spin-us`. RoPE cubre 8.192 posiciones según la model card. No se documentan datos de entrenamiento, composición del dataset ni etapas de RLHF/DPO, ya que corresponden al modelo base y no se reproducen en esta conversión.

## Capacidades

- Generación de texto autorregresiva en inglés y conversación con plantilla de chat tipo `im_start`/`im_end`.
- Modo de razonamiento con etiquetas think, que el propio ejemplo del autor muestra activado y desactivado; la model card compara ambos modos en la precisión publicada.
- Ejecución de grafos de prompt y de decodificación en NPU DX-M1, con opciones de prefill (`--prefill`) y límite de tokens nuevos (`--max-new`).
- Inferencia local en hardware de borde (NPU), sin GPU.
- No se documentan otras capacidades (vision, audio, tool calling, agentes o multilingüismo) en la información disponible.

## Casos de uso

- Asistentes conversacionales embebidos en dispositivos DX-M1: el modelo responde en NPU con ~24,6 ms por token y 1,11 GiB de memoria, suficiente para turnos interactivos en un dispositivo de borde con ventana de 8.192 posiciones.
- Clasificación y resumen de documentos en local: grafos de prompt de 64 filas reducen el tiempo al primer token a 263 ms, adecuado para procesar textos de forma por lotes sin salida a la nube.
- Razonamiento ligero con etiquetas think activadas: la card reporta 4/7 respuestas greedy correctas con razonamiento activado frente a FP32 (4/7), útil en tareas donde el trazado ayuda a depurar.
- Integración en sistemas industriales o automoción con NPU DEEPX: al ejecutarse con dx-open-runtime v0.7.2 sobre Ubuntu 26.04 x86-64 con AVX2/FMA, encaja en despliegues donde no hay GPU ni conexión externa.
- Prototipado de agentes locales: el ejemplo de la card incluye un flujo `dx_open_llm` con salida a `out/prompt.tokens`, que se puede encadenar con los scripts del repositorio como base de un pipeline agente.
- Evaluación comparativa de cuantización: el repositorio publica métricas KL y top-1 frente a FP32 en WikiText-2 y en conversación, lo que permite medir la pérdida de calidad de la conversión antes de llevarla a producción.

## Benchmarks y rendimiento

128 tokens de prompt y 128 tokens greedy:

| Filas de prompt | Primer token (ms) | Decodificación (ms/token) | Memoria NPU |
|---:|---:|---:|---:|
| 16 | 411,54 | 24,58 | 1,11 GiB |
| 64 | 263,23 | 24,62 | 1,11 GiB |

DEEPX v0.4.3 alpha reporta 259 ms hasta el primer token en un PC con Intel Core Ultra 7 265K (enlace en la card).

Precisión reportada (comparada con el modelo de referencia):

| Ruta de precisión | WikiText-2 KL / top-1 | Chat KL / top-1 |
|---|---:|---:|
| Token a token | 0,00902 / 93,71 % | 0,0204 / 92,69 % |
| Grafos de prompt | 0,00598 / 94,89 % | 0,0146 / 91,03 % |

Respuestas greedy del autor: 22/33 correctas con etiquetas think desactivadas (FP32: 20/33) y 4/7 con think activadas (FP32: 4/7).

## Requisitos de hardware

- NPU DEEPX DX-M1: memoria de NPU requerida 1,11 GiB según el autor.
- CPU de host: ejemplo sobre Ubuntu 26.04 x86-64 con AVX2/FMA; el benchmark citado usa un Intel Core Ultra 7 265K.
- GPU: no es necesaria; el modelo se ejecuta sobre NPU con el runtime dxrt / dx-open-runtime.
- Descarga: 2,1 GB de repositorio, de los cuales 0,8 GB son ficheros de host.
- Despliegue: stack dx-open-runtime v0.7.2 (instalador `--prebuilt`), `hf download` para obtener el modelo, `uv` 0.14.0 y `tokenizers<1`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 263-412 ms al primer token según filas de prompt; 24,6 ms/token en decodificación; 259 ms reportados por DEEPX v0.4.3 alpha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-DX-M1 (este) | 1B (W6/W8) | 8.192 | NPU DEEPX DX-M1 | Apache 2.0 | Hugging Face (Xylolabs) |
| openbmb/MiniCPM5-1B | 1B | no disponible en la card citada | GPU/CPU convencional | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de MiniCPM5-1B | 1B | no disponible | GPU/CPU (según formato) | Apache 2.0 | no verificado en la información disponible |

No se dispone de benchmarks comparativos con otros modelos de 1B en la información proporcionada.

## Limitaciones y advertencias

- Paquete atado a hardware: solo funciona en NPU DEEPX DX-M1 con dxrt/dx-open-runtime; no es portable a GPU o CPU genéricas en los formatos habituales.
- Pérdida de precisión cuantizada: KL de 0,00598/0,0146 y top-1 de 91-95 % frente al modelo de referencia; el rendimiento en razonamiento con etiquetas think (4/7) queda lejos de ser fiable.
- Riesgo de alucinación: al ser una cuantización de un modelo de 1B, la tasa de errores factuales es inherente al tamaño; la card no aporta evaluaciones de seguridad.
- Idiomas no declarados en la información disponible: no se garantiza soporte multilingüe fuera del inglés mostrado en el ejemplo.
- La card advierte de que es un proyecto comunitario independiente y no está afiliado, respaldado ni patrocinado por DEEPX; «DEEPX» y «DX-M1» son marcas de DEEPX Co., Ltd.
- Licencia Apache 2.0 heredada del modelo base; mantener el fichero NOTICE y las atribuciones correspondientes al redistribuir.
- Las métricas publicadas no incluyen evaluaciones externas ni comparación con otros modelos; se basan en benchmarks autocontenidos del autor (WikiText-2, chat y respuestas greedy).

## Enlaces

- https://huggingface.co/Xylolabs/MiniCPM5-1B-DX-M1
- https://huggingface.co/openbmb/MiniCPM5-1B
- https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- https://github.com/XylolabsInc/dx-open-runtime
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://community.deepx.ai/t/88
- BENCHMARKS.md (referencia interna del repositorio, secciones `#earlier-series` y `#replaced-files`)
- LICENSE y NOTICE (ficheros del repositorio)
