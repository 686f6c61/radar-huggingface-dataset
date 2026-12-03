# p-hoep/jevma-4-E2B-it-L25

## Resumen

Jevma-4-E2B-it-L25 es un modelo de decisión probabilística desarrollado por el usuario p-hoep. Se construye podando el modelo multimodal `google/gemma-4-E2B-it` (licencia Apache 2.0) hasta un decodificador de solo texto (`Gemma4TextModel`) de 25 capas de las 35 originales, y se le acopla una cabeza de decisión (MLP de 2 capas en float32, `1536 → 512 → 10`) que produce logits enmascarados dinámicamente sobre entre 2 y 10 opciones. No es un modelo generativo al uso, sino un clasificador de decisión calibrado de una sola pasada ("System 1"), pensado para elegir entre alternativas en milisegundos.

El modelo se entrena sobre el corpus `SargeDev/jev-distill-corpus-v3` y se evalúa con el benchmark JevBench. Su relevancia radica en la latencia: alcanza 18,1 ms de mediana (p50) en una RTX 5090 en bf16, con una precisión del 100% en las tareas fáciles y del 80,56% en las originales de JevBench, manteniendo un error de calibración esperado (ECE) bajo. Está pensado para integrarse en pipelines de decisión automatizada donde un LLM generativo resultaría demasiado lento o costoso.

El repositorio ocupa 15,1 GB y contiene 3.303.875.865 parámetros según los pesos safetensors. Existe una familia de variantes cuantizadas (MLX de 3, 4, 6 y 8 bits para Apple Silicon, ONNX Q4 para WebGPU y versiones 4 y 8 bits para CUDA) que reducen el tamaño hasta 1,38 GB. El modelo solo admite inglés y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma4TextModel) podado a 25 capas + cabeza MLP de decisión (1536 → 512 → 10) |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (principal); MLX 3, 4, 6 y 8 bits; ONNX Q4; versiones 4 y 8 bits para CUDA |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), MLX, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo Gemma 4 de 35 capas. El autor poda el modelo a las 25 primeras capas y descarta las componentes multimodales para quedarse con un decodificador de solo texto. Sobre la representación final se añade una cabeza de decisión MLP de dos capas en float32 (`1536 → 512 → 10`) que genera logits sobre un máximo de 10 opciones, con enmascaramiento dinámico para ajustarse a entre 2 y 10 alternativas por consulta. La inferencia es de una sola pasada, sin generación autoregresiva, lo que explica la baja latencia.

El entrenamiento se realizó sobre el corpus `SargeDev/jev-distill-corpus-v3`, descrito por el autor como "full-corpus" para esta variante L25. La model card menciona la etiqueta "early-exit" entre las características, aunque no detalla el mecanismo exacto. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cabeza de decisión se mantiene sin cuantizar en float32, lo que la distingue de los pesos del decodificador.

## Capacidades

- Decisión probabilística calibrada entre 2 y 10 opciones por consulta, con logits enmascarados dinámicamente.
- Clasificación de texto orientada a la toma de decisiones (pipeline `text-classification`).
- Inferencia de una sola pasada con latencia muy baja (18,1 ms p50 en RTX 5090 en bf16).
- Calibración de probabilidades medida con ECE (0,0221 en tareas fáciles, 0,0428 en originales).
- Soporte de esquema estricto: la model card declara 0 fallos y 100% de validez de esquema estricto en las 231 tareas de JevBench.
- No soporta generación de texto libre, tool calling, agentes multi-paso ni visión; es un modelo de decisión, no un LLM generativo.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Triaje de alertas en producción: dado un contexto de incidente (por ejemplo, CPU al 100% y pool de conexiones agotado) y una lista de acciones posibles, el modelo elige la respuesta más probable en milisegundos, como muestra el ejemplo de la model card.
- Enrutamiento de peticiones en un microservicio: clasificar cada solicitud entrante entre un conjunto acotado de rutas o handlers según el texto de la petición, con latencia compatible con un servicio FastAPI (`serve.py` expone `/v1/systemone`).
- Decisión automatizada en sistemas de recomendación acotada: seleccionar entre un conjunto de 2 a 10 acciones o ítems candidatos a partir de un contexto textual, aprovechando la calibración de probabilidades.
- Control de calidad en pipelines de datos: clasificar registros o mensajes entre categorías predefinidas con umbrales de confianza fiables gracias al ECE bajo.
- Moderation y clasificación de contenido: asignar mensajes a categorías de política con probabilidades calibradas, útil para umbrales de escalado.
- Inferencia en el navegador: la variante ONNX Q4 (1,96 GB) permite ejecutar el modelo en Chrome, Edge o Safari vía WebGPU, habilitando decisiones locales sin servidor.
- Despliegue en Apple Silicon: la variante MLX 4 bits (1,76 GB) permite ejecutar el modelo en un Mac con M2 con latencias de alrededor de 300 ms.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Dataset (JevBench Public) | Métrica | Valor |
|---|---|---|
| easy (48 tareas) | Accuracy | 1,0 (100%) |
| easy (48 tareas) | ECE | 0,0221 |
| original (72 tareas) | Accuracy | 0,8056 (80,56%) |
| original (72 tareas) | ECE | 0,0428 |
| hard (111 tareas) | Accuracy | 0,4414 (44,14%) |

Rendimiento por variante y hardware, según la model card:

| Variante / hardware | Disco (GB) | easy Acc | original Acc | hard Acc | original p50 (ms) |
|---|---|---|---|---|---|
| L25 bf16 (RTX 5090) | 6,19 | 100,00% | 80,56% | 44,14% | 18,1 |
| L25-MLX-4bit (Apple M2) | 1,76 | 100,00% | 80,56% | 44,14% | 301,7 |
| L25-ONNX-Q4 (WebGPU/ORT) | 1,96 | 100,00% | 79,17% | 42,34% | 209,0 (CUDA) |
| L25-MLX-6bit (Apple M2) | 2,53 | 100,00% | 80,56% | 41,44% | 320,5 |
| L25-MLX-8bit (Apple M2) | 3,30 | 100,00% | 80,56% | 41,44% | 453,1 |
| L25-MLX-3bit (Apple M2) | 1,38 | 97,92% | 72,22% | 36,04% | 284,5 |

## Requisitos de hardware

- VRAM estimada: alrededor de 6,2 GB en bf16 (tamaño en disco de la variante principal); las variantes cuantizadas bajan a 1,38–3,30 GB.
- GPU recomendadas: RTX 5090 para la latencia mínima reportada (18,1 ms p50); cualquier GPU con al menos 8 GB de VRAM debería alojar la variante bf16.
- Cabe en GPU de consumo: sí, la variante bf16 en tarjetas con 8 GB o más; las variantes MLX y ONNX Q4 caben en equipos con menos memoria.
- Opciones de despliegue: cargador propio `jevmma.py`, microservicio FastAPI `serve.py`, MLX para Apple Silicon, ONNX Runtime con WebGPU para navegador. No se menciona compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI; de hecho, la model card advierte de que no debe usarse el `pipeline("text-classification")` genérico por la cabeza de decisión personalizada.
- Latencia y throughput: 18,1 ms p50 en RTX 5090 (bf16); 209,0 ms en CUDA con ONNX Q4; entre 284,5 y 453,1 ms en Apple M2 según cuantización.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de decisión probabilística de un solo paso en la información proporcionada. Como referencia del modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jevma-4-E2B-it-L25 | 3.303.875.865 | no disponible | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it (L35, original) | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe declarado.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- La precisión cae notablemente en tareas difíciles: 44,14% en JevBench hard frente al 100% en easy.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La cuantización a 3 bits degrada la calibración de forma acusada (ECE 0,1598 en easy frente a 0,0221 en bf16).
- Requiere un cargador propio (`jevmma.py`) y una cabeza de decisión en float32; el uso de pipelines genéricos de transformers puede no funcionar correctamente.
- Riesgo de alucinación en el sentido de decisiones mal calibradas en dominios alejados del corpus de entrenamiento; no se documentan sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Gemma 4; conviene revisar los términos de Google para el modelo original.
- El repositorio tiene pocas descargas (62) y ningún "like", lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Demo en HF Space: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Todos los modelos Jevma: https://huggingface.co/p-hoep
- Benchmark JevBench: https://github.com/fstandhartinger/jevbench
- Variante MLX 4 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-ONNX-Q4
