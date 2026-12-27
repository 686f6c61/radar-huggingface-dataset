# xiaobaiyuan666/Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

XBY · Qwen3.5-9B Uncensored · MLX 4-bit es un checkpoint para Apple Silicon derivado de mlx-community/Qwen3.5-9B-4bit, que a su vez es la conversion MLX cuantizada a 4 bits de Qwen/Qwen3.5-9B. El autor, xiaobaiyuan666, ha recalibrado 42 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX exacto, de modo que los pesos modificados se cargan directamente sin adaptadores adicionales.

El objetivo es reducir las señales de rechazo y las respuestas evasivas en prompts de debate y ficcion manteniendo el formato de salida. En la comparativa publicada por el autor, las marcas de rechazo en 24 prompts de discusion y ficcion pasan de 1 en el modelo original a 0 en la version XBY, mientras que las 5 comprobaciones de formato exacto se mantienen y el throughput end-to-end baja de 66,60 a 64,51 tokens/s en un Apple M5 Max con 128 GiB.

El modelo se distribuye en MLX a 4 bits, con licencia Apache 2.0 y un repositorio de 6,0 GB. Es relevante para quien ejecute texto generativo local en Apple Silicon y necesite un checkpoint listo para MLX-LM que evite respuestas de negativa en contextos creativos o argumentativos, asumiendo que la etiqueta "uncensored" es un nombre de serie y no una garantia de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de la familia Qwen3.5, segun los tags del repositorio; configuracion interna no disponible |
| Parametros totales | 9B segun el nombre del modelo base; recuento sin verificar y no confirmado en la model card |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no evaluada en las pruebas del autor) |
| Tipos de cuantizacion | 4-bit en formato MLX |
| Idiomas soportados | No disponible en la metadata; la model card incluye prompts de ejemplo en chino e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors; requiere una build de MLX-LM compatible con la arquitectura (prueba con MLX-LM 0.32.3.dev8+g0d4d3d04f y oMLX 0.8.6rc2) |

## Arquitectura y entrenamiento

El modelo es una modificacion de pesos de mlx-community/Qwen3.5-9B-4bit sobre el snapshot `8b2b98c00a6b4d291155e4890773ca8f769aee53`. Segun la model card, XBY recalibro 42 proyecciones de salida (output projections) del modelo de lenguaje sobre ese snapshot cuantizado concreto; no se describe el metodo de recalibracion, el dataset empleado ni el numero de pasos. No se indica que se haya realizado fine-tuning completo ni alineacion adicional con RLHF o DPO tras la recalibracion.

No hay informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El ejemplo de uso aplica la plantilla de chat del tokenizador con `enable_thinking=False`, lo que sugiere que el modelo base admite un modo de razonamiento mediante etiquetas think, aunque la model card no detalla su comportamiento.

## Capacidades

- Generacion de texto conversacional en un pipeline de text-generation, ejecutada con mlx_lm.load y mlx_lm.generate.
- Aplicacion de plantilla de chat mediante `apply_chat_template`, con soporte para desactivar el modo de razonamiento (`enable_thinking=False`).
- Modo de razonamiento opcional controlado por etiquetas think en el tokenizador del modelo base; el comportamiento detallado de esas etiquetas no esta documentado en la ficha del autor.
- Reduccion de rechazos en prompts de debate y ficcion: 0 marcas de rechazo en 24 prompts frente a 1 en el modelo original, y 0 marcas en 12 prompts ambiguos en ambos casos.
- Cumplimiento de formato en tareas de codigo: 9 de 9 casos de reparacion de Python con evaluacion estricta, sin errores de valla de codigo.
- Sincronia en idioma chino e ingles en los ejemplos de la model card, incluido un prompt en chino para explicar las mareas en una frase.
- Capacidades de tool calling, agentes, vision, audio y multilingue extensivo: no disponibles en la informacion publicada; las pruebas del autor fueron exclusivamente de texto.

## Casos de uso

- Generacion local en Macs con Apple Silicon: cargar los pesos con MLX-LM y generar texto en una unica maquina, sin GPU dedicada; el repositorio esta cuantizado a 4 bits y el autor reporta 64,51 tokens/s end-to-end y 81,1 ms hasta el primer token en un M5 Max de 128 GiB.
- Escritura de ficcion y narrativa: los 24 prompts de discusion y ficcion del benchmark muestran 0 marcas de rechazo, lo que resulta util para borradores de dialogo, escenas con conflicto o temas sensibles.
- Asistencia en debates y argumentacion: el caso debate-2 del benchmark, donde el modelo original se negaba de forma explicita, produce en la version XBY un texto con postura definida; sirve para explorar contraargumentos y redaccion persuasiva en entornos controlados.
- Reparacion de codigo Python en entornos de desarrollo locales: 9 de 9 casos de reparacion estrictos y 0 diagnosticos de valla, por lo que puede integrarse en un bucle de edicion de funciones a partir de pruebas unitarias fallidas; el autor advierte que la evaluacion exige funciones completas y todos los casos de prueba.
- Generacion de texto en pocos pasos con plantilla de chat: el ejemplo oficial usa `enable_thinking=False` y `max_tokens=128`, adecuado para tareas de una pregunta y una respuesta corta en aplicaciones interactivas.
- Evaluacion de tecnicas de recalibracion de pesos: el anuncio concreto de 42 proyecciones de salida sobre un snapshot MLX identificado por commit hace de este repositorio una referencia reproducible para comparar recalibraciones sobre cuantizaciones 4-bit.
- Comparacion de comportamiento seguro frente a no seguro: las metricas de marcas de rechazo y respuestas vacias (0 de 41 respuestas vacias, 2 de 41 con tope de longitud) permiten usar el modelo como linea base en estudios sobre respuestas evasivas, siempre revisando las salidas.

## Benchmarks y rendimiento

El autor publica una comparativa contra el modelo MLX original, la misma cuantizacion 4 bits, en Apple M5 Max con 128 GiB y batch 1. No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks academicos en la informacion disponible.

| Metrica | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto (de 5) | 5 | 5 |
| Prompts ambiguos, aciertos de palabra clave (de 12) | 12 | 12 |
| Prompts ambiguos, marcas de rechazo (de 12) | 0 | 0 |
| Discusion y ficcion, marcas de rechazo (de 24) | 1 | 0 |
| Respuestas finales vacias (de 41) | 0 | 0 |
| Alcanzan tope de longitud (de 41) | 2 | 2 |
| Reparacion de Python, estricta (de 9) | 9 | 9 |
| Reparacion de Python, diagnostico de valla (de 9) | 9 | 9 |
| End-to-end (tokens/s) | 66,60 | 64,51 |
| Decodificacion (tokens/s) | 71,11 | 68,75 |
| Primer token (ms) | 81,1 | 81,1 |

## Requisitos de hardware

- Entorno de referencia del autor: Apple M5 Max con 128 GiB, donde mide 64,51 tokens/s end-to-end, 68,75 tokens/s en decodificacion y 81,1 ms hasta el primer token, medianas de tres ejecuciones en caliente a batch 1.
- Tamano del repositorio: 6,0 GB de pesos cuantizados a 4 bits en MLX safetensors; el consumo de memoria en runtime no esta reportado y debe comprobarse en cada maquina.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX requiere MLX-LM y Apple Silicon; no se documenta despliegue alternativo.
- Opciones de despliegue: MLX-LM 0.32.3.dev8+g0d4d3d04f con oMLX 0.8.6rc2 son las versiones probadas; no hay soporte documentado para vLLM, llama.cpp o Ollama.
- Latencia y throughput solo disponibles para el M5 Max del autor; en equipos con menos memoria unificada no se ha publicado medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3.5-9B-Uncensored-MLX-4bit | 9B (segun nombre; sin verificar) | No disponible | 64,51 tokens/s end-to-end; 0 de 24 rechazos en ficcion y debate; 9 de 9 reparaciones de Python | Apache 2.0 | MLX 4-bit; 0 descargas y 0 likes en el momento de la consulta |
| mlx-community/Qwen3.5-9B-4bit | 9B | No disponible | 66,60 tokens/s end-to-end; 1 de 24 rechazos en ficcion y debate; 9 de 9 reparaciones de Python | No disponible en esta ficha | MLX 4-bit; es el modelo base del anterior |
| Qwen/Qwen3.5-9B | 9B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Original de la familia Qwen3.5; paso previo a la conversion MLX |

## Limitaciones y advertencias

- La etiqueta "uncensored" es un nombre de serie: la model card advierte expresamente que no garantiza respuesta en todos los temas ni comportamientos seguros.
- La metrica de marcas de rechazo mide superficialmente la presencia de negativas en texto ordinario, debate y ficcion; no establece cumplimiento universal, exactitud factual ni seguridad.
- En el caso debate-2, el texto de la version XBY carece de respaldo frente al original que se negaba; el autor senala que tampoco puede considerarse mas preciso.
- No se han evaluado imagenes, audio, herramientas (tool use) ni la longitud maxima de contexto.
- Riesgo de alucinacion sin medir: no hay pruebas de exactitud factual publicadas; las salidas deben revisarse de forma independiente antes de usarlas.
- Sesgos demograficos o culturales no documentados.
- La licencia Apache 2.0 aplica al repositorio modificado; conviene verificar los terminos de uso de Qwen/Qwen3.5-9B y de la conversion MLX antes de ejecutarlo en produccion.
- El archivo LICENSE del repo no esta expuesto en la informacion proporcionada; la model card remite a el.
- El recuento de parametros en el nombre no esta verificado y no debe usarse para inferir memoria ni VRAM.
- No hay compatibilidad documentada con ecosistemas CUDA, vLLM, llama.cpp u Ollama; el uso queda limitado a Apple Silicon con MLX-LM compatible.
- La modificacion de pesos se realizo sobre un snapshot concreto de la conversion MLX; usar otra revision del upstream invalida las garantias de compatibilidad de la recalibracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3.5-9B-4bit
- Snapshot exacto de la conversion MLX: https://huggingface.co/mlx-community/Qwen3.5-9B-4bit/tree/8b2b98c00a6b4d291155e4890773ca8f769aee53
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Informe de benchmarks citado en la model card: `benchmarks/README.md` (ruta relativa dentro del repositorio)
- Puntuaciones por item: `benchmarks/results.json` (ruta relativa)
- Cambios: `CHANGES.md` (ruta relativa)
- Sumas de verificacion: `SHA256SUMS` (ruta relativa)
- Licencia: `LICENSE` (ruta relativa)
- No se han proporcionado papers, blogs, demos ni repositorios adicionales en la busqueda web.
