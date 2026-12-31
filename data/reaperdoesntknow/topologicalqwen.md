# reaperdoesntknow/TopologicalQwen

## Resumen

TopologicalQwen es un modelo de lenguaje de 1,7B parámetros efectivos (2,03B totales en los pesos del Hub) desarrollado por reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC. Se trata de un destilado de Qwen3-30B-A3B-Thinking-2507 mediante una metodología propietaria denominada Topological Knowledge Distillation (TKD), que descompone la transferencia de conocimiento en tres canales (componente suave, correcciones de salto y correcciones de deriva) en lugar de aplicar únicamente la divergencia KL estándar.

El modelo parte de Qwen3-1.7B, pasa por un refinamiento SFT sin censura (Disctil-Qwen3-1.7B) y finalmente se destila desde el profesor Qwen3-30B-A3B-Thinking-2507 sobre un conjunto de datos de física con razonamiento en cadena de pensamiento (unos 1.599 ejemplos repartidos entre ecuaciones diferenciales, mecánica teórica, electromagnetismo y relatividad general). Su rasgo más distintivo es el formato DualMind, que estructura cada respuesta en tres bloques secuenciales: derivación libre, autocrítica adversarial y respuesta final sintetizada.

Es relevante ahora porque propone una alternativa a la destilación clásica para modelos pequeños orientados a edge, con una ventana de contexto de 40.960 tokens y licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible (el autor indica BF16/FP16 para inferencia; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: hidden size 2048, 28 capas, 16 cabezas de atención Q y 8 KV (GQA), dimensión intermedia 6144, vocabulario de 151.936 tokens. Precisión de entrenamiento FP32, inferencia en BF16/FP16.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de Qwen3 (Qwen3ForCausalLM) con 28 capas, atención con query grouping (16 cabezas Q, 8 KV) y un vocabulario de 151.936 tokens. No emplea mezcla de expertos ni mecanismos híbridos SSM; es un modelo denso de 1,7B parámetros efectivos.

El entrenamiento se articula en cuatro fases dentro del pipeline TKD. La fase 1 cachea los logits del profesor Qwen3-30B-A3B-Thinking-2507 en una sola pasada con compresión top-64. La fase 2 aplica un operador de discrepancia vectorizado (DISC) que detecta saltos en la variedad de conocimiento con umbral 3σ y amplificación 1,25×, y calcula densidad de energía de hueco en ventanas de 64 tokens. La fase 3 segmenta el flujo en ventanas adaptativas de 512 tokens cortadas en posiciones de baja discrepancia (solapamiento 32-128) en lugar de stride fijo. La fase 4 ejecuta destilación continua con currículum de 4 fases (30% más fácil primero), pérdida ponderada por proof (2,25× → 1,1× decreciente sobre tokens de razonamiento), alpha de KD que sube de 0 a 0,45 entre el 15% y el 45% del entrenamiento, KL a temperatura 2,0, batch efectivo 32 (2 × 16 de acumulación), LR coseno de 5e-6 a 5e-7, warmup de 30 pasos, weight decay 1e-3 y gradient clipping 1,0.

El dataset de entrenamiento son aproximadamente 1.599 muestras de física con CoT: 636 de ecuaciones diferenciales, 307 de mecánica teórica, 580 de electromagnetismo y 76 de relatividad general. Cada muestra se reestructura en formato DualMind con bloques de exploración, examen y respuesta. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto con razonamiento matemático y físico estructurado en cadena de pensamiento.
- Formato DualMind nativo: produce bloques de derivación (explore), autocrítica adversarial (examine) y respuesta final (response), con etiquetas XML que el modelo emite de forma consistente.
- Razonamiento multi-paso con verificación interna: el modelo critica su propia derivación antes de sintetizar la respuesta.
- Generación de código y matemáticas: no se documenta explícitamente, pero el dominio de entrenamiento (física con CoT) implica capacidad matemática.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: el formato DualMind implementa un bucle cognitivo de generación-examen-síntesis, que puede considerarse razonamiento multi-paso interno, pero no se documenta uso como agente autónomo con herramientas.
- Capacidades multilingües: no disponible.
- Capacidad especial: destilación topológica desde un profesor MoE de 30B a un estudiante denso de 1,7B, con ventana de contexto de 40.960 tokens.

## Casos de uso

- Resolución de problemas de física y matemáticas en entornos educativos: el modelo está entrenado específicamente en ecuaciones diferenciales, mecánica, electromagnetismo y relatividad, y su formato DualMind muestra la derivación y la autocrítica, lo que lo hace adecuado para tutoría paso a paso con trazabilidad del razonamiento.
- Generación de explicaciones verificables en dominio científico: el bloque de examen permite al usuario inspeccionar la autocrítica del modelo antes de la respuesta final, útil en pipelines de revisión humana donde se requiere auditar el razonamiento.
- Despliegue en edge y dispositivos con recursos limitados: con 1,7B parámetros efectivos y ventana de 40.960 tokens, cabe en GPUs de consumo y en entornos embebidos, y puede servir para asistentes locales de dominio técnico.
- Destilación y fine-tuning posterior: al ser un modelo pequeño con licencia Apache 2.0 y formato safetensors, puede usarse como base para SFT adicional en dominios específicos sin restricciones comerciales.
- Investigación en métodos de destilación: el modelo es un caso de estudio reproducible de TKD con pipeline documentado (4 fases, hiperparámetros completos), útil para comparar contra KD estándar en experimentos académicos.
- Evaluación de formato estructurado en generación: el formato DualMind con etiquetas XML permite construir benchmarks de consistencia estructural y de transición entre modos de razonamiento.
- Asistente de documentación técnica con contexto largo: la ventana de 40.960 tokens permite procesar documentos extensos de física o ingeniería en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/FP16, aproximadamente 4 GB para los pesos (2,03B parámetros × 2 bytes) más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 2-2,5 GB; en 4 bits, alrededor de 1,2-1,5 GB (estimación basada en el tamaño de parámetros, no documentada por el autor).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 3060 12GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, por el tamaño de 1,7B efectivos; no se documenta una lista oficial de GPUs validadas.
- Opciones de despliegue: el modelo usa la librería transformers y está etiquetado como text-generation-inference y endpoints_compatible, por lo que es compatible con TGI y con la infraestructura de endpoints de Hugging Face. No se documenta soporte explícito de vLLM, llama.cpp u Ollama, aunque al ser un Qwen3ForCausalLM estándar en safetensors, estas herramientas podrían convertirlo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TopologicalQwen | 2,03B totales (1,7B efectivos) | 40.960 | Apache 2.0 | Destilado TKD desde Qwen3-30B-A3B-Thinking-2507, formato DualMind |
| Qwen3-1.7B | 1,7B | 32.768 (según documentación pública de Qwen3) | Apache 2.0 | Modelo base de la cadena de destilación; no disponible en la información proporcionada como comparativa oficial |
| Qwen3-30B-A3B-Thinking-2507 | 30B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | Profesor del que se destila; mucho mayor y con activación dispersa |

No se dispone de resultados de benchmarks que permitan comparar rendimiento numérico entre estos modelos. La comparativa se limita a parámetros, contexto y licencia según la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; el modelo parte de una variante "uncensored" de Qwen3, lo que puede implicar menor filtrado de contenido sensible.
- Riesgo de alucinación: no se documenta evaluación de tasas de alucinación; el dominio de entrenamiento es acotado (física con CoT) y el modelo puede generalizar mal fuera de ese dominio.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el entrenamiento se realizó sobre datos de física en inglés presumiblemente (no confirmado), por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la cadena de destilación deben respetar las licencias de Qwen3 (Apache 2.0) y de los modelos intermedios; no se documentan restricciones adicionales.
- Caveats para producción: el formato DualMind exige prompts con etiquetas específicas y la generación debe iniciarse con la etiqueta de explore; el pipeline TKD no ha sido validado por terceros en la información disponible; el modelo tiene 0 likes y 2.816 descargas, lo que indica adopción limitada; no se documentan cuantizaciones oficiales ni soporte verificado en vLLM/llama.cpp/Ollama.
- El tamaño del repo es de 4,1 GB, coherente con pesos en FP32/BF16, pero no se especifica si hay versiones cuantizadas en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo intermedio (Disctil-Qwen3-1.7B): https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Metodología (DOI): https://doi.org/10.57967/hf/8165
- Portfolio de Convergent Intelligence: no disponible (el enlace aparece truncado en la model card)
