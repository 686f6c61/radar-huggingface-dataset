# SPK1337/Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3 es un artefacto cuantizado y adaptado del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, publicado por el usuario SPK1337. Combina los pesos de texto en precisión mixta GSQ-RCO IQ3_S de ISTA-DASLab con un adaptador Rank-1 fijo de AtomicChat, soporte de visión y dos borradores de decodificación especulativa alternativos (DFlash2 y DSpark). El resultado es un checkpoint orientado a inferencia local en una única NVIDIA RTX 4090 de 24 GB bajo Windows y CUDA 13.4 (SM89).

El modelo resuelve el problema de ejecutar un LLM multimodal de contexto largo con tool calling en hardware de consumo, a cambio de un formato propietario y un runtime específico (NInfer v3). No es un GGUF, ni un checkpoint de Transformers, ni compatible con llama.cpp: requiere el runtime NInfer RTX 4090 v0.1.8 o posterior, donde el soporte nativo de Rank-1 sigue marcado como experimental.

Su relevancia actual es doble: por un lado, demuestra que la cuantización mixta agresiva (IQ3_S) más decodificación especulativa puede superar los 300 tok/s en una 4090 con un contexto configurado de hasta 262.144 tokens; por otro, ilustra el coste de los formatos cerrados y de las variantes "uncensored" derivadas de modelos base, con implicaciones de licencia y de reproducibilidad que conviene evaluar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen) con mezcla de expertos; el artefacto aplica un adaptador Rank-1 sobre embeddings de tokens, proyecciones de salida de atención y proyecciones down de expertos en cada capa física |
| Parametros totales | No disponible (el artefacto ocupa 12.966.136.064 bytes, 12,08 GiB, en cuantización IQ3_S) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262.144 tokens configurados; 250.006 tokens de prompt reales probados |
| Tipos de cuantizacion | GSQ-RCO IQ3_S de precisión mixta para los pesos de texto; adaptador Rank-1 con factores FP32 y escala fija 1; caché KV RK8V4 en los benchmarks |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`), tipo de modelo protegido `inkling2_rank1_v1`; no es GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines Lab, un modelo multimodal de entrada texto e imagen y salida texto. Sobre esa base, el artefacto publicado por SPK1337 no reentrena ni recuantiza los pesos de texto: mantiene intactas las matrices GSQ-RCO IQ3_S y añade un adaptador Rank-1 fijo de AtomicChat que se aplica en cada visita a capa física sobre tres puntos concretos: embeddings de tokens, proyecciones de salida de atención y proyecciones down de expertos. El adaptador forma parte de la identidad del artefacto, no es un interruptor por petición.

La innovación técnica principal es la decodificación especulativa con dos borradores alternativos, DFlash2 (K7) y DSpark (K3), que se ejecutan por separado y no de forma simultánea. En el prompt de codificación medido, DFlash2 K7 multiplica por 2,79 el throughput de decodificación respecto a no usar borrador, y DSpark K3 por 2,22. También se documenta una ruta de activación con adaptador BF16 (75,4 tok/s), Q8 sin grafos (86,3 tok/s), Q8 con grafos (116,6 tok/s) y el modelo original con grafos (144,1 tok/s), todas ellas ejecuciones separadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: entrada de texto e imagen, salida de texto.
- Generación de código: el autor reporta 160/164 tareas de HumanEval con protocolo local adaptado a chat.
- Contexto largo: hasta 262.144 tokens configurados y 250.006 tokens de prompt efectivos en pruebas sintéticas de recuperación.
- Tool calling estructurado mediante API local compatible con OpenAI (chat completions y llamadas a herramientas estructuradas).
- Decodificación especulativa con borradores DFlash2 K7 y DSpark K3.
- Variante "uncensored": el autor indica que se ha eliminado o relajado el filtrado de contenido del modelo base; no se detalla el método.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.

## Casos de uso

- Asistente de código local en una RTX 4090: con 302,2 tok/s de decodificación en DFlash2 K7 y 97,56% de pass@1 en HumanEval (protocolo local), es viable como autocompletado y generación de funciones en entornos de desarrollo sin conexión a la nube.
- Análisis de documentos largos con imágenes: la ventana de 262.144 tokens permite ingerir manuales, informes o contratos completos junto con capturas o diagramas, y responder preguntas sobre ellos en una sola pasada.
- Agente con tool calling en local: la API compatible con OpenAI permite integrarlo en pipelines de automatización (consulta de bases de datos, ejecución de scripts, llamadas a APIs internas) manteniendo los datos en la máquina.
- Recuperación de información en contexto masivo: los 250.006 tokens de prompt probados con tres claves plantadas lo hacen adecuado para búsqueda semántica sobre corpus extensos sin fragmentación agresiva.
- Prototipado de asistentes sin restricciones de contenido: la variante "uncensored" encaja en investigación sobre seguridad, red teaming o generación creativa donde los filtros del modelo base resultan limitantes, siempre que se asuma la responsabilidad legal del uso.
- Evaluación comparativa de cuantizaciones: el artefacto documenta rutas BF16, Q8 y Q8 con grafos, útil para estudiar el impacto de la cuantización y de los grafos CUDA en latencia y calidad.
- Despliegue en estaciones de trabajo Windows con CUDA 13.4: el runtime NInfer ofrece una alternativa a llama.cpp u Ollama para equipos con RTX 4090 y sistema operativo Windows.

## Benchmarks y rendimiento

Throughput de decodificación especulativa en RTX 4090 (prompt de codificación de 30 tokens, 512 tokens comprometidos, decodificación greedy, RK8V4, contexto de 8K, una ejecución por configuración):

| Decodificador | Decodificación (tok/s) | Relativo a sin borrador |
|---|---:|---:|
| Sin borrador | 108,3 | 1,00× |
| DSpark K3 | 240,7 | 2,22× |
| DFlash2 K7 | 302,2 | 2,79× |

Calidad de código en HumanEval (164 tareas, protocolo local adaptado a chat, una muestra greedy por tarea, DFlash2 K7, RK8V4, contexto 8.192, temperatura 0, límite de 4.096 tokens de salida):

| Métrica | GSQ-RCO original | GSQ-RCO + AtomicChat Rank-1 |
|---|---:|---:|
| pass@1 funcional (protocolo local) | 160/164 (97,56%) | 160/164 (97,56%) |
| Decodificación media por petición | 303,61 tok/s | 288,30 tok/s |
| Finalización normal | 164/164 | 164/164 |
| Tokens totales generados | 150.002 | 149.921 |

Ruta de activación (ejecuciones separadas, no forman parte de la comparativa de borradores):

| Configuración | Tokens/s |
|---|---:|
| Adaptador BF16 | 75,4 |
| Q8 sin grafos | 86,3 |
| Q8 con grafos | 116,6 |
| Modelo original con grafos | 144,1 |

Advertencia del autor: los 160/164 no son comparables directamente con el protocolo canónico de HumanEval en formato de completado; los tests oficiales se ejecutaron por separado con Python 3.13.5 y se adaptó la generación a chat. Las cifras de throughput son específicas de la carga medida y no garantizan rendimiento sostenido.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 12,08 GiB en disco; el autor advierte explícitamente de que ese tamaño no equivale a la VRAM total del runtime. Con caché KV RK8V4 y contexto de 8K la inferencia cabe en los 24 GB de una RTX 4090; a 262.144 tokens de contexto la huella de KV crece de forma significativa y no se documenta el consumo exacto.
- GPU recomendadas: NVIDIA GeForce RTX 4090 de 24 GB (SM89) es el único hardware probado y soportado oficialmente. No se documenta soporte para A100, H100, RTX 3090 u otras arquitecturas.
- GPU de consumo: sí, en RTX 4090. No hay datos para RTX 4080, 4070, 3090 ni GPUs AMD.
- Restricción de ejecución: expertos residentes en un único dispositivo GPU ("single-GPU device-resident experts only").
- Opciones de despliegue: exclusivamente el runtime NInfer RTX 4090 v0.1.8 o posterior, con CUDA 13.4 y Windows. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 302,2 tok/s con DFlash2 K7 y 240,7 tok/s con DSpark K3 en el prompt de codificación medido; 108,3 tok/s sin borrador; 288,30 tok/s de media por petición en HumanEval con el adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Uncensored GSQ-RCO IQ3_S NInfer v3 | No disponible (12,08 GiB en IQ3_S) | 262.144 configurados; 250.006 probados | 302,2 tok/s (DFlash2 K7); 97,56% HumanEval local | Apache 2.0 | NInfer v3, solo Windows + RTX 4090 |
| Inkling 2 Mini (base, Thinking Machines Lab) | No disponible | No disponible | 144,1 tok/s con grafos en la ruta de activación | No disponible en esta ficha | Checkpoint del autor original |
| GSQ-RCO IQ3_S sin adaptador Rank-1 | No disponible | Igual que el artefacto | 303,61 tok/s de media en HumanEval; 160/164 | Apache 2.0 (según el artefacto) | NInfer v3 |
| Cuantizaciones GGUF de modelos comparables (p. ej. Q4_K_M) | Variable | Variable | No comparable directamente | Variable | GGUF, multiplataforma (llama.cpp, Ollama) |

La comparativa con alternativas de la misma categoría (modelos multimodales de ~12 GB en cuantización de 3-4 bits para GPU de consumo) no está disponible en la información proporcionada; no se han documentado resultados de modelos externos en la model card.

## Limitaciones y advertencias

- Formato propietario y runtime único: el artefacto `.ninfer` no se puede cargar en llama.cpp, vLLM, Ollama, TGI ni Transformers. Depende de NInfer RTX 4090 v0.1.8 o posterior, disponible solo para Windows.
- Hardware restringido: probado únicamente en RTX 4090 (SM89) con CUDA 13.4. No hay soporte documentado para otras GPUs ni para Linux.
- Soporte experimental: el soporte nativo de Rank-1 está marcado como experimental por el autor; el adaptador es parte fija del artefacto y no se puede activar o desactivar por petición.
- Variante "uncensored": el autor no documenta el método de eliminación de filtros ni los riesgos asociados. Puede generar contenido dañino, ilegal o sesgado; el uso comercial y la exposición a usuarios finales requieren revisión legal y de seguridad propia.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación; los benchmarks se limitan a HumanEval y a recuperación sintética de claves.
- Benchmarks no canónicos: el 97,56% de HumanEval corresponde a un protocolo local adaptado a chat, no al formato canónico de completado, y no es directamente comparable con cifras publicadas de otros modelos.
- Contexto largo: los 262.144 tokens son la configuración máxima; solo se probaron 250.006 tokens en un prompt sintético con tres claves. El comportamiento en contextos largos reales y el consumo de VRAM asociado no están documentados.
- Idiomas: no se especifica la cobertura lingüística; no hay garantía de rendimiento en castellano.
- Licencia: Apache 2.0 en el artefacto, pero la licencia y las condiciones del modelo base Inkling 2 Mini no se detallan en la información disponible; conviene verificar la cadena de licencias antes de un uso comercial.
- Reproducibilidad: los benchmarks son de una sola ejecución por configuración y el propio autor advierte de que no garantizan throughput sostenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SPK1337/Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Descarga directa del artefacto: https://huggingface.co/SPK1337/Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3/resolve/main/Inkling-2-Mini-GSQ-RCO-IQ3S-Rank1-v1-EXPERIMENTAL.ninfer
- Repositorio del runtime NInfer RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090
- Release del runtime v0.1.8: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.8
- Portal del proyecto: https://spk-c.github.io/ninfer-all-rtx4090/
- Catálogo de modelos: https://spk-c.github.io/ninfer-all-rtx4090/models.html
- Benchmarks: https://spk-c.github.io/ninfer-all-rtx4090/benchmarks.html
- Guía de instalación en Windows: https://spk-c.github.io/ninfer-all-rtx4090/windows.html#inkling2-start
