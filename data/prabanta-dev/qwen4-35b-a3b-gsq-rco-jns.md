# prabanta-dev/Qwen4-35B-A3B-GSQ-RCO-JNS

## Resumen

Qwen4-35B-A3B-GSQ-RCO-JNS es una conversión al formato JNS del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Cloud (Qwen). La conversión la firma el usuario prabanta-dev y parte de la cuantización IQ3_XXS realizada por ISTA-DASLab mediante las técnicas GSQ y RCO. El resultado es un artefacto pensado exclusivamente para Janas-LLM, un motor de inferencia escrito en C que permite ejecutar el modelo en CPU, GPU (Vulkan y Metal) y NPU de Intel.

El interés de esta ficha reside en su enfoque: demuestra que un MoE de 35.000 millones de parámetros con 3.000 millones activos puede correr en un portátil de gama alta (Core Ultra 9 185H con 32 GB de DDR5) a velocidades cercanas a las de una cuantización Q4_K_M pero ocupando menos de la mitad de memoria para los expertos (13,8 GB). La conversión preserva los tensores en el tipo elegido por GSQ-RCO, salvo las claves y valores de la atención dispersa, que pasan de BF16 a Q8_0, e incluye un bloque de predicción multi-token (MTP) propio para acelerar la decodificación.

La licencia es Apache 2.0, heredada de los pesos originales de Alibaba Cloud, aunque el formato JNS y el motor Janas-LLM tienen su propio régimen (GPL-3.0-or-later para el motor, no para los archivos convertidos). El repositorio tiene 37,3 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención dispersa y bloque de predicción multi-token (MTP) |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (expertos), Q8_0 (claves y valores de atención), Q4_K (bloque MTP) |
| Idiomas soportados | no disponible (la model card cita pruebas en C e italiano, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 (pesos); motor Janas-LLM bajo GPL-3.0-or-later |
| Formato de pesos | JNS (formato propio de Janas-LLM); origen GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos en el que solo se activan 3.000 millones de parámetros por token, lo que reduce el coste computacional manteniendo una capacidad total de 35.000 millones. Incorpora atención dispersa (sparse attention), cuyas claves y valores en el GGUF original están en BF16 y en esta conversión se reescriben como Q8_0. Además, el build incluye un bloque de predicción multi-token (MTP) en Q4_K que actúa como decodificador especulativo, generando borradores que luego se verifican, lo que eleva el throughput de respuesta de 20,3 a 27,6 tokens/s en modo greedy.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card de esta conversión no los detalla. Las técnicas de cuantización aplicadas son GSQ (paper arXiv:2604.18556) y RCO (paper arXiv:2605.00649), desarrolladas por ISTA-DASLab, que permiten comprimir los expertos a IQ3_XXS con una fidelidad declarada alta: el token más probable coincide con el Q8_0 de llama.cpp en 445 y 467 de 512 posiciones en dos textos de código C, y en 387 y 396 de 512 en dos textos de prosa italiana.

## Capacidades

- Generación de texto en modo conversacional y de continuación de prosa.
- Razonamiento y código: las pruebas de fidelidad de la model card se hacen sobre textos de C, lo que sugiere buen comportamiento en lenguajes de programación.
- Decodificación especulativa mediante bloque MTP integrado, que acelera la inferencia sin cambiar el resultado greedy.
- Inferencia en CPU, GPU (Vulkan y Metal en Apple Silicon) y NPU de Intel, con un sintonizador que selecciona el backend más rápido.
- Ejecución local orientada a privacidad, sin dependencia de servicios en la nube.
- Soporte multilingüe: no declarado explícitamente; la model card solo menciona pruebas en italiano y en C.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y completar código en C y otros lenguajes directamente en el portátil del desarrollador, sin enviar el código a un servicio externo, gracias a su naturaleza MoE de 3B activos y a su ejecución en CPU con Janas-LLM.
- Chat privado con documentos sensibles: al correr íntegramente en local (CPU, GPU o NPU), permite conversar sobre material confidencial (informes médicos, contratos, código propietario) sin salir del equipo, con 13,8 GB de expertos en memoria.
- Prototipado rápido en equipos sin GPU dedicada: un portátil con Core Ultra 9 185H y 32 GB de RAM puede servir un prompt a 88,3 tokens/s y una respuesta a 20,3-27,6 tokens/s, suficiente para iterar en el diseño de prompts y flujos conversacionales.
- Evaluación de cuantizaciones agresivas: investigadores pueden comparar la fidelidad de IQ3_XXS frente a Q8_0 con las métricas de coincidencia de token más probable que reporta la model card (445/512 y 467/512 en C; 387/512 y 396/512 en italiano).
- Despliegue en entornos con restricciones de red: al no requerir conexión, encaja en instalaciones aisladas (laboratorios, plantas industriales, administraciones) donde no se permite tráfico saliente.
- Experimentación con decodificación especulativa: el bloque MTP incluido permite medir el impacto del draft especulativo en latencia y throughput sin modificar el modelo base.
- Educación e investigación en sistemas de inferencia: sirve como banco de pruebas para estudiar el equilibrio entre memoria, velocidad y calidad en modelos MoE cuantizados a 3 bits.

## Benchmarks y rendimiento

La model card no presenta resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos publicados son métricas de fidelidad de cuantización y de velocidad en CPU, comparadas con el Q8_0 de llama.cpp:

| Métrica (CPU, 512 tokens) | GSQ-RCO IQ3_XXS | Janas Q4_K_M |
|---|---:|---:|
| C, texto 1: posiciones con coincidencia de token más probable | 445/512 | 480/512 |
| C, texto 2: posiciones con coincidencia de token más probable | 467/512 | no disponible |
| Italiano, texto 1: posiciones con coincidencia | 387/512 | 428/512 |
| Italiano, texto 2: posiciones con coincidencia | 396/512 | no disponible |
| Prompt (tokens/s) | 88,3 | no disponible |
| Respuesta (tokens/s) | 20,3 | no disponible |
| Respuesta con drafts MTP, greedy / muestreado (tokens/s) | 27,6 / 26,1 | no disponible |
| Memoria de expertos | 13,8 GB | no disponible |
| Tamaño de archivo | 36,8 GB (21,8 GB de tabla n-gram) | 32,9 GB |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible. Los benchmarks propios de GSQ-RCO frente al modelo BF16 están en la página del repositorio de ISTA-DASLab.

## Requisitos de hardware

- VRAM/RAM estimada: los expertos ocupan 13,8 GB; el archivo completo pesa 36,8 GB, de los cuales 21,8 GB corresponden a la tabla n-gram. Se recomienda un mínimo de 32 GB de RAM para ejecución en CPU con margen.
- Configuración de referencia validada: Intel Core Ultra 9 185H con 32 GB de DDR5-5600, Linux, sin GPU dedicada.
- GPU: compatible con Vulkan (GPU discretas e integradas) y Metal (Apple Silicon). No se especifican modelos concretos de GPU en la información disponible.
- NPU: soporte para la NPU de Intel.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; el tamaño de 36,8 GB excede la VRAM de la mayoría de GPU de consumo, por lo que la ejecución en CPU o el uso de memoria unificada (Apple Silicon) resulta más realista.
- Opciones de despliegue: Janas-LLM (motor propio, Linux/Windows/macOS) y la aplicación Brebus, que integra Janas. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato JNS es exclusivo de Janas-LLM.
- Latencia y throughput: prompt a 88,3 tokens/s y respuesta a 20,3 tokens/s (27,6 con drafts MTP en greedy, 26,1 en muestreo) en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-JNS (este) | 35B / 3B | no disponible | JNS / Janas-LLM | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35B / 3B | no disponible | GGUF / llama.cpp | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (original, Alibaba Cloud) | 35B / 3B | no disponible | safetensors / transformers | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-JNS (Janas Q4_K_M) | 35B / 3B | no disponible | JNS / Janas-LLM | Apache 2.0 | Hugging Face |

La comparación se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de tarea que permitan confrontarlo con arquitecturas distintas. La diferencia clave entre ellas es el formato y el motor de inferencia: el GGUF de ISTA-DASLab es portable a llama.cpp, mientras que el JNS solo se ejecuta en Janas-LLM. La variante Q4_K_M de Janas ocupa 32,9 GB y muestra mayor fidelidad (480/512 y 428/512) a costa de más memoria.

## Limitaciones y advertencias

- Formato propietario: los archivos JNS solo los lee Janas-LLM; no son compatibles con llama.cpp, vLLM, Ollama, TGI ni transformers, lo que limita la portabilidad y la integración en stacks existentes.
- Fidelidad de cuantización reducida: la coincidencia de token más probable frente a Q8_0 cae al 75-91 % según el texto (387/512 en el peor caso en italiano), lo que puede degradar tareas sensibles a la precisión.
- Idiomas no declarados: la model card no especifica una lista de idiomas soportados; las pruebas solo cubren C e italiano, por lo que el rendimiento en castellano no está verificado.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que impide planificar casos de uso con documentos largos.
- Sin benchmarks de tarea: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que la calidad real del modelo en tareas estándar no está cuantificada.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia: los pesos son Apache 2.0, pero el motor Janas-LLM es GPL-3.0-or-later; el repositorio no está respaldado por Alibaba Cloud ni por ISTA-DASLab.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el ecosistema de usuarios y el soporte son inexistentes.
- Tamaño en disco elevado: 36,8 GB, de los cuales 21,8 GB son la tabla n-gram, lo que puede ser problemático en equipos con almacenamiento limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/Qwen4-35B-A3B-GSQ-RCO-JNS
- Modelo base (GGUF de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0 del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante Q4_K_M de Janas: https://huggingface.co/prabanta-dev/Qwen4-35B-A3B-JNS
- Motor Janas-LLM (GitHub): https://github.com/prabanta-dev/janas
- Releases de Janas-LLM: https://github.com/prabanta-dev/janas/releases/latest
- Aplicación Brebus: https://github.com/prabanta-dev/brebus/releases/latest
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
