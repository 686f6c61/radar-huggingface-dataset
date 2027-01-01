# tensorwire/Laguna-S-2.1-int5k32

## Resumen

Laguna-S-2.1-int5k32 es una cuantizacion a 5 bits del modelo poolside/Laguna-S-2.1, realizada por tensorwire. El modelo original lo desarrolla poolside, un laboratorio de IA con sede en Estados Unidos (etiquetas "maker-usa" y "base-usa"), y esta orientado a generacion de texto, codigo y flujos de agentes. La cuantizacion reduce el formato de pesos del modelo original (BF16) a un formato propio denominado int5k32, con una estructura de bloques similar a Q5_K de llama.cpp, lo que deja el conjunto completo en 81,65 GB.

El paquete contiene 48 archivos safetensors, uno por capa, mas un archivo `skeleton.safetensors` con los tensores que no pertenecen a ninguna capa (embeddings y cabeza de salida). Los pesos lineales, los expertos, el router y la cabeza de salida estan en int5k32 (5,5 bits por peso), mientras que los embeddings, las normalizaciones y el sesgo pequeno del router permanecen en FP16. Es relevante ahora porque permite ejecutar una variante de 5 bits de un modelo grande de codigo y agentes con un motor especializado (Tensorwire), aunque no es compatible con transformers ni vLLM.

La ficha cubre unicamente los datos disponibles en la informacion proporcionada; no se dispone de especificaciones del modelo original (parametros totales, contexto, idiomas) ni de resultados de benchmarks para esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de expertos (MoE) segun la estructura de archivos (48 capas, expertos y router); arquitectura exacta no disponible |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; no se infiere a partir del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int5k32 (5 bits por peso, 5,5 bits efectivos con escalas y minimos por bloque) y FP16 para embeddings, normas y sesgo del router |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (48 archivos por capa mas skeleton.safetensors), layout propio de Tensorwire; no es GGUF |

## Arquitectura y entrenamiento

El modelo base es poolside/Laguna-S-2.1 (revision `0f573140834b11cfac0c2af97a101a7a69a13e22`). La cuantizacion conserva la estructura de 48 capas del original y aplica int5k32 a las capas lineales, los expertos, el router y la cabeza de salida. El formato int5k32 divide cada fila de una matriz de pesos en grupos de 256 pesos y cada grupo en 8 bloques de 32; cada peso es un entero de 5 bits, cada bloque tiene una escala y un minimo de 6 bits, y cada grupo dos factores FP16 para ambos. El resultado son 5,5 bits por peso. La estructura de bloques coincide con Q5_K de llama.cpp, pero el orden de bytes es propio de Tensorwire.

No se dispone de informacion sobre los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas del base. La cuantizacion tambien convierte a FP16 los tensores que estaban en BF16, lo que provoca perdida de bits en valores muy pequenos. Los tensores cuantizados suman 36.528 en int5k32 (80,61 GB) y 241 en FP16 (0,62 GB), para un total de 81,65 GB.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline text-generation, etiqueta conversational).
- Generacion de codigo (etiqueta code).
- Flujos de agentes (etiqueta agent).
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas figura como no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de codigo en produccion: el modelo esta etiquetado para codigo y agentes; puede integrarse en pipelines de generacion y revision de codigo siempre que el entorno de ejecucion use el motor Tensorwire en lugar de transformers o vLLM.
- Asistentes de programacion en local: al ocupar 81,65 GB, puede desplegarse en un servidor con GPU de gama alta para autocompletado y explicacion de codigo en un entorno controlado.
- Agentes autonomos de desarrollo: la etiqueta agent sugiere uso en tareas multi-paso; para ello habria que verificar en el modelo base el soporte de tool calling, no documentado en esta ficha.
- Evaluacion comparativa de cuantizaciones: sirve para medir la degradacion de calidad de int5k32 frente a los pesos BF16 originales en tareas de codigo y texto.
- Despliegue en entornos con requisitos de memoria reducidos frente al modelo original: la cuantizacion a 5,5 bits por peso reduce el espacio de almacenamiento respecto a BF16, aunque el ahorro exacto depende del tamano del original, no disponible.
- Investigacion sobre formatos de cuantizacion: el layout int5k32 con grupos de 256 y bloques de 32 permite estudiar el impacto de escalas y minimos de 6 bits en la precision de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones del modelo original pertenecen a los pesos originales en el software del creador y no a esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el conjunto de pesos ocupa 81,65 GB en disco, por lo que la inferencia requiere al menos esa cantidad de memoria mas el overhead del motor y la cache KV (tamano de contexto no disponible).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el volumen de pesos, se necesitarian GPU de gama alta con 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: improbable con una sola GPU de consumo (24 GB o menos) dado el tamano del conjunto; no se dispone de datos de offloading.
- Opciones de despliegue: unicamente el motor Tensorwire a partir de la version posterior a la 1.0.3 (la 1.0.3 y anteriores no cargan este conjunto). No es compatible con llama.cpp (no es GGUF), ni con transformers ni vLLM (el layout no se puede cargar como modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Laguna-S-2.1-int5k32 (este) | No disponible | No disponible | int5k32 (5,5 bits) y FP16 | OpenMDW-1.1 | Solo motor Tensorwire |
| poolside/Laguna-S-2.1 (original) | No disponible | No disponible | BF16 | OpenMDW-1.1 | transformers, vLLM y software del creador |
| Otros modelos comparables | No disponible | No disponible | - | - | - |

No se dispone de datos de rendimiento ni de especificaciones del modelo original para realizar una comparativa numerica con alternativas.

## Limitaciones y advertencias

- Los pesos de 5 bits son proximos a los originales pero no iguales; las respuestas pueden diferir de las del modelo base.
- Los tensores convertidos de BF16 a FP16 pierden bits en valores muy pequenos.
- El `config.json` hace referencia a archivos Python del repositorio original que no estan incluidos; el motor Tensorwire no los usa, pero otras herramientas podrian fallar.
- No se puede cargar con transformers ni vLLM; requiere el motor Tensorwire en una version posterior a la 1.0.3.
- Los resultados de benchmarks del modelo original no son aplicables a esta cuantizacion.
- Las limitaciones, riesgos y recomendaciones de uso de la model card original tambien aplican; no se detallan en la informacion disponible.
- La cuantizacion es trabajo de Tensorwire y no ha sido revisada por poolside.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Restricciones de licencia: OpenMDW-1.1, la misma que el original; no se detallan condiciones en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/Laguna-S-2.1-int5k32
- Modelo base: https://huggingface.co/poolside/Laguna-S-2.1
