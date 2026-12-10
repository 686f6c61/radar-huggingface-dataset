# tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2K

## Resumen

Mellum2.1-12B-A2.5B-Thinking-trnr-Q2K es una cuantización de 2 bits del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un transformer de arquitectura mixture-of-experts (MoE) desarrollado por JetBrains y orientado a tareas de programación agéntica con modo de razonamiento. El artefacto lo publica el usuario tarekfurthy, no JetBrains, y su interés principal es técnico: no se ha generado con `llama-quantize`, sino con un codificador GPTQ y una transformación de rotación propia que permite comprimir los pesos de los expertos en Q2_K manteniendo el resto de la pila de atención intacta byte a byte respecto al GGUF oficial Q4_K_M.

El modelo base tiene 12.155.231.488 parámetros totales y 2.500 millones activos por token (según la nomenclatura A2.5B del identificador), lo que lo sitúa en la categoría de MoE disperso con una relación de activación de aproximadamente 1:5. El archivo resultante ocupa 5,202 GB con 3,43 bits por peso y 340 tensores, y alcanza una perplejidad de 11,4998 en wikitext-2 con el arnés `llama-perplexity`, frente a 9,7199 del GGUF oficial MXFP4_MOE de 7,030 GB.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco habitual (rotación block-Hadamard antes de GPTQ para redistribuir la energía de los outliers); por otro, advierte de que el archivo requiere un fork parcheado de llama.cpp, lo que limita seriamente su uso en producción sin trabajo adicional de integración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), según tags del repo |
| Parámetros totales | 12.155.231.488 |
| Parámetros activos | 2.500 millones (deducido del identificador A2.5B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K (expertos gate/up), Q4_0 (expertos down), Q4_K/Q6_K/F32 copiados del oficial |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (340 tensores, 5.202 GB, 3,43 bits/peso) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 12,16 mil millones de parámetros totales con 2,5 mil millones activos por token. La model card del artefacto cuantizado no detalla la arquitectura interna del base (número de capas, dimensión oculta, número de expertos por capa), aunque sí se deduce del proceso de cuantización que tiene 28 capas y 64 expertos por capa, con `moe_intermediate` de 896 y dimensión de atención de 2304. La pila de atención, las normas, los embeddings y la cabeza de salida se copian byte a byte del GGUF oficial Q4_K_M de JetBrains (141 tensores F32, 99 Q4_K, 15 Q6_K); solo los expertos enrutados se recuantizan.

La innovación técnica del artefacto es la rotación previa a GPTQ. Se aplica una transformación block-Hadamard sobre bloques de 256 elementos con un patrón diagonal aleatorio de ±1/16 y una permutación fija de filas (semilla 20261202). Al ser ortogonal, no altera el modelo matemáticamente, pero reparte la energía de los outliers para que los sub-bloques de 16 elementos de Q2_K se aprovechen mejor. El calibrado usa Hessianas de entrada recogidas sobre wikitext-2 (5,3 MB), con 262.400 muestras para gate_up y 2.099.200 para down por capa. El GPTQ se aplica con 256 superbloques, tres iteraciones alternas y realimentación del error vía Hessiana inversa. El router se pliega como `W_r @ A` para que el enrutamiento sea idéntico bajo la rotación. No hay información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` del repo.
- Modo de razonamiento (thinking): el nombre del modelo base incluye `Thinking`, e incorpora etiquetas think en su formato de salida.
- Programación agéntica: la model card describe el base como "agentic coding model", orientado a tareas de código con uso de herramientas.
- Soporte de tool calling y function calling: implícito en su orientación agéntica, aunque no se detalla en la información disponible.
- Razonamiento multi-paso: coherente con el modo thinking y el uso agéntico.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistencia de código en local con hardware limitado: el archivo de 5,2 GB cabe en GPUs de consumo con 8 GB de VRAM, lo que permite desplegar un MoE de 12B en estaciones de trabajo sin GPU de datacenter, a cambio de asumir la perplejidad adicional y el fork de llama.cpp.
- Evaluación de técnicas de cuantización extrema: útil como referencia para investigadores que estudien el impacto de rotaciones ortogonales y GPTQ en modelos MoE, ya que el autor publica el patch, las Hessianas y el registro de build.
- Prototipado de agentes de código en entornos aislados: el modelo base está pensado para tareas agénticas; con este GGUF se puede montar un pipeline de pruebas en una máquina sin acelerador dedicado.
- Investigación sobre calibración de cuantizaciones: el autor advierte de que el calibrado se hizo solo con wikitext, lo que convierte este artefacto en un caso de estudio sobre el desajuste entre datos de calibración y tarea objetivo.
- Reproducibilidad de cuantizaciones: el repositorio incluye `gguf_build.json` y el hash sha256 del archivo, lo que facilita auditorías y comparaciones entre builds.
- Despliegue educativo: sirve para demostrar el flujo completo de GPTQ sobre MoE con llama.cpp parcheado en un curso o taller, sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

| Archivo | Tamaño | Bits/peso | Perplejidad (wikitext-2) |
|---|---|---|---|
| MXFP4_MOE oficial | 7,030 GB | 4,63 | 9,7199 |
| trnr Q2K (este) | 5,202 GB | 3,43 | 11,4998 |
| Variante Q8_0 no publicada | 5,664 GB | 3,73 | 10,8718 |

Protocolo: `llama-perplexity -c 512 --chunks 32` sobre `wiki.test.raw` (16.384 tokens), llama.cpp parcheado en el commit `3a4d30417d94`, CPU, acumulación f32. El autor advierte de que la perplejidad es muy sensible al arnés: un arnés PyTorch bf16 con los mismos pesos se desvía un 33 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5,5-6 GB con overhead de contexto; el archivo pesa 5,202 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070, RTX 4090); también funciona en CPU, dado que el autor midió la perplejidad en CPU.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más.
- Opciones de despliegue: llama.cpp con el fork parcheado (`trnr_rot.patch`, siete ediciones, sin nuevos tipos GGML ni kernels); vLLM, TGI y Ollama no soportan el tensor `trnr.rot.weight` sin parche equivalente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad wikitext-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (trnr Q2K) | 12,16B totales / 2,5B activos | no disponible | 11,4998 | Apache 2.0 | HF, requiere fork |
| Mellum2.1-12B-A2.5B-Thinking MXFP4_MOE oficial | 12,16B totales / 2,5B activos | no disponible | 9,7199 | Apache 2.0 | HF, llama.cpp estándar |
| Mellum2.1-12B-A2.5B-Thinking (bf16 base) | 12,16B totales / 2,5B activos | no disponible | no disponible | Apache 2.0 | HF |

No se dispone de datos de benchmarks de tareas (código, matemáticas, razonamiento) para comparar con alternativas de la misma categoría; la comparación se limita a perplejidad y tamaño.

## Limitaciones y advertencias

- Requiere un fork parcheado de llama.cpp: el tensor `trnr.rot.weight` no lo reconoce la versión upstream, que falla con "expected 340 tensors, got 339". Sin el patch, el archivo no carga.
- Calibración solo con wikitext: el propio autor advierte de que el modelo base es de código agéntico y las Hessianas se estimaron sobre 5,3 MB de Wikipedia, por lo que la calidad en código será peor de lo que sugiere la perplejidad.
- Pérdida de calidad medible: 18 % peor perplejidad que el GGUF oficial más pequeño a cambio de un 26 % menos de tamaño.
- Riesgo de alucinación: no cuantificado en la información disponible; esperable en un modelo de 2 bits con perplejidad superior a 11.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; el protocolo de medición usó solo 512 tokens de contexto, lo que no informa sobre ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el fork necesario para cargarlo debe auditarse y mantenerse por separado.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria independiente.
- El autor no publica la variante de mayor calidad (Q8_0 en no-expertos, perplejidad 10,8718), por lo que no está disponible como alternativa.
- Fecha de creación del repo (2026-12-09) posterior a la del commit de llama.cpp citado; conviene verificar la compatibilidad exacta antes de desplegar.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2K
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Dataset con el patch y el tooling: https://huggingface.co/datasets/tarekfurthy/trnr-v15-state
- Dataset con las Hessianas de calibración: https://huggingface.co/datasets/tarekfurthy/mellum-hess
