# SIXlabdesign/ccvox-qwen3.5-2b

## Resumen

ccvox-qwen3.5-2b es un espejo sin modificaciones del modelo Qwen3.5-2B convertido a 4 bits para MLX por mlx-community, publicado por SIXlabdesign para su uso en ccVox, una aplicación nativa de dictado para macOS. El modelo original lo desarrolla el equipo Qwen (Alibaba Cloud, Tongyi Lab) y está pensado como base para prototipado y ajuste fino. Este repositorio concreto no aporta pesos nuevos: replica byte a byte los ficheros de mlx-community en el commit `674aaa7`, empaquetados en un único directorio `4bit/` de aproximadamente 1,7 GB.

La relevancia de esta ficha es acotada y conviene entenderla bien: no es un modelo nuevo ni un fine-tune, sino una distribución de conveniencia para un caso de uso muy concreto, la reescritura local de texto dictado en Mac antes de insertarlo en la aplicación activa. El modelo base es de tipo transformer, con 2B parámetros, licencia Apache 2.0 y soporte declarado de chino e inglés; el resto de especificaciones del modelo original (longitud de contexto, composición del dataset, benchmarks) no se detallan en la información disponible.

En ccVox el modelo opera en modo solo texto, con el razonamiento desactivado y decodificación voraz con penalización de presencia. El autor lo posiciona explícitamente como adecuado para ediciones pequeñas (traducción, corrección de palabras) y poco fiable para reescrituras grandes como cambios de tono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 2B (según nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (cuantización afín, grupos de 64) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `model.safetensors.index.json`, `config.json`, tokenizer y `chat_template.jinja` |
| Tamano del repositorio | aproximadamente 1,7 GB |
| Libreria de inferencia | mlx (en ccVox, mlx-swift-lm) |
| Plataforma objetivo | macOS / Apple Silicon |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del Qwen3.5-2B más allá de su naturaleza transformer y su tamaño de 2B parámetros. No se detallan el número de capas, la dimensión oculta, el mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se especifican los datos de entrenamiento (número de tokens, composición del corpus) ni si hubo etapas de RLHF o DPO.

Lo que sí se documenta es el proceso de conversión: mlx-community transformó los pesos originales a 4 bits mediante cuantización afín con grupos de 64, y SIXlabdesign replica esos ficheros sin cambios. El modelo conserva los pesos de visión en los ficheros, pero ccVox no los utiliza. La model card menciona que existe un modo de razonamiento (etiquetas think) que la aplicación desactiva mediante `enable_thinking: false`.

## Capacidades

- Generación de texto en chino e inglés.
- Traducción y corrección de palabras o frases dentro de un texto dictado.
- Reescritura ligera de texto (pulido de dictado) antes de insertarlo en otra aplicación.
- Modo de razonamiento disponible en el modelo base (etiquetas think), desactivado en el uso que hace ccVox.
- Pesos de visión presentes en los ficheros, aunque no utilizados por la aplicación que lo distribuye.
- Ejecución local en Apple Silicon mediante MLX.

No se documentan en la información disponible capacidades de tool calling, function calling, uso como agente, razonamiento multi-paso ni soporte de audio.

## Casos de uso

- Reescritura de dictado en macOS: el modelo recibe el texto transcrito y devuelve una versión pulida antes de que se escriba en la aplicación activa. Es el caso de uso para el que se publica este repositorio y el que motiva su existencia.
- Traducción rápida en local: con el modo de traducción configurado, traduce el dictado entre chino e inglés sin salir del Mac ni enviar texto a la nube, lo que resulta adecuado por privacidad y latencia.
- Corrección ortográfica y de palabras sueltas: el autor lo considera fiable en este tipo de ediciones pequeñas, donde el modelo solo debe ajustar términos concretos sin reescribir la estructura.
- Prototipado de aplicaciones de dictado: al ser un modelo de 2B en 4 bits (1,7 GB), permite iterar en un portátil Apple Silicon sin infraestructura GPU dedicada.
- Base para ajuste fino: Qwen posiciona oficialmente el 2B como modelo para prototipado y fine-tuning, de modo que sirve como punto de partida para adaptar el comportamiento de reescritura a un dominio concreto.
- Filtro o normalización de texto previo a inserción: dado que ccVox descarta las respuestas que agotan el límite de tokens (entre 256 y 4096, cuatro tokens por carácter dictado), el modelo puede usarse como paso de normalización con una salvaguarda clara frente a salidas degeneradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es cualitativo y relativo: en un Apple M3, el autor indica que este 2B es aproximadamente el doble de rápido que la variante de 4B del mismo linaje. No se aportan cifras de latencia absoluta ni de throughput.

## Requisitos de hardware

- VRAM o memoria unificada: los pesos en 4 bits ocupan aproximadamente 1,7 GB; el consumo total dependerá del contexto y de la implementación, pero el modelo está diseñado para caber holgadamente en memoria unificada de un Mac.
- GPU recomendadas: Apple Silicon (el autor cita un Apple M3 como referencia de medida). No se documenta soporte para GPU NVIDIA ni CUDA en esta distribución.
- GPU de consumo: sí cabe en equipos Apple Silicon de gama consumer; no aplica a tarjetas gráficas discretas en este formato MLX.
- Opciones de despliegue: MLX y mlx-swift-lm (el runtime que usa ccVox). No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en cifras absolutas; solo la comparación relativa de aproximadamente el doble de velocidad frente al 4B en M3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ccvox-qwen3.5-2b (este) | 2B | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face, formato MLX |
| ccvox-qwen3.5-4b | 4B | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face, formato MLX |
| ccvox-qwen3.5-9b | 9B | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.5-2B (original) | 2B | no disponible | pesos completos | Apache 2.0 | Hugging Face |

La comparación más directa es con las otras dos variantes del mismo linaje publicadas por el mismo autor: el 4B y el 9B ofrecen presumiblemente mayor calidad de reescritura a costa de velocidad y memoria, mientras que el 2B prioriza latencia y huella reducida. No se dispone de datos de benchmarks que permitan comparar calidad entre ellos ni frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- El propio autor advierte de que las reescrituras grandes, como un cambio de tono, son poco fiables en este tamaño; solo las ediciones pequeñas (traducción, corrección de palabras) se consideran adecuadas.
- El modelo solo declara soporte de chino e inglés; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Al ser una cuantización a 4 bits, cabe esperar una degradación de calidad frente a los pesos originales, aunque no se cuantifica en la información disponible.
- Riesgo de alucinación y de bucles en decodificación voraz: ccVox mitiga lo segundo con una penalización de presencia de 1,5 sobre los últimos 20 tokens, lo que sugiere que el problema existe en la práctica.
- El límite de respuesta (entre 256 y 4096 tokens, cuatro por carácter dictado) provoca el descarte de la salida cuando se agota, lo que puede traducirse en que la reescritura no se aplique.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base original y atribuir correctamente al equipo Qwen y a mlx-community, ya que este repositorio es solo un espejo.
- Los pesos de visión están presentes pero no se usan; no debe asumirse capacidad multimodal operativa en este despliegue.
- No hay datos publicados de benchmarks, sesgos conocidos ni evaluación de seguridad en la información disponible.
- El formato MLX limita el despliegue a entornos Apple; no es portable directamente a CUDA sin reconversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SIXlabdesign/ccvox-qwen3.5-2b
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Conversión de mlx-community: https://huggingface.co/mlx-community/Qwen3.5-2B-4bit
- Variante 4B del mismo autor: https://huggingface.co/SIXlabdesign/ccvox-qwen3.5-4b
- Variante 9B del mismo autor: https://huggingface.co/SIXlabdesign/ccvox-qwen3.5-9b
