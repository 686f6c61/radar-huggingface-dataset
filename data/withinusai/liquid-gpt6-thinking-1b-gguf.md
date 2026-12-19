# WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF

## Resumen

Liquid.GPT6.Thinking.1B-GGUF es la cuantización Q8_0 en formato GGUF del modelo WithinUsAI/Liquid.GPT6.Thinking.1B, un fine-tuning en tres fases de LiquidAI/LFM2.5-1.2B-Thinking (Liquid AI) realizado por WithinUsAI. El modelo está orientado a generación de texto con razonamiento siempre activo ("thinking" permanente) y se distribuye exclusivamente como un único archivo GGUF de 1.246.259.456 bytes (Q8_0), generado con `convert_hf_to_gguf.py` de llama.cpp.

La arquitectura subyacente es `lfm2` (Lfm2ForCausalLM), un transformer híbrido de 16 capas que combina 10 capas de convolución corta y 6 capas de atención completa, con dimensión oculta 2048, vocabulario de 65536 entradas (tokenizer de longitud 64402) y embeddings atados. Los pesos totales ascienden a 1.170.340.608 parámetros (~1,17B), lo que lo sitúa en la categoría de modelos pequeños desplegables en hardware de consumo.

Su relevancia radica en que empaqueta un fine-tuning de razonamiento con modos de esfuerzo configurables (`med`, `high`, `xhigh`, `xhyper`) en un único archivo GGUF ejecutable con runtimes compatibles con `lfm2`, y en que documenta de forma explícita los 13 datasets de destilación empleados y las pérdidas held-out por fase. No obstante, el autor no publica resultados de benchmarks y el modelo presenta caveats operativos relevantes (EOS poco fiable, thinking no desactivable).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2` (Lfm2ForCausalLM): 16 capas (10 short-conv + 6 full-attention), hidden 2048, vocab 65536, tied embedding |
| Parametros totales | 1.170.340.608 (~1,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única publicada en este repo); tensores 2D en Q8_0, normas y tensores pequeños en F32 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (`Liquid.GPT6.Thinking.1B-Q8_0.gguf`, 1.246.259.456 bytes) |
| Tokenizer | Longitud 64402; BOS 1 / EOS 7 / PAD 0 |
| Tensores | 148 (F32: 55, Q8_0: 93) |
| SHA-256 del GGUF | `21dd9a972a7464dd4d9cd0e27b3f16af22721b4fffb81a4f641df858bb3c22b2` |
| Commit base bf16 | `c005c11e6fb19877e446084c85e3cf0d42d9660b` |
| Modelo base | WithinUsAI/Liquid.GPT6.Thinking.1B (derivado de LiquidAI/LFM2.5-1.2B-Thinking) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Thinking y conserva su arquitectura `lfm2`: 16 capas repartidas entre 10 capas de convolución corta y 6 capas de atención completa, con dimensión oculta 2048, vocabulario de 65536 entradas y embeddings atados. Esta combinación híbrida reduce el coste de atención frente a un transformer puramente atencional, algo coherente con un modelo de ~1,17B pensado para inferencia local. La cuantización Q8_0 mantiene los pesos 2D en 8 bits y deja las normas y tensores pequeños en F32, siguiendo la práctica estándar de llama.cpp.

El fine-tuning se realizó en tres fases sobre 13 datasets de destilación de trazas de razonamiento y código (entre ellos TeichAI/gpt-5-codex-1000x, TeichAI/gpt-5.1-codex-max-1000x, TeichAI/gpt-5.1-high-reasoning-1000x, Roman1111111/gpt-5.4-step-by-step-reasoning, empero-ai/gpt-5.6-luna-sft-900x, techfren/pelican-astra-trace, greghavens/gpt-5.6-sol-coding-and-debugging-traces, tres variantes de Kazuki1450/pb-traj-astra_6_3, zai-org/AgentInstruct, FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled y FVLabs/tiny-gpt6.2sol-distill-math). Las pérdidas held-out reportadas por el autor son: fase 1 de 1,6476 a 1,4406; fase 2 de 2,3226 a 0,6540; fase 3 de 2,3351 a 1,9925. El autor advierte que los conjuntos held-out difieren entre fases, por lo que los valores no son comparables entre sí.

Una innovación destacable es el tratamiento de las etiquetas think: cada objetivo supervisado se sincronizó para que el razonamiento real aparezca literalmente dentro de un único bloque de etiquetas think, con bloque vacío cuando la fuente no tenía razonamiento visible y sin inventar contenido. Ningún ejemplo de entrenamiento fue truncado. Además, el chat template embebido inyecta de forma permanente la instrucción de razonamiento y abre siempre con la etiqueta think de apertura, de modo que el modo "thinking" no puede desactivarse.

## Capacidades

- Generación de texto conversacional con razonamiento siempre activo (no existe modo sin thinking).
- Modos de esfuerzo de razonamiento seleccionables mediante el kwarg `reasoning_effort` del chat template: `med` (pensamiento breve y directo), `high` (por defecto, paso a paso con comprobación de resultado), `xhigh` (alternativas exhaustivas, casos límite y autocrítica) y `xhyper` (pensamiento multi-pasada de máxima profundidad). Los valores inválidos, incluido `"off"`, provocan un error por diseño.
- Capacidades de código y depuración, derivadas de los datasets de trazas de coding y debugging incluidos en las fases 1 y 2.
- Capacidades de razonamiento matemático y resolución de problemas, procedentes de los datasets de matemáticas y razonamiento paso a paso de la fase 3.
- Capacidades de agente y trazas multi-turno, gracias a zai-org/AgentInstruct y a los datasets de trayectorias turn-segmented.
- No se documenta soporte de tool calling / function calling, visión, audio ni capacidades multimodales en la información disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío y la model card no las detalla).

## Casos de uso

- Asistente de razonamiento local en portátil o estación de trabajo: con ~1,17B parámetros en Q8_0 (~1,2 GB de archivo), el modelo puede ejecutarse íntegramente en CPU o en GPU de consumo mediante llama.cpp. Es adecuado para tareas de análisis paso a paso donde el usuario acepta un modo de pensamiento permanente y controla la profundidad con `reasoning_effort`.
- Generación y revisión de código en entornos sin conexión: el fine-tuning incluye trazas de coding y debugging (greghavens/gpt-5.6-sol-coding-and-debugging-traces, TeichAI/gpt-5-codex-1000x), por lo que puede usarse como asistente de programación offline integrado en editores o scripts CLI, siempre con límite de tokens máximo por la emisión poco fiable de EOS.
- Resolución de problemas matemáticos paso a paso: los datasets de razonamiento matemático de la fase 3 (FVLabs/tiny-gpt6.2sol-distill-math, FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled) lo orientan a problemas de varios pasos; el modo `xhigh` o `xhyper` permite forzar autocrítica y verificación de casos límite.
- Prototipado de agentes multi-paso: al haberse entrenado con datos de trayectorias y AgentInstruct, puede emplearse en bucles de agente sencillos donde cada turno incluya razonamiento explícito; requiere que el runtime pase correctamente el chat template con las etiquetas think.
- Evaluación comparativa de técnicas de destilación: al documentar 13 datasets, tres fases y pérdidas held-out, el modelo sirve como caso de estudio reproducible para investigadores que analicen destilación de razonamiento en modelos pequeños.
- Despliegue en entornos con requisitos de privacidad estricta: al ser un GGUF ejecutable localmente con llama.cpp, no requiere enviar datos a servicios externos, lo que encaja en escenarios con datos sensibles siempre que se respete la licencia LFM Open License v1.0.
- Calibración de profundidad de razonamiento por coste: en aplicaciones donde la latencia importa, el modo `med` reduce el número de tokens de pensamiento frente a `high`/`xhigh`/`xhyper`, permitiendo ajustar el equilibrio coste/calidad por consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no realiza ninguna afirmación de benchmark para este modelo ni para esta cuantización, y solo reporta pérdidas held-out por fase de entrenamiento (1,6476→1,4406 en fase 1; 2,3226→0,6540 en fase 2; 2,3351→1,9925 en fase 3), no comparables entre fases.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,2–1,5 GB para el archivo Q8_0 (1.246.259.456 bytes) más overhead de contexto KV; con contexto moderado, cabe holgadamente en 2–4 GB de VRAM.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM puede ejecutarlo; tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 son suficientes. En entornos de servidor, A100/H100 no son necesarias y estarían sobredimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con ≥4 GB de VRAM; también en CPU (con llama.cpp) y en Apple Silicon.
- Opciones de despliegue: llama.cpp (u otro runtime GGUF que implemente la arquitectura `lfm2`), Ollama si soporta `lfm2`, y cualquier runtime GGUF con soporte de `lfm2`. Los builds antiguos de llama.cpp sin soporte `lfm2` rechazarán cargar el archivo. El autor no ha evaluado carga/generación en un build concreto de runtime para esta cuantización.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de latencia ni throughput para esta cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF (este) | ~1,17B | No disponible | GGUF Q8_0 | LFM Open License v1.0 | Thinking permanente, modos de esfuerzo, sin benchmarks |
| LiquidAI/LFM2.5-1.2B-Thinking | ~1,2B | No disponible | No disponible en esta ficha | LFM Open License v1.0 | Modelo base del que deriva; misma arquitectura `lfm2` |
| WithinUsAI/Liquid.GPT6.Thinking.1B | ~1,17B | No disponible | safetensors (bf16) | LFM Open License v1.0 | Repo fuente bf16 del que se cuantiza este GGUF |

La comparativa con alternativas de otros autores no está disponible en la información proporcionada; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con modelos de la misma categoría.

## Limitaciones y advertencias

- Thinking no desactivable: el chat template inyecta siempre la instrucción de pensamiento y abre con la etiqueta think; pasar `"off"` u otro valor inválido lanza un error por diseño. No existe modo sin razonamiento.
- Emisión de EOS poco fiable: el smoke test del modelo bf16 fuente reportó `eos_emitted=False`, por lo que la generación puede no terminar con EOS; es imprescindible configurar un límite de tokens máximo o cadenas de parada en el runtime.
- Compatibilidad de runtime: requiere un build de llama.cpp (u otro runtime GGUF) con soporte de la arquitectura `lfm2`; los builds antiguos rechazarán el archivo. El autor no ha evaluado el rendimiento en un build concreto.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares; las únicas métricas son pérdidas held-out por fase, no comparables entre fases.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de ~1,17B con thinking permanente, el riesgo de razonamiento incorrecto o inventado no está documentado.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: el campo de idiomas del Hub está vacío y la model card no especifica cobertura multilingüe; no se debe asumir buen rendimiento fuera del inglés sin evaluación previa.
- Restricciones de licencia: LFM Open License v1.0; el uso comercial está condicionado al umbral de 10 millones de dólares de ingresos anuales, y se requiere atribución. Algunos datasets de entrenamiento tienen licencias propias (por ejemplo, FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled es GPL-2.0; FVLabs/tiny-gpt6.2sol-distill-math no declara licencia en su repo fuente), lo que puede afectar a la redistribución.
- Longitud de contexto no documentada: no se indica la ventana de contexto soportada, lo que dificulta planificar despliegues con conversaciones largas.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 19 de diciembre de 2026; se trata de una publicación muy reciente y poco validada por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B-GGUF
- Modelo base bf16: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Dataset TeichAI/gpt-5-codex-1000x: https://huggingface.co/datasets/TeichAI/gpt-5-codex-1000x
- Dataset TeichAI/gpt-5.1-codex-max-1000x: https://huggingface.co/datasets/TeichAI/gpt-5.1-codex-max-1000x
- Dataset TeichAI/gpt-5.1-high-reasoning-1000x: https://huggingface.co/datasets/TeichAI/gpt-5.1-high-reasoning-1000x
- Dataset Roman1111111/gpt-5.4-step-by-step-reasoning: https://huggingface.co/datasets/Roman1111111/gpt-5.4-step-by-step-reasoning
- Dataset empero-ai/gpt-5.6-luna-sft-900x: https://huggingface.co/datasets/empero-ai/gpt-5.6-luna-sft-900x
- Dataset techfren/pelican-astra-trace: https://huggingface.co/datasets/techfren/pelican-astra-trace
- Dataset greghavens/gpt-5.6-sol-coding-and-debugging-traces: https://huggingface.co/datasets/greghavens/gpt-5.6-sol-coding-and-debugging-traces
- Dataset Kazuki1450/pb-traj-astra_6_3_xhigh: https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_xhigh
- Dataset Kazuki1450/pb-traj-astra_6_3_high: https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_high
- Dataset Kazuki1450/pb-traj-astra_6_3_medium: https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_medium
- Dataset zai-org/AgentInstruct: https://huggingface.co/datasets/zai-org/AgentInstruct
- Dataset FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled: https://huggingface.co/datasets/FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled
- Dataset FVLabs/tiny-gpt6.2sol-distill-math: https://huggingface.co/datasets/FVLabs/tiny-gpt6.2sol-distill-math
