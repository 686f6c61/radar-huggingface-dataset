# NeosQ/SenseNova-Loop-9B-Uncensored-SFT-MLX-8bit

## Resumen

SenseNova-Loop-9B-Uncensored-SFT-MLX-8bit es una compilación cuantizada a 8 bits en formato MLX del modelo NeosQ/SenseNova-Loop-9B-Uncensored-SFT, un ajuste fino supervisado (SFT) sin censura del SenseNova-Loop-9B original desarrollado por el equipo SenseNova de SenseTime. Está pensado para ejecutarse en Apple Silicon mediante la librería MLX y requiere un runtime personalizado, ya que la arquitectura de bucle de dos flujos (mHC) no es compatible con mlx-lm estándar.

El modelo emplea una arquitectura de transformer con bucles (looped-transformer) en la que las capas intermedias se ejecutan dos veces por token, lo que incrementa la capacidad efectiva sin aumentar proporcionalmente el número de parámetros. Cuenta con 8.956.947.840 parámetros totales (aproximadamente 9B) y una capa MTP (multi-token prediction) opcional que permite decodificación especulativa.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura no estándar que exige runtime propio, una cuantización de 8 bits con grupo de 64 (8,51 bits por peso de media) optimizada para Apple Silicon, y un ajuste fino sin censura. El autor advierte explícitamente de que la cuantización a 4 bits degrada el modelo mucho más de lo habitual y no la recomienda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer de dos flujos (mHC), con capa MTP opcional |
| Parametros totales | 8.956.947.840 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afín MLX, group size 64 (8,51 bits por peso de media); MTP en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards para el LM + 1 shard MTP opcional |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura de transformer con bucles: las capas intermedias se ejecutan dos veces por token, lo que le confiere mayor profundidad efectiva que un transformer convencional de tamaño similar. Además, usa un esquema de dos flujos (mHC, multi-head communication o variante equivalente según la nomenclatura del autor) que combina dos corrientes de representación. Esta arquitectura no es compatible con mlx-lm estándar y requiere instalar el fichero `mlx_sensenova_loop.py` como módulo `sensenova_loop` dentro de `mlx_lm/models/`.

El ajuste fino de la variante Uncensored-SFT se realizó mediante SFT (supervised fine-tuning) con LoRA sobre el modelo original, según indican las etiquetas del repositorio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La capa MTP (multi-token prediction) proviene del modelo original y no fue reentrenada; se mantiene en BF16 como fichero separado y se carga solo cuando se activa la variable de entorno `SENSENOVA_MTP=1`. La conversión a MLX se hizo con `mlx_lm.convert` desde el checkpoint fusionado en BF16.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de múltiples pasos (multi-step reasoning) con modo thinking activable mediante la plantilla de chat (`enable_thinking`).
- Generación de código, aunque el autor recomienda desactivar el modo thinking para uso general.
- Decodificación especulativa mediante la capa MTP opcional, con profundidad de borrador 2.
- No soporta entrada de imágenes en esta compilación MLX (es solo texto); para visión hay que usar el modelo principal o la versión GGUF.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está cuantizado a 8 bits para MLX y se ejecuta de forma nativa en chips de la serie M, con unas 29 tok/s en un M5 Max de 128 GB. Adecuado para prototipado y uso personal en escritorio.
- Generación de texto creativo sin restricciones de contenido: el ajuste SFT sin censura permite escribir ficción, guiones o contenido para adultos donde otros modelos rechazarían la petición, siempre que se cumplan las obligaciones legales y éticas del usuario.
- Asistente conversacional bilingüe inglés-chino: útil para aplicaciones que requieran alternar entre ambos idiomas en la misma sesión, con plantilla de chat que soporta modo thinking on/off.
- Investigación sobre arquitecturas con bucles: sirve como banco de pruebas para estudiar el comportamiento de looped-transformers y comparar su latencia y calidad frente a transformers convencionales de tamaño similar.
- Evaluación de decodificación especulativa MTP: el repositorio incluye `mlx_mtp_speculative.py`, que permite medir la aceleración (1,15× de media, hasta 1,39× en prompts de código) frente a decodificación normal.
- Generación de código asistida en local: con decodificación greedy (`temp 0`) y modo thinking desactivado, puede integrarse en editores o scripts de automatización en Mac sin depender de la nube.
- Experimentación con cuantización MLX: el modelo documenta el impacto de la cuantización a 8 bits frente a 4 bits, lo que lo hace útil para estudiar la robustez de la cuantización en arquitecturas no convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo proporciona datos de velocidad de generación en un Apple M5 Max (128 GB), con decodificación greedy, thinking desactivado y hasta 512 tokens nuevos, media de 5 prompts:

| Modo | Velocidad de generación |
|---|---:|
| Decodificación normal | 29,0 tok/s |
| MTP, profundidad 2 | 33,4 tok/s (1,15×) |

Adicionalmente, el autor indica que la versión GGUF Q8_0 en llama.cpp sobre la misma máquina alcanza 8,5 tok/s en normal y 11,2 tok/s con MTP, por lo que esta compilación MLX es aproximadamente 3× más rápida en ese Mac. La tasa de aceptación de tokens borrador con MTP es del 46 % de media, con variación entre 1,39× en un prompt de código y 0,98× en un prompt corto de matemáticas.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 10,0 GB; los pesos del LM suman 9,5 GB en 8 bits y la capa MTP añade 0,49 GB en BF16. Se recomienda al menos 16 GB de memoria unificada para margen de trabajo.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). Probado en Apple M5 Max de 128 GB. No está pensado para GPUs NVIDIA ni AMD; para esas plataformas habría que usar la versión GGUF o el modelo principal.
- ¿Cabe en GPU de consumo? Sí, en cualquier Mac con 16 GB o más de memoria unificada, siempre que se instale el runtime personalizado.
- Opciones de despliegue: `mlx_lm.generate` con el módulo `sensenova_loop` instalado manualmente; script `mlx_mtp_speculative.py` para MTP con `SENSENOVA_MTP=1` y oMLX 0.7.3 para el rollback. No es compatible con vLLM, TGI, llama.cpp ni Ollama en esta compilación MLX.
- Latencia y throughput: 29,0 tok/s en normal y 33,4 tok/s con MTP en M5 Max, una petición a la vez. El autor advierte de que el modelo decodifica más despacio que transformers 9B convencionales de tamaño de fichero similar porque ejecuta las capas intermedias dos veces por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-Uncensored-SFT-MLX-8bit | ~9B | No disponible | Apache 2.0 | Apple Silicon (MLX) | Runtime personalizado, MTP opcional, 29-33 tok/s en M5 Max |
| SenseNova-Loop-9B-Uncensored-SFT (original) | ~9B | No disponible | Apache 2.0 | Multiplataforma (BF16) | Modelo base del que deriva esta compilación; soporta imagen |
| SenseNova-Loop-9B-Uncensored-SFT-GGUF | ~9B | No disponible | Apache 2.0 | llama.cpp / CPU / GPU | 8,5-11,2 tok/s en el mismo Mac, ~3× más lento que MLX |
| sensenova/SenseNova-Loop-9B | ~9B | No disponible | Apache 2.0 | Multiplataforma | Modelo original de SenseTime, presumiblemente con censura |

## Limitaciones y advertencias

- Requiere runtime personalizado: mlx-lm estándar no soporta la arquitectura de bucle mHC; sin instalar `mlx_sensenova_loop.py` como `sensenova_loop` los pesos no se cargan.
- Solo texto en esta compilación: no admite entrada de imágenes, a diferencia del modelo principal.
- Cuantización a 4 bits desaconsejada: el autor documenta que el redondeo a 4 bits degrada este modelo mucho más que al original y no publica esa variante.
- La salida con MTP no es siempre idéntica a la decodificación normal: en 2 de 5 prompts el modelo eligió una palabra distinta y siguió una rama diferente. Para reproducibilidad exacta hay que usar decodificación normal.
- El modelo es "uncensored": el ajuste SFT elimina filtros de contenido, lo que implica riesgo de generar material sensible, ofensivo o ilegal. El usuario es responsable del uso y de cumplir la legislación aplicable.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; como todo modelo de 9B, puede inventar datos, especialmente en dominios especializados.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Longitud de contexto no disponible en la información proporcionada; conviene consultar la model card del modelo principal antes de usarlo en tareas de contexto largo.
- Thinking desactivado recomendado por el autor para uso general; el modo thinking puede degradar la estabilidad de la salida.
- Licencia Apache 2.0 permite uso comercial, pero el autor aclara que esta compilación no está afiliada ni respaldada por SenseTime ni por el equipo SenseNova.
- MTP requiere oMLX 0.7.3 instalado en el mismo entorno para la ruta de rollback.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeosQ/SenseNova-Loop-9B-Uncensored-SFT-MLX-8bit
- Modelo base (SFT sin cuantizar): https://huggingface.co/NeosQ/SenseNova-Loop-9B-Uncensored-SFT
- Versión GGUF: https://huggingface.co/NeosQ/SenseNova-Loop-9B-Uncensored-SFT-GGUF
- Modelo original de SenseTime: https://huggingface.co/sensenova/SenseNova-Loop-9B
- README en chino: https://huggingface.co/NeosQ/SenseNova-Loop-9B-Uncensored-SFT-MLX-8bit/blob/main/README_CN.md
- oMLX (runtime para MTP): https://github.com/jundot/omlx
