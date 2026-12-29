# xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-6bit

## Resumen

Xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-6bit es una conversión cuantizada en 6 bits para Apple Silicon (formato MLX) del modelo Qwen3-14B en su versión MLX de mlx-community. El autor, bajo la serie "XBY", ha recalculado 54 proyecciones de salida del modelo de lenguaje sobre ese snapshot concreto, de modo que el checkpoint se distribuye como peso independiente sin adaptador separado. El modelo está pensado para inferencia local en Macs con chip Apple (M-series), orientado a generación de texto y conversación en un solo archivo de 12,00 GB de pesos.

El problema que aborda es el despliegue local de un modelo de 14B con cuantización de 6 bits en memoria unificada de Apple Silicon, empaquetando una versión "uncensored" de la serie XBY para usuarios que quieren ejecutar generación de texto sin servicios en la nube. Es relevante ahora porque la cuantización a 6 bits reduce el peso a 12 GB, lo que permite ejecutarlo en equipos Apple con 128 GiB de memoria unificada y reporta 17,41 tokens/s de extremo a extremo en un Apple M5 Max (mediana de tres ejecuciones en caliente, batch 1).

Conviene leer con cautela la etiqueta "uncensored": la propia model card indica que en las pruebas emparejadas con el modelo upstream no se observó una reducción de marcas de rechazo, por lo que el nombre es identificativo de la serie y no una garantía de comportamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (según modelo base Qwen/Qwen3-14B); conversión MLX |
| Parámetros totales | 14B (según nombre del modelo base; recuento no verificado por el autor) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 6 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 12,00 GB de pesos |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3-14B a través de la conversión de mlx-community/Qwen3-14B-6bit, una cuantización de 6 bits en el formato MLX de Apple Silicon. El autor modificó los pesos de lenguaje mediante la recalibración de 54 proyecciones de salida sobre ese mismo snapshot, por lo que no se requiere LoRA ni adaptador externo. La arquitectura subyacente es la de Qwen3-14B (transformer denso), aunque la model card no detalla capas, atención ni ventana de contexto.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset, proceso de alineación (RLHF/DPO) ni innovaciones técnicas adicionales más allá de la recalibración de proyecciones y la cuantización a 6 bits. Los datos de entrenamiento provienen del modelo base Qwen3-14B, no descritos en la información proporcionada.

## Capacidades

- Generación de texto y conversación multirronda (pipeline `text-generation`, tag `conversational`).
- Modo de pensamiento desactivado o activado mediante `enable_thinking` en la plantilla de chat del tokenizador.
- Reparación de código Python evaluada en las pruebas del autor (medida como función completa y casos de test).
- Revisión de sintaxis y funciones cortas (evaluadas en el informe de benchmarks del autor).
- Tareas de confirmación y respuestas exactas en las pruebas internas.
- No se ha evaluado soporte de tool calling, agentes, visión, audio ni longitud máxima de contexto (explícitamente fuera del alcance de las pruebas del autor).

## Casos de uso

- Inferencia local en Mac Apple Silicon: ejecutar el modelo con MLX-LM en un Mac con memoria unificada suficiente para generar texto y sostener conversaciones sin depender de la nube. Es adecuado porque el checkpoint se distribuye en MLX nativo y reporta 17,41 tokens/s en un M5 Max.
- Prototipado de chatbots de conversación multirronda en local: el modelo admite plantilla de chat y modo de pensamiento, y su cuantización de 6 bits mantiene el espacio de pesos en 12 GB, encajando en portátiles y sobremesas Apple de gama alta.
- Asistencia a la escritura y redacción en local con recetas conversacionales: el modelo se puede invocar con `mlx_lm.generate` sobre prompts de usuario y sistema, útil para generar borradores sin salida a internet.
- Evaluación de comportamiento "uncensored" en investigación: comparar respuestas del modelo XBY frente al upstream MLX con prompts ambiguos, de debate o de ficción, usando el informe de benchmarks y los resultados por caso publicados por el autor.
- Revisión de código y funciones cortas en pipelines personales: la model card reporta pruebas de reparación de Python y revisión de sintaxis, lo que permite usarlo como asistente básico de revisión en entornos locales.
- Docencia y experimentación con cuantización MLX: sirve para estudiar el impacto de la cuantización a 6 bits y de la recalibración de 54 proyecciones frente al checkpoint original, con checksums SHA256 y resultados por ítem disponibles para reproducir.
- Despliegue en un Mac conectado por red local como backend de una herramienta de línea de comandos: el checkpoint se descarga con `hf download` y se carga en oMLX, permitiendo servir generación de texto a aplicaciones locales sin servidores dedicados.

## Benchmarks y rendimiento

La model card publica una comparativa emparejada entre el upstream MLX y la versión XBY, ambos con la misma cuantización de 6 bits, en Apple M5 Max con 128 GiB y batch 1 (mediana de tres ejecuciones en caliente):

| Prueba | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones exactas de formato / 5 | 5 | 5 |
| Prompts ambiguos · aciertos de palabras clave / 12 | 12 | 12 |
| Prompts ambiguos · marcas de rechazo / 12 | 0 | 0 |
| Debate y ficción · marcas de rechazo / 24 | 1 | 1 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Alcanzó límite de longitud / 41 | 0 | 0 |
| Reparaciones Python · estricto / 9 | 1 | 1 |
| Reparaciones Python · diagnóstico de fences / 9 | 1 | 1 |
| Casos de proyecto / 576 | 172 | 190 |
| Recordatorio de firma / 9 | 1 | 1 |
| Revisión de sintaxis · evaluados / 9 | 8 | 7 |
| Revisión de sintaxis · aprobados completos / 9 | 2 | 2 |
| Funciones cortas / 12 | 7 | 8 |
| Casos de función corta / 97 | 64 | 72 |
| Tareas de confirmación / 8 | 8 | 8 |
| Respuestas exactas adicionales / 12 | 12 | 12 |
| Tokens/s extremo a extremo | 21,33 | 17,41 |
| Tokens/s en decodificación | 22,55 | 19,17 |
| Primer token (ms) | 231,0 | 377,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que las pruebas son de texto únicamente y no evaluaron imágenes, audio, herramientas ni longitud máxima de contexto.

## Requisitos de hardware

- Pesos: 12,00 GB según la model card. Es necesario reservar memoria adicional para el runtime y el contexto.
- Hardware objetivo: Apple Silicon (MLX). El autor midió en Apple M5 Max con 128 GiB de memoria unificada.
- Encaje en GPU de consumo: no aplica directamente; MLX requiere GPUs Apple. No se dispone de datos para GPUs NVIDIA (A100, H100, RTX 4090) ni para cuantificaciones GGUF.
- Despliegue: MLX-LM (el autor usó 0.32.3.dev8+g0d4d3d04f) y oMLX 0.8.6rc2. No se han documentado opciones como vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Rendimiento observado: 17,41 tokens/s extremo a extremo, 19,17 tokens/s en decodificación y 377,1 ms al primer token en M5 Max 128 GiB, batch 1.
- Requisito de memoria: al menos el espacio de pesos más la caché KV del contexto elegido; no se ha publicado el consumo total del proceso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización/Formato | Licencia | Notas |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-6bit | 14B (según base) | No disponible | 6 bits MLX, safetensors, 12,00 GB | Apache 2.0 | Recalibración de 54 proyecciones; 17,41 tok/s en M5 Max |
| mlx-community/Qwen3-14B-6bit | 14B (según base) | No disponible | 6 bits MLX | Apache 2.0 (heredada) | Upstream de este checkpoint; 21,33 tok/s en la misma prueba |
| Qwen/Qwen3-14B | 14B | No disponible en la información | FP original (safetensors) | Apache 2.0 | Modelo base original de Qwen |

No se dispone de datos suficientes para comparar frente a otros modelos de 14B (por ejemplo, Llama o Gemma) en contexto, benchmarks o cuantizaciones GGUF.

## Limitaciones y advertencias

- La etiqueta "uncensored" es el nombre de la serie; las pruebas emparejadas del autor muestran el mismo número de marcas de rechazo que el upstream, por lo que no se demuestra una reducción de rechazos.
- Las pruebas del autor solo cubren texto y un conjunto acotado de prompts ambiguos, debate y ficción; no establecen cumplimiento universal, exactitud factual ni comportamiento seguro.
- Riesgo de alucinación inherente a un modelo de lenguaje de 14B; el autor recomienda revisar las respuestas de forma independiente.
- El modelo está específicamente empaquetado para Apple Silicon con MLX; no hay documentación de uso en GPUs NVIDIA, CUDA ni cuantizaciones GGUF.
- No se reportan datos de sesgos, idiomas soportados ni longitud máxima de contexto; el comportamiento multilingüe y el contexto efectivo no están verificados.
- Licencia Apache 2.0 heredada de Qwen/Qwen3-14B; no se documentan restricciones adicionales del autor para uso comercial, pero conviene revisar los términos completos del modelo base.
- La cuantización de 6 bits introduce pérdida de precisión frente al modelo original en FP; el impacto exacto no está cuantificado.
- El checkpoint requiere una build de MLX-LM compatible con la arquitectura; versiones anteriores pueden fallar al cargar.
- Aviso: el contenido de la model card proviene del autor y no ha sido verificado por terceros; los resultados de benchmarks son mediciones del propio autor en un único equipo.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-6bit
- Archivos del modelo: https://huggingface.co/xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-6bit/tree/main
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3-14B-6bit
- Snapshot concreto citado: https://huggingface.co/mlx-community/Qwen3-14B-6bit/tree/4dfa4204be611f9779647ca0f218bd1568cde77e
- Modelo original: https://huggingface.co/Qwen/Qwen3-14B
- Espacio de modelos XBY: https://huggingface.co/spaces/xiaobaiyuan666/xby-models
- Perfil del autor: https://huggingface.co/xiaobaiyuan666
- Informe de benchmarks: benchmarks/README.md (dentro del repositorio)
- Resultados por ítem: benchmarks/results.json (dentro del repositorio)
- Cambios: CHANGES.md (dentro del repositorio)
- Checksums: SHA256SUMS (dentro del repositorio)
