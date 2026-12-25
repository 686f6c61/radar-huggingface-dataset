# V3sr/GLM-5.4-DFlash2-chonk-GGUF

## Resumen
V3sr/GLM-5.4-DFlash2-chonk-GGUF es un drafter especulativo cuantizado en formato GGUF, derivado de Inferact/GLM-5.4-DFlash2 (y este a su vez del modelo base zai-org/GLM-5.4). No es un modelo de uso independiente: su función es acompañar al modelo principal V3sr/GLM-5.4-chonk-GGUF para acelerar la generación de texto mediante decodificación especulativa con el motor chonk.cpp.

El drafter cuenta con 5 capas (arquitectura `dflash`), 81 tensores, `block_size=8` y un total de 1.921.442.432 parámetros según los metadatos del Hub. Los pesos están disponibles en tres cuantizaciones: Q4_K_M (1080 MiB), Q8_0 (1956 MiB) y BF16 (3674 MiB), lo que facilita su despliegue junto con el modelo objetivo, incluso en GPUs de 24 GB.

Es relevante para desarrolladores que buscan reducir la latencia de inferencia en producción sin necesidad de un segundo modelo completo: el drafter sonda cinco capas específicas del modelo objetivo (`target_layer_ids=[82,88,94,100,106]`) y propone tokens que el modelo principal verifica en paralelo. Su licencia MIT y su inclusión de sumas SHA-256 hacen que sea fácil de auditar e integrar en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | dflash (drafter especulativo de 5 capas, `block_size=8`) |
| Parametros totales | 1.921.442.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Modelo base | Inferact/GLM-5.4-DFlash2, zai-org/GLM-5.4 |
| Libreria | gguf / chonk.cpp |
| Target layer ids | [82, 88, 94, 100, 106] |
| Mask token id | 154856 |
| Token tensores | 81 (5 capas) |
| Tamano del repo | 7.0 GB |

Tamanos de los ficheros GGUF:

| Fichero | Tamano (MiB) | Cuantizacion |
|---|---:|---|
| `GLM-5.4-DFlash2-Q4_K_M.gguf` | 1080.23 | Q4_K_M |
| `GLM-5.4-DFlash2-Q8_0.gguf` | 1956.85 | Q8_0 |
| `GLM-5.4-DFlash2-BF16.gguf` | 3674.47 | BF16 |

## Arquitectura y entrenamiento
La arquitectura es un drafter especulativo `dflash` de 5 capas y 81 tensores. Emplea el mecanismo de decodificación especulativa común en este tipo de modelos: propone bloques de hasta 8 tokens (`block_size=8`) a partir de las activaciones de cinco capas concretas del modelo objetivo (`[82,88,94,100,106]`) y de un token de máscara (`mask_token_id=154856`). El modelo principal (V3sr/GLM-5.4-chonk-GGUF) verifica esas propuestas en una única pasada, de modo que se reducen las iteraciones de decode.

Esta ficha es una cuantización del modelo original Inferact/GLM-5.4-DFlash2, realizada por V3sr usando el motor chonk.cpp. No se dispone de detalles del entrenamiento del drafter original (tokens de entrenamiento, composición del dataset, si hubo RLHF/DPO o continua). Los pesos pertenecen a Inferact/GLM-5.4-DFlash2 y la relación con zai-org/GLM-5.4 es indirecta (el drafter se apoya en el modelo base primario). No hay innovaciones documentadas adicionales más allá del uso de decodificación especulativa.

## Capacidades
- Generación de texto: no genera por sí solo; actúa como asistente de decodificación del modelo objetivo.
- Decodificación especulativa: propone bloques de hasta 8 tokens que el modelo principal valida, reduciendo la latencia.
- Compatibilidad con chonk.cpp: diseñado para el motor chonk.cpp (integración documentada en el repo del autor).
- Sintonización de capas: el drafter se conecta a las capas 82, 88, 94, 100 y 106 del modelo objetivo.
- `mask_token_id=154856`: mecanismo de enmascaramiento integrado para construir propuestas.
- Tool calling / function calling: no disponible como capacidad del drafter (depende del modelo principal).
- Capacidades multilingües: no disponibles.
- Capacidades de visión, audio o thinking: no disponibles.

## Casos de uso
- Reducción de latencia en servidores de generación: usar el drafter Q8_0 o Q4_K_M junto con GLM-5.4-chonk para disminuir el tiempo medio por token en aplicaciones interactivas (chat, autocompletado), manteniendo la calidad del modelo grande.
- Despliegue en GPUs de 24 GB: combinando Q4_K_M (1.05 GiB) con el modelo principal cuantizado, cabe en RTX 4090 o A6000 para inferencia de un modelo mucho mayor sin sobrepasar memoria.
- Sistemas de agente en producción: dentro de bucles de razonamiento multi-step donde la latencia por iteración es crítica, el drafter acelera cada paso de generación sin cambiar la trayectoria del modelo principal.
- Evaluación de motores y cuantizaciones: comparar el impacto del drafter (BF16 vs Q8_0 vs Q4_K_M) en throughput y aceptación de tokens especulados, útil para benchmarks internos.
- Edge / on-premise: en entornos donde no se permite enviar datos a la nube, el drafter permite acelerar generación local siempre que el modelo objetivo esté desplegado con chonk.cpp.
- Prototipado de pipelines de decodificación especulativa: servir de ejemplo reproducible para implementar especulación con capas objetivo personalizadas y verificar la latencia en distintos `block_size`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para el drafter: ~1.05 GiB (Q4_K_M), ~1.91 GiB (Q8_0), ~3.67 GiB (BF16), además de la VRAM del modelo objetivo (GLM-5.4-chonk-GGUF).
- GPU recomendadas: el autor indica pensando en GPUs de 24 GB (RTX 4090, RTX A6000, L4), donde el drafter convive con el modelo principal cuantizado.
- Cabe en consumer GPU: sí, en GPUs de 24 GB siempre que el modelo objetivo cuantizado también quepa; el drafter en Q4_K_M supone solo ~1 GiB adicional.
- Opciones de despliegue: chonk.cpp es el motor recomendado por el autor; no se documentan otras integraciones (llama.cpp, vLLM, Ollama, TGI) para este drafter en la información proporcionada.
- Latencia y throughput estimados: no disponibles (no hay mediciones publicadas). La ganancia esperada depende del ratio de aceptación del drafter y del motor utilizado.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizaciones | Contexto | Licencia | Funcion |
|---|---|---|---|---|---|
| V3sr/GLM-5.4-DFlash2-chonk-GGUF | 1.92B parametros; 1.05-3.67 GiB | Q4_K_M, Q8_0, BF16 (GGUF) | no disponible | MIT | Drafter especulativo para GLM-5.4-chonk |
| Inferact/GLM-5.4-DFlash2 | no disponible | no disponible | no disponible | no disponible | Drafter original (upstream) |
| V3sr/GLM-5.4-chonk-GGUF | no disponible | GGUF (chonk) | no disponible | no disponible | Modelo objetivo compatible |
| zai-org/GLM-5.4 | no disponible | no disponible | no disponible | no disponible | Modelo base original |

La comparativa con otros drafters especulativos de propósito general no está disponible en la información proporcionada. La diferencia clave de este drafter frente al original es su formato GGUF y su disponibilidad en tres cuantizaciones para el motor chonk.cpp.

## Limitaciones y advertencias
- No es un modelo autónomo: si se carga sin el modelo principal compatible (V3sr/GLM-5.4-chonk-GGUF) no produce texto utilizable. La dependencia de las capas objetivo (`[82,88,94,100,106]`) lo ata a una arquitectura específica.
- Sesgos conocidos: no disponibles; al heredar del modelo base, podría presentar los sesgos de zai-org/GLM-5.4, que no están documentados en esta ficha.
- Riesgo de alucinación: depende del modelo principal; el drafter solo propone tokens que el principal valida, por lo que no debería incrementar la tasa de alucinación, pero no hay mediciones publicadas.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: MIT para este repositorio, pero los pesos upstream pertenecen a Inferact/GLM-5.4-DFlash2; verificar la licencia de upstream antes de uso comercial.
- Advertencias de producción: el drafter solo aporta ganancia si el ratio de aceptación es alto; en GPU con poca VRAM, la cuantización Q4_K_M añade ~1 GiB y puede comprimir el margen disponible. Verificar checksums SHA-256 antes de desplegar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/V3sr/GLM-5.4-DFlash2-chonk-GGUF
- Modelo upstream del drafter: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Modelo base original: https://huggingface.co/zai-org/GLM-5.4
- Modelo principal compatible: https://huggingface.co/V3sr/GLM-5.4-chonk-GGUF
- Motor chonk.cpp: https://github.com/V3sr/chonk.cpp
- Discusión técnica del drafter: https://github.com/V3sr/chonk.cpp/discussions/18
- Contacto del autor: andy@v3sr.ca
