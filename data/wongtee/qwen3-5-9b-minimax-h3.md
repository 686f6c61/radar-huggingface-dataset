# wongteE/Qwen3.5-9B-Minimax-H3

## Resumen

Qwen3.5-9B-Minimax-H3 es un adaptador de condicionamiento (no un modelo generativo completo) que convierte el codificador de texto multimodal Qwen/Qwen3.5-9B en un encoder de condicionamiento compatible con MiniMax-H3 Ref2VA dentro de ComfyUI. Lo publica el usuario wongteE y consta de dos artefactos: una proyeccion lineal con MLP residual de 4096 a 5120 dimensiones y un LoRA de rango 16 aplicado sobre 34 modulos lineales del modelo base. El objetivo es sustituir al teacher Qwen3-VL-32B que usa MiniMax-H3, reduciendo el coste de inferencia a la mitad de parametros manteniendo la fidelidad de condicionamiento.

El modelo resuelve un problema concreto de integracion: MiniMax-H3 espera representaciones de un encoder de 32B, y este trabajo destila esas representaciones en un encoder de 9B mediante entrenamiento conjunto de proyeccion y LoRA. La relevancia practica esta en que permite ejecutar pipelines de text-to-video con referencias de imagen en hardware mas modesto, ya que el encoder pasa de 32B a 9B parametros.

Se distribuye bajo licencia Apache 2.0, esta etiquetado como pipeline text-to-video e incluye pesos en safetensors para ComfyUI. El repositorio ocupa 5,1 GB, coherente con un LoRA de rango 16 mas una proyeccion pequena sobre un base de 9B en precision reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer multimodal Qwen3.5-9B (proyeccion 4096→5120 + LoRA rango 16 sobre 34 modulos lineales) |
| Parametros totales | No disponible (el adaptador es pequeno; el base Qwen3.5-9B tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el base Qwen3.5-9B se ofrece en bf16, int8_convrot y w4a8_gptq via Comfy-Org |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (proyeccion y LoRA por separado) |

## Arquitectura y entrenamiento

El adaptador se compone de una proyeccion lineal de 4096 a 5120 dimensiones con MLP residual, que toma las hidden states del tap de la capa 20 de Qwen3.5-9B, y un LoRA de rango 16 entrenado conjuntamente sobre 34 modulos lineales. El LoRA actua en dos frentes: por un lado adapta `model.visual.merger` (`linear_fc1`, `linear_fc2`) para mejorar la proyeccion de parches de imagen de referencia (`<Picture 1..N>`) al flujo del lenguaje; por otro ajusta las capas 12 a 19 (`o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) para alinear las hidden states justo antes del tap de la capa 20. En carga, el nodo de ComfyUI fusiona el LoRA en los pesos lineales base, por lo que no anade coste de inferencia.

El entrenamiento se hizo contra el teacher Qwen3-VL-32B de MiniMax-H3. La fase 2 destilo 21.156 muestras en 5.289 pasos, con 1.138 muestras cacheadas de v1, 10.339 muestras autogeneradas por MiniMax-H3, 1.679 captions de Higgsfield y 8.000 prompts de VidProM. Las metricas finales reportadas son coseno de texto 0.9562, coseno de vision 0.9021, score global 0.9292 y train_loss 0.3109. Los checkpoints intermedios estan en `experimental/`.

## Capacidades

- Condicionamiento multimodal: procesa texto e imagenes de referencia (`<Picture 1..N>`) para alimentar MiniMax-H3 Ref2VA.
- Destilacion de representaciones: aproxima las hidden states del teacher Qwen3-VL-32B con un encoder de 9B.
- Mejora de fidelidad de referencia e identidad: el LoRA sobre `model.visual.merger` eleva el coseno de vision de 0.7873 a 0.8879.
- Alineacion de hidden states de lenguaje: el LoRA sobre capas 12-19 eleva el coseno de texto de 0.8919 a 0.9507.
- Integracion en ComfyUI mediante nodo personalizado con auto-descarga de pesos y selector de version (`v1`/`v2`).
- Soporte de multiples referencias por prompt (los ejemplos cubren de 1 a 4 imagenes de referencia).
- No es un modelo de chat ni de generacion de texto general: su funcion es exclusivamente de encoder de condicionamiento.

## Casos de uso

- Generacion de video con referencias de personaje: el adaptador codifica una o varias imagenes de referencia y las inyecta en MiniMax-H3 Ref2VA para mantener identidad consistente entre planos, aprovechando la mejora del coseno de vision.
- Sustitucion del teacher de 32B en produccion: permite ejecutar el pipeline text-to-video con un encoder de 9B en lugar de Qwen3-VL-32B, reduciendo VRAM y latencia del componente de condicionamiento.
- Prototipado rapido en ComfyUI: el nodo personalizado auto-descarga los pesos y expone el selector de version, lo que facilita iterar sobre prompts y referencias sin gestionar manualmente los safetensors.
- Investigacion en destilacion de encoders multimodales: los logs, metricas y checkpoints intermedios en `training_artifacts/` y `experimental/` sirven como referencia para reproducir el proceso con otros pares teacher/student.
- Generacion de video con multiples referencias: los casos 02, 03 y 04 del repositorio demuestran el uso con 2, 3 y 4 imagenes de referencia, util para escenas con varios sujetos.
- Evaluacion comparativa de fidelidad: las metricas de PSNR y correlacion de frames por caso permiten medir la calidad del condicionamiento frente al teacher en un pipeline propio.

## Benchmarks y rendimiento

| Variante | Text cosine | Vision cosine | Score global | PSNR video | Correlacion de frames |
|---|---|---|---|---|---|
| Solo proyeccion (sin LoRA) | 0.8919 | 0.7873 | 0.8396 | 12.877 dB | 0.4410 |
| LoRA + proyeccion, epoca 1 | 0.9417 | 0.8801 | 0.9109 | No disponible | No disponible |
| LoRA + proyeccion, epoca 2 | 0.9492 | 0.8867 | 0.9180 | No disponible | No disponible |
| LoRA + proyeccion, epoca 3 (actual) | 0.9507 | 0.8879 | 0.9193 | 14.764 dB | 0.6310 |

Resultados por caso con la variante de epoca 3:

| Caso | Referencias | PSNR | Correlacion de frames |
|---|---|---|---|
| Case 01 | 1 | 18.353 dB | 0.8359 |
| Case 02 | 2 | 14.858 dB | 0.8223 |
| Case 03 | 3 | 14.743 dB | 0.3852 |
| Case 04 | 4 | 11.104 dB | 0.4808 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del base Qwen3.5-9B y de la cuantizacion elegida (bf16, int8_convrot o w4a8_gptq).
- El adaptador en si es ligero (proyeccion + LoRA de rango 16); el coste dominante es el encoder base de 9B.
- GPU recomendadas: no disponibles en la informacion proporcionada; el base de 9B en bf16 requiere aproximadamente 18 GB solo para pesos, por lo que encaja en A100, H100 y, con cuantizacion, en GPUs consumer de gama alta.
- Despliegue: ComfyUI con el nodo `alisson-anjos/ComfyUI-Qwen3.5-H3` (v0.2.7 o superior). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI, ya que el uso previsto es dentro del grafo de ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Minimax-H3 (este) | Adaptador sobre base 9B | Encoder de condicionamiento para MiniMax-H3 | No disponible | Apache 2.0 | Hugging Face + nodo ComfyUI |
| Qwen3-VL-32B (teacher de MiniMax-H3) | 32B | Encoder de condicionamiento nativo | No disponible | No disponible | Uso interno en MiniMax-H3 |
| Qwen/Qwen3.5-9B (base) | 9B | Modelo multimodal general | No disponible | No disponible | Hugging Face |

La comparativa directa con otros adaptadores de condicionamiento para MiniMax-H3 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen/Qwen3.5-9B como base y el nodo ComfyUI-Qwen3.5-H3 v0.2.7 o superior para funcionar.
- Solo soporta ingles segun la model card.
- La fidelidad cae con el numero de referencias: la correlacion de frames baja de 0.8359 con una referencia a 0.3852 y 0.4808 con tres y cuatro.
- El PSNR global (14.764 dB) es bajo en terminos absolutos; el adaptador aproxima al teacher, no lo iguala.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y el propio MiniMax-H3 tienen sus propias condiciones que deben verificarse por separado.
- Solo se han publicado pesos en safetensors para ComfyUI; no hay soporte documentado para otros runtimes.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wongteE/Qwen3.5-9B-Minimax-H3
- Nodo ComfyUI: https://github.com/alisson-anjos/ComfyUI-Qwen3.5-H3
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Encoders de texto Qwen3.5 para ComfyUI: https://huggingface.co/Comfy-Org/Qwen3.5/tree/main/text_encoders
