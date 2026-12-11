# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4

## Resumen
Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo microsoft/Phi-4-reasoning-plus, publicada por Xylolabs, optimizada especificamente para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix. No se trata de un modelo nuevo, sino de una redistribucion de los pesos originales en formatos de coma flotante por bloques (block floating point) compatibles con la pila de software tt-metal y ttnn, lo que permite desplegar el modelo en hardware de Tenstorrent sin necesidad de conversion adicional.

El modelo base Phi-4-reasoning-plus es un transformer denso de aproximadamente 14.660 millones de parametros, disenado por Microsoft para tareas de razonamiento complejo y con un modo de "thinking" que emite un bloque de razonamiento antes de la respuesta final. Esta version cuantizada mantiene la licencia MIT del original y reduce el peso del repositorio a unos 11 GB empaquetados, frente a los aproximadamente 29 GB que ocuparian los pesos en bf16.

La relevancia de esta ficha radica en que documenta una ruta de despliegue alternativa para Phi-4-reasoning-plus fuera del ecosistema GPU convencional, orientada a hardware de inferencia especializado. La cuantizacion emplea bfloat4_b en las capas MLP y bfloat8_b en la atencion, manteniendo el resto en bf16, con una divergencia media de KL de 0,021 respecto al modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-reasoning-plus) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); formatos BFP4 y BFP4 empaquetado en tiles Tensix |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp4-packed/ con tiles Tensix) |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer denso de tipo decoder-only con aproximadamente 14.660 millones de parametros, desarrollado por Microsoft como parte de la familia Phi-4 orientada a razonamiento. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento con la herramienta tensix-bfp-gptq de Xylolabs, que convierte los pesos a formatos de coma flotante por bloques propios de Tensix. En concreto, las capas MLP se almacenan en bfloat4_b, las capas de atencion en bfloat8_b y el resto de tensores permanece en bf16.

La carpeta bfp4/ contiene los pesos en formato de rejilla, mientras que bfp4-packed/ almacena los mismos valores como bytes de tile Tensix, cargables con tensix-runner (commit 1cd8d64 o posterior). Segun la model card, ambos conjuntos son identicos tensor a tensor salvo el signo del cero (-0,0 se carga como +0,0), por lo que las metricas de precision de bfp4/ aplican tambien a la version empaquetada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada.

## Capacidades
- Generacion de texto con modo de razonamiento: el modelo emite un bloque de pensamiento (etiquetas think) antes de la respuesta final, segun indica la model card.
- Razonamiento multi-paso y resolucion de problemas complejos, herencia del modelo base Phi-4-reasoning-plus.
- Generacion de codigo y matematicas, capacidades propias de la familia Phi-4 (no verificadas con benchmarks en esta ficha).
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Inferencia en hardware Tenstorrent Tensix mediante ttnn y tt-metal.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso
- Despliegue en aceleradores Tenstorrent: el caso principal de esta publicacion es ejecutar Phi-4-reasoning-plus en NPUs Tensix usando ttnn, lo que permite aprovechar hardware alternativo a GPU en entornos de inferencia con restricciones de suministro o de eficiencia energetica.
- Razonamiento asistido en entornos con hardware especializado: al conservar el modo de pensamiento del modelo base, puede emplearse para tareas de analisis y resolucion de problemas donde se requiera una cadena de razonamiento explicita, ejecutandose sobre Tensix.
- Generacion de codigo en pipelines internos: el modelo puede integrarse en flujos de generacion y revision de codigo, siempre que el entorno de ejecucion disponga de NPUs Tensix o de una GPU capaz de cargar los pesos cuantizados.
- Prototipado de investigacion en cuantizacion: la publicacion incluye scripts de empaquetado (pack_tensix.py) y verificacion (verify_grid.py), utiles para estudiar el impacto de BFP4/BFP8 en la calidad de un modelo de razonamiento de 14B.
- Evaluacion comparativa de precision: la metrica de KL (0,021 respecto a BF16) permite usar esta version como referencia para medir la degradacion de otros esquemas de cuantizacion sobre el mismo modelo base.
- Chatbot de dominio tecnico en ingles: dado su soporte de plantilla de chat y su ventana de contexto (no especificada), puede emplearse en asistentes conversacionales en ingles desplegados sobre infraestructura Tenstorrent.
- Educacion y divulgacion: sirve como ejemplo practico de flujo completo de cuantizacion y empaquetado para hardware no convencional, con codigo y verificacion incluidos.

## Benchmarks y rendimiento
La model card solo reporta una metrica de fidelidad de cuantizacion, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Divergencia KL media respecto a BF16 (bfp4/) | 0,0211821047483 |
| Cobertura de la KL | 14.528 posiciones de una referencia de 16 secuencias en ingles/coreano |
| Tamano empaquetado (bfp4/) | 11,03 GB |
| Tamano empaquetado (bfp4-packed/) | 11,04 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no aplica directamente; el modelo esta pensado para NPUs Tenstorrent Tensix, no para GPU. El repositorio ocupa 39,3 GB, pero la carpeta bfp4/ empaquetada pesa unos 11 GB.
- GPU recomendadas: no especificadas para esta version. La carga en transformers con device_map="auto" requiere memoria suficiente para los pesos en el formato de la carpeta (los tensores se cargan como bf16 en el ejemplo de la model card).
- Cabe en GPU de consumo: no confirmado; el modelo base de 14B en bf16 requiere del orden de 28-30 GB, lo que excede la mayoria de GPU de consumo, aunque la version cuantizada podria reducir ese requisito (no verificado).
- Opciones de despliegue: transformers (carga de la carpeta bfp4/), ttnn/tt-metal sobre Tensix, tensix-runner (para bfp4-packed/). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 (este) | 14,66B | no disponible | MIT | Tenstorrent Tensix | Cuantizado BFP4/BFP8, KL 0,021 vs BF16 |
| microsoft/Phi-4-reasoning-plus | 14,66B | no disponible | MIT | GPU | Modelo base en bf16, referencia de calidad |
| Otros modelos de razonamiento de ~14B | no disponible | no disponible | no disponible | GPU | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento en tareas con alternativas concretas.

## Limitaciones y advertencias
- Solo soporta ingles segun la etiqueta de idioma del repositorio; el uso en castellano no esta garantizado.
- La cuantizacion introduce degradacion: la KL media de 0,021 frente a BF16 implica divergencias en la distribucion de salida, que pueden afectar a tareas sensibles a la precision.
- El modo de razonamiento genera bloques de pensamiento que consumen tokens y aumentan la latencia; hay que presupuestar max_new_tokens en consecuencia (el ejemplo usa 4096).
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE con los cambios realizados.
- Los scripts pack_tensix.py y verify_grid.py estan bajo Apache 2.0 (CODE_LICENSE), distinta de la licencia del modelo.
- El despliegue esta orientado a hardware Tenstorrent; no se documenta soporte para vLLM, llama.cpp u otros motores habituales.
- No se dispone de informacion sobre sesgos especificos, longitud de contexto ni datos de entrenamiento en la informacion proporcionada.
- La fecha de creacion del repositorio (2026-11-13) y las actualizaciones indicadas deben verificarse en la pagina original antes de usarlo en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
