# Xylolabs/TML-d24-varloop-research-MLX

## Resumen

TML-d24-varloop-research MLX es la conversión al formato MLX del modelo multimodal thinkingmachines/TML-d24-varloop-research, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de 26.388 millones de parámetros totales, con torre de visión integrada y capacidad image-text-to-text, orientado a generación de texto, razonamiento y conversación multimodal. La conversión elimina la cabeza de predicción multi-token del modelo original y cuantiza los pesos para reducir el tamaño del repositorio hasta 18,1 GB.

La relevancia de esta ficha radica en que la arquitectura subyacente (identificada internamente como `inkling2_loop`) no está soportada por la versión estable de `mlx-lm` (0.32.2), por lo que requiere instalar un pull request específico (PR 2086) para poder ejecutarse. Además, el modelo emplea capas en bucle (looped layers) que se ejecutan varias pasadas, un patrón poco común en modelos abiertos que conviene documentar con precisión.

El modelo está pensado para despliegue local en Mac Studio con memoria unificada de 36 GB en adelante, con una longitud de contexto que escala hasta 1.024K tokens según la memoria disponible. La licencia es Apache 2.0, aunque el uso está sujeto a la política de uso aceptable de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas en bucle (`inkling2_loop`), transformer con torre de visión |
| Parametros totales | 26.388.559.360 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.024K tokens (máximo del modelo); 200K con 36 GB, 469K con 48 GB, 826K con 64 GB |
| Tipos de cuantizacion | expertos en NVFP4 y MXFP8; atención, embedding y LM head en 8-bit afín |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (sujeta a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) que incorpora capas en bucle: las capas 6 a 17 se ejecutan en 3 pasadas según lo definido en `config.json`. Esta técnica de reutilización de capas permite aumentar la profundidad efectiva del cómputo sin incrementar proporcionalmente el número de parámetros. El modelo incluye una torre de visión que forma parte de la arquitectura y se conserva en esta conversión, lo que habilita la entrada de imágenes junto con texto. La conversión a MLX mantiene los expertos sin modificar y aplica cuantización afín de 8 bits al resto de capas lineales, omitiendo la cabeza de predicción multi-token del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta conversión no detalla el proceso de entrenamiento del modelo original, solo las modificaciones de cuantización y formato.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text) gracias a la torre de visión incluida.
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Ejecución de capas en bucle que incrementa la profundidad de cómputo efectiva.
- Contexto extensible hasta 1.024K tokens en hardware con memoria suficiente.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta modo de razonamiento extendido (thinking mode) ni capacidades de audio.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Asistente conversacional local en Mac Studio: el modelo puede gestionar diálogos multi-turno con contexto de hasta 1.024K tokens, adecuado para sesiones largas de análisis o soporte sin depender de la nube.
- Análisis de documentos e imágenes: al aceptar entrada image-text-to-text, permite extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en local.
- Prototipado de investigación en arquitecturas con capas en bucle: útil para estudiar el comportamiento de modelos que reutilizan capas (6 a 17 en 3 pasadas) y comparar su eficiencia frente a transformers convencionales.
- Procesamiento de contexto largo en local: con 96 GB o más de memoria unificada se alcanza el máximo de 1.024K tokens, lo que permite resumir o consultar corpus extensos sin salir del equipo.
- Evaluación de cuantización NVFP4/MXFP8: sirve como referencia práctica para medir la degradación (KL de 0,003 en WikiText-2) frente al modelo BF16 original en flujos de trabajo MLX.
- Desarrollo y pruebas en `mlx-lm`: útil para validar la integración del PR 2086 y la compatibilidad de la arquitectura `inkling2_loop` en pipelines de la librería.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware Apple local, los datos no abandonan el dispositivo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,003331 | 97,436% |
| Chat | 0,019627 | 96,696% |
| Held-out | 0,002881 | 97,520% |

Estos valores corresponden a la configuración con expertos en NVFP4 y MXFP8 y el resto en 8-bit, con un tamaño de 18,09 GB. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,09 GB para los pesos cuantizados; el contexto adicional consume memoria según la longitud.
- Hardware objetivo: Apple Silicon (Mac Studio M5 Max y M5 Ultra). No se documenta soporte para GPU NVIDIA en esta conversión MLX.
- Memoria y contexto: 36 GB → 200K; 48 GB → 469K; 64 GB → 826K; 96 GB o más → 1.024K (máximo del modelo).
- Configuraciones documentadas: M5 Max de 40 núcleos GPU con 128 GB, M5 Ultra de 80 núcleos GPU con 512 GB.
- Despliegue: `mlx-lm` con el PR 2086 (commit `0c4c99192230f1943dd468d297f0b8a64ae7b7c2`); la versión 0.32.2 no incluye la arquitectura Inkling 2.
- Comandos: `mlx_lm.generate` y `mlx_lm.chat` con el identificador del modelo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo se sitúa en la categoría de MoE multimodales de ~26B parámetros con contexto de hasta 1M tokens y licencia Apache 2.0, pero no se han encontrado alternativas documentadas en la información disponible para contrastar parámetros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- Solo soporta inglés según la etiqueta de idioma; no se documentan capacidades multilingües.
- Requiere una versión no estable de `mlx-lm` (PR 2086); la versión estable 0.32.2 no carga la arquitectura.
- Exclusivo para hardware Apple Silicon; no hay soporte documentado para CUDA ni otras plataformas en esta conversión.
- La cabeza de predicción multi-token se ha eliminado, por lo que no se dispone de esa capacidad del modelo original.
- El uso está sujeto a la Model Acceptable Use Policy de Thinking Machines además de la licencia Apache 2.0.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de sesgo en la información disponible.
- La cuantización introduce una degradación medible (KL de hasta 0,0196 en el conjunto Chat), relevante en tareas sensibles a la fidelidad.
- El contexto máximo de 1.024K exige al menos 96 GB de memoria unificada; configuraciones menores ven reducida la ventana.
- No se documentan resultados de benchmarks de tareas, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-MLX
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Pull request de `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2086
- Repositorio MLX: https://github.com/ml-explore/mlx
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
