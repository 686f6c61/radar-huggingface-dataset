# StuartRiffle/Inkling-2-Mini-Flashbang

## Resumen

Inkling-2-Mini-Flashbang es un paquete de pesos cuantizados del modelo base `thinkingmachines/Inkling-2-Mini`, preparado por el desarrollador StuartRiffle para su motor de inferencia Flashbang. No se trata de un modelo entrenado desde cero, sino de un reempaquetado de los GGUF cuantizados publicados por Unsloth, con el formato específico que exige Flashbang: un ZIP sin compresión que contiene los bytes de los tensores, la capa MTP (con su drafter DSpark en Q8_0), el codificador de visión, el tokenizador y la plantilla de chat.

La relevancia de este paquete es logística: Flashbang es un servidor local compatible con la API de OpenAI orientado a NVIDIA GPUs y diseñado para maximizar el rendimiento con muchos agentes concurrentes. Los pesos no son cargables por llama.cpp ni por otros motores estándar, lo que convierte a este repositorio en un artefacto utilizable únicamente dentro de ese ecosistema.

Además de los pesos cuantizados en Q2, Q3, Q4 y Q8, cada paquete incluye una abliteración comunitaria (OpenUncensored/Inkling-2-Mini-Uncensored) aplicada como ediciones de pocos MB sobre los pesos originales, que Flashbang aplica en tiempo de ejecución si se activa el ajuste `abliterated` (desactivado por defecto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini; incluye capa MTP con drafter DSpark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2, Q3, Q4, Q8 (derivados de UD-Q2_K_XL, UD-Q3_K_XL, UD-Q4_K_XL y UD-Q8_K_XL de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete `.flashbang.zip` (ZIP sin compresión con bytes de tensores GGUF, capa MTP, codificador de visión, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura interna del modelo base `thinkingmachines/Inkling-2-Mini`, ni sobre su número de parámetros, composición del dataset de entrenamiento o método de alineación (RLHF, DPO u otros). El paquete sí revela dos componentes estructurales: una capa MTP (multi-token prediction) con un drafter DSpark en cuantización Q8_0, que sugiere decodificación especulativa para acelerar la generación, y un codificador de visión, lo que implica capacidades multimodales en el modelo base.

El entrenamiento del modelo base no está documentado en la información proporcionada. La única modificación conocida sobre los pesos originales es la abliteración de OpenUncensored, que proyecta dos direcciones de rechazo fuera de la salida de atención de las capas 4 a 23. Esta edición no forma parte de los pesos por defecto y solo se aplica si el usuario activa el ajuste correspondiente en Flashbang.

## Capacidades

- Generación de texto y razonamiento (inferido del modelo base, sin detalles verificables).
- Capacidades multimodales: el paquete incluye un codificador de visión, lo que indica soporte de entrada de imágenes.
- Decodificación especulativa mediante la capa MTP con drafter DSpark incluida en el paquete.
- Compatibilidad con la API de OpenAI a través del servidor Flashbang.
- Soporte de etiquetas think en la plantilla de chat (mencionadas en la model card del ecosistema).
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada.
- Modo abliterado opcional: elimina direcciones de rechazo en las capas 4 a 23, con el resultado medido de que en 100 peticiones dañinas del test split de `mlabonne/harmful_behaviors` (con thinking desactivado), el modelo Q4 rechazó 100 con la abliteración desactivada y 23 con ella activada.

## Casos de uso

- Despliegue local multiagente en NVIDIA GPU: Flashbang está construido para throughput con muchos agentes concurrentes, por lo que este paquete encaja en escenarios donde varios procesos consumen la API de OpenAI de forma simultánea desde una sola máquina.
- Integración en aplicaciones que ya hablan la API de OpenAI: al ser compatible, se puede sustituir el endpoint remoto por el local sin reescribir el cliente.
- Evaluación de cuantizaciones Q2 a Q8: al ofrecer cuatro niveles del mismo modelo, permite medir el compromiso entre calidad y requisitos de memoria en el mismo motor.
- Investigación sobre abliteración: el paquete permite comparar el comportamiento del modelo stock frente al abliterado activando o desactivando el ajuste, con la métrica de rechazos ya reportada.
- Procesamiento de imágenes en local: el codificador de visión incluido permite flujos de análisis visual sin salida a servicios externos.
- Aceleración de generación con decodificación especulativa: la capa MTP con drafter DSpark está pensada para reducir latencia en producción, útil en aplicaciones interactivas.
- Escenarios sin moderación propia: la variante abliterada está pensada para entornos donde el operador aporta su propio sistema de moderación, según indica la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de evaluación presente es el recuento de rechazos sobre 100 peticiones dañinas de `mlabonne/harmful_behaviors` (test split, thinking desactivado) para la cuantización Q4: 100 rechazos con la abliteración desactivada y 23 con ella activada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 135,9 GB en total, lo que corresponde a la suma de los cuatro paquetes (Q2, Q3, Q4 y Q8); cada paquete individual debe descargarse por separado.
- GPU recomendadas: NVIDIA, por requisito del motor Flashbang. No se especifican modelos concretos en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente Flashbang (instalador disponible en su página de releases para Windows). Los pesos no son GGUFs estándar y llama.cpp u otros motores no pueden cargarlos.
- Latencia y throughput: no disponibles. El motor está optimizado para throughput con agentes concurrentes y el paquete incluye decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Flashbang | no disponible | no disponible | Apache 2.0 | `.flashbang.zip` | Solo motor Flashbang |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | GGUF (UD-Q2_K_XL a UD-Q8_K_XL) | llama.cpp y motores GGUF |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | no disponible | ediciones de abliteración | Hugging Face |

La diferencia práctica entre estas variantes no es de calidad del modelo, sino de formato y motor: el paquete de Flashbang solo funciona en Flashbang, mientras que los GGUF de Unsloth son la vía estándar para llama.cpp y derivados.

## Limitaciones y advertencias

- Los pesos no son GGUFs convencionales: llama.cpp y otros motores no pueden cargarlos. Solo funcionan con Flashbang.
- El paquete requiere NVIDIA GPU y, en Windows, el instalador de Flashbang.
- La variante abliterada elimina las salvaguardas integradas: con ella activada, el modelo responde a la mayoría de peticiones que el modelo stock rechaza (23 rechazos frente a 100 en la prueba citada). Solo debe usarse con moderación propia.
- La abliteración está desactivada por defecto en Flashbang.
- No hay información sobre sesgos, riesgo de alucinación, límites de contexto ni cobertura de idiomas del modelo base.
- La licencia Apache 2.0 se hereda del modelo base; no se detallan restricciones adicionales.
- El repositorio no tiene descargas ni likes registrados, y no se ha publicado pipeline ni documentación de evaluación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StuartRiffle/Inkling-2-Mini-Flashbang
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Abliteración comunitaria: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Motor Flashbang: https://github.com/StuartRiffle/Flashbang
- Releases de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
