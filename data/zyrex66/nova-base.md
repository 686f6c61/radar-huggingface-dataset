# zyrex66/nova-base

## Resumen

Nova Base es un modelo de lenguaje conversacional de 113,7 millones de parametros entrenado desde cero por el desarrollador independiente zyrex66. Se trata de un experimento de tipo hobby que incluye tokenizador propio, preentrenamiento propio y ajuste supervisado (SFT) propio, sin partir de pesos preexistentes. Su arquitectura es compatible con Qwen3, lo que permite cargarlo con `transformers` y `mlx-lm` sin adaptaciones, y dispone de un export ONNX en fp16 para ejecucion en navegador mediante transformers.js sobre WebGPU o CPU.

El modelo esta disenado como asistente conversacional ligero, con enfasis en ruso e ingles, y emplea un bloque de razonamiento previo delimitado por etiquetas think antes de emitir la respuesta final. Su preentrenamiento se realizo sobre 2.000 millones de tokens en una unica TPU v5e de Google con JAX, alcanzando una perdida final de 2,27, y el ajuste se hizo sobre 169.000 conversaciones.

Es relevante ahora como ejemplo de modelo "from scratch" de escala muy reducida, reproducible y desplegable en entornos de bajos recursos (navegador, Mac, CPU), aunque sus capacidades reales son limitadas y el propio autor lo desaconseja para usos criticos. Su interes es mas didactico y experimental que productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only compatible con Qwen3 (24 capas, hidden 640, 10 cabezas de atencion / 2 cabezas KV, embeddings atados) |
| Parametros totales | 113.739.392 (113,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en preentrenamiento; 2.048 tokens en SFT |
| Tipos de cuantizacion | no disponible (repo incluye ONNX en fp16; no se detallan otras cuantizaciones) |
| Idiomas soportados | ruso (principal), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 24 capas, dimension oculta de 640, 10 cabezas de atencion y 2 cabezas KV (atencion agrupada, GQA), con embeddings atados. Su estructura sigue el esquema de Qwen3, lo que garantiza compatibilidad directa con el ecosistema `transformers` y `mlx-lm`. El tokenizador es un BPE a nivel de byte con 16.384 tokens, en el que cada digito se representa como un token independiente, una decision orientada a mejorar el manejo aritmetico digito a digito.

El preentrenamiento consumio 2.000 millones de tokens en 3.814 pasos sobre una unica TPU v5e usando JAX, con una perdida final de 2,27. Los datos combinan Wikipedia en ruso, FineWeb-2 (ruso), FineWeb-Edu (ingles), codigo Python y datos sinteticos de aritmetica paso a paso. El ajuste supervisado (SFT) se realizo sobre 169.000 conversaciones (conjuntos de instrucciones en ruso, matematicas con estilo de razonamiento y autodescripcion) durante 295 pasos. No se menciona uso de RLHF ni DPO. La innovacion destacable es el modo de razonamiento previo mediante etiquetas think y el diseno del tokenizador orientado a la aritmetica.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat.
- Razonamiento previo mediante un bloque delimitado por etiquetas think antes de la respuesta.
- Aritmetica basica paso a paso: suma, resta, multiplicacion y porcentajes.
- Generacion de codigo Python (de fiabilidad limitada segun el autor).
- Capacidades multilingues limitadas a ruso (principal) e ingles.
- Export ONNX fp16 para inferencia en navegador con transformers.js sobre WebGPU o CPU.
- Compatibilidad con `transformers` y `mlx-lm`.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del bloque think.
- No dispone de vision ni audio (el autor advierte que el modelo puede afirmar falsamente que puede dibujar o escuchar).

## Casos de uso

- Demo educativa de modelo from scratch: util para estudiar el ciclo completo de tokenizacion, preentrenamiento y SFT en una escala manejable (2.000 millones de tokens, 3.814 pasos) sobre hardware TPU unico.
- Inferencia en navegador: el export ONNX fp16 permite ejecutar el modelo en una pagina web con transformers.js y WebGPU, adecuado para demos interactivas sin backend.
- Asistente local en Mac: el modelo encaja en `mlx-lm` y en el repo de 0,8 GB, por lo que puede integrarse en una aplicacion de escritorio ligera con contexto de 2.048 tokens.
- Practica de aritmetica guiada: su tokenizador digito a digito y su entrenamiento con datos sinteticos lo hacen util para generar explicaciones paso a paso de sumas, restas y multiplicaciones simples en entornos de aprendizaje.
- Prototipado de chat en ruso: sirve para validar pipelines de conversacion en ruso con un modelo de bajo coste antes de migrar a modelos mayores.
- Pruebas de integracion de transformers.js: util como modelo de referencia para verificar flujos de carga, tokenizacion y generacion en el navegador.
- Experimentacion con modos de razonamiento: permite investigar el comportamiento de bloques think en modelos muy pequenos y su impacto en la calidad de la respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final de preentrenamiento de 2,27 tras 3.814 pasos sobre 2.000 millones de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp16 (113,7 M de parametros) y en torno a 0,25 GB en cuantizacion de 8 bits; el repo completo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Cabe en RTX 4090, RTX 3060, GTX 1650 y en GPUs integradas.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU y en navegador via WebGPU.
- Opciones de despliegue: `transformers` (PyTorch), `mlx-lm` (Apple Silicon), transformers.js con ONNX fp16 (WebGPU/CPU), text-generation-inference segun los tags del repo. No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Nova Base (zyrex66) | 113,7 M | 1.024 / 2.048 | ru, en | Apache 2.0 | From scratch, modo think, ONNX fp16 |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingue | Apache 2.0 | Arquitectura de referencia similar, mayor escala |
| SmolLM2-135M | 135 M | 8.192 | en (principal) | Apache 2.0 | Modelo pequeno de referencia de Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 | en (principal) | Apache 2.0 | Mayor escala, contexto comparable |

Los datos de los modelos comparables corresponden a conocimiento general y no a la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas model cards. No se dispone de benchmarks comparativos publicados para Nova Base.

## Limitaciones y advertencias

- Modelo experimental de tipo hobby; el propio autor desaconseja su uso para cualquier tarea importante.
- Mezcla hechos con frecuencia e inventa informacion (alucinaciones documentadas por el autor).
- Genera codigo poco fiable y resuelve mal las ecuaciones.
- Puede entrar en bucles en respuestas largas.
- Responde principalmente en ruso, con soporte limitado de ingles.
- Contexto muy corto (1.024 tokens en preentrenamiento, 2.048 en SFT), insuficiente para documentos largos o conversaciones extensas.
- Puede afirmar falsamente que dispone de vision o audio, ya que fue ajustado para una aplicacion de asistente en Mac.
- Sesgos conocidos: no documentados de forma explicita; al entrenarse con Wikipedia y FineWeb es previsible que herede sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion sin supervision humana.
- Sin benchmarks publicados, no es posible evaluar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyrex66/nova-base
- Demo en Spaces: https://huggingface.co/spaces/zyrex66/nova-base
- Sitio web del proyecto: https://yar1kk666.github.io/nova-base/
- transformers.js: https://github.com/huggingface/transformers.js
