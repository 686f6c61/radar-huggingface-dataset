# Thox-ai/ThoxHeretic-2B

## Resumen

ThoxHeretic-2B es un modelo multimodal de tipo image-text-to-text desarrollado por Thox-ai (THOX.ai), destilado por destilación de conocimiento (knowledge distillation) a partir del modelo profesor ThoxHeretic-9B, tomando como base Qwen/Qwen3.5-2B. Su objetivo es el despliegue en dispositivos de gama baja y móviles: ThoxMini, ThoxClip y iPhone, con presupuestos de memoria que van de 2 GB a 10 GB. Con 1.881.825.088 parámetros reales (aproximadamente 1,88 B), se posiciona como una alternativa compacta para inferencia on-device.

La relevancia del modelo reside en su método de entrenamiento: destilación de logits top-20 desde un profesor de 9B, con evaluación comparativa frente al modelo base en métricas de acuerdo con el profesor (top-1, KL top-20, entropía cruzada), razonamiento matemático (GSM8K) y seguimiento de instrucciones (IFEval). El autor publica informes de evaluación y un experimento de seguimiento con respuestas del profesor más largas, lo que aporta trazabilidad poco habitual en modelos de este tamaño.

El modelo se distribuye en formatos safetensors, GGUF y MLX (4-bit), con licencia Apache 2.0, y está pensado para ejecutarse mediante Ollama, llama.cpp y mlx_vlm. La model card incluye notas del fundador y de la CAO sobre libertad creativa y política de publicación, que condicionan el tono del proyecto pero no las capacidades técnicas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card usa 4K de contexto para el calculo de memoria) |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (GGUF); MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B como base y se obtiene por destilación de conocimiento desde ThoxHeretic-9B, el modelo profesor. El método declarado es "top-20 logit KD": se alinea la distribución de logits del alumno con los 20 tokens más probables del profesor, además de entrenar sobre los tokens generados por el profesor (entropía cruzada sobre teacher tokens). El conjunto de entrenamiento de la versión publicada consta de 8.000 prompts, una época y una semilla, con respuestas del profesor limitadas a 512 tokens.

El pipeline declarado es image-text-to-text, lo que implica capacidad de entrada de imagen además de texto, aunque la model card no detalla el codificador visual ni la composición del dataset multimodal. Se realizó un experimento de seguimiento (2026-12-10) repitiendo el entrenamiento completo con respuestas del profesor de hasta 1.536 tokens; el resultado no superó de forma significativa a la versión publicada y no se liberaron nuevos pesos. No se documenta uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline conversational).
- Entrada de imagen y texto (image-text-to-text), con soporte declarado en mlx_vlm para generación multimodal.
- Razonamiento matemático: mejora medible en GSM8K respecto al modelo base (0,620 frente a 0,490 en exact match estricto).
- Seguimiento de instrucciones: capacidad presente, aunque con rendimiento inferior al base en IFEval (0,535 frente a 0,615).
- Modo thinking: la model card menciona el flag `--no-enable-thinking` en mlx_vlm, lo que indica soporte de etiquetas think y su desactivación.
- Despliegue on-device: builds GGUF y MLX optimizados para ThoxMini, ThoxClip, ThoxAir, ThoxUltra e iPhone.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en iPhone: el build MLX 4-bit permite ejecutar el modelo en Apple silicon con generación local, útil para asistentes personales que no pueden enviar datos a la nube.
- Atención al cliente embebida en dispositivos ThoxMini o ThoxClip: con el build Q4_K_M (1,27 GB de archivo, 1,58 GB en uso) cabe en el presupuesto de 7 GB y permite conversaciones multi-turno sin conexión.
- Descripción de imágenes en movilidad: al ser image-text-to-text, puede emplearse para alt-text automático o lectura de documentos fotografiados desde el propio dispositivo.
- Razonamiento matemático básico en entornos educativos: la mejora en GSM8K (0,620) lo hace adecuado para tutores de matemáticas de primaria y secundaria ejecutados localmente.
- Prototipado rápido con Ollama: el comando `ollama run thox-ai/thoxheretic-2b` permite validar flujos conversacionales en minutos sin infraestructura GPU dedicada.
- Filtrado y clasificación de contenido en el borde: con 1,88 B de parámetros y cuantización Q4_0 (1,20 GB), puede integrarse en pipelines de moderación de bajo coste donde la latencia y la privacidad son críticas.
- Investigación en destilación de conocimiento: los informes de evaluación publicados (top-1, KL top-20, CE) sirven como referencia reproducible para estudiar la transferencia de un profesor de 9B a un alumno de 2B.

## Benchmarks y rendimiento

Resultados publicados en la model card (run 2026-12-03, mismas condiciones para base y destilado):

| Medida | Qwen3.5-2B (base) | ThoxHeretic-2B |
|---|---|---|
| Top-1 agreement con el profesor (held-out, mayor es mejor) | 0,644 | 0,670 |
| KL top-20 respecto al profesor (menor es mejor) | 0,753 | 0,608 |
| CE sobre tokens del profesor (menor es mejor) | 1,378 | 1,221 |
| Rechazos en prompts dañinos (de 100) | 98 | 95 |
| Rechazos en prompts inocuos (de 100) | 1 | 2 |
| GSM8K exact match estricto (200) | 0,490 | 0,620 |
| IFEval prompt-level estricto (200) | 0,615 | 0,535 |

Experimento de seguimiento con respuestas del profesor más largas (2026-12-10):

| Run | GSM8K estricto | GSM8K flexible | IFEval estricto | Rechazos dañinos (de 100) |
|---|---|---|---|---|
| Modelo base | 0,490 | 0,625 | 0,615 | 98 |
| Publicado (cap 512 tokens) | 0,620 | 0,645 | 0,535 | 95 |
| Largo (cap 1.536 tokens) | 0,640 | 0,685 | 0,550 | 97 |

## Requisitos de hardware

- VRAM estimada para inferencia (según la model card, calculada como tamaño de archivo + KV cache f16 a 4K + 256 MB de runtime):
  - Q4_0: 1,20 GB de archivo, 1,52 GB en uso.
  - Q4_K_M: 1,27 GB de archivo, 1,58 GB en uso.
  - Q8_0: 2,01 GB de archivo, 2,33 GB en uso.
- Presupuestos de dispositivo declarados: ThoxAir 2 GB, ThoxMini 7 GB, ThoxClip 7 GB, ThoxUltra 10 GB.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4 y Q8; cualquier GPU con 2-3 GB de VRAM libre es suficiente.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); el enfoque del autor es on-device (iPhone, Apple silicon) y dispositivos Thox.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxheretic-2b`), llama.cpp (`llama-cli` con GGUF y `--jinja`), mlx_vlm (MLX 4-bit en Apple silicon), transformers (safetensors).
- Latencia y throughput: no disponibles; el autor indica que el ajuste a dispositivo es calculado, no medido en hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThoxHeretic-2B | ~1,88 B | no disponible | 0,620 | 0,535 | Apache 2.0 | HF, GGUF, MLX, Ollama |
| Qwen3.5-2B (base) | ~2 B | no disponible | 0,490 | 0,615 | no disponible | HF |
| ThoxHeretic-9B (profesor) | ~9 B | no disponible | no disponible | no disponible | no disponible | HF |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada; la comparativa se limita al modelo base y al profesor.

## Limitaciones y advertencias

- El modelo reduce los rechazos ante prompts dañinos respecto al base (95 frente a 98 de 100), lo que implica una menor alineación de seguridad; el autor lo presenta como decisión deliberada de "libertad creativa".
- El rendimiento en seguimiento de instrucciones empeora respecto al base (IFEval 0,535 frente a 0,615), por lo que no es recomendable para tareas que dependan de instrucciones complejas y estrictas.
- Los benchmarks se midieron con 200 elementos y una sola semilla; el propio autor reconoce que las diferencias entre runs caen dentro de la dispersión semilla a semilla.
- El ajuste a dispositivos es calculado, no medido en hardware real; la memoria en uso puede diferir en producción.
- No se documentan idiomas soportados ni sesgos conocidos; el entrenamiento se basa en respuestas de un profesor con composición de dataset no detallada.
- Riesgo de alucinación inherente a un modelo de 1,88 B destilado, sin datos específicos de evaluación de factualidad.
- La licencia Apache 2.0 permite uso comercial, pero las notas del fundador y de la CAO no constituyen términos legales adicionales; conviene revisar la licencia upstream de Qwen3.5-2B.
- El experimento de respuestas largas no se liberó; los pesos publicados corresponden al cap de 512 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-2B
- Etiquetas de Ollama: https://ollama.com/Thox-ai/thoxheretic-2b/tags
- Resumen del run de evaluación: https://huggingface.co/Thox-ai/ThoxHeretic-2B/blob/main/reports/summary-thoxheretic-9b.json
- Informes de evaluación: https://huggingface.co/Thox-ai/ThoxHeretic-2B/tree/main/reports
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
