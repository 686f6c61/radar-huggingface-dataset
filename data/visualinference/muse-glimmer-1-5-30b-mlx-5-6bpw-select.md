# VisualInference/Muse-Glimmer-1.5-30B-MLX-5.6bpw-Select

## Resumen
Muse-Glimmer-1.5-30B-MLX-5.6bpw-Select es una conversión independiente a MLX de precisión mixta afín del checkpoint BF16 de Meta `meta-models/Muse-Glimmer-1.5-30B`, publicada por VisualInference. No es un modelo nuevo: es un cuantizado post-entrenamiento de 30B orientado a inferencia en Apple Silicon, con el tower de visión mantenido en BF16 y los pesos de texto repartidos en una asignación de precisión no uniforme que concentra bits en las proyecciones de atención y MLP de mayor impacto.

La variante Select ocupa el punto alto de una familia de tres releases (Compact 4.7 BPW, Balanced 5.0 BPW y Select 5.6 BPW) y se caracteriza por la menor divergencia en sondas cortas frente al modelo original en BF16: 94,09 % de acuerdo top-1 en WikiText y perplejidad 7,061 frente a 7,120 del BF16. El repo pesa 23,5 GB, con 19,58 GB de pesos de texto (5,62 bits por peso incluyendo sobrecarga) y 23,42 GB de payload completo de tensores.

Su relevancia práctica es inmediata para desarrolladores en macOS: permite ejecutar un modelo multimodal de 30B con tool calling y razonamiento multi-turno en un Apple M5 Max de 36 GiB a unos 19,8 tok/s de decodificación, sin GPU dedicada y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), según el modelo base; detalles finos no disponibles |
| Parametros totales | 30B (denominación del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Límite de configuración upstream: 1.048.576 tokens; capacidad probada no disponible |
| Tipos de cuantizacion | MLX affine mixed precision, ~5,62 bits/peso de texto (4-bit en tags); tower de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal de 30B parámetros con pipeline `image-text-to-text`, plantilla de chat propia con canales de razonamiento y marcado ATEM para llamadas a herramientas. La conversión de VisualInference parte del checkpoint BF16 de Meta (commit `4bc2b405`) y aplica cuantización afín de precisión mixta para MLX: no usa los pesos INT4 destilados por Meta ni incluye un drafter especulativo. Las activaciones se mantienen en BF16 y el tower de visión conserva sus pesos BF16 originales, lo que añade 3,844 GB adicionales al cargar la ruta de imagen.

La asignación de bits no es uniforme: Select gasta más memoria en proyecciones de atención y MLP de alto impacto, lo que explica su menor divergencia (KL corta 0,0269 y KL larga 0,0239) frente a un control uniforme de 5 bits con grupo 64 (0,0337 y 0,1078 respectivamente). No se dispone de datos sobre el corpus de entrenamiento del modelo base, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla de chat nativa y canales de razonamiento (etiquetas think, con `reasoning_effort` configurable: low, high, xhigh).
- Razonamiento multi-paso y modo agente: 36/36 turnos estrictos de agente superados en las pruebas del autor.
- Tool calling / function calling mediante marcado ATEM y formato de recipiente (`to=user<|message|>`), con paso de argumentos como diccionarios a la plantilla.
- Procesamiento de imagen en entrada (image-text-to-text) vía `mlx-vlm`; solo se validaron dos comprobaciones de humo con colores sólidos.
- Capacidades multilingües: no disponible.
- Capacidades de código y matemáticas: no documentadas explícitamente en la información disponible.

## Casos de uso
- Asistente local en macOS con privacidad total: ejecutar un modelo de 30B en un Mac con 32 GiB o más de memoria unificada, sin enviar datos a la nube, usando `mlx-lm` para texto y `mlx-vlm` para imagen.
- Agentes con herramientas en escritorio: el modelo completa 36/36 turnos estrictos de agente, por lo que es adecuado para flujos que encadenan búsqueda, escritura y verificación con llamadas a funciones.
- Análisis de documentos con imagen: la ruta multimodal permite pasar capturas, diagramas o páginas escaneadas junto a una pregunta textual; útil para extracción de información en local.
- Prototipado de pipelines RAG con razonamiento: el modo de razonamiento configurable permite ajustar el presupuesto de cómputo entre respuestas rápidas (low) y análisis profundo (xhigh) según la consulta.
- Evaluación de cuantizaciones: el repo incluye mapas de precisión y resultados de fidelidad, lo que lo convierte en referencia para comparar estrategias de cuantización mixta frente a uniformes.
- Investigación sobre migración de código: el autor probó una sesión de investigación de migración de Python con índice local y resúmenes congelados de la documentación, un escenario replicable para asistentes de refactorización.

## Benchmarks y rendimiento

Rendimiento nativo en Apple M5 Max (macOS 26.7.2, batch 1, sin draft model, KV cache BF16):

| Prompt (tokens) | Prefill (tok/s) | Decode (tok/s) | Primer token | Pico MLX (GiB) |
|---:|---:|---:|---:|---:|
| 512 | 788 | 20,63 | 0,65 s | 18,75 |
| 4.096 | 676 | 19,83 | 6,06 s | 18,89 |

Fidelidad frente al BF16 de Transformers:

| Medida | Select | Comparador |
|---|---:|---:|
| Acuerdo top-1 en Metal (820 posiciones) | 92,93 % | BF16 como profesor |
| Cota inferior KL en Metal (top 128 + cola) | 0,0232 | BF16 como profesor |
| Perplejidad WikiText (8.192 predicciones) | 7,061 | 7,120 BF16 |
| Acuerdo top-1 WikiText | 94,09 % | BF16 como profesor |
| KL corta completa (MLX CUDA empaquetado) | 0,0269 | 0,0337 uniforme 5-bit grupo 64 |
| KL larga completa (MLX dequantizado) | 0,0239 | 0,1078 uniforme 5-bit grupo 64 |

Comparativa interna de la familia (mismo M5 Max, prompts de 4.096 tokens):

| Release | Texto (GB) | Pico (GiB) | Prefill (tok/s) | Decode (tok/s) | Acuerdo Wiki | Turnos agente |
|---|---:|---:|---:|---:|---:|---:|
| 4.7 BPW Compact | 16,22 | 15,75 | 711 | 23,77 | 87,99 % | 35/36 |
| 5.0 BPW Balanced | 17,27 | 16,73 | 588 | 22,97 | 93,03 % | 36/36 |
| 5.6 BPW Select | 19,58 | 18,89 | 676 | 19,83 | 94,09 % | 36/36 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Memoria unificada recomendada: 32 GiB o más para margen práctico con otras aplicaciones; solo se probó en un Apple M5 Max de 36 GiB.
- Pico de memoria MLX: 18,75 GiB con prompt de 512 tokens y 18,89 GiB con 4.096 tokens.
- Ruta de imagen: añade 3,844 GB de pesos de visión en BF16.
- KV cache de texto: aproximadamente `1024 × (39 × min(L, 2048) + 13 × L)` bytes antes de redondeos y búferes temporales, donde L es la longitud de contexto.
- GPU: exclusivamente Apple Silicon vía Metal; no se documenta soporte para CUDA ni ROCm en esta conversión.
- Despliegue: `mlx-lm==0.32.2` para texto y `mlx-vlm==0.8.5` para imagen, con `mlx==0.33.0` y `transformers==5.27.1` sobre Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 19,83 tok/s de decodificación y 676 tok/s de prefill con 4.096 tokens de prompt en M5 Max; primer token en 6,06 s.
- El límite de configuración de 1.048.576 tokens no es una capacidad probada en este entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-5.6bpw-Select | 30B (sin verificar) | Config 1.048.576; probado no disponible | 19,83 tok/s decode en M5 Max; 94,09 % acuerdo WikiText | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced | 30B | igual | 22,97 tok/s; 93,03 % acuerdo; 36/36 turnos | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact | 30B | igual | 23,77 tok/s; 87,99 % acuerdo; 35/36 turnos | Apache 2.0 | Hugging Face, MLX |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B | igual | Referencia de fidelidad; perplejidad WikiText 7,120 | no disponible | Hugging Face |

No se dispone de comparación con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias
- La calidad visual general y el soporte de vídeo no están verificados: solo pasaron dos comprobaciones de humo con imágenes de color sólido.
- El acuerdo con el BF16 es del 92,93 % en Metal, por lo que existe divergencia acumulable en generaciones largas.
- La perplejidad WikiText se mide sobre un único extracto contiguo; pequeñas diferencias no implican mejora general.
- El recuento de parámetros de 30B está sin verificar; no debe inferirse VRAM a partir de él.
- La plantilla upstream usa por defecto razonamiento xhigh: con presupuestos de salida pequeños puede no llegar a la respuesta final (el ejemplo lanza error si no encuentra el marcador `to=user<|message|>`).
- Los endpoints de chat sin adaptador pueden exponer canales intermedios de razonamiento; hay que probar el adaptador de cliente antes de conectar herramientas reales.
- Para tool calling es obligatorio preservar el marcado ATEM y detener la generación en los tokens 200008 o 200001 (el 200007 separa mensajes intermedios).
- No hay datos sobre sesgos, idiomas soportados ni composición del entrenamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la conversión deben cumplir sus propios términos; no se documentan restricciones adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.6bpw-Select
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Variante Compact: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact
- Variante Balanced: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced
- Comparativa del autor: study/COMPARISON.md (en el repo)
- Métodos: study/METHODS.md (en el repo)
- Mapa de precisión: study/results/select-map.json (en el repo)
- Ejemplo de visión: study/vision_test.py (en el repo)
