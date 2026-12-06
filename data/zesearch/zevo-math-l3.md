# Zesearch/Zevo-Math-L3

## Resumen

Zevo-Math-L3 es un modelo de lenguaje especializado en matematicas desarrollado por Zesearch mediante un proceso que el autor denomina "evolucion autonoma de modelos" en nivel de autonomia L3. En este paradigma, el sistema Zevo selecciona de forma automatica los datos de entrenamiento, el metodo y los detalles de ejecucion, partiendo de un modelo base especificado por el usuario, en este caso Qwen/Qwen2.5-Math-7B. El resultado es un ajuste fino completo (no un adaptador) publicado con pesos integros.

Arquitectonicamente hereda la estructura transformer decoder-only de Qwen2.5, con 7.615.616.512 parametros totales (aproximadamente 7,6 mil millones), lo que lo situa en la categoria de modelos de 7B. El checkpoint liberado corresponde a la iteracion 15 de la ejecucion, seleccionada por validacion, y el metodo de entrenamiento de la etapa seleccionada fue GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo orientada a mejorar el razonamiento.

Su relevancia actual es doble: por un lado, ofrece un punto de comparacion empirico sobre hasta donde llega el ajuste fino con RL sobre una base ya especializada en matematicas; por otro, documenta de forma publica el journal de entrenamiento y el historial de la ejecucion, lo que lo convierte en un caso de estudio sobre pipelines de evolucion autonoma de modelos. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, aptos para cuantizacion posterior) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Math-7B, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parametros. Sobre esa base, Zevo aplico un ajuste fino completo cuya etapa seleccionada utilizo GRPO, un algoritmo de optimizacion de politica que estima ventajas relativas dentro de grupos de respuestas generadas, evitando la necesidad de un modelo critico separado. El proceso de evolucion autonoma selecciono datos, metodo y detalles de ejecucion; el checkpoint publicado es el mejor por validacion de la iteracion 15, no necesariamente el ultimo entrenado.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas previas de SFT o DPO antes del GRPO. Tampoco especifica innovaciones de inferencia como decodificacion especulativa o atencion lineal. Los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint, lo que reduce el riesgo de sobreajuste a la metrica de test.

## Capacidades

- Generacion de texto y razonamiento matematico: resolucion de problemas aritmeticos, algebraicos y de competicion, con especial rendimiento en GSM8K (91,36 %) y MATH500 (75,60 %).
- Razonamiento multi-paso: el entrenamiento con GRPO esta orientado a cadenas de razonamiento extensas.
- Conversacion: la model card incluye ejemplo con `apply_chat_template` y formato de mensajes system/user, por lo que soporta dialogos multi-turno.
- Generacion de codigo y matematicas aplicadas: capacidad heredada de la base Qwen2.5, aunque no se reportan benchmarks de codigo.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso autonomo: no documentado especificamente.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: no se declaran modos de pensamiento explicitos ni vision o audio.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver paso a paso problemas de nivel escolar y preuniversitario, con buen rendimiento en GSM8K y MATH500, adecuado para asistentes educativos en ingles.
- Generacion de problemas y soluciones para bancos de ejercicios: util para crear datasets sinteticos de entrenamiento o evaluacion matematica, dado su dominio especializado.
- Verificacion de razonamientos matematicos: puede emplearse como segundo modelo en pipelines de validacion de respuestas de otros sistemas, comprobando pasos intermedios.
- Investigacion sobre RL aplicado a LLM: sirve como referencia reproducible para estudiar el efecto de GRPO sobre una base ya especializada, con journal de ejecucion publico.
- Prototipado de asistentes de calculo en entornos de desarrollo: integrable via transformers o text-generation-inference para consultas aritmeticas y algebraicas dentro de herramientas internas.
- Evaluacion comparativa de metodos de evolucion autonoma: util como baseline en estudios sobre seleccion automatica de datos y metodos de entrenamiento.
- Generacion de explicaciones matematicas para documentacion tecnica: redaccion de derivaciones y ejemplos numericos en ingles para manuales o materiales formativos.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; validacion y test usan conjuntos distintos y no son intercambiables):

| Benchmark | Score (%) |
|---|---:|
| val-omni | 23,50 |
| val-hendrycks | 86,86 |
| gsm8k | 91,36 |
| math500 | 75,60 |
| minerva | 32,72 |
| olympiad | 40,74 |
| aime2426 | 11,11 |
| amc23 | 55,00 |

| Metrica agregada | Score (%) |
|---|---:|
| Media suite validacion | 55,18 |
| Media suite test | 51,09 |
| Baseline inicial test (comparacion del paper) | 31,05 |
| Human Ref. test (comparacion del paper) | 49,88 |

La comparacion con baseline y Human Ref. sigue las tablas del paper citado por el autor; las baselines se promedian entre evaluaciones de referencia y pueden implicar modelos base distintos. No se dispone de comparativas directas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB de pesos; en 4 bits, aproximadamente 4-5 GB, aunque estos valores son estimaciones y no estan confirmados por el autor.
- GPU recomendadas: A100 (40/80 GB), H100 para despliegue en produccion; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion, en GPUs de 8-12 GB como RTX 3060/4070, siempre que el contexto no sea muy largo.
- Opciones de despliegue: transformers (ejemplo oficial), text-generation-inference (etiqueta `text-generation-inference`), vLLM y llama.cpp/Ollama tras conversion a GGUF (no se proporcionan pesos GGUF oficiales).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Math-L3 | 7,6B | No disponible | Matematicas, GRPO sobre Qwen2.5-Math-7B | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B (base) | 7,6B | No disponible en esta ficha | Matematicas, SFT + RL | Apache 2.0 (segun base) | Hugging Face |
| Modelos matematicos de 7B de otros laboratorios | ~7B | Variable | Matematicas | Variable | Hugging Face |

La comparacion cuantitativa directa con alternativas no esta disponible en la informacion proporcionada; los unicos datos comparativos son las baselines del paper citado por el autor (media test 31,05 % y Human Ref. 49,88 % frente al 51,09 % del modelo).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo en ingles y en dominio matematico, puede presentar sesgos linguisticos y de dominio.
- Riesgo de alucinacion: la model card advierte explicitamente que las salidas pueden ser incorrectas o sesgadas y que las puntuaciones no garantizan fiabilidad en entradas arbitrarias.
- Limitaciones de contexto e idioma: solo se declara ingles; la longitud de contexto no se especifica en la informacion disponible.
- Rendimiento desigual: los resultados en benchmarks de competicion son bajos (AIME 11,11 %, Minerva 32,72 %), por lo que no es adecuado para matemticas de alto nivel sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a la licencia y terminos del modelo base; conviene verificar la procedencia de los datos de entrenamiento.
- Caveat de produccion: es un modelo de investigacion sobre evolucion autonoma; no se documentan garantias de estabilidad, soporte ni actualizaciones.
- El checkpoint es una iteracion seleccionada por validacion (iteracion 15), no necesariamente la mejor en test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Math-L3
- Ejecucion publica (journal de entrenamiento): https://console.zevoai.dev/runs/b53669b5-9936-4055-bf10-c970a2505b37?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Zevo Math: https://huggingface.co/collections/Zesearch/zevo-math-6b14a9ed5aa894b8be7969f6
- Modelo base Qwen2.5-Math-7B: https://huggingface.co/Qwen/Qwen2.5-Math-7B
