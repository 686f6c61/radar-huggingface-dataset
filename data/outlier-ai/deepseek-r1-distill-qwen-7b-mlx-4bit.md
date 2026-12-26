# Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit

## Resumen

DeepSeek-R1-Distill-Qwen-7B-MLX-4bit es una conversion cuantizada en 4 bits para MLX del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicada por Outlier-Ai. Se trata de un modelo de razonamiento de 7B parametros basado en la arquitectura Qwen2, destilado del modelo R1 de DeepSeek y repaquetado en formato safetensors MLX 4-bit para ejecucion local en Apple Silicon (M1 a M4).

El modelo resuelve el problema de ejecutar razonamiento tipo cadena de pensamiento (etiquetas think) en un Mac sin cloud ni conexion a internet: los pesos originales se han cuantizado con grupo 64 simetrico, reduciendo el repositorio a 4,3 GB. Es relevante ahora porque la demanda de modelos de razonamiento on-device crece, y esta conversion permite usar un 7B de razonamiento con tool calling sobre Metal en portatiles y equipos de escritorio Apple.

Outlier-Ai aclara que el modelo no se distribuye dentro de su aplicacion Outlier: es una conversion publicada por su equipo, con numeros de experimentos internos y no pruebas de release. La licencia heredada del modelo base es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | no disponible en la informacion proporcionada (el alcance del recuento de parametros no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX, grupo 64, simetrico |
| Idiomas soportados | en, zh, fr, es, pt, de, ru, ja, ko, ar |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX 4-bit, shards), con config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-R1-Distill-Qwen-7B, un Qwen2 decoder-only (mixed precision FP8) destilado por DeepSeek desde DeepSeek-R1 para tareas de razonamiento. La model card de esta conversion no detalla numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base; solo indica que se destruye el conocimiento de DeepSeekR1 (frezeado) y se aplica una destilacion simple via SFT (supervised fine-tuning) con datos de razonamiento.

La conversion de Outlier-Ai no modifica los pesos originales: solo cambia el formato en disco a safetensors MLX 4-bit (grupo 64, simetrico) y anade chat_template.jinja y tokenizer, manteniendo compatibilidad con mlx-lm 0.31.x. No se introducen innovaciones tecnicas propias (ni decodificacion especulativa, ni attention linear, ni cambios de arquitectura).

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento mediante etiquetas think.
- Resolucion de problemas matematicos y logicos (los ejemplos de widget de la model card incluyen problemas de logica y trenes).
- Codigo y function calling o tool calling (etiquetado como function-calling e instruct).
- Conversacion multi-turno y modo chat (etiqueta chat_template).
- Multilingue en 10 idiomas: ingles, chino, frances, espanol, portugues, aleman, ruso, japones, coreano y arabe.
- Ejecucion on-device y offline en Apple Silicon con Metal, sin cloud.
- Modo thinking nativo heredado del R1 distill.

## Casos de uso

- Razonamiento matematico local en un Mac: resolver problemas de palabra y algebraicos mostrando la cadena de pensamiento con etiquetas think, sin enviar datos a la nube mediante mlx-lm generate.
- Asistente privado de soporte tecnico: atender conversaciones multi-turno donde los datos no deben salir del portatil, aprovechando la cuantizacion 4-bit para caber en memoria unificada de 4,3 GB.
- Generacion de codigo asistida con tool calling: integrar el modelo en un asistente local que invoque funciones o herramientas via chat template para tareas de scripting y automatizacion.
- Educacion y tutoria STEM: usar la cadena de pensamiento para explicar paso a paso problemas de logica, porcentajes o cinematica a estudiantes, con el modelo ejecutandose en un MacBook Air o Mini.
- Prototipado de agentes multi-paso offline: construir flujos de agente on-device en entornos sin conectividad (aviones, redes aisladas) empleando el razonamiento y las llamadas a herramientas.
- Investigacion academica reproducible: realizar experimentos sobre destilacion y razonamiento en 7B con una huella de memoria reducida, comparando el comportamiento 4-bit frente a los pesos FP8 originales en hardware Apple.
- Limpieza y extraccion de datos multilingues: procesar documentos en ingles, chino, espanol, frances, aleman y japones localmente, evitando subir contenido sensible a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los numeros que motivaron la conversion provienen de experimentos internos de Outlier y no de sus pruebas de release, por lo que no se incluyen cifras verificables.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,3 GB en disco en safetensors 4-bit; a efectos de inferencia debe reservarse margen adicional para KV cache y buffers (la model card no publica una cifra exacta).
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 (etiquetas m1/m2/m3/m4, mac-mini, mac-studio, macbook-air, macbook-pro) con aceleracion Metal via MLX.
- Cabe en GPU consumer: si, en cualquier Mac con chip Apple Silicon; no es compatible con GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: mlx-lm 0.31.x (library_name mlx), ejecucion via python -m mlx_lm.generate o API load/generate; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B-MLX-4bit (este) | 7B (no verificado) | no disponible | MLX 4-bit safetensors | MIT | HF, Outlier-Ai |
| DeepSeek-R1-Distill-Qwen-32B-MLX-4bit | 32B (no verificado) | no disponible | MLX 4-bit safetensors | MIT (heredada) | HF, Outlier-Ai |
| DeepSeek-R1-Distill-Llama-8B-MLX-4bit | 8B (no verificado) | no disponible | MLX 4-bit safetensors | MIT (heredada) | HF, Outlier-Ai |
| DeepSeek-R1-Distill-Qwen-14B-MLX-4bit | 14B (no verificado) | no disponible | MLX 4-bit safetensors | MIT (heredada) | HF, Outlier-Ai |

Las alternativas de la misma familia (32B, 14B y 8B) se ofrecen en la misma pagina como conversiones MLX 4-bit, con 1.353, 1.087 y 1.148 descargas respectivamente frente a las 1.032 de este modelo. No se dispone de comparativas de rendimiento ni de ventanas de contexto en la informacion suministrada.

## Limitaciones y advertencias

- El modelo base es una destilacion por SFT; la model card advierte de que el conocimiento de DeepSeekR1 no esta preservado (Kullback-Leibler: DeepSeekR1 -> 0).
- Riesgo de alucinacion en razonamiento largo y con cuantizacion 4-bit: conviene validar cadenas think en tareas criticas.
- Longitud de contexto y limites por idioma no documentados en esta conversion.
- Licencia MIT heredada; para uso comercial revisar la model card original y las inclusiones de Qwen2 y DeepSeek.
- El alcance del recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM exacta a partir de los tags.
- Requiere Apple Silicon y MLX 0.31.x; no funciona en GPUs CUDA ni en entornos que solo soporten ollama/llama.cpp.
- El modelo no se distribuye con la app Outlier; es una conversion independiente del equipo, sin garantia de soporte de release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Outlier (app): https://outlier.host/
- Datos y benchmarks de Outlier: https://outlier.host/data/
- DeepSeek-R1-Distill-Qwen-32B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit
- DeepSeek-R1-Distill-Llama-8B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-14B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit
- Outlier-Core-27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
