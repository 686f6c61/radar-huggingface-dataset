# zememena/SearchSwarm-30B-A3B-GGUF

## Resumen

SearchSwarm-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) orientado a investigación profunda automatizada (*deep research*), desarrollado por el equipo SearchSwarm. La arquitectura subyacente es `qwen3moe`, con 48 capas, 128 expertos de los que 8 se activan por token, unos 30.530 millones de parámetros totales y aproximadamente 3.000 millones activos por inferencia. El contexto de entrenamiento es de 131.072 tokens. Está diseñado para operar dentro de un arnés de agente propio que emite llamadas a herramientas en texto delimitado y produce un bloque final de respuesta.

Este repositorio concreto no es el modelo original, sino una cuantización GGUF independiente y no oficial producida por el usuario Žemė mena. Se ofrecen dos ficheros (IQ4_XS y Q4_K_M, ambos con matriz de importancia) para su uso con llama.cpp y Ollama. El modelo base se distribuye en BF16 safetensors (13 shards, 61,08 GB); las versiones GGUF reducen el peso a 16,37 GB y 18,56 GB respectivamente.

La relevancia actual radica en que permite ejecutar un modelo de 30B con activación de 3B y contexto largo en hardware de consumo (una única RTX 3090 de 24 GB), manteniendo la licencia MIT del modelo original. Está pensado para flujos de investigación multi-paso con uso intensivo de herramientas, no como modelo conversacional genérico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen3moe` (Mixture-of-Experts, transformer) |
| Parámetros totales | 30.532.122.624 (~30,5 B) |
| Parámetros activos | ~3 B (8 de 128 expertos por token) |
| Longitud de contexto | 131.072 tokens (entrenamiento) |
| Tipos de cuantización | IQ4_XS (con imatrix), Q4_K_M (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 safetensors |
| Capas | 48 |
| Expertos | 128 totales, 8 activos |
| Fichero IQ4_XS | 16.368.348.736 bytes (~16,4 GB) |
| Fichero Q4_K_M | 18.556.685.888 bytes (~18,6 GB) |
| Repositorio | 34,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen3moe`: un transformer con 48 capas y capa de mezcla de expertos con 128 expertos, de los cuales 8 se activan por token. Esto da un total de ~30,5 B de parámetros con un coste de cómputo por token equivalente a un modelo denso de ~3 B. El contexto de entrenamiento declarado es de 131.072 tokens.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. El modelo está entrenado específicamente para un arnés de agente propio: las llamadas a herramientas se emiten como texto dentro de etiquetas `tool_call`, los resultados se reciben en etiquetas `tool_response` y la respuesta final se entrega en un bloque `answer`. El repositorio de cuantización documenta que la plantilla de chat y los ficheros de tokenizador son idénticos a los de Tongyi-DeepResearch. El artículo asociado es arXiv:2606.09730.

La cuantización se realizó con llama.cpp b6490 (commit `8ff2060`, CUDA 12.4): conversión a BF16 con `convert_hf_to_gguf.py` y posterior `llama-quantize` con `--imatrix`. La matriz de importancia se calculó sobre un intermedio Q8_0 con 818 fragmentos de 512 tokens, usando texto de calibración de bartowski (v3) y del inicio de `eaddario/imatrix-calibration`. El autor documenta que los ficheros publicados son copias con metadatos corregidos de los ficheros probados, con solo tres claves de metadatos distintas (`general.name` y las dos `quantize.imatrix.*`), y que todos los tensores son byte-idénticos a los originales probados (verificado con SHA-256 por tensor).

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a investigación.
- Uso de herramientas (*tool calling*) mediante un protocolo textual propio con etiquetas `tool_call` y `tool_response`.
- Ejecución de agentes con razonamiento encadenado y bloque final de respuesta en etiquetas `answer`.
- Investigación profunda (*deep research*): búsqueda iterativa, agregación de fuentes y síntesis.
- Contexto largo de hasta 131.072 tokens de entrenamiento, útil para acumular resultados de múltiples llamadas a herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (*thinking*): no confirmado en la información disponible.

## Casos de uso

- Investigación profunda automatizada: el modelo está entrenado para emitir llamadas a herramientas de búsqueda y sintetizar resultados en un bloque `answer`, lo que permite construir pipelines de investigación autónoma con múltiples iteraciones.
- Agente de búsqueda web con contexto largo: gracias a sus 131.072 tokens de contexto puede acumular decenas de resultados de búsqueda y páginas completas sin truncar, manteniendo coherencia entre pasos.
- Asistente de revisión bibliográfica: integrado en un arnés que consulte APIs de artículos (arXiv, PubMed), el modelo puede encadenar búsquedas, leer resúmenes y producir una síntesis estructurada.
- Automatización de informes técnicos: con tool calling hacia bases de datos internas o APIs REST, el modelo puede recopilar métricas y redactar el informe final en una sola sesión.
- Despliegue local en estación de trabajo con una RTX 3090: la cuantización IQ4_XS cabe entera en 24 GB de VRAM (asignación Ollama de 19,66 GB con contexto de 32 K y KV en f16), lo que permite investigación con datos sensibles sin salir de la máquina.
- Prototipado de agentes en Ollama: los Modelfiles incluidos permiten crear el modelo con `ollama create` y probar flujos de agente con la plantilla de chat correcta sin configuración adicional.
- Evaluación de pipelines de agentes en CI: al ser un GGUF ligero (16-18 GB) y con licencia MIT, se puede integrar en pruebas automatizadas de arneses de agente sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio de cuantización solo documenta medidas de memoria y velocidad de inferencia, no métricas de calidad (MMLU, HumanEval, GSM8K u otras).

Medidas de memoria declaradas por el autor (una NVIDIA RTX 3090, 24 GB, Ollama 0.40.21 y llama.cpp b6490, Linux):

| Configuración | Memoria GPU | Notas |
|---|---|---|
| IQ4_XS, contexto 32 K, KV f16 | Asignación Ollama 19,66 GB; modelo completo en GPU | llama.cpp: modelo 15.447 (dato truncado en la información) |

## Requisitos de hardware

- VRAM estimada: IQ4_XS ~16,4 GB de pesos; Q4_K_M ~18,6 GB de pesos. Con contexto de 32 K y caché KV en f16, Ollama asigna 19,66 GB para IQ4_XS y mantiene el modelo completo en GPU.
- GPU recomendadas: RTX 3090 (24 GB) validada por el autor; caben también en RTX 4090 (24 GB), A100 40/80 GB, H100 y L40S. Para Q4_K_M con contexto largo conviene disponer de 24 GB o más.
- GPU de consumo: sí, cabe en RTX 3090 y RTX 4090 con IQ4_XS y contexto moderado (32 K). Para contextos cercanos a 131 K se recomienda caché KV cuantizada (`--cache-type-k q8_0 --cache-type-v q8_0`) y `-fa on`.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -c 32768 -ngl 99`), Ollama (Modelfiles incluidos en `ollama/`), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI con estos ficheros.
- Latencia y throughput: no disponibles en la información proporcionada (el dato de llama.cpp aparece truncado en el material de referencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|---|
| SearchSwarm-30B-A3B (esta ficha) | ~30,5 B | ~3 B | 131.072 | MIT | GGUF (IQ4_XS, Q4_K_M); BF16 safetensors |
| Tongyi-DeepResearch (referencia citada) | no disponible | no disponible | no disponible | no disponible | GGUF (IQ4_XS citado) |
| Qwen3 MoE de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite establecer que la plantilla de chat y el tokenizador de SearchSwarm son byte-idénticos a los de Tongyi-DeepResearch. No hay datos de benchmarks ni de otros modelos comparables en el material disponible, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Cuantización no oficial: el repositorio no está producido, revisado ni respaldado por los autores de SearchSwarm. La cuantización es con pérdida, por lo que los tensores no son idénticos al original BF16.
- Dependencia del arnés: el modelo está entrenado para un protocolo textual concreto (`tool_call`, `tool_response`, `answer`). Fuera de ese arnés, el rendimiento puede degradarse; es necesario usar la plantilla de chat y los tokens de parada correctos (los Modelfiles incluidos los proporcionan).
- Parámetros de muestreo: el arnés de los autores usa temperatura 0,85, top-p 0,95 y presencia 1,1. Los Modelfiles incluyen los valores por defecto del conversor, por lo que hay que fijar el muestreo explícitamente en las peticiones.
- Idiomas soportados: no disponibles; no se puede garantizar un comportamiento multilingüe equivalente al de modelos generalistas.
- Sesgos y alucinación: no se documentan análisis específicos de sesgo ni tasas de alucinación. En tareas de investigación con fuentes externas, el riesgo de citar o sintetizar incorrectamente es relevante y requiere verificación.
- Metadatos modificados: los ficheros publicados difieren de los probados en tres claves de metadatos (`general.name` y dos `quantize.imatrix.*`). El autor argumenta que no afectan a la inferencia en llama.cpp b6490 y Ollama 0.40.21, pero otros runtimes o versiones podrían leerlos de forma distinta.
- Contexto largo: para aprovechar los 131.072 tokens se necesita caché KV cuantizada y suficiente VRAM; en 24 GB el contexto práctico con KV en f16 se limita a unos 32 K.
- Licencia MIT: permite uso comercial, pero al ser una cuantización de terceros conviene conservar la atribución al modelo base y revisar la licencia del modelo original.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/zememena/SearchSwarm-30B-A3B-GGUF
- Modelo base: https://huggingface.co/SearchSwarm/SearchSwarm-30B-A3B
- Artículo: arXiv:2606.09730
- Repositorio del arnés de agente: https://github.com/Search-Swarm/SearchSwarm
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibración imatrix de bartowski (v3): gist citado en el repositorio
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
