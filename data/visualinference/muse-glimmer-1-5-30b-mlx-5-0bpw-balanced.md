# VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced

## Resumen

Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced es una cuantización mixta en precisión afín (affine mixed precision) para MLX del checkpoint BF16 original de Meta `meta-models/Muse-Glimmer-1.5-30B`. La conversión la ha realizado el usuario VisualInference como trabajo independiente de post-entrenamiento, sin incluir los pesos INT4 destilados por Meta ni un draft model especulativo. El objetivo es ofrecer un punto intermedio entre las variantes Compact (4.7 BPW) y Select (5.6 BPW) del mismo modelo, optimizado para tareas de programación y uso de herramientas (tool calling).

El modelo es multimodal (pipeline `image-text-to-text`) y conserva la torre de visión en BF16 mientras cuantiza el tronco de texto a una media de 4,96 bits por peso (17,27 GB de pesos de texto, 21,11 GB de payload completo de tensores). La cuantización protege la tabla de embeddings y la cabeza de salida a 6 bits, lo que mejora la fidelidad frente a una cuantización uniforme de 4 bits con grupos de 32. El contexto configurado en el modelo original es de 1.048.576 tokens, aunque el autor advierte que no se ha probado esa capacidad real.

Su relevancia radica en que permite ejecutar un modelo de 30B con capacidades de visión y agentes en Apple Silicon con memoria unificada de 32 GiB o más, manteniendo un 93,03% de acuerdo top-1 con el modelo BF16 original en WikiText y completando 36 de 36 turnos estrictos de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de texto + torre de visión), según el modelo base; detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens en la configuración original; capacidad real no probada |
| Tipos de cuantizacion | MLX affine mixed precision a ~4,96 BPW (4-bit con grupos, embeddings y output head a 6 bits); torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

La ficha corresponde a una conversión de cuantización, no a un entrenamiento nuevo. El autor parte del checkpoint BF16 de Meta (`meta-models/Muse-Glimmer-1.5-30B`, revisión `4bc2b405`) y aplica cuantización afín mixta para MLX con activaciones en BF16 y los pesos de visión originales intactos. La estrategia de precisión asigna 6 bits a la tabla de embeddings y a la cabeza de salida, y una media de 4,96 bits por peso al resto del tronco de texto, con un tamaño resultante de 17,27 GB de pesos de texto y 21,11 GB de payload total de tensores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones de arquitectura propias del modelo base más allá de lo indicado por el pipeline multimodal. La conversión no incluye los pesos INT4 destilados por Meta ni un modelo borrador para decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat nativa y formato de destinatario (`to=user<|message|>`).
- Razonamiento con niveles de esfuerzo configurables (`reasoning_effort`, por defecto `xhigh` en la plantilla original; los benchmarks usan `low` con decodificación greedy).
- Tool calling y function calling mediante marcado ATEM, con parseo de destinatarios del asistente y paso de argumentos como diccionarios.
- Comportamiento de agente sostenido: 36 de 36 turnos estrictos en sesiones de nueve turnos con búsqueda sobre índice local y resúmenes congelados de documentación de Python.
- Capacidades de visión: entrada image-text-to-text con torre de visión en BF16; solo se han validado dos comprobaciones de humo con imágenes de color sólido (2/2).
- Capacidades multilingües: no disponibles.
- Modo de razonamiento con etiquetas think gestionadas por la plantilla de chat.

## Casos de uso

- Asistente de programación en local sobre Apple Silicon: el modelo cabe en 16,73 GiB de pico con prompts de 4.096 tokens y decodifica a 22,97 tok/s en un M5 Max de 36 GiB, lo que permite usarlo como copiloto interactivo sin salir del equipo.
- Agentes con tool calling en pipelines de automatización: el soporte de marcado ATEM y el paso de argumentos como diccionarios permite conectar herramientas reales tras validar el adaptador del cliente, con 36/36 turnos completados en pruebas de agente.
- Investigación asistida con búsqueda local: el modelo elige llamadas, escribe y prueba aritmética sobre un índice local de páginas sintéticas y resúmenes de documentación, escenario validado en las sesiones de agente del autor.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas o figuras acompañadas de instrucciones textuales, aunque la calidad visual general está sin verificar.
- Evaluación de cuantizaciones en investigación: sirve como referencia intermedia entre Compact (4.7 BPW) y Select (5.6 BPW) para estudiar el compromiso entre fidelidad (93,03% de acuerdo WikiText) y velocidad (588 tok/s de prefill).
- Despliegue de chat conversacional con contexto largo: la configuración admite hasta 1.048.576 tokens, aunque el coste de KV cache (aproximadamente `1024 × (39 × min(L, 2048) + 13 × L)` bytes) limita la longitud práctica en memoria unificada de 32-36 GiB.
- Prototipado de razonamiento con presupuesto de salida ajustable: el nivel `reasoning_effort` permite alternar entre respuestas rápidas (`low`) y razonamiento extendido (`xhigh`) según la tarea.

## Benchmarks y rendimiento

| Metrica | Balanced | Comparador |
|---|---:|---:|
| Acuerdo top-1 en Metal, 820 posiciones | 89,88% | Transformers BF16 (profesor) |
| Cota inferior KL en Metal, top 128 + cola | 0,0456 | Transformers BF16 (profesor) |
| Perplejidad WikiText, 8.192 predicciones | 7,186 | 7,120 BF16 |
| Acuerdo top-1 WikiText | 93,03% | Transformers BF16 (profesor) |
| KL completo corto, MLX CUDA empaquetado | 0,0514 | 0,0857 uniforme 4-bit grupo 32 |
| KL completo largo, MLX deconvolucionado | 0,0311 | 0,0900 uniforme 4-bit grupo 32 |
| Turnos de agente estrictos | 36/36 | — |

| Prompt tokens | Prefill tok/s | Decode tok/s | Primer token | Pico MLX |
|---:|---:|---:|---:|---:|
| 512 | 815 | 23,57 | 0,63 s | 16,59 GiB |
| 4.096 | 588 | 22,97 | 6,97 s | 16,73 GiB |

Mediciones en macOS 26.7.2, batch uno, sin draft model, KV cache en BF16, medianas de tres ensayos de 512 tokens y seis de 4.096 tokens sobre dos cargas, con fragmentos de 512 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,73 GiB de pico MLX con prompts de 4.096 tokens; el autor recomienda 32 GiB o más de memoria unificada para margen práctico con otras aplicaciones (solo se probó con 36 GiB).
- La ruta de imagen carga 3,844 GB adicionales de pesos.
- GPU recomendadas: Apple M5 Max de 36 GiB (único hardware probado). No hay datos para A100, H100 ni RTX 4090, ya que el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada de 32 GiB o superior; no aplica a GPU NVIDIA de consumo en formato MLX.
- Opciones de despliegue: `mlx-lm` (tronco de texto) y `mlx-vlm` (imágenes), con Python 3.12, `mlx==0.33.0`, `mlx-lm==0.32.2` y `transformers==5.27.1`. No se ha validado con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token en 0,63 s con 512 tokens de prompt y 6,97 s con 4.096 tokens; decodificación de 22,97-23,57 tok/s.

## Comparativa con modelos similares

| Modelo | BPW | Pesos texto (GB) | Pico (GiB) | Prefill tok/s | Decode tok/s | Acuerdo WikiText | Turnos agente |
|---|---:|---:|---:|---:|---:|---:|---:|
| Compact (4.7 BPW) | 4,7 | 16,22 | 15,75 | 711 | 23,77 | 87,99% | 35/36 |
| Balanced (5.0 BPW) | 4,96 | 17,27 | 16,73 | 588 | 22,97 | 93,03% | 36/36 |
| Select (5.6 BPW) | 5,6 | 19,58 | 18,89 | 676 | 19,83 | 94,09% | 36/36 |

Las tres variantes comparten licencia Apache 2.0, formato MLX safetensors y el mismo modelo base. Balanced ofrece el mejor equilibrio entre velocidad de decodificación y fidelidad, con 36/36 turnos de agente igual que Select pero con 2,16 GB menos de pesos. No se dispone de comparativas con modelos de otras familias (Llama, Qwen, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: perplejidad WikiText de 7,186 frente a 7,120 del BF16 original y 89,88% de acuerdo top-1 en Metal.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo base puede presentarlo como cualquier LLM.
- El contexto máximo de 1.048.576 tokens no está probado; la KV cache crece linealmente y limita la longitud práctica en 32-36 GiB.
- La calidad visual general y el soporte de vídeo están sin verificar; solo se validaron dos imágenes de color sólido.
- El template original usa `reasoning_effort=xhigh` por defecto, lo que puede agotar presupuestos de salida pequeños; se recomienda ajustar el presupuesto o el nivel de esfuerzo.
- En tool calling, un endpoint de chat crudo puede exponer canales intermedios; es necesario probar el adaptador del cliente antes de conectar herramientas reales.
- Requiere detener la generación en los tokens 200008 o 200001; el token 200007 separa mensajes intermedios.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base de Meta.
- Solo se ha probado en Apple Silicon; no hay garantías de funcionamiento en otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revisión del checkpoint BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Variante Compact 4.7 BPW: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact
- Variante Select 5.6 BPW: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.6bpw-Select
- Comparativa del autor: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced/blob/main/study/COMPARISON.md
- Métodos de cuantización: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced/blob/main/study/METHODS.md
- Mapa de precisión: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced/blob/main/study/results/balanced-map.json
- Ejemplo de visión: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced/blob/main/study/vision_test.py
- Resultados Metal: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced/blob/main/study/results/metal-balanced.json
- Repetición de resultados: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced/blob/main/study/results/repeat-balanced.json
- Puntuaciones nativas: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced/blob/main/study/results/native-balanced.json
- WikiText por bloque de 2.048 tokens: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced/blob/main/study/results/wiki-balanced.json
