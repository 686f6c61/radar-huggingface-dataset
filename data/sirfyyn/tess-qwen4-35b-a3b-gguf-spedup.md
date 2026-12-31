# sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp

## Resumen

Tess v2 Qwen4-35B-A3B GGUF SpedUp es una cuantización en formato GGUF, optimizada para velocidad, del modelo post-entrenado Swift-Qwen4-35B-A3B (ukisai, Apache-2.0), a su vez derivado de Qwen4-35B-A3B. La publica el usuario sirfyyn y está pensada para ejecutarse en una única GPU de consumo de 32, 24 o 16 GB mediante el motor FLE (Fast Local Experts), aunque los ficheros GGUF son compatibles con llama.cpp. El modelo es de arquitectura MoE con 35.896.231.808 parámetros totales y un subconjunto activo de 3B (según la nomenclatura A3B), con capacidades de visión (pipeline image-text-to-text) y decodificación especulativa mediante cabezas MTP.

El autor ha aplicado un LoRA adicional sobre atención, atención lineal y experto compartido, entrenado con trayectorias de agentes y herramientas puntuadas por un juez, conversaciones en alemán y respuestas de DeepSeek-V4.1-Flash (MIT), todo plegado en los pesos. La cuantización se ha realizado con imatrix y tipos de tensor elegidos por tamaño según mediciones de divergencia KL, con redondeo aprendido para los ficheros de 32 y 24 GB.

La relevancia actual radica en que demuestra que un MoE de 35B puede servir en tarjetas de gama alta de consumo con velocidades de decodificación declaradas de hasta 591 tok/s (fichero rápido en 32 GB) y 388 tok/s en el fichero preciso de 32 GB, manteniendo una divergencia KL de 0,0129 frente a su modelo fuente, muy inferior a la de cuantizaciones comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención lineal y decodificación especulativa (MTP v3) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (por nomenclatura A3B; no se detalla el número exacto) |
| Longitud de contexto | 64k (receta de 16 GB; no se especifica para el resto) |
| Tipos de cuantizacion | GGUF con imatrix, tipos de tensor por tamaño, redondeo aprendido en 32 y 24 GB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / FLE) |

## Arquitectura y entrenamiento

El modelo parte de Swift-Qwen4-35B-A3B, un Qwen4-35B-A3B post-entrenado que difiere del original en los pesos de atención y que razona aproximadamente la mitad de tiempo. Sobre esa base, el autor entrenó un LoRA que afecta a la atención, la atención lineal y el experto compartido, utilizando trayectorias de agentes y herramientas puntuadas con 4 o 5 sobre 5 por un juez, conversaciones en alemán y respuestas generadas por DeepSeek-V4.1-Flash (MIT). El LoRA se plegó en los pesos finales.

La cuantización emplea imatrix y selecciona los tipos de tensor por tamaño de fichero según mediciones de divergencia KL, con redondeo aprendido para los ficheros de 32 y 24 GB. Incluye una cabeza de borrador MTP v3 (desde FLE 2.1.0) que mejora la tasa de aceptación de la decodificación especulativa, y aprovecha kernels Basalt en FLE 2.2 para prompt, decode y pasos de borrador en GPUs Blackwell bajo Linux. El modelo está entrenado con el bloque de razonamiento activado y realiza su cadena de pensamiento dentro de las etiquetas think.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking (cadena de pensamiento en etiquetas think) y modo directo sin thinking, aunque el autor desaconseja desactivarlo.
- Capacidades de visión: el pipeline es image-text-to-text y la receta de 24 GB mantiene la visión en CPU.
- Soporte de agentes y trayectorias multi-paso con uso de herramientas (tool calling), entrenado específicamente con trayectorias de agente puntuadas.
- Decodificación especulativa con cabeza MTP v3 para acelerar la generación.
- Capacidades multilingües: se mencionan conversaciones en alemán en el entrenamiento; el resto de idiomas no está detallado.
- Compatible con el servidor llama.cpp y con el motor FLE mediante recetas predefinidas.

## Casos de uso

- Agentes autónomos con uso de herramientas: el modelo fue entrenado con trayectorias de agente puntuadas por un juez y soporta tool calling, por lo que encaja en pipelines donde el modelo decide qué herramienta invocar y encadena varios pasos con razonamiento en el bloque think.
- Asistente de programación en local: con 64k de contexto en la receta de 16 GB y modo thinking activado, puede trabajar sobre repositorios medianos y mantener conversaciones largas sobre código sin salir de la máquina.
- Atención al cliente multi-turno con contexto largo: la ventana de 64k permite arrastrar historial extenso de conversación; el modelo responde en varios idiomas aunque solo el alemán está documentado en el entrenamiento.
- Análisis de imágenes en local: al ser un modelo image-text-to-text, puede recibir capturas o documentos escaneados y generar descripciones o respuestas; en la receta de 24 GB la visión se ejecuta en CPU, lo que reduce la VRAM necesaria.
- Despliegue en estación de trabajo con una sola RTX 4090 o RTX 5090: las recetas de 24 y 32 GB permiten servir el modelo completo en una tarjeta de consumo con velocidades declaradas de 388 a 591 tok/s en decodificación.
- Evaluación de cuantizaciones y experimentos de decodificación especulativa: el repo incluye ficheros con distintos niveles de precisión (32 GB preciso, 32 GB rápido, 24 GB, 16 GB por defecto y 16 GB calidad) y mediciones de divergencia KL, útil para investigar el compromiso precisión/velocidad en MoE.
- Generación de código y tareas de razonamiento con thinking activado: el autor reporta 53 frente a 48 en LiveCodeBench con thinking frente a Tess v1, aunque sin significación estadística demostrada.

## Benchmarks y rendimiento

| Metrica | Tess v2 SpedUp | Referencia |
|---|---|---|
| Decodificación, 32 GB (fichero preciso) | 388 tok/s | — |
| Decodificación, 32 GB (fichero rápido) | 591 tok/s (508 con thinking) | — |
| Decodificación, 24 GB | 407 tok/s | — |
| Decodificación, 16 GB | 141 tok/s | — |
| Lectura de prompt, fichero rápido 32 GB | 20.326 tok/s (tabla n-gram en RAM) | — |
| Divergencia KL frente al modelo fuente | 0,0129 | 0,0415 (unsloth UD-Q4_K_XL) |
| Divergencia KL, receta 16 GB calidad | 0,0226 | 0,0676 (receta 16 GB por defecto) |
| LiveCodeBench sin thinking | 26 | 36 (Tess v1) |
| LiveCodeBench con thinking | 53 | 48 (Tess v1, p = 0,33) |
| Tokens de thinking en tareas de agente | −50 % frente a Tess v1 | — |
| Tiempo por respuesta en tareas de agente | −29 % frente a Tess v1 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el fichero de 32 GB ocupa toda una tarjeta de 32 GB; el de 24 GB cabe en 24 GB con la visión en CPU; el de 16 GB deja una parte de los expertos en RAM del sistema y la visión en CPU.
- GPU recomendadas: RTX 5090 y RTX PRO 4500 Blackwell (32 GB), RTX 4090 y RTX 3090 (24 GB), y GPUs de 16 GB para la receta por defecto. Los kernels Basalt solo funcionan en Blackwell (sm_120) bajo Linux; en otras GPUs y en Windows FLE calcula por su cuenta.
- RAM del sistema: 32 GB para las recetas de 32 GB y 16 GB por defecto; 48 GB o más para la receta de 16 GB calidad; en torno a 55 GiB disponibles (máquina de 64 GB o más) para cargar la tabla n-gram de 41 GB del fichero rápido en RAM.
- Almacenamiento: NVMe rápido recomendado para la tabla n-gram.
- Despliegue: motor FLE 2.2.0 con FLE Link (`flelink run tess-35b-a3b`, `-24gb`, `-16gb`, `-32gb-fast`, `-16gb-quality`) o llama.cpp (`llama-server --recipe ... --recipe-models <carpeta>`).
- Latencia y throughput: ver tabla de benchmarks; el primer token de prompts largos es más lento en la receta de 16 GB calidad (1.118 frente a 2.472 tok/s en una RTX PRO 2000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess v2 Qwen4-35B-A3B GGUF SpedUp | 35,9B totales / 3B activos | 64k (receta 16 GB) | KL 0,0129; 388–591 tok/s en 32 GB | Apache-2.0 | Hugging Face, GGUF |
| Unsloth UD-Q4_K_XL de Qwen4-35B-A3B | 35B MoE | no disponible | KL 0,0415; 1,7× más lento que el fichero de 32 GB | Apache-2.0 (base) | Hugging Face, GGUF |
| Tess v1 Qwen4-35B-A3B FLE GGUF | 35B MoE | no disponible | LiveCodeBench 36 sin thinking / 48 con thinking; más lento por respuesta | Apache-2.0 | Hugging Face, GGUF |
| Swift-Qwen4-35B-A3B (modelo base) | 35B MoE | no disponible | Punto de partida en BF16 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es una cuantización con pérdida de un modelo fine-tuned; no equivale a Qwen4 ni a Swift en BF16.
- El autor recomienda mantener el modo thinking activado: sin él, el modelo responde sin razonar y rinde peor que Tess v1 en LiveCodeBench (26 frente a 36).
- La mejora en LiveCodeBench con thinking (53 frente a 48) no es estadísticamente significativa (p = 0,33).
- Los kernels Basalt solo funcionan en GPUs NVIDIA Blackwell bajo Linux; en Windows y en GPUs no Blackwell el rendimiento será menor que las cifras publicadas.
- El fichero rápido de 32 GB es más grueso (menos preciso) que el fichero preciso y requiere unos 55 GiB de RAM disponible para cargar la tabla n-gram completa.
- La receta de 16 GB calidad exige 48 GB o más de RAM del sistema y penaliza la lectura de prompts largos.
- El modelo está entrenado con thinking activado y con datos de agente y alemán; el comportamiento en otros idiomas y dominios no está documentado.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgo.
- Licencia Apache-2.0 en el modelo base y en esta cuantización; conviene verificar las condiciones del modelo fuente Qwen4 y de los datos de entrenamiento derivados de DeepSeek-V4.1-Flash (MIT).
- Existe una variante abliterada del mismo autor con nombres de fichero distintos; no mezclar recetas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante abliterada: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- Tess v1: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Motor FLE, release 2.2.0: https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.2.0
- Instalador FLE: https://flelink.run/install.sh
