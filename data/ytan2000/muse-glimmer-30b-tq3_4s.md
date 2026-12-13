# YTan2000/Muse-Glimmer-30B-TQ3_4S

## Resumen

Muse-Glimmer-30B-TQ3_4S es una cuantización GGUF del modelo Muse-Glimmer-30B, publicada por el usuario YTan2000 sobre el trabajo previo de unsloth (que a su vez deriva de meta-models/Muse-Glimmer-30B). Se trata de un modelo multimodal de tipo image-text-to-text con 27.854.794.240 parámetros reales (≈27,85 mil millones) y una ventana de contexto nativa de 131.072 tokens, orientado a generación de texto, razonamiento, código y entrada de imágenes.

La particularidad de esta ficha es el formato de cuantización: no emplea los tipos estándar de llama.cpp, sino un tipo de tensor propietario denominado TQ3_4S (TurboQuant, "four-scale turbo quant") con receta out6k, que preserva los tensores de salida y de embedding en precisión q6_K. El archivo principal ocupa 13,78 GiB a 4,25 bits por peso, lo que permite ejecutar un modelo de casi 28 mil millones de parámetros en una GPU de consumo de 24 GB como la RTX 3090.

Su relevancia práctica es doble: por un lado demuestra que es posible servir un modelo de este tamaño con capacidades de visión en hardware de gama alta de consumo; por otro, introduce una dependencia fuerte de runtime, ya que las builds estándar de llama.cpp sin soporte TurboQuant no pueden cargar el archivo. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal image-text-to-text; detalles no publicados en la informacion disponible) |
| Parametros totales | 27.854.794.240 (≈27,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens nativos |
| Tipos de cuantizacion | TQ3_4S (TurboQuant four-scale, 4,25 bpw) con receta out6k; tensores de salida y embedding en q6_K; proyector visual en Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / TurboQuant) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Muse-Glimmer-30B en la documentación proporcionada: no se detalla si emplea atención completa, atención lineal, mezcla de expertos o una combinación híbrida, ni el número de capas, cabezas o dimensión oculta. Lo que sí se confirma es su naturaleza multimodal: el repositorio incluye un proyector visual separado (`mmproj-Muse-Glimmer-30B-Q8_0.gguf`, 2,0 GiB) que habilita la entrada de imágenes junto con texto, y la pipeline declarada es text-generation con soporte image-text-to-text.

Tampoco se especifican los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) ni innovaciones de arquitectura del modelo original. La innovación documentada pertenece a esta publicación concreta: la cuantización TurboQuant TQ3_4S, que aplica cuatro escalas por bloque y mantiene en q6_K los tensores más sensibles (embeddings y capa de salida) para limitar la degradación. El autor reporta además compatibilidad con decodificación especulativa DFlash mediante un modelo drafter separado, con un incremento de velocidad de decodificación de aproximadamente el 20 %.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento explícito: el runtime se configura con `--reasoning-format deepseek`, lo que indica soporte de modo thinking con etiquetas think.
- Generación de código: los resultados en HumanEval, HumanEval+, MBPP y MBPP+ confirman competencia en síntesis de funciones Python.
- Matemáticas y razonamiento cuantitativo: suite reasonmath con 80,0 de puntuación y 12/15 tareas superadas.
- Tool calling / function calling: suite toolcall con 80,0 y 11/15 tareas superadas.
- Seguimiento de instrucciones: suite instructfollow con 96,7 y 14/15.
- Extracción de datos estructurados: suite dataextract con 82,8 y 9/15.
- Visión (image-text-to-text): entrada de imágenes mediante el proyector mmproj en Q8_0.
- Decodificación especulativa opcional con drafter DFlash (`--spec-type draft-dflash`, `--spec-draft-n-max 3`).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente de código en local: con 93,3 en HumanEval y 89,7 en MBPP, el modelo es adecuado para autocompletado y generación de funciones en un servidor llama.cpp propio, sin enviar código a APIs externas, gracias a sus 13,78 GiB que caben en una RTX 3090.
- Revisión de pull requests con contexto largo: la ventana de 131.072 tokens permite cargar varios archivos y el diff completo en una sola pasada para detectar inconsistencias entre módulos.
- Agente con tool calling: la puntuación de 80,0 en toolcall y el soporte `--jinja` habilitan pipelines de agentes que invocan funciones externas (consulta de bases de datos, APIs HTTP) en varios pasos.
- Extracción de datos de documentos e imágenes: la combinación de visión y la suite dataextract (82,8) permite procesar facturas, formularios o capturas y devolver JSON estructurado.
- Análisis de imágenes técnicas: con el proyector mmproj se pueden describir diagramas, leer gráficos o interpretar capturas de pantalla dentro de un flujo conversacional.
- Razonamiento matemático asistido: útil para tutoría o verificación de cálculos, con 80,0 en reasonmath y modo thinking activable.
- Servicio de chat de bajo coste: a 44,6 tok/s de decodificación en RTX 3090 y 47,9 tok/s sostenidos en las suites, un único slot (`--np 1`) cubre cargas de un solo usuario o prototipos internos.
- Despliegue en estaciones de trabajo con una sola GPU: prefill de 1.155 tok/s en pp2048 permite absorber prompts largos sin esperas excesivas.

## Benchmarks y rendimiento

Medidos por el autor en NVIDIA RTX 3090 24 GB con la build `turbo-tan/llama.cpp-tq3` `f755f1ac1`, thinking activado y temperatura 0.

| Benchmark | Resultado |
|---|---:|
| HumanEval (pass@1) | 93,3 |
| HumanEval+ (pass@1) | 89,0 |
| MBPP (pass@1) | 89,7 |
| MBPP+ (pass@1) | 74,6 |
| Hard86 | 74/86 (86,0 %) |

| Suite de tareas | Puntuación | Tareas superadas |
|---|---:|---:|
| instructfollow | 96,7 | 14/15 |
| coding | 87,5 | 10/12 |
| dataextract | 82,8 | 9/15 |
| reasonmath | 80,0 | 12/15 |
| toolcall | 80,0 | 11/15 |
| speed | 70,8 | 9/9 |

| Métrica de velocidad | Resultado |
|---|---:|
| llama-bench pp2048 | 1.155 tok/s |
| llama-bench tg128 | 43,3 tok/s |
| Decodificación, contexto 8K, sin drafter | 44,6 tok/s |
| Decodificación, contexto 8K, DFlash n_max=3 | 53,7 tok/s (+20 %) |
| Throughput durante suites de tareas | 47,9 tok/s |
| tqLLM 3.2.0, prefill corto / largo | 489 / 1.397 tok/s |
| tqLLM 3.2.0, decode corto / largo | 52,9 / 51,3 tok/s |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,78 GiB para el modelo principal más 2,0 GiB del proyector visual si se usa visión; en total unos 16 GiB de pesos, más KV cache.
- Con contexto de 32.768 tokens y procesamiento por lotes moderado, se recomienda reservar entre 20 y 24 GB de VRAM en total.
- GPU validadas: RTX 3090 24 GB (todas las cifras del autor). Cabe previsiblemente en RTX 4090 24 GB, RTX 4080 16 GB solo en modo texto y con contexto reducido, y en A100/H100 con holgura.
- No cabe en GPU de consumo de 8 o 12 GB en esta cuantización.
- Despliegue: tqLLM 3.2.0 o superior (`pip install tqllm`, imagen `ytan2000/tqllm:3.2.0` o script de instalación), o la build `turbo-tan/llama.cpp-tq3`. Las builds estándar de llama.cpp, Ollama o vLLM sin soporte TurboQuant no pueden cargar el archivo.
- Parámetros de servido recomendados: `-c 32768 -np 1 -ngl 99 -fa on --reasoning-format deepseek --jinja`.
- Latencia y throughput: 44,6 tok/s de decodificación sin drafter y 53,7 tok/s con DFlash en RTX 3090; prefill de 1.155 tok/s en pp2048.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-TQ3_4S | 27,85 B | 131.072 | Apache-2.0 | GGUF TQ3_4S, solo tqLLM / llama.cpp-tq3 | Visión, 4,25 bpw, 13,78 GiB |
| unsloth/Muse-Glimmer-30B-GGUF | 27,85 B | 131.072 (heredado) | Apache-2.0 | GGUF estándar, llama.cpp | Modelo base de esta cuantización; sin receta TurboQuant |
| meta-models/Muse-Glimmer-30B | 27,85 B | 131.072 | Apache-2.0 | Pesos originales | Modelo upstream; cuantizaciones estándar disponibles en el ecosistema |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento entre ellos.

## Limitaciones y advertencias

- Dependencia estricta de runtime: las builds estándar de llama.cpp, Ollama, LM Studio o vLLM no cargan el tipo de tensor TQ3_4S. Esto rompe la portabilidad habitual de los GGUF y complica el despliegue en plataformas gestionadas.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano no está evaluado y previsiblemente será inferior.
- La cuantización a 4,25 bpw introduce degradación respecto al modelo original; los benchmarks publicados corresponden a esta versión cuantizada y no al modelo base, por lo que no son directamente comparables con las cifras oficiales del modelo original.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de factualidad ni de calibración.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineación en la información disponible.
- Licencia Apache-2.0, pero el uso queda además sujeto a la licencia del modelo base y a los términos del runtime (tqLLM / llama.cpp-tq3), que deben revisarse por separado antes de un despliegue comercial.
- Un solo slot en tqLLM 3.2.0 (`--np 1`): no apto para servir a múltiples usuarios concurrentes sin desplegar varias instancias.
- El rendimiento reportado procede de una única GPU (RTX 3090) y una única build; la variabilidad entre versiones de runtime no está cuantificada.
- Repositorio con 566 descargas y 1 like: validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YTan2000/Muse-Glimmer-30B-TQ3_4S
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF
- Runtime tqLLM: https://github.com/turbo-tan/tqllm
- Build llama.cpp con soporte TQ3: https://github.com/turbo-tan/llama.cpp-tq3
- Instalador de tqLLM: https://tqllm.com/install.sh
