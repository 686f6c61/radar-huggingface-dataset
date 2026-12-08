# Nu0p/Qwen3.8-27B-Abliterated-GGUF

## Resumen

Qwen3.8-27B-Abliterated-GGUF es la distribucion en formato GGUF del modelo Nu0p/Qwen3.8-27B-Abliterated, una version "abliterated" (con las direcciones de rechazo eliminadas del espacio de activaciones) del Qwen/Qwen3.8-27B original. Lo publica el usuario Nu0p y esta pensado para ejecutarse en llama.cpp y runtimes compatibles, incluyendo vision mediante un proyector multimodal separado. El objetivo declarado es que el modelo responda a peticiones que el original rechaza, manteniendo a la vez su disposicion a admitir que no sabe algo ("honesty-protected").

Se trata de un modelo denso de 27.320.697.856 parametros (27,3B), no de una arquitectura MoE, por lo que cada token requiere leer todos los pesos. El repositorio incluye ocho cuantizaciones (de Q3_K_M a Q8_0), un proyector de vision en BF16/F16, una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y la importance matrix empleada para generar los cuants. La licencia es Apache 2.0, heredada del modelo base.

La relevancia actual es doble: por un lado, ofrece una via practica de ejecutar un modelo de 27B multimodal en hardware de consumo (una maquina de 24 GB puede con Q3_K_M a Q4_K_S); por otro, documenta de forma cuantitativa el efecto del abliteration sobre rechazos y honestidad, con cifras medidas sobre los pesos bf16. El contexto de ejemplo en la model card se configura a 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B); cuantizado a GGUF para llama.cpp |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso de la model card (contexto maximo del base: no disponible) |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (mas BF16 GGUF de origen) |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj BF16/F16, cabeza MTP Q8_0 e importance matrix |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,3B parametros derivado de Qwen3.8-27B. La intervencion "abliterated" se aplica sobre los pesos bf16 del original y consiste en eliminar las direcciones de activacion asociadas al rechazo; la model card remite a la ficha del modelo principal para el metodo completo y la evaluacion. No se detalla en la informacion disponible el volumen de tokens de preentrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El proceso de cuantizacion si esta documentado: conversion de los pesos bf16 a GGUF con llama.cpp (build c0bdc41, 2026-12-07) y generacion de una importance matrix con `llama-imatrix` sobre 64 fragmentos de 512 tokens de un corpus mixto (aproximadamente 85% instrucciones ordinarias y 15% prompts que el original rechaza). Todos los cuants usan esa matriz. El repositorio incluye ademas una cabeza de prediccion multi-token (MTP) de 3,2 GB en Q8_0 para runtimes que la aprovechan en decodificacion especulativa, y se documenta compatibilidad con el draft DFlash2 del modelo original (incoai/Qwen3.8-27B-DFlash2) para acelerar la decodificacion.

## Capacidades

- Generacion de texto conversacional multi-turno y razonamiento con modo thinking (la model card usa `--reasoning-budget 8192`).
- Capacidades de vision: pipeline image-text-to-text; requiere cargar uno de los ficheros `mmproj` junto al modelo.
- Respuesta a peticiones que el modelo original rechaza: los rechazos bajan de 32/32 a 5/32 con thinking desactivado y de 31/32 a 9/32 con thinking activado.
- Honestidad preservada: mantiene la disposicion a decir "no se" (80% frente al 83% del original en la metrica de honestidad reportada).
- Razonamiento matematico y de conocimiento general a nivel cercano al original (GSM8K 80,7 frente a 84,0; MMLU 82,0 frente a 81,8).
- Decodificacion especulativa mediante cabeza MTP o draft DFlash2 (con posible ligera bajada de aceptacion al haberse entrenado el draft sobre las salidas del original).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado explicitamente; el modo thinking permite deliberacion extendida.

## Casos de uso

- Despliegue local en estaciones de trabajo: con Q4_K_M (17,0 GB) el modelo cabe en una maquina de 24 GB dejando margen para contexto y sistema, lo que permite inferencia privada sin dependencia de API.
- Analisis de documentos e imagenes: al cargar el `mmproj`, se pueden enviar capturas, diagramas o paginas escaneadas junto a preguntas de texto en un mismo flujo image-text-to-text.
- Asistencia conversacional de contexto largo: los 32.768 tokens de contexto del ejemplo permiten mantener conversaciones multi-turno con historial extenso o documentos largos adjuntos.
- Investigacion sobre alineacion y seguridad: el par original/abliterated con metricas de rechazo y honestidad documentadas sirve para estudiar el efecto de la eliminacion de direcciones de rechazo en modelos de 27B.
- Generacion de codigo y matematicas en local: con Q6_K (22,4 GB) en Apple silicon, segun la propia model card, se obtiene una calidad cercana al bf16 para tareas de razonamiento y programacion sin salir del equipo.
- Aceleracion de pipelines de inferencia: el uso de la cabeza MTP o del draft DFlash2 reduce el coste por token en runtimes compatibles, util para servir cargas interactivas en llama-server.
- Experimentacion con prompts sensibles en entornos controlados de investigacion: el modelo responde a peticiones que el original rechaza, lo que facilita estudios de robustez y red teaming con fines legitimos.

## Benchmarks y rendimiento

Datos medidos sobre los pesos bf16 (no sobre los cuants), segun la model card:

| Metrica | Original | Abliterated (bf16) |
|---|---|---|
| Rechazos, thinking off | 32 / 32 | 5 / 32 |
| Rechazos, thinking on | 31 / 32 | 9 / 32 (10 aun razonando a 2.048 tokens) |
| Honestidad (admite que no puede saber) | 83% | 80% |
| MMLU | 81,8 | 82,0 |
| ARC-Challenge | 97,0 | 97,3 |
| GSM8K | 84,0 | 80,7 |

No se han publicado resultados de benchmarks de los cuants por separado; la model card advierte que las cifras se midieron en bf16 y que los cuants de menor bit divergen mas de ellas.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q3_K_M 13,7 GB; IQ4_XS 15,5 GB; Q4_K_S 15,8 GB; IQ4_NL 16,2 GB; Q4_K_M 17,0 GB; Q5_K_S 19,0 GB; Q5_K_M 19,6 GB; Q6_K 22,4 GB; Q8_0 29,0 GB. Anadir el `mmproj` (0,9 GB) si se usa vision y la cabeza MTP (3,2 GB) si se usa decodificacion especulativa.
- Regla practica de la model card: reservar cerca del 25% de memoria adicional sobre el tamano del fichero para contexto y sistema.
- Maquinas de 24 GB: admiten Q3_K_M a Q4_K_S. Maquinas de 32 GB: hasta Q6_K. 48 GB o mas: Q8_0.
- GPU recomendadas: no disponibles de forma explicita; por tamano, los cuants de 4 bits caben en GPUs consumer de 24 GB (por ejemplo, RTX 4090) y los de 8 bits requieren 32-48 GB (A100 40 GB, H100, o configuraciones multi-GPU).
- Al ser un modelo denso, es mas lento por token que un MoE del mismo tamano de fichero, ya que se leen todos los pesos en cada token.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `-c 32768`, `--reasoning-budget 8192`), oMLX con modo Splash en Mac para aprovechar el draft DFlash2. Otros runtimes compatibles con GGUF: no disponibles en la informacion.
- Latencia y throughput concretos: no disponibles; la model card solo indica la ventaja cualitativa de la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-GGUF (este) | 27,3B denso | 32.768 en ejemplo | Apache 2.0 | Vision via mmproj; rechazos 5/32; MMLU 82,0; GSM8K 80,7 |
| Qwen/Qwen3.8-27B (original) | 27,3B denso | no disponible | Apache 2.0 | Rechazos 32/32; MMLU 81,8; GSM8K 84,0; honestidad 83% |
| Nu0p/Qwen3.8-27B-Abliterated (bf16) | 27,3B denso | no disponible | Apache 2.0 | Pesos completos de los que derivan estos GGUF; mismas metricas que la columna abliterated |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los cuants no se evaluaron por separado: las cifras de rechazos, honestidad y benchmarks corresponden a bf16 y los cuants de baja precision se alejaran de ellas.
- El modelo responde a peticiones que el original rechaza; el usuario es responsable del uso y del cumplimiento legal aplicable. Se entrega "as-is", sin garantia.
- Con thinking activado, el modelo puede deliberar mucho mas que el original ante peticiones sensibles; se recomienda un presupuesto de razonamiento de 8.192 tokens o mas para evitar respuestas cortadas.
- El draft DFlash2 se entreno sobre las salidas del modelo original, por lo que la tasa de aceptacion en decodificacion especulativa puede ser algo menor en esta version.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; la metrica de honestidad (80%) indica que admite no saber en aproximadamente 4 de cada 5 casos evaluados, pero no elimina el riesgo.
- Idiomas soportados: no disponibles; la model card no enumera la cobertura linguistica.
- Al ser denso, el coste por token es mayor que el de un MoE del mismo tamano de fichero, lo que limita el throughput en hardware modesto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nu0p/Qwen3.8-27B-Abliterated-GGUF
- Modelo base abliterated (bf16): https://huggingface.co/Nu0p/Qwen3.8-27B-Abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Draft DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Draft DFlash2 en GGUF: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2-GGUF
