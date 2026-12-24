# pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF

## Resumen

Repositorio de cuantizaciones GGUF creado por el usuario pengsonal que reúne en un solo lugar dos familias de modelos "uncensored" derivadas de DeepSeek V4: por un lado, destilados de Qwen3.5 de 4B y 9B entrenados sobre respuestas de DeepSeek‑V4‑Pro y posteriormente abliterados con Heretic por xtools‑at; por otro, enlaces a cuantizaciones de los pesos completos de DeepSeek V4 y V4.1 Flash (MoE de 284B parámetros y 13B activos según la model card) alojados en repositorios de terceros.

El propósito del repo es ofrecer una guía de descarga "para todos los dispositivos": desde móviles con 4 GB de RAM hasta estaciones de trabajo con más de 128 GB, incluyendo ficheros mmproj para entrada de imagen. La model card aclara explícitamente la distinción entre destilados (modelos pequeños de Qwen3.5, **no** son el DeepSeek V4 real) y los pesos completos de DeepSeek V4/V4.1 Flash.

Es relevante ahora porque consolida en un único punto de entrada cuantizaciones Q3_K_M a Q8_0 de modelos abliterados, con tamaños desde 2,32 GB hasta 9,79 GB en los destilados, más referencias a ficheros de 86,72 GB en adelante para los modelos completos, todos compatibles con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Según model card: destilados basados en Qwen3.5 (4B y 9B); pesos completos DeepSeek V4 Flash, MoE de 284B parámetros totales y 13B activos |
| Parametros totales | 4.326.350.848 (destilado 4B, metadatos del Hub); 9B en destilado 9B; 284B en DeepSeek V4 Flash completo |
| Parametros activos | 13B en DeepSeek V4 Flash (MoE); no aplica a los destilados |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q6_K, Q8_0; mmproj Q8_0 para visión; Q2_K (Q2) en los modelos completos enlazados |
| Idiomas soportados | No disponible |
| Licencia | mixed-mit-apache-2.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Los destilados son modelos Qwen3.5 de 4B y 9B entrenados por Jackrong sobre respuestas generadas por DeepSeek‑V4‑Pro, y posteriormente "abliterados" por xtools‑at con la herramienta Heretic para reducir los rechazos. La model card subraya que no son el modelo DeepSeek V4 completo, sino aproximaciones pequeñas aptas para móviles y PC convencionales. Se ofrecen ficheros mmproj para habilitar entrada de imagen en llama.cpp.

Los modelos completos enlazados corresponden a los pesos reales de DeepSeek V4 Flash 0731 y V4.1 Flash 1017 con abliteración aplicada, distribuidos por huihui‑ai, AtomicChat y fraserprice. La model card cita a DeepSeek V4 Flash como un MoE de 284B parámetros con 13B activos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Entrada de imagen en los destilados si se descarga el fichero mmproj correspondiente (0,37 GB para 4B; 0,62 GB para 9B).
- Comportamiento "uncensored" (abliterado): reducción de rechazos en los modelos derivados.
- Compatibilidad con llama.cpp por formato GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi‑paso, modo thinking ni audio.

## Casos de uso

- Inferencia local en móviles: el destilado 4B Q3_K_M (2,32 GB) permite ejecutar un modelo conversacional en teléfonos con 4–6 GB de RAM mediante llama.cpp, sin depender de la nube.
- Portátiles modestos sin GPU: el destilado 9B Q3_K_M o Q4_K_M (4,74–5,78 GB) se ajusta a equipos con 8 GB de RAM dedicando la mayor parte al modelo.
- Estaciones con GPU consumer de 8–16 GB: los ficheros 9B Q6_K (7,56 GB) y Q8_0 (9,79 GB) aprovechan GPUs de 12–16 GB para generación de mayor fidelidad numérica.
- Análisis de imágenes en local: combinando el destilado 4B o 9B con su mmproj Q8_0 se habilita descripción o preguntas sobre imágenes sin salida a servicios externos.
- Experimentación con modelos abliterados: útil para investigadores que estudian el efecto de la abliteración sobre el comportamiento de rechazo en modelos pequeños.
- Evaluación comparativa de cuantizaciones: el repo ofrece los mismos pesos en Q3_K_M, Q4_K_M, Q6_K y Q8_0, facilitando medir la degradación por cuantización.
- Despliegue en servidores grandes: los enlaces a V4 Flash Q2 y V4.1 Flash 1017 Q2_K (86,72 GB en adelante) sirven para máquinas con 128–200 GB de RAM o multi‑GPU con 2x RTX Pro 6000 mediante vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Destilado 4B Q3_K_M: 2,32 GB en disco; apto para móviles con 4–6 GB de RAM.
- Destilado 4B Q4_K_M: 2,78 GB; recomendado para móviles con 8 GB o portátiles antiguos.
- Destilado 4B Q6_K / Q8_0: 3,56 GB / 4,61 GB; equipos con más margen de memoria.
- Destilado 9B Q3_K_M: 4,74 GB; ajustado en PC con 8 GB totales (la model card advierte que puede quedarse sin memoria y sugiere el 4B Q4_K_M como alternativa).
- Destilado 9B Q4_K_M: 5,78 GB; PC con 16 GB de RAM o GPU de 8 GB.
- Destilado 9B Q6_K: 7,56 GB; GPU de 12 GB.
- Destilado 9B Q8_0: 9,79 GB; GPU de 16 GB o 32 GB de RAM.
- Ficheros mmproj: 0,37 GB (4B) y 0,62 GB (9B).
- DeepSeek V4 Flash completo Q2: 86,72 GB; estación de trabajo con 128 GB o Mac.
- DeepSeek V4.1 Flash 1017 Q2_K: alrededor de 200 GB de servidor.
- Pesos completos para vLLM: multi‑GPU con 2x RTX Pro 6000 (según la model card).
- Regla indicada por el autor: tamaño del fichero más 1–2 GB de RAM/VRAM libres, más con contexto largo.
- Opciones de despliegue: llama.cpp (formato GGUF), vLLM para pesos completos y compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repo (destilado 4B/9B Heretic) | 4B y 9B (Qwen3.5) | No disponible | mixed-mit-apache-2.0 | GGUF en este repo |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4B | No disponible | No disponible | Modelo base en Hugging Face |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9B | No disponible | No disponible | Modelo base en Hugging Face |
| huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF | 284B MoE, 13B activos | No disponible | No disponible | GGUF en Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | No disponible | No disponible | No disponible | GGUF en Hugging Face |

No hay datos de benchmarks ni de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias

- Los destilados de 4B y 9B no son el DeepSeek V4 real; son modelos Qwen3.5 reentrenados sobre sus respuestas, por lo que la calidad y el conocimiento difieren de los pesos completos.
- La abliteración reduce los mecanismos de rechazo, lo que puede aumentar el riesgo de generar contenido problemático o inapropiado y desviarse de las directrices de seguridad originales.
- Al estar basados en cuantización Q3_K_M y Q4_K_M, los modelos pequeños sufren degradación adicional; el 9B Q3_K_M puede no caber operativamente en PC de 8 GB.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados en la información disponible.
- La licencia se declara como "mixed-mit-apache-2.0" y "other" en el Hub; la model card remite a un ancla local del repositorio. Debe revisarse antes de uso comercial, especialmente en los modelos completos enlazados (huihui‑ai, AtomicChat, fraserprice) cuyas licencias no se detallan aquí.
- Idioma y contexto soportados no documentados.
- Casos de uso sensible (médico, legal, finanzas) requieren supervisión humana por el sesgo propio de los modelos abliterados y del destilado.
- El repo es de cuantización y agregación, no de entrenamiento; la trazabilidad de las modificaciones Heretic y abliteración depende de los repositorios base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF
- Modelo base 4B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Modelo base 9B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- DeepSeek V4 Flash completo abliterado (huihui-ai): https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF
- DeepSeek V4.1 Flash 1017 completo (AtomicChat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- DeepSeek V4 Flash pesos completos (fraserprice): https://huggingface.co/fraserprice/DeepSeek-V4-Flash-Abliterated
- Fichero 4B Q3_K_M: https://huggingface.co/pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF/resolve/main/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.Q3_K_M.gguf?download=true
- Fichero 4B Q4_K_M: https://huggingface.co/pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF/resolve/main/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.Q4_K_M.gguf?download=true
- Fichero 4B Q6_K: https://huggingface.co/pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF/resolve/main/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.Q6_K.gguf?download=true
- Fichero 4B Q8_0: https://huggingface.co/pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF/resolve/main/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.Q8_0.gguf?download=true
- mmproj 4B Q8_0 (visión): https://huggingface.co/pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF/resolve/main/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.mmproj-Q8_0.gguf?download=true
- Fichero 9B Q3_K_M: https://huggingface.co/pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF/resolve/main/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic.Q3_K_M.gguf?download=true
- Fichero 9B Q4_K_M: https://huggingface.co/pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF/resolve/main/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic.Q4_K_M.gguf?download=true
- Fichero 9B Q6_K: https://huggingface.co/pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF/resolve/main/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic.Q6_K.gguf?download=true
- Fichero 9B Q8_0: https://huggingface.co/pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF/resolve/main/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic.Q8_0.gguf?download=true
- mmproj 9B Q8_0 (visión): https://huggingface.co/pengsonal/DeepSeek-V4-Uncensored-All-Devices-GGUF/resolve/main/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic.mmproj-Q8_0.gguf?download=true
