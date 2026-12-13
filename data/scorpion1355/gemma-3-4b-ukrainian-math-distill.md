# Scorpion1355/gemma-3-4b-ukrainian-math-distill

## Resumen

El modelo `Scorpion1355/gemma-3-4b-ukrainian-math-distill` es un adaptador LoRA (PEFT) construido sobre `google/gemma-3-4b-it` y especializado en la resolución de problemas de matematicas con enunciado en ucraniano. Lo desarrolla el usuario Scorpion1355 en el marco de la asignatura UCU Artificial Intelligence 2026 (Homework 4), y su proposito es demostrar una estrategia de destilacion de un profesor mas grande (Qwen3-4B) hacia un adaptador pequeno capaz de generar programas de calculadora verificables.

El adaptador no contiene pesos completos: el repositorio ocupa 0,1 GB y solo incluye `adapter_config.json` y `adapter_model.safetensors`, que deben combinarse con el modelo base de Google. La innovacion principal es el uso de un pipeline de dos pasadas (generacion de expresion + ejecucion en una calculadora restringida, con fallback a razonamiento directo) que alcanza 300/306 aciertos exactos en el split de validacion local del curso.

Es relevante como ejemplo reproducible de fine-tuning con LoRA sobre un modelo pequeno de 4B parametros, cuantizacion 4-bit NF4 y un esquema de entrenamiento por fases con datos verificados por ejecucion. No es un modelo de proposito general ni un checkpoint independiente: es un artefacto educativo ligado a un cuaderno concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base); el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Gemma 3 4B IT; no especificada en la model card) |
| Tipos de cuantizacion | Base cuantizada a 4-bit NF4 con computo BF16 durante el entrenamiento; no se especifican formatos de inferencia |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only de 4B parametros de la familia Gemma 3 de Google. El entrenamiento se realizo con LoRA de rango 16, alpha 32 y dropout 0,05, sobre una base cuantizada a 4-bit NF4 con computo en BF16, y con acumulacion de 16 lotes de un solo ejemplo por actualizacion. Se distinguen tres fases: un SFT inicial con 488 programas de calculadora generados por un profesor Qwen3-4B y verificados contra las respuestas, 488 soluciones aportadas y 126 objetivos solo-respuesta (69 actualizaciones a learning rate 1e-4); un "Candidate B" que continua sobre los problemas reales del split fit durante 64 actualizaciones a 2e-5; y "B-distill", que parte de Candidate B y entrena 80 actualizaciones con AdamW a 8e-6, cuatro pasos de warmup y decaimiento coseno.

El conjunto de entrenamiento de B-distill consta de 1.280 muestras: 1.013 programas verificados, 31 correcciones muestreadas cuatro veces cada una, 23 correcciones para problemas resueltos previamente por fallback y 120 ejemplos de razonamiento. Las correcciones provienen de alternativas generadas por el modelo y validadas ejecutandolas y comparando el resultado con la etiqueta del split fit. El split fijo del curso contiene 1.102 problemas de fit, 118 de desarrollo y 306 de validacion; solo se usaron los de fit y no se anadieron problemas sinteticos. La innovacion tecnica destacable es el uso de una calculadora acotada como verificador en tiempo de inferencia: el modelo genera una expresion, se ejecuta en un evaluador restringido y, si falla, el mismo adaptador produce una respuesta de razonamiento.

## Capacidades

- Generacion de expresiones aritmeticas y programas de calculadora para problemas de enunciado en ucraniano.
- Razonamiento matematico de un solo paso con fallback cuando la ruta de calculadora falla.
- Generacion de texto en ucraniano (unico idioma declarado).
- Soporte de tool calling implicito mediante el pipeline de calculadora restringida descrito en la model card.
- Capacidad de producir objetivos "solo respuesta" ademas de soluciones paso a paso.
- No se documentan capacidades de vision, audio, agentes multi-paso ni modo thinking explicito.

## Casos de uso

- Evaluacion academica de pipelines de matematicas: el adaptador sirve como referencia reproducible para comparar estrategias de destilacion y verificacion por ejecucion en un split fijo de 306 problemas.
- Generacion de expresiones verificables: en un sistema de resolucion de problemas, el modelo propone una expresion aritmetica que se ejecuta en un evaluador restringido antes de devolver la respuesta al usuario, reduciendo errores de calculo.
- Investigacion en destilacion de profesores: permite estudiar como un profesor Qwen3-4B transfiere conocimiento a un adaptador LoRA de rango 16 sobre un modelo base de 4B, con datos filtrados por verificacion.
- Prototipado de asistentes educativos en ucraniano: con el pipeline de calculadora y fallback, puede integrarse en un tutor que muestre el programa generado y su resultado para problemas de primaria y secundaria.
- Reproduccion de experimentos docentes: el cuaderno `homework4.ipynb` y las variables `HW4_MODE=smoke` y `HW4_MODE=validation` permiten replicar el entrenamiento y la evaluacion en un entorno con transformers 4.57.1 y PEFT 0.18.0.
- Base para adaptadores especializados: al ser un adaptador PEFT, puede combinarse con otros adaptadores del mismo cuaderno para comparar estrategias antes de desplegar un modelo final.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Exact match en validacion local | 300/306 (98,04%) | Pipeline calculadora + fallback de razonamiento, decodificacion greedy, normalizacion de respuesta |
| Split de validacion | 306 problemas | Split fijo del curso, reutilizado durante el desarrollo |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. La cifra de 98,04% corresponde a un split local reutilizado durante el desarrollo y no debe interpretarse como rendimiento en un conjunto de test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros y la model card menciona una GPU CUDA con soporte BF16 para el entorno probado.
- GPU recomendadas: no especificadas; se requiere una GPU CUDA capaz de BF16.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 4B, pero no se confirma en la informacion disponible.
- Opciones de despliegue: el adaptador se carga con transformers 4.57.1 y PEFT 0.18.0; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-ukrainian-math-distill (este) | 4B base + LoRA | no disponible | 300/306 en validacion local (pipeline) | Gemma | Adaptador PEFT |
| google/gemma-3-4b-it | 4B | no disponible en la informacion | no disponible | Gemma | Pesos completos en HF |
| Qwen3-4B (profesor) | 4B | no disponible en la informacion | no disponible | no disponible en la informacion | Pesos completos en HF |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- El adaptador puede elegir operaciones incorrectas o producir formatos numericos erroneos; las expresiones generadas deben tratarse como entrada no confiable y ejecutarse solo en el evaluador restringido del cuaderno.
- El 98,04% de exact match se obtuvo en un split reutilizado durante el desarrollo, por lo que puede estar sobreajustado a esa particion.
- Solo soporta ucraniano; no se declaran capacidades multilingues.
- Es un adaptador LoRA, no un modelo autonomo: requiere el modelo base `google/gemma-3-4b-it` en la revision `093f9f388b31de276ce2de164bdc2081324b9767`.
- La licencia Gemma impone restricciones de uso y distribucion (seccion 3.2 de los Terminos de Uso y Politica de Uso Prohibido), que deben acompanar cualquier redistribucion.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Scorpion1355/gemma-3-4b-ukrainian-math-distill
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de uso de Gemma: https://gemma.ai/resources/prohibited_use_policy/
- Politica de uso prohibido: https://gemma.ai/resources/prohibited_use_policy/
