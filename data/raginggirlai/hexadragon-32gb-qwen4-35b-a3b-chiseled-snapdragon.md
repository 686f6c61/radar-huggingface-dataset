# RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon

## Resumen

HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon es una cuantizacion GGUF del modelo Qwen4-35B-A3B Chiseled, un modelo MoE de 35.037.607.040 parametros totales con aproximadamente 3.000 millones de parametros activos (nomenclatura A3B) desarrollado por WarCollarIndustries a partir de Qwen4 y afinado para reducir el consumo de tokens. La version publicada por RagingGirlAI aplica un proceso iterativo de mejora automatica (80 iteraciones, la ultima conocida como `RSI-80`, fechada el 26 de diciembre de 2026) en el que un agente de IA genera, mide en la maquina destino y ajusta la compresion de los pesos.

El objetivo principal es ejecutar un modelo de 35.000 millones de parametros en un mini PC con SoC Snapdragon X y 32 GB de memoria, aprovechando el NPU Hexagon, la CPU Oryon y la GPU Adreno. El resultado ocupa 33,7 GB frente a los 60,9 GB de la version original en 8 bits, con una perdida de calidad declarada de −0,23 % (una mejora marginal) y un rendimiento de 620 tokens/s en prefill y 53 tokens/s en generacion con el motor HexaDragon, no publicado. Los ficheros tambien son ejecutables en llama.cpp.

Es relevante porque combina tres cosas poco habituales: un MoE de gran tamano compactado para inferencia en el borde (edge), una tecnica de compresion automatizada verificada empiricamente en hardware real y un ecosistema de herramientas (tokens MTP, decodificacion especulativa, tabla de n-gramas externa) orientado a ARM64 con Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con MTP y decodificacion especulativa |
| Parametros totales | 35.037.607.040 |
| Parametros activos | A3B (aproximadamente 3.000 millones, segun la nomenclatura del modelo base) |
| Longitud de contexto | No disponible (se ha medido con prompts de hasta 16.384 tokens) |
| Tipos de cuantizacion | GGUF con Q4_K y Q8_0 (imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 98,1 GB con multiples builds |
| Tamano del build publicado | 33,7 GB (incluye 11,5 GB de tabla de n-gramas) |
| Modalidad | Image-text-to-text (pipeline declarado) |
| Hardware objetivo | Snapdragon X (Hexagon NPU, Oryon CPU, Adreno GPU), Linux ARM64 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Qwen4 con 35.037.607.040 parametros totales y aproximadamente 3.000 millones activos por token, etiquetado como `qwen4_moe`. WarCollarIndustries aplico un ajuste denominado "Chiseled" y "abliterated" (sin censura) para reducir el numero de tokens generados por respuesta y eliminar los filtros de rechazo. El pipeline declarado es `image-text-to-text`, lo que indica soporte de entrada multimodal por imagen junto a texto, aunque no se detallan detalles de la torre de vision.

La innovacion principal de esta ficha no reside en el entrenamiento del modelo base, sino en el proceso de compresion: un agente de IA construye iterativamente compilaciones GGUF (80 builds hasta el 26 de diciembre de 2026), mide calidad y velocidad en el propio Snapdragon X y usa los resultados para ajustar la cuantizacion en la siguiente iteracion. El modelo conserva las etiquetas `mtp` y `speculative-decoding`, lo que implica soporte de Multi-Token Prediction y decodificacion especulativa para acelerar la generacion. La tabla de n-gramas asociada (11,5 GB) actua como indice externo leido desde SSD bajo demanda para evitar cargar todo el conjunto en RAM. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de tareas de programacion: 52 de 80 tareas de codigo resueltas al primer intento (frente a 46 de la version original en 8 bits).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text` declarado).
- Salida sin censura ("abliterated"), lo que permite respuestas a temas que otros modelos rechazarian.
- Decodificacion especulativa mediante MTP, orientada a reducir la latencia en generacion.
- Ejecucion on-device en ARM64 Linux con NPU Hexagon y GPU Adreno.
- Compatibilidad con llama.cpp, lo que habilita integracion con el ecosistema GGUF (Ollama, servidores OpenAI-compatibles derivados de llama.cpp).
- Agente RSI: el propio proceso de construccion usa el modelo para generar y evaluar nuevas compilaciones, lo que indica capacidad de auto-mejora asistida.
- Emparejamiento con indice de n-gramas leido desde SSD como mecanismo de aceleracion o memorizacion.

## Casos de uso

- Inferencia local en mini PC Snapdragon X: el modelo cabe en 23,6 GiB de RAM con el build RSI-80 y ofrece 53 tokens/s de generacion, suficiente para asistentes personales sobre Linux ARM64 sin nube.
- Generacion de codigo en editor local: con 52/80 tareas resueltas al primer intento y un buen ritmo de prefill (620 tokens/s), encaja en flujos de autocompletado y refactorizacion en portatiles ARM.
- Asistente conversacional multimodal: al declarar pipeline `image-text-to-text`, puede atender consultas que combinan una captura o foto con instrucciones de texto, util en soporte tecnico de campo.
- Sistemas embebidos y robots autonomos: el consumo de NPU Hexagon permite integrar el modelo en dispositivos ARM sin Internet, con contexto largo (16.384 tokens medidos) para tareas de planificacion.
- Prototipado de agentes con razonamiento multi-paso: el soporte MTP y la decodificacion especulativa reducen el coste por paso en cadenas de acciones largas.
- Analisis de documentos en chino e ingles: el bilingue en/zh cubre casos de extraccion y resumen de contratos o informes tecnicos en entornos donde no se puede usar la nube.
- Investigacion sobre compresion automatica: los 80 builds documentados en el repo sirven como dataset reproducible para estudiar el intercambio entre velocidad, calidad y RAM en cuantizaciones GGUF.
- Despliegue con llama.cpp en estaciones de trabajo x86 con 32 GB o mas: los ficheros Q4_K/Q8_0 son compatibles con llama.cpp aunque hayan sido optimizados para Snapdragon.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tareas de codigo resueltas al primer intento (de 80) | 52 (RSI-80) frente a 46 (original 8 bits) |
| Perdida de calidad frente al original 8 bits | −0,23 % (marginalmente mejor) |
| Prefill | 620 tokens/s |
| Generacion | 53 tokens/s |
| Prompt maximo medido | 16.384 tokens, leidos en 26 s |
| RAM en llama.cpp | 23,6 GiB (34 GiB si la tabla de n-gramas se carga en RAM) |
| Tamano en disco | 33,7 GB (frente a 60,9 GB del original 8 bits) |

El autor advierte que diferencias de menos de 0,5 % en calidad, menos de 8 tareas de codigo, menos de 5 % en velocidad o menos de 1 GB de RAM pueden deberse al azar. RSI-74 y RSI-80 son los builds con mayor calidad declarada (−0,24 % y −0,23 %), mientras que RSI-77 y RSI-63 son los unicos con 0,00 % o casi sin perdida y rendimiento similar.

No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 23,6 GiB para el build RSI-80 con llama.cpp; 34 GiB si la tabla de n-gramas se carga en memoria. El hardware objetivo es un mini PC Snapdragon X con 32 GB de memoria unificada.
- GPU recomendadas: no se han evaluado GPUs de escritorio. El autor indica que "puede funcionar bien" en maquinas rapidas con Q4_K y Q8_0, pero solo se ha medido en Snapdragon X con NPU Hexagon, CPU Oryon y GPU Adreno.
- Cabe en GPU consumer: no hay mediciones publicadas. 23,6 GiB excede los 24 GB de una RTX 4090 solo en su limite, por lo que en la practica requeriria cuantizaciones adicionales o GPU con mas memoria, sin datos confirmados.
- Despliegue: llama.cpp documentado; el motor propietario HexaDragon no esta publicado. Compatible con herramientas del ecosistema GGUF (Ollama, servidores compatibles con API OpenAI sobre llama.cpp).
- Latencia y throughput: prefill 620 tokens/s y generacion 53 tokens/s en el Snapdragon X con el motor HexaDragon. Un prompt de 16.384 tokens tarda 26 s en leerse.
- Tabla de n-gramas: debe residir en SSD y no en RAM para evitar fallos de memoria; se leen solo las filas necesarias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Chiseled (8 bits) | 35B totales, A3B activos | No disponible | GGUF 8 bits (60,9 GB) | Apache 2.0 | Referencia de calidad (46/80) |
| HexaDragon RSI-80 (este modelo) | 35B totales, A3B activos | No disponible | GGUF Q4_K/Q8_0 (33,7 GB) | Apache 2.0 | 52/80 en codigo, 620/53 tok/s |
| Qwen4 MoE generico (familia) | Hasta 35B (segun variante) | No disponible | Safetensors/GGUF | Apache 2.0 | Sin datos detallados en la ficha |

Los modelos comparables de la misma categoria (MoE de ~35B activando ~3B) se describen solo por referencia; el autor no incluye tablas comparativas con modelos de otros proveedores. Los datos disponibles se centran en la comparacion interna entre el original 8 bits y los distintos builds RSI.

## Limitaciones y advertencias

- El modelo base es "abliterated" (sin censura), lo que implica riesgo de generar contenido sensible, ilegal o inseguro si no se aplica moderacion externa.
- La evaluacion de calidad es autoinformada sobre 80 tareas de codigo, muestra pequena; el propio autor reconoce que las diferencias pequenas no son significativas.
- La tabla de n-gramas (11,5 GB) debe permanecer en SSD; cargarla en RAM infla el consumo a 34 GiB, lo que puede agotar un equipo de 32 GB.
- Solo se ha medido en Snapdragon X; el comportamiento en NVIDIA, AMD o Apple Silicon no esta verificado.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano ni en otras lenguas.
- El motor HexaDragon no esta publicado, por lo que los rendimientos de 620/53 tokens/s no son reproducibles fuera del entorno del autor.
- El proceso RSI es automatico y puede introducir regresiones no detectadas por las 80 tareas de codigo utilizadas como validacion.
- El repo pesa 98,1 GB por incluir multiples builds; descargar solo el build deseado requiere seleccionar ficheros concretos del repositorio.
- Licencia Apache 2.0 (permite uso comercial), pero el modelo deriva de Qwen4 con un ajuste "abliterated" cuya compatibilidad con la licencia original no se detalla en la informacion disponible.
- No hay informacion sobre longitud de contexto efectiva, ni sobre el rendimiento en prompts muy largos mas alla de los 16.384 tokens medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Modelo base (WarCollarIndustries): https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Version original 8 bits del base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF
- Lista de builds y recetas: `candidates/all.md` dentro del repositorio
- Fichas de cada build: `candidates/RSI-74.md`, `candidates/RSI-80.md`, `candidates/RSI-78.md`, entre otras, en el mismo repositorio
- Grafico de rendimiento del build publicado: `assets/speed-map-RSI-80.png`
- Grafico de compromiso velocidad/calidad: `assets/tradeoff.png`

No se proporcionan enlaces a papers, blogs tecnicos ni demos en la informacion disponible.
