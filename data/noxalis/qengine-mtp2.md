# noxalis/qengine-mtp2

## Resumen

`noxalis/qengine-mtp2` es una cabeza de predicción multi-token (MTP, *multi-token prediction*) reentrenada para actuar como *draft model* en decodificación especulativa sobre el modelo base `Qwen/Qwen4-35B-A3B`. No es un modelo generativo autónomo: sustituye a la cabeza MTP original del checkpoint de Qwen4-35B-A3B como proponente de tokens borrador dentro del motor de inferencia `qengine`, un motor de inferencia en BF16 exacto diseñado para ejecutar ese modelo sobre dos NVIDIA DGX Spark.

Su relevancia radica en que acelera la decodificación sin alterar la salida: el motor verifica cada token propuesto contra el modelo completo en BF16, de modo que las salidas greedy son idénticas con o sin borradores y las muestreadas siguen la distribución del modelo fijada por semilla. La cabeza solo modifica cuántos tokens se aceptan por paso, es decir, la velocidad. El artefacto pesa 1,7 GB (1 714 630 920 bytes) en BF16 y contiene únicamente los tensores `mtp.*`, con los mismos nombres y formas que la cabeza MTP del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de predicción multi-token (MTP) sobre transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | No disponible (el artefacto contiene solo los tensores `mtp.*`; el modelo base es de 35B con 3B activos según su denominación) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las secuencias de entrenamiento se truncaron a 2048 tokens) |
| Tipos de cuantizacion | BF16 únicamente (el motor qengine es de inferencia BF16 exacta) |
| Idiomas soportados | Entrenado con texto de chat en inglés, francés, español, alemán, ruso e italiano, y código con predominio de Python |
| Licencia | Apache-2.0 (Copyright 2026 Alibaba Cloud para el modelo base) |
| Formato de pesos | safetensors (`mtp2.safetensors`, BF16) |

## Arquitectura y entrenamiento

La cabeza MTP se entrena tal como qengine la encadena durante el *drafting*: el paso 1 lee el estado oculto del modelo objetivo y los pasos k > 1 leen el estado de salida del paso k-1, con la atención viendo la caché tal como está durante la generación de borradores. El entrenamiento usa 4 pasos con pesos 1, 0,8, 0,64 y 0,5, y la pérdida se calcula sobre la distribución top-20 del modelo objetivo. Los pesos del modelo base Qwen4-35B-A3B permanecen congelados; solo se entrena la cabeza.

El procedimiento es de autodestilación sobre las propias salidas del objetivo. Los prompts provienen de datasets públicos de instrucciones muestreados con semillas fijas: `HuggingFaceH4/ultrachat_200k` (10 500 prompts), primeros turnos de usuario de `OpenAssistant/oasst2` en inglés, francés, español, alemán, ruso e italiano (unos 9 700) e `ise-uiuc/Magicoder-OSS-Instruct-75K` (4 000), deduplicados entre las dos rondas de recogida. Las respuestas las genera el propio Qwen4-35B-A3B a través de qengine en BF16 con temperatura muestreada de {0, 0,6, 0,6, 1,0}, top_k 20, top_p 0,95, modo *thinking* activado en el 15 % de los casos y hasta 700 tokens (1200 con *thinking*), produciendo 4 754 + 10 272 secuencias truncadas a 2048 tokens. Con `qengine dump` se registraron, para cada posición, los últimos estados ocultos del objetivo y sus logits top-20. El entrenamiento consta de dos etapas: la etapa 1 (mtp1) parte de la cabeza del checkpoint con el primer conjunto de datos, 2 épocas y lr 3e-5; la etapa 2 (mtp2) parte de mtp1 con ambos conjuntos, 1,5 épocas y lr 3e-5. Todo se ejecutó en una GPU DGX Spark en 2,5 h (etapa 1) y unas 4,5 h (etapa 2).

## Capacidades

- Decodificación especulativa como *draft proposer*: propone hasta 4 tokens por paso que el motor qengine verifica contra el modelo completo en BF16.
- No decide tokens de salida: las salidas greedy son idénticas con esta cabeza, con la cabeza original del checkpoint o sin borradores; las muestreadas siguen la distribución del modelo y quedan fijadas por la semilla.
- Mejora de velocidad de decodificación: 81-131 tokens/s en flujo único sobre dos DGX Spark según el texto.
- Acuerdo top-1 con el siguiente token del objetivo de 0,765 en el rango 1, frente a 0,727 de la cabeza original del checkpoint.
- Cobertura multilingüe de entrenamiento en inglés, francés, español, alemán, ruso e italiano, más código con predominio de Python.
- No dispone de capacidades propias de generación, razonamiento, tool calling ni agentes: depende íntegramente de Qwen4-35B-A3B.

## Casos de uso

- Aceleración de inferencia de Qwen4-35B-A3B en producción: sustituyendo la cabeza MTP del checkpoint por `mtp2.safetensors` mediante la variable `QE_MTP_WEIGHTS` de qengine, se obtienen 81-131 tokens/s en decodificación sin cambiar las salidas del modelo, lo que reduce la latencia percibida en servicios de chat.
- Servicios de chat interactivo con requisitos de reproducibilidad: al ser la verificación exacta en BF16, las respuestas greedy son idénticas a las del modelo sin borradores, lo que permite acelerar sin comprometer auditorías ni comparaciones de salida.
- Despliegue en clústeres de dos DGX Spark: es el escenario para el que se entrenó, con el instalador de qengine descargando automáticamente el repositorio mediante `DRAFT_HF_REPO=noxalis/qengine-mtp2`.
- Generación de código asistida en Python: el entrenamiento incluye 4 000 prompts de Magicoder-OSS-Instruct-75K, por lo que la tasa de aceptación de borradores es mayor en código Python que en otros dominios.
- Evaluación de motores de decodificación especulativa: sirve como referencia para medir tasas de aceptación por rango de borrador (0,765, 0,680, 0,630 y 0,595 en los rangos 1 a 4) frente a cabezas alternativas.
- Experimentos de autodestilación de cabezas MTP: los scripts de entrenamiento en `training/mtp2/` del repositorio de qengine documentan el pipeline completo (generación de respuestas, volcado de estados ocultos y entrenamiento en dos etapas) replicable para otros modelos.

## Benchmarks y rendimiento

Evaluación sobre secuencias retenidas (3 % de cada conjunto de datos, 335 839 posiciones), con el acuerdo top-1 del borrador con el siguiente token del objetivo por rango de borrador:

| Rango | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Cabeza propia del checkpoint | 0,727 | 0,486 | 0,287 | 0,195 |
| mtp2 | 0,765 | 0,680 | 0,630 | 0,595 |

La primera fila corresponde al conjunto retenido de la etapa 1, donde la cabeza del checkpoint se midió antes del entrenamiento. En qengine, en flujo único sobre dos DGX Spark, mtp2 proporciona 81-131 tokens/s de decodificación según el texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto de la cabeza ocupa 1,7 GB en BF16 y debe sumarse a la memoria del modelo base Qwen4-35B-A3B (35B parámetros en BF16).
- GPU recomendadas: dos NVIDIA DGX Spark, el entorno para el que se entrenó y evaluó.
- GPU de consumo: no disponible; no hay datos de ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: exclusivamente el motor qengine (`QE_MTP_WEIGHTS`, con `DRAFT_HF_REPO=noxalis/qengine-mtp2` en el instalador). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 81-131 tokens/s de decodificación en flujo único sobre dos DGX Spark, según las condiciones descritas en el README de qengine.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| noxalis/qengine-mtp2 | Cabeza MTP para decodificación especulativa | No disponible (artefacto de 1,7 GB BF16) | No disponible | Acuerdo top-1 de 0,765 en rango 1; 81-131 tokens/s en dos DGX Spark | Apache-2.0 | Hugging Face, 0 descargas |
| Cabeza MTP original de Qwen4-35B-A3B | Cabeza MTP incluida en el checkpoint | No disponible | No disponible | Acuerdo top-1 de 0,727 en rango 1 | Apache-2.0 | Incluida en Qwen/Qwen4-35B-A3B |
| Otros borradores para Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo es útil con Qwen4-35B-A3B; con cualquier otro modelo no tiene sentido.
- Entrenada con texto de chat en inglés, francés, español, alemán, ruso e italiano y código con predominio de Python; la tasa de aceptación es menor en otros idiomas y dominios, lo que afecta solo a la velocidad y nunca a la corrección.
- Los prompts de benchmark de `bench/speed.py` de qengine se escribieron después del entrenamiento de esta cabeza y no están en sus datos; no consta si los dos prompts de la tabla del 13 de diciembre de 2026 lo estaban.
- Depende del motor qengine y de la infraestructura de dos DGX Spark para la que se diseñó; no hay evidencia de funcionamiento en otros motores.
- Riesgo de alucinación: no aplica directamente, ya que la cabeza no decide tokens de salida; cualquier error de generación proviene del modelo base verificado.
- Restricciones de licencia: Apache-2.0, compatible con uso comercial, con Copyright 2026 Alibaba Cloud para el modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/noxalis/qengine-mtp2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio qengine: https://github.com/NoxalisLab/qengine
- Scripts de entrenamiento: https://github.com/NoxalisLab/qengine/tree/main/training/mtp2
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
