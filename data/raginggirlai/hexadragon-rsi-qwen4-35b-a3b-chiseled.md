# RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled

## Resumen

HexaDragon-32GB (build `RSI-80`) es una cuantizacion GGUF del modelo Qwen4-35B-A3B Chiseled, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, publicado por RagingGirlAI. El modelo base, `WarCollarIndustries/Qwen4-35B-A3B-Chiseled`, es un Qwen4 "abliterated" (sin mecanismos de rechazo) reajustado por WarCollarIndustries para generar menos tokens. El pipeline declarado es image-text-to-text, por lo que conserva la torre de vision del modelo original.

La particularidad de esta publicacion es el proceso de construccion: un agente de IA genera una version cuantizada, mide su velocidad y calidad en una maquina Snapdragon X con 32 GB de RAM, aprende del resultado y produce la siguiente (recursive self improvement, RSI). Se han realizado 80 builds y la descargable es la numero 80, con fecha de 26 de diciembre de 2026. Frente al original en 8 bits, los ficheros ocupan 33,7 GB en lugar de 60,9 GB con una perdida de calidad declarada del 0,23 %.

El objetivo es ejecutar un modelo de 35B en un mini PC con ARM64 (Qualcomm Snapdragon X, con NPU Hexagon, CPU Oryon y GPU Adreno), aunque los pesos GGUF son compatibles con llama.cpp en otras plataformas. Es relevante porque combina cuantizacion agresiva, decodificacion especulativa con MTP y una tabla de n-gramas externa para reducir el consumo de memoria en inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con MTP y decodificacion especulativa |
| Parametros totales | 35.037.607.040 |
| Parametros activos | 3.000.000.000 (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible (se han medido prompts de 16.384 tokens) |
| Tipos de cuantizacion | Q4_K y Q8_0 (imatrix); build distribuida de 33,7 GB frente a 60,9 GB en 8 bits |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Tamano del repositorio | 98,1 GB |
| Motor de referencia | HexaDragon-32GB (no publicado actualmente) |
| Descargas / likes | 15.189 / 2 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B de parametros totales y 3B activos por token, lo que reduce el coste de calculo por token frente a un denso equivalente. Incluye MTP (multi-token prediction) y soporte de decodificacion especulativa, y mantiene la capacidad image-text-to-text heredada del modelo base. El modelo base es una variante "abliterated" (sin direccion de rechazo) reajustada por WarCollarIndustries para reducir el numero de tokens generados.

El proceso de entrenamiento del modelo base no esta detallado en la informacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: 80 iteraciones de un agente que aplica cuantizacion con matriz de importancia (imatrix), evalua velocidad de prefill y generacion y calidad en una maquina Snapdragon X, y selecciona la siguiente receta. La build publicada (`RSI-80`) declara una perdida de calidad de -0,23 % respecto al original de 8 bits y resuelve 52 de 80 tareas de codigo a la primera, frente a 46 del original. Se advierte que diferencias inferiores al 0,5 % en calidad, 8 tareas de codigo, 5 % en velocidad o 1 GB de RAM pueden ser ruido estadistico.

Una innovacion destacable es la tabla de n-gramas externa: ocupa 11,5 de los 33,7 GB y solo se leen las filas necesarias. Debe mantenerse en SSD, no en RAM; cargada en memoria eleva el consumo de llama.cpp de 23 a 34 GiB.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y resolucion de tareas de codigo: 52 de 80 tareas resueltas a la primera en la evaluacion del autor.
- Decodificacion especulativa mediante MTP, orientada a acelerar la generacion en hardware ARM64.
- Inferencia en dispositivo (on-device) sobre Snapdragon X con 32 GB de memoria, aprovechando NPU Hexagon, CPU Oryon y GPU Adreno.
- Compatibilidad con llama.cpp para despliegue en Linux ARM64 y otras plataformas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en mini PC Snapdragon X: el modelo esta ajustado para un equipo con 32 GB de memoria y aceleracion Hexagon/Adreno, con 620 tokens/s de prefill y 53 tokens/s de generacion medidos por el autor; encaja en escritorios ARM64 sin GPU dedicada.
- Copiloto de codigo offline: con 52 de 80 tareas de codigo resueltas a la primera, puede usarse en editores o terminales locales sin enviar codigo a la nube, util en entornos con requisitos de confidencialidad.
- Procesamiento de documentos con imagen: al ser image-text-to-text, permite extraer texto y describir capturas, escaneos o diagramas en un flujo local.
- Generacion de codigo en pipelines de CI/CD: la compatibilidad con llama.cpp permite integrarlo como servidor HTTP local para revisiones de parches o generacion de tests, siempre que se valide la salida.
- Chat multilingue ingles-chino: atiende conversaciones en ambos idiomas, util para equipos o productos con usuarios en esos mercados; no hay soporte declarado de castellano.
- Prototipado de agentes con decodificacion especulativa: el soporte MTP permite experimentar con generacion acelerada en ARM64 antes de escalar a infraestructura mayor.
- Evaluacion de cuantizacion: las 80 recetas documentadas en la tabla de builds sirven como banco de pruebas para estudiar el compromiso entre velocidad, memoria y perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas internas de calidad, velocidad y memoria:

| Metrica | 8-bit original | RSI-80 (publicada) |
|---|---|---|
| Perdida de calidad | 0 % | -0,23 % |
| Tareas de codigo resueltas a la primera | 46 / 80 | 52 / 80 |
| Prefill | no disponible | 620 tok/s |
| Generacion | no disponible | 53 tok/s |
| RAM en llama.cpp | no disponible | 23,6 GiB (34 GiB si la tabla de n-gramas se carga en RAM) |
| Tamano de ficheros | 60,9 GB | 33,7 GB |
| Prompt de 16.384 tokens | no disponible | 26 s |

El autor indica que diferencias por debajo de 0,5 % en calidad, 8 tareas de codigo, 5 % en velocidad o 1 GB de RAM pueden deberse al azar.

## Requisitos de hardware

- VRAM/RAM estimada: 23,6 GiB en llama.cpp para una build de 33,7 GB con la tabla de n-gramas en SSD; 34 GiB si la tabla se carga en memoria. El equipo objetivo tiene 32 GB.
- Hardware de referencia: mini PC con Qualcomm Snapdragon X (NPU Hexagon, CPU Oryon, GPU Adreno), ARM64 y Linux.
- Otras GPU: el autor solo ha medido en Snapdragon; no hay datos para A100, H100 ni RTX 4090. El modelo deberia caber en GPU consumer con 24 GB de VRAM en cuantizacion Q4_K, pero no esta verificado.
- Despliegue: llama.cpp para los GGUF publicados; el motor HexaDragon-32GB no esta publicado actualmente.
- Latencia y throughput: 620 tok/s de prefill y 53 tok/s de generacion en Snapdragon X; 16.384 tokens de prompt procesados en 26 s.
- Almacenamiento: SSD recomendado para la tabla de n-gramas por su acceso por filas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HexaDragon-32GB RSI-80 | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face, GGUF | Cuantizacion Q4_K/Q8_0 para Snapdragon X |
| Qwen4-35B-A3B Chiseled GGUF 8-bit | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face, GGUF | 60,9 GB, calidad de referencia (46/80 en codigo) |
| HexaDragon-16GB | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face, GGUF | Variante para equipos con 16 GB de memoria |

No se dispone de datos de benchmarks para comparar con modelos de otras familias (Llama, Mistral, DeepSeek) de tamano o tarea equivalente.

## Limitaciones y advertencias

- El modelo base es "abliterated", es decir, con los mecanismos de rechazo eliminados; puede producir contenido inapropiado o no filtrado y requiere controles propios en produccion.
- Riesgo de alucinacion propio de un modelo de 35B cuantizado a 4 bits; la cuantizacion añade una perdida declarada de 0,23 %.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- La longitud maxima de contexto no esta publicada; solo se ha medido un prompt de 16.384 tokens.
- Solo se ha medido en un Snapdragon X; el rendimiento en otras GPU o CPU puede diferir.
- El motor HexaDragon-32GB que reporta las cifras de 620/53 tok/s no esta publicado.
- La tabla de n-gramas debe residir en SSD; cargarla en RAM consume 34 GiB y puede agotar un equipo de 32 GB.
- Las ganancias reportadas sobre el original 8-bit (52 frente a 46 tareas de codigo) estan dentro del margen de ruido que el propio autor reconoce para diferencias menores de 8 tareas.
- No hay evidencia publicada de soporte de tool calling, function calling ni razonamiento multi-paso.
- El repositorio ocupa 98,1 GB aunque los ficheros del build son 33,7 GB, por lo que la descarga completa consume bastante mas espacio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Original base en GGUF 8-bit: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF
- Variante para 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Tabla completa de builds (referenciada en la model card): `candidates/all.md` dentro del repositorio
- No se han encontrado papers, blogs o demos adicionales en la informacion disponible.
