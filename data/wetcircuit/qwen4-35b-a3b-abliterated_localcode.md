# wetcircuit/Qwen4-35B-A3B-abliterated_LocalCode

## Resumen

Qwen4-35B-A3B-abliterated_LocalCode es un repositorio de pesos publicado por wetcircuit que contiene variantes "abliterated" (con las direcciones de rechazo suprimidas) del modelo Qwen4-35B-A3B, empaquetadas en el formato .ckpt que utiliza LocalCode, una aplicación local de generación de código asistida por imagen y texto. El origen de los pesos es una versión abliterated creada por ArtificialPossom a partir del modelo base LocalCode de Qwen4-35B-A3B, mediante una LoRA de abliteración (P3-LoRA-r2-F16) aplicada sobre los pesos base y recodificada a una tasa de bits ligeramente superior para compensar las pérdidas de recodificación.

El modelo pertenece a la familia Qwen4, una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí la denominación A3B). El repositorio ocupa 37,4 GB y se distribuye con el pipeline image-text-to-text, lo que indica capacidad multimodal de entrada imagen y texto.

Es relevante porque ofrece una alternativa lista para usar en LocalCode que permite alternar entre la versión estándar y la abliterated simplemente renombrando los archivos i2x (cuantización de 2 bits) e i4x (cuantización de 4 bits), sin necesidad de reinstalar el modelo. El repositorio no incluye licencia, idiomas declarados ni datos de entrenamiento en su model card, por lo que la evaluación para producción debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 35 mil millones (según nombre del modelo) |
| Parametros activos | aproximadamente 3 mil millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i2x (2 bits), i4x (4 bits); recodificación a mayor tasa de bits |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | .ckpt (formato LocalCode); base GGUF con LoRA de abliteración P3-LoRA-r2-F16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad paramétrica. La entrada es multimodal (imagen y texto) y el pipeline declarado es image-text-to-text.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO. La variante abliterated se obtiene aplicando una LoRA de abliteración (identificada como P3-LoRA-r2-F16, en formato F16 GGUF) sobre los pesos base de LocalCode, seguida de una recodificación a una tasa de bits superior (i2x para 2 bits, i4x para 4 bits) para mitigar las pérdidas introducidas por el proceso de recodificación. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y de código asistida por imagen: el pipeline image-text-to-text permite recibir capturas de pantalla, diagramas o imágenes junto a instrucciones de texto.
- Integración en LocalCode como modelo de generación de código local, con soporte para cuantizaciones i2x (2 bits) e i4x (4 bits).
- Alternancia entre versiones: el usuario puede renombrar los archivos i2x/i4x para mantener simultáneamente la versión estándar y la abliterated y cambiar entre ellas.
- Abliteración: eliminación de las direcciones de rechazo para reducir las negativas del modelo ante ciertas peticiones.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling, agentes, razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Autocompletado y generación de código en LocalCode: el modelo se usa como motor local de generación de código dentro de la aplicación LocalCode, aprovechando el formato .ckpt i2x/i4x para reducir requisitos de memoria en equipos modestos.
- Análisis de capturas de pantalla y diagramas de código: al ser un modelo image-text-to-text, puede recibir una imagen de una interfaz, un diagrama UML o un error de consola y generar explicaciones o parches de código asociados.
- Prototipado de asistentes de programación sin censura: la variante abliterated resulta útil en entornos de investigación donde se necesita estudiar el comportamiento del modelo sin las direcciones de rechazo, comparándolo con la versión estándar alternando archivos i2x/i4x.
- Despliegue en estaciones de trabajo con recursos limitados: las cuantizaciones de 2 y 4 bits permiten ejecutar un modelo de 35.000 millones de parámetros en GPU de consumo o en equipos con memoria unificada.
- Generación de documentación técnica a partir de imágenes: el modelo puede describir diagramas de arquitectura, capturas de pantalla de herramientas o interfaces y convertirlos en texto técnico para documentación.
- Evaluación de robustez de modelos abliterated: el repositorio permite reproducir experimentos comparando la versión base y la abliterated con el mismo pipeline y los mismos pesos recodificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en cuantización i2x (2 bits): aproximadamente 8-10 GB para los 35.000 millones de pesos, más overhead de contexto y activaciones; cifra estimada, no confirmada por el autor.
- VRAM estimada en cuantización i4x (4 bits): aproximadamente 17-20 GB para los pesos, más overhead; cifra estimada, no confirmada por el autor.
- GPU recomendadas: no disponibles en la información del repositorio. Por tamaño de pesos, las cuantizaciones i4x encajan en GPUs de 24 GB como la RTX 4090 o la RTX 3090; i2x podría ejecutarse en GPUs de 12-16 GB.
- Cabe en GPU de consumo: previsiblemente sí para i2x en GPU de 12-16 GB y para i4x en GPU de 24 GB, aunque el autor no lo confirma.
- Opciones de despliegue: LocalCode (formato .ckpt nativo). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated_LocalCode | 35 mil millones (aproximadamente 3 mil millones activos) | no disponible | no disponible | 37,4 GB en HF, 0 descargas |
| Qwen4-35B-A3B base | 35 mil millones (aproximadamente 3 mil millones activos) | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B-abliterated (ArtificialPossom) | 35 mil millones (aproximadamente 3 mil millones activos) | no disponible | no disponible | enlazado por el autor |
| Qwen4-35B-A3B-abliterated-UD-GGUF (SC117) | 35 mil millones (aproximadamente 3 mil millones activos) | no disponible | no disponible | GGUF con LoRA de abliteración |

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide su uso comercial sin verificar previamente los términos del modelo base Qwen4-35B-A3B y de la LoRA de abliteración de SC117.
- No se especifican idiomas soportados ni longitud de contexto, por lo que no se pueden garantizar prestaciones concretas en castellano ni en tareas de contexto largo.
- La abliteración puede degradar capacidades de razonamiento, instrucciones y seguridad, además de aumentar la probabilidad de respuestas dañinas o no alineadas.
- El proceso de recodificación a mayor bitrate puede introducir pérdidas adicionales respecto a los pesos originales; el autor lo menciona explícitamente.
- Riesgo de alucinación estándar en modelos generativos; no hay evaluación disponible que lo cuantifique.
- El formato .ckpt es específico de LocalCode, por lo que no se garantiza la compatibilidad con otras herramientas de inferencia.
- Repositorio sin descargas ni likes en el momento de la consulta; creado y actualizado el 27 de diciembre de 2026, sin historial de mantenimiento.
- El nombre del modelo no se corresponde de forma estandarizada con una versión Qwen completamente documentada; conviene contrastar con el modelo base oficial.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/wetcircuit/Qwen4-35B-A3B-abliterated_LocalCode
- Modelo abliterated de ArtificialPossom: https://huggingface.co/artificialpossum/Qwen4-35B-A3B-abliterated-SC117-LC
- LoRA de abliteración P3-LoRA-r2-F16 (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf
