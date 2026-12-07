# timmyGPT/Ornith-1.5-122B-Basalt

## Resumen

Ornith-1.5-122B-Basalt es un fichero de pesos convertido para Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. No es una publicacion oficial de Ornith ni de Basalt, sino una conversion comunitaria realizada por el usuario timmyGPT a partir del checkpoint NVFP4 original de Ornith (ornith-ai/Ornith-1.5-122B-NVFP4, revision f049036f), cuyo modelo base es ornith-ai/Ornith-1.5-122B.

El modelo es un transformer de tipo mezcla de expertos (MoE) con arquitectura qwen35moe: 48 capas (36 de delta-net con compuertas y 12 de atencion con compuertas), tamano oculto de 3072, 256 expertos enrutados por capa con top-8 mas un experto compartido, y una torre de vision integrada. El fichero es autocontenido: incluye pesos, tokenizador, plantilla de chat, torre de vision y el borrador MTP (multi-token prediction) del propio modelo, todo en un unico archivo de 74,1 GB.

Su relevancia practica esta en que permite ejecutar un modelo de 122B parametros en una sola tarjeta Blackwell, manteniendo en RAM paginada los expertos que no caben en la GPU y calculandolos con la CPU. El contexto maximo es de 262.144 tokens y la licencia es MIT, lo que facilita su uso comercial siempre que se respete la atribucion correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35moe (MoE con capas gated delta-net y gated attention) |
| Parametros totales | 122B (segun nombre del modelo; no disponible el desglose exacto) |
| Parametros activos | top-8 de 256 expertos enrutados por capa mas un experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | hasta 262.144 tokens (por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, experto compartido y cabeza de salida), FP8 (proyecciones de capa), BF16 redondeado a NVFP4 en GPU para el borrador MTP; KV cache en int8 o NVFP4 opcional |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .basalt (fichero unico propietario del motor Basalt); checkpoint origen en NVFP4 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 48 capas, de las cuales 36 son gated delta-net (un mecanismo de estado lineal con compuertas) y 12 son gated attention. El tamano oculto es de 3072 y cada capa dispone de 256 expertos enrutados con activacion top-8, mas un experto compartido siempre activo. Esta combinacion de capas lineales y de atencion busca reducir el coste computacional en contextos largos manteniendo capacidad de modelado.

El fichero incluye una torre de vision y un borrador MTP (multi-token prediction) propio del modelo, que actua como decodificador especulativo: los tokens propuestos se verifican, de modo que la salida final es la del propio modelo. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se ha construido una referencia BF16 para este modelo, por lo que la evaluacion de calidad se limita a la comparacion KL entre ejecutar todos los expertos en GPU frente a mantener 212 de 256 en RAM: en las primeras 8 capas la diferencia es de KL medio 0,0001 con el mismo token top en todas las filas.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Ornith-1.5-122B.
- Procesamiento de vision: el fichero incluye la torre de vision del modelo.
- Decodificacion especulativa mediante el borrador MTP, activada por defecto y con aceptacion de borradores del 62,8% al 74,7% segun el tipo de tarea.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Soporte de API compatible con OpenAI y Anthropic a traves del motor Basalt, lo que facilita la integracion con clientes existentes.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto se pueden procesar informes, expedientes o bases de codigo completas en una sola pasada sin trocear el contenido.
- Asistencia conversacional multi-turno: el modelo mantiene contexto largo y la decodificacion especulativa acelera las respuestas en conversacion (61,3 tok/s medidos), lo que lo hace viable para chat interactivo.
- Generacion de salida estructurada: el modo de salida estructurada alcanza 63,2 tok/s con un 74,0% de aceptacion de borradores, adecuado para extraccion de datos, JSON y pipelines de automatizacion.
- Procesamiento de imagenes: la torre de vision integrada permite tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes.
- Despliegue local con API compatible: al exponer endpoints compatibles con OpenAI y Anthropic, se puede sustituir un proveedor en la nube por una instancia local sin reescribir los clientes.
- Prototipado e investigacion en una sola GPU: permite experimentar con un modelo de 122B en hardware de una sola tarjeta Blackwell, con los expertos excedentes en RAM, reduciendo la barrera de acceso frente a configuraciones multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de velocidad, medidos con `basalt-bench --seed 7` en una RTX PRO 4000 Blackwell (24 GB) a 145 W, con 44 de los 256 expertos de cada capa en la tarjeta y el resto en un Threadripper 7970X de 32 nucleos con 128 GB DDR5:

| Prueba | tok/s | Aceptacion de borradores |
|---|---:|---:|
| Lectura de prompt, 16K tokens | 2.363 | - |
| Decodificacion, conversacion | 61,3 | 74,7% |
| Decodificacion, salida estructurada | 63,2 | 74,0% |
| Decodificacion, prosa | 59,3 | 62,8% |

## Requisitos de hardware

- VRAM: una tarjeta Blackwell (sm_120); en la prueba de referencia se uso una RTX PRO 4000 Blackwell de 24 GB, con 44 de los 256 expertos por capa en la GPU.
- RAM: aproximadamente 56 GiB libres para el pool de expertos en memoria paginada; 64 GB es el minimo y 96 GB la configuracion comoda.
- GPU recomendadas: cualquier GPU Blackwell (sm_120); la prueba documentada usa RTX PRO 4000 Blackwell. No se documenta soporte para generaciones anteriores.
- Cabe en GPU de consumo: solo modelos Blackwell; no hay datos para otras familias.
- Despliegue: exclusivamente mediante el motor Basalt, con builds que incluyan el tier de expertos qwen35moe (PR #1676, con #1373 y #1334). El comando es `bin/basalt serve models/Ornith-1.5-122B-NVFP4.basalt`.
- Latencia y throughput: 2.363 tok/s en lectura de prompt de 16K tokens y entre 59,3 y 63,2 tok/s en decodificacion, segun la prueba citada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE de ~122B, contexto de 262K y licencia MIT) que permitan una comparacion rigurosa de parametros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- No es una publicacion oficial: es una conversion comunitaria de los pesos de Ornith para el motor Basalt, sin el respaldo de los autores originales.
- Requiere una build concreta de Basalt: sin el tier de expertos qwen35moe y sin el arreglo del experto compartido (#1334), el modelo escala dos veces el experto compartido NVFP4 y lee mal los prompts.
- Dependencia de hardware Blackwell: el motor solo soporta GPUs sm_120; no hay soporte documentado para otras generaciones.
- Requisito de RAM elevado: 64 GB minimo y 96 GB recomendado, ademas de una CPU con suficientes nucleos para el pool de expertos.
- Calidad no verificada contra referencia BF16: no existe una referencia BF16 para este modelo, por lo que la fidelidad se evalua solo con diferencias KL en las primeras capas.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre sesgos conocidos ni evaluaciones de alucinacion para este modelo o su base.
- Idiomas soportados: no disponible, lo que impide garantizar un rendimiento multilingue uniforme.
- Licencia MIT: permite uso comercial y modificacion, pero conviene conservar la atribucion y el aviso de licencia original de Ornith.
- Formato propietario: el fichero .basalt no es portable a otros motores como vLLM, llama.cpp u Ollama; queda ligado a Basalt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timmyGPT/Ornith-1.5-122B-Basalt
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Checkpoint NVFP4 original: https://huggingface.co/ornith-ai/Ornith-1.5-122B-NVFP4
- Licencia original: https://huggingface.co/ornith-ai/Ornith-1.5-122B/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- PR del tier de expertos qwen35moe: https://github.com/jesdga95/basalt/pull/1676
- PR relacionado: https://github.com/jesdga95/basalt/pull/1373
- PR con el arreglo del experto compartido: https://github.com/jesdga95/basalt/pull/1334
