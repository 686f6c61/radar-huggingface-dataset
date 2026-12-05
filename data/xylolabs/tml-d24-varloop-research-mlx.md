# Xylolabs/TML-d24-varloop-research-MLX

## Resumen

TML-d24-varloop-research MLX es una conversión al formato MLX del modelo thinkingmachines/TML-d24-varloop-research, publicada por Xylolabs. Se trata de una cuantización de 4 bits orientada a la librería mlx-lm, pensada para ejecutar el modelo en hardware Apple Silicon (familias M5 Max y M5 Ultra) con memoria unificada. El modelo base es un transformer de tipo Mixture of Experts (MoE) con arquitectura propietaria denominada inkling2_loop, que repite las capas 6 a 17 en tres pasadas, y que incorpora una torre de visión, por lo que su pipeline es image-text-to-text.

El modelo cuenta con 26.388.559.360 parámetros totales y una longitud de contexto máxima de 1.024K tokens según la model card. La conversión mantiene la torre de visión pero elimina la cabeza de predicción multi-token del modelo original. El repositorio ocupa 18,1 GB y está publicado bajo licencia Apache 2.0, aunque el uso queda sujeto a la política de uso aceptable de Thinking Machines.

Su relevancia actual reside en que permite ejecutar localmente en Mac un modelo multimodal MoE de gran tamaño con contexto de hasta un millón de tokens, algo poco habitual en el ecosistema MLX. No obstante, requiere instalar una pull request específica de mlx-lm (PR 2086), ya que la versión estable 0.32.2 no reconoce esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas (inkling2_loop), torre de visión incluida |
| Parametros totales | 26.388.559.360 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.024K tokens (máximo del modelo); 200K-826K según memoria disponible |
| Tipos de cuantizacion | Expertos en NVFP4 y MXFP8; atención, embedding y LM head en 8 bits (afín) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts con una innovación estructural denominada varloop o inkling2_loop: las capas 6 a 17 se ejecutan de forma repetida en tres pasadas, según la configuración incluida en config.json. Esta reutilización de capas intermedias busca aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. El modelo incorpora además una torre de visión que procesa imágenes junto con texto, lo que habilita el pipeline image-text-to-text.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión realizada por Xylolabs mantiene los expertos sin modificar y cuantiza el resto de capas lineales en 8 bits afín, y elimina la cabeza de predicción multi-token presente en el modelo original. No se dispone de datos sobre innovaciones adicionales como decodificación especulativa o atención lineal más allá de la estructura de capas repetidas.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de imágenes junto con texto (image-text-to-text) gracias a la torre de visión incluida.
- Razonamiento multi-paso mediante la arquitectura de capas repetidas.
- Contexto largo de hasta 1.024K tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en local: con hasta 1.024K tokens de contexto en equipos con memoria suficiente, el modelo puede ingerir informes completos o bases de código y responder preguntas sobre ellos sin fragmentación.
- Asistente conversacional multimodal en Mac: la torre de visión permite adjuntar capturas de pantalla o diagramas y mantener conversaciones multi-turno sobre su contenido.
- Procesamiento de imágenes técnicas: interpretación de gráficos, esquemas o documentación visual combinada con texto explicativo, útil en entornos de ingeniería o soporte.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que quieran validar flujos image-text-to-text sin depender de servicios en la nube pueden desplegarlo con mlx-lm y la PR correspondiente.
- Investigación sobre arquitecturas MoE con capas repetidas: el modelo sirve como banco de pruebas para estudiar el comportamiento de la técnica varloop en tareas de razonamiento y generación.
- Generación de código asistida: aunque no se documenta soporte específico de tool calling, el modelo puede emplearse para completar y explicar código en flujos locales de desarrollo.
- Experimentación con cuantización NVFP4/MXFP8: útil para evaluar la degradación de calidad frente a la referencia BF16 en tareas de chat y modelado de lenguaje.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad frente a la referencia BF16, no benchmarks de tareas estándar:

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,003331 | 97,436% |
| Chat | 0,019627 | 96,696% |
| Held-out | 0,002881 | 97,520% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El archivo cuantizado ocupa 18,09 GB y requiere hardware Apple Silicon con memoria unificada.
- Mac Studio M5 Max con 36 GB: contexto de 200K.
- Mac Studio M5 Max con 48 GB: contexto de 469K.
- Mac Studio M5 Max con 64 GB: contexto de 826K.
- Mac Studio M5 Ultra con 96 GB o superior: contexto máximo de 1.024K.
- No está pensado para GPUs NVIDIA ni para CUDA; el formato es MLX y requiere mlx-lm.
- Despliegue mediante mlx-lm (comandos mlx_lm.generate y mlx_lm.chat) con la PR 2086 instalada desde el commit 0c4c99192230f1943dd468d297f0b8a64ae7b7c2.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (MoE multimodal en formato MLX con contexto de 1M tokens) en la documentación proporcionada. La comparación con alternativas como otros MoE multimodales convertidos a MLX no está disponible.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Requiere una versión no estable de mlx-lm (PR 2086); la versión 0.32.2 no reconoce la arquitectura, lo que complica el despliegue en producción.
- Exclusivo para hardware Apple Silicon; no es ejecutable en GPUs NVIDIA ni en entornos CUDA estándar.
- La cuantización introduce divergencia respecto a BF16, con un KL de 0,019627 en el conjunto de chat, superior al de WikiText-2 y held-out.
- Se ha eliminado la cabeza de predicción multi-token del modelo original, por lo que no se dispone de esa capacidad.
- El uso está sujeto a la Model Acceptable Use Policy de Thinking Machines además de la licencia Apache 2.0.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de sesgo o seguridad.
- No se dispone de información sobre parámetros activos del MoE, lo que dificulta estimar el coste computacional real por token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-MLX
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Pull request de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2086
- Repositorio MLX: https://github.com/ml-explore/mlx
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
