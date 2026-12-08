# the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-LoRA

## Resumen

BUSTA-BB-Nemotron-3-Nano es un adaptador LoRA (PEFT) entrenado por The MITRE Corporation sobre el modelo base NVIDIA Nemotron-3-Nano-30B-A3B-BF16. Su tarea es muy concreta: dado el desensamblado de un bloque básico de x86-64 y un estado de registro de salida deseado, el modelo predice los valores de los registros de entrada y etiqueta cada registro como "conocible" o "desconocible". Forma parte del proyecto BUSTA (Basic-block Understanding and State Analysis), orientado a razonamiento sobre ejecución de programas a bajo nivel y a ingeniería inversa asistida.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 30 000 millones de parámetros totales y aproximadamente 3000 millones activos por token (de ahí el sufijo A3B), distribuido por NVIDIA en BF16. Sobre él, MITRE aplica un ajuste fino con GRPO (Group Relative Policy Optimization) y LoRA, una combinación que refuerza el formato estructurado de salida y la precisión de las predicciones de registros frente al modelo base.

Su relevancia práctica es doble: por un lado, demuestra que el ajuste fino con RL sobre un MoE grande mejora de forma sustancial tareas de razonamiento binario que los modelos generalistas resuelven mal; por otro, se publica junto a un dataset (BUSTA-BB-Execution, 17 801 ejemplos) y un artículo (arXiv:2610.36288), lo que facilita la reproducibilidad. El adaptador pesa unos 207 MB y se distribuye bajo la NVIDIA Nemotron Open Model License, con las condiciones de redistribución que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Nemotron-3-Nano-30B-A3B); adaptador LoRA sobre atención y proyecciones |
| Parametros totales | 30 000 millones (modelo base); adaptador LoRA ~207 MB |
| Parametros activos | ~3000 millones por token (modelo base, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base en BF16) |
| Idiomas soportados | en |
| Licencia | nvidia-open-model-license (el paper menciona Apache-2.0 para los fine-tunes; consultar términos) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); pesos fusionados también disponibles en repo separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre NVIDIA Nemotron-3-Nano-30B-A3B-BF16, un transformer con arquitectura Mixture-of-Experts de 30 000 millones de parámetros totales y unos 3000 millones activos por token. El ajuste se realiza mediante LoRA combinado con GRPO, un algoritmo de optimización por refuerzo que compara grupos de respuestas para maximizar una recompensa; en este caso la recompensa puntúa la corrección de los valores de registro predichos y la etiqueta conocible/desconocible.

Los datos de entrenamiento proceden de ejecuciones emuladas de bloques básicos extraídos de binarios Windows PE del corpus Assemblage. El dataset distribuido contiene 17 801 ejemplos (15 243 de entrenamiento, 2076 de validación y 482 de test) provenientes de 31 binarios fuente con licencias permisivas. Los splits están separados por función fuente para evitar fuga de información. La innovación técnica principal es el uso de RL con recompensa específica de dominio para forzar salidas estructuradas y etiquetado de incertidumbre (registros desconocibles), algo que los modelos base no hacen de forma fiable.

## Capacidades

- Predicción de valores de registros de entrada para un bloque básico x86-64 dado su desensamblado y un estado de salida objetivo.
- Etiquetado de cada registro como conocible o desconocible, reconociendo cuándo varios valores de entrada son compatibles con la misma salida.
- Generación de salida estructurada (parseable) con alta tasa de validez (99,8 % en la evaluación del paper).
- Razonamiento sobre semántica de instrucciones x86-64 a nivel de bloque básico.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la tarea evaluada es de un solo bloque).
- Capacidades multilingües: limitadas al inglés (idioma declarado: en).
- Capacidad especial: modo de etiquetado de incertidumbre (knowable/unknowable) integrado en la salida.

## Casos de uso

- Análisis de malware: dado el desensamblado de un bloque sospechoso y un estado de registro de interés, el modelo infiere qué valores de entrada podrían producirlo, ayudando a reconstruir flujos de datos en binarios ofuscados.
- Ingeniería inversa de binarios PE: permite generar hipótesis sobre estados de registro previos a un bloque, acelerando la reconstrucción manual de funciones en herramientas como Ghidra o IDA.
- Verificación de parches: comparar el comportamiento de un bloque antes y después de un parche prediciendo los registros de entrada esperados en cada versión.
- Generación de casos de prueba para emuladores: las predicciones de registros de entrada sirven como semillas para pruebas de ejecución simbólica o emulación (p. ej. Unicorn, QEMU).
- Investigación en razonamiento de programas: base para experimentos sobre cómo los modelos pequeños/MoE razonan sobre semántica de bajo nivel, con dataset y paper reproducibles.
- Detección de desviaciones en análisis dinámico: contrastar los registros predichos con los observados en ejecución para señalar bloques con comportamiento anómalo.
- Formación y docencia en análisis binario: usar el modelo como asistente que explica qué entradas producen una salida dada en un bloque concreto.

## Benchmarks y rendimiento

Resultados del paper (Tabla 1) sobre 635 ejemplos retenidos del split de test. "Valid" es la tasa de respuestas parseables; "Coverage" el porcentaje de registros esperados predichos; las tres últimas columnas miden precisión en valores conocibles, etiquetas y valores desconocibles.

| Modelo | Valid | Coverage | Knowable value | Labels | Unknowable value |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen3-1.7B (base) | 97,2 % | 77,8 % | 73,2 % | 59,5 % | 6,3 % |
| BUSTA-BB-Qwen3-1.7B | 94,1 % | 89,4 % | 85,3 % | 72,8 % | 10,2 % |
| Nemotron-3-Nano (base) | 72,0 % | 68,3 % | 63,3 % | 58,4 % | 9,3 % |
| BUSTA-BB-Nemotron-3-Nano | 99,8 % | 99,5 % | 95,2 % | 91,2 % | 11,8 % |

## Requisitos de hardware

- El adaptador LoRA ocupa ~207 MB; el modelo base Nemotron-3-Nano-30B-A3B-BF16 requiere aproximadamente 60 GB de VRAM en BF16 (30 000 millones de parámetros × 2 bytes), más el adaptador.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2× A100 40 GB, 2× RTX 4090 24 GB con tensor parallelism). No cabe en una única GPU de consumo de 24 GB en BF16.
- En consumer GPU solo sería viable con cuantización agresiva del modelo base (p. ej. 4 bits, ~15-18 GB), aunque el adaptador está entrenado en BF16 y la cuantización puede degradar la precisión de la tarea.
- Opciones de despliegue: transformers + PEFT (recomendado por el autor), vLLM o TGI para el modelo base con adaptadores LoRA, llama.cpp/Ollama si se generan pesos GGUF del modelo fusionado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tarea BUSTA-BB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUSTA-BB-Nemotron-3-Nano (este) | 30B MoE (3B activos) | no disponible | 95,2 % valor conocible; 91,2 % etiquetas | nvidia-open-model-license | Hugging Face (adaptador + fusionado) |
| BUSTA-BB-Qwen3-1.7B | 1,7B denso | no disponible | 85,3 % valor conocible; 72,8 % etiquetas | Apache-2.0 (según paper) | Hugging Face |
| Nemotron-3-Nano (base) | 30B MoE (3B activos) | no disponible | 63,3 % valor conocible; 58,4 % etiquetas | nvidia-open-model-license | Hugging Face |
| Qwen3-1.7B (base) | 1,7B denso | no disponible | 73,2 % valor conocible; 59,5 % etiquetas | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La evaluación cubre únicamente bloques básicos individuales de binarios Windows PE x86-64; el rendimiento en otras arquitecturas, ejecución multi-bloque y programas completos no está medido.
- El modelo puede omitir registros, devolver salidas mal formadas o dar valores incorrectos; cada predicción debe tratarse como candidata y verificarse de forma independiente cuando la corrección sea crítica.
- La precisión en valores de registros desconocibles es baja (11,8 %), por lo que la etiqueta "desconocible" no es fiable como clasificador.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse solo con binarios PE de un corpus concreto (31 binarios), puede generalizar mal fuera de esa distribución.
- Idioma limitado al inglés.
- Licencia: el modelo base está bajo NVIDIA Nemotron Open Model License, que impone condiciones para redistribuir derivados; el paper menciona Apache-2.0 para los fine-tunes, pero conviene consultar los términos de los artefactos publicados antes de uso comercial.
- El adaptador requiere ensamblarse con el modelo base (o usar los pesos fusionados del repo separado); no es un modelo autónomo.
- Fecha de publicación reciente (diciembre de 2026) y cero descargas/likes: ecosistema y validación comunitaria aún inexistentes.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-LoRA
- Pesos fusionados: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano
- Dataset BUSTA-BB-Execution: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Modelo base NVIDIA Nemotron-3-Nano-30B-A3B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper (arXiv): https://arxiv.org/abs/2610.36288
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
