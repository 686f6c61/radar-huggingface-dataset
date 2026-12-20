# p4ik/Qwen4-35B-A3B-Multilingual-v2-MLX-BEAM-4bit

## Resumen

Qwen4-35B-A3B-Multilingual-v2-MLX-BEAM-4bit es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario p4ik, orientada a Apple Silicon mediante la libreria MLX. El modelo base es un transformer de mezcla de expertos (MoE) de 35B parametros totales con 3B activos, con capacidad de vision y de decodificacion especulativa mediante MTP (multi-token prediction).

Lo relevante de esta version es que integra dos LoRA fusionados para corregir la mezcla de idiomas: segun la model card, reduce las respuestas con palabras o caracteres extranos del 49 % al 13 % en una prueba sobre 15 idiomas, y del 66 % al 9 % en una prueba mas larga en aleman. La cuantizacion resultante tiene un promedio de 4.83 bits por peso (4.98 bits incluyendo todo el paquete), con expertos en 4 bits y capas de atencion, atencion lineal, hyper-connections, expertos compartidos y `lm_head` en 8 bits.

El checkpoint esta marcado como experimental y solo se ha probado en los motores y lenguas indicados en la model card; la entrada de video no esta probada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, hyper-connections, torre de vision y cabeza MTP |
| Parametros totales | 35B (segun el nombre del modelo; no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: 4 bits en expertos y tabla de n-gramas (grupo 32); 8 bits en atencion, atencion lineal, hyper-connections, expertos compartidos y `lm_head`; MTP en 8 bits con expertos en 4 bits; torre de vision en bf16. Promedio de 4.83 bits por peso (modelo de lenguaje) y 4.98 bits (paquete completo) |
| Idiomas soportados | Multilingue; probado en 15 idiomas (arabe, chino simplificado y tradicional, frances, aleman, griego, hebreo, hindi, hungaro, japones, coreano, ruso, espanol, tailandes y ucraniano). Etiquetas: multilingual, de, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); ficheros `model-*.safetensors`, `vision.safetensors`, `mtp/weights.safetensors` |

Datos adicionales de cuantizacion: grupo de 64 (128 en expertos compartidos), tabla de n-gramas de 4 bits con 11.92 GiB, MTP de 486 MiB, torre de vision de 852 MiB, pesos totales de 32.92 GiB (frente a 32.80 GiB en oQ4e-mtp).

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con atencion lineal, hyper-connections y torre de vision, que habilita la tarea `image-text-to-text`. La cuantizacion se construye sobre el checkpoint oQ4e-mtp de mlx-community (`b2ba2a3`), del que hereda la asignacion de bits: los expertos en 4 bits con redondeo por matriz de importancia y el resto de modulos en 8 bits. El 95 % de los pesos es identico byte a byte a oQ4e-mtp.

La diferencia principal son dos LoRA fusionados en las capas bf16 del modelo base (`c93e56b`) y cuantizados a 8 bits despues: `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (`b34eb57`) sobre `lm_head` con escala 1.0, y `Max77788990/Qwen4-35B-A3B-German-Fix-LoRA` (`a4a4f1e`) sobre 190 capas de atencion y atencion lineal con escala 1.0. El segundo LoRA se entreno solo en aleman, pero tambien reduce errores en los otros 14 idiomas (de 45 a 24 respuestas con error sobre 168). La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

Incluye una cabeza MTP para decodificacion especulativa, verificada en mlx-beam y oMLX, y una tabla de n-gramas empaquetada de 11.92 GiB. No hay plantilla de chat Jinja: el formato de prompt es codigo Python incluido en el repositorio (`encoding_qwen4.py`, `tokenization_qwen4.py`, `tiktoken.model`).

## Capacidades

- Generacion de texto multilingue en 15 idiomas evaluados, con mezcla de idiomas reducida respecto al checkpoint de referencia.
- Entrada de imagenes (vision-language), verificada en mlx-beam, oMLX, mlx-serve y vllm-mlx. La entrada de video no esta probada.
- Modo de razonamiento con etiquetas think (thinking on/off), con parametros de muestreo distintos para cada modo.
- Soporte de tool calling y function calling, verificado en los motores probados; los 44 prompts de control incluyen casos que requieren herramienta y casos que no deben usarla.
- Decodificacion especulativa MTP, verificada en mlx-beam y oMLX.
- Capacidad de vision-language con pipeline `image-text-to-text` y ficheros de preprocesado de imagen incluidos.

## Casos de uso

- Asistente multilingue en local para Apple Silicon: el modelo puede atender conversaciones en 15 idiomas con una tasa de mezcla de idiomas del 13 % frente al 49 % del checkpoint base, lo que lo hace adecuado para usuarios que alternan idiomas o para despliegues europeos donde el aleman y el espanol son relevantes.
- Atencion al cliente automatizada en aleman: con la LoRA alemana fusionada, la model card reporta 9 % de respuestas con error en una prueba de 120 respuestas (frente al 66 % del base) y 0.3 palabras en ingles por cada 1.000 palabras, lo que reduce el riesgo de respuestas con cambios de idioma no deseados.
- Procesamiento de documentos con imagenes: al soportar entrada de imagen en mlx-beam, oMLX, mlx-serve y vllm-mlx, puede usarse para extraer y resumir informacion de capturas, formularios o graficos en un flujo local sin enviar datos a la nube.
- Agentes con uso de herramientas: el soporte de tool calling y modo thinking permite construir agentes multi-paso que deciden cuando llamar a una herramienta y cuando no, con prompts de control verificados en el repositorio.
- Generacion de codigo asistida en estaciones de trabajo Mac: los 44 prompts de control incluyen tareas de codigo, y la decodificacion especulativa MTP en mlx-beam u oMLX reduce la latencia en generacion autoregresiva.
- Traduccion y redaccion multilingue: la reduccion de caracteres de otro alfabeto (de 64 a 10 sobre 180 respuestas en la prueba de 15 idiomas) lo hace util para traduccion entre idiomas con alfabetos distintos, aunque ruso, griego y lenguas asiaticas siguen mostrando errores.
- Inferencia local con privacidad: al ejecutarse con MLX en Apple Silicon y pesar 32.92 GiB, permite desplegar un MoE de 35B en un Mac con memoria unificada suficiente sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas propias de mezcla de idiomas y control de prompts:

| Metrica | oQ4e-mtp | Este repo |
|---|---|---|
| Respuestas con palabra o caracter erroneo, 15 idiomas (langleak-bench 0.4.2, 12 respuestas por idioma, thinking off) | 49 % | 13 % |
| Respuestas con caracteres de otro alfabeto (sobre 180) | 64 | 10 |
| Prueba larga en aleman, respuestas con error (sobre 120) | 66 % | 9 % |
| Caracteres de otro alfabeto en aleman (sobre 120) | 29 | 0 |
| Palabras en ingles por cada 1.000 palabras en aleman | 3.9 | 0.3 |
| Prompts de control resueltos (sobre 44) | 44 | 44 |
| Bits por peso (modelo de lenguaje) | 4.80 | 4.83 |
| Pesos (GiB) | 32.80 | 32.92 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos del paquete ocupan 32.92 GiB, por lo que se necesita un Mac con al menos 48 GB de memoria unificada para dejar margen a la cache KV, la tabla de n-gramas (11.92 GiB incluida en el paquete) y el contexto. La model card no publica cifras de VRAM ni de contexto maximo.
- GPU recomendadas: exclusivamente Apple Silicon (requiere MLX). No hay soporte documentado para GPU NVIDIA o AMD.
- Cabe en GPU consumer: no aplica en el sentido habitual; requiere un Mac con memoria unificada alta (por ejemplo, configuraciones de 48 GB o 64 GB en adelante).
- Opciones de despliegue: mlx-beam 0.1.0a13 (texto, thinking, tool calls, imagen y MTP), oMLX 0.8.7 (texto, thinking, tool calls, imagen y MTP con "Lightning MTP"), mlx-serve 26.12.6 (texto, thinking, tool calls e imagen, sin MTP) y vllm-mlx 0.7.0 (texto, thinking, tool calls e imagen, sin MTP). mlx-vlm 0.8.5 no aplica el formato de prompt de Qwen4, por lo que thinking, tool calls e imagenes no funcionan en esa libreria.
- Latencia y throughput: no disponibles. La model card indica que la decodificacion especulativa MTP esta verificada en mlx-beam y oMLX, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mezcla de idiomas (15 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (p4ik) | 35B totales, 3B activos (segun nombre) | no disponible | 13 % de respuestas con error | Apache 2.0 | Hugging Face, MLX |
| oQ4e-mtp (mlx-community) | 35B totales, 3B activos (segun nombre) | no disponible | 49 % de respuestas con error | no disponible | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos (segun nombre) | no disponible | no disponible | Apache 2.0 (segun el repo derivado) | Hugging Face |

La comparativa se limita a los checkpoints de la misma familia mencionados en la model card; no se dispone de datos de rendimiento de alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimental: solo se ha probado en los motores y lenguas listados; la entrada de video no esta probada.
- Ruso, griego y las lenguas asiaticas siguen mostrando errores de mezcla de idiomas segun la model card.
- La gramatica alemana no mejora con la LoRA fusionada, aunque se reduzcan los cambios de idioma.
- La cuantizacion a 4.83 bits por peso degrada la precision respecto al modelo base en bf16; la model card no cuantifica el impacto en tareas de razonamiento o codigo.
- Requiere Apple Silicon y MLX; no hay soporte documentado para CUDA ni para llama.cpp, Ollama o TGI.
- mlx-vlm 0.8.5 no aplica el formato de prompt de Qwen4, por lo que thinking, tool calls e imagenes no funcionan en esa libreria.
- No hay plantilla de chat Jinja; es necesario usar el codigo Python de prompt incluido en el repositorio, y vllm-mlx requiere `--trust-remote-code`.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las LoRA fusionadas tienen sus propias condiciones que conviene revisar (la licencia de oQ4e-mtp no aparece en la informacion disponible).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/p4ik/Qwen4-35B-A3B-Multilingual-v2-MLX-BEAM-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de referencia oQ4e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA alemana: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- langleak-bench: https://github.com/baguvics/langleak-bench
- mlx-beam: https://github.com/p4ik/mlx-beam
- oMLX: https://github.com/jundot/omlx
- mlx-serve: https://github.com/ddalcu/mlx-serve
- vllm-mlx: https://github.com/waybarrios/vllm-mlx
