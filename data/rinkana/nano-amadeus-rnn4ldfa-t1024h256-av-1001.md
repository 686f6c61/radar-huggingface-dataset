# RinKana/Nano-AMADEUS-RNN4LDFA-T1024H256-AV-1001

## Resumen

Nano-AMADEUS-RNN4LDFA-T1024H256-AV-1001 es una red neuronal recurrente lineal paralela de cuatro capas desarrollada por RinKana, publicada bajo licencia MIT. Su interés no reside en la calidad del texto que genera, sino en el método de entrenamiento: prescinde de la retropropagación global a través del tiempo (BPTT) y la sustituye por tres mecanismos de aprendizaje local de inspiración biológica (Direct Feedback Alignment con puentes residuales, coadaptación de Kolen-Pollack y propagación de elegibilidad asociativa). El modelo es, en la práctica, un banco de pruebas reproducible para investigar alternativas al backpropagation en arquitecturas recurrentes.

La arquitectura es un apilamiento de cuatro bloques `AmadeusBlock` con Pre-RMSNorm, gating dependiente de datos, escaneo asociativo paralelo y MLP de estilo SwiGLU. El modelo limpio de inferencia tiene 1.842.433 parámetros (unos 7,37 MB en safetensors), con dimensión oculta de 256, vocabulario BPE propio de 1.024 tokens y longitud de contexto de 512. El checkpoint de entrenamiento completo, que incluye las matrices de feedback de Kolen-Pollack, alcanza los 2.301.185 parámetros.

Se entrenó durante una sola época sobre el corpus TinyStories (karpathy/tinystories-gpt4-clean), por lo que su dominio efectivo es la generación de cuentos infantiles muy simples en inglés. No es un modelo de propósito general ni compite con LLMs: su relevancia es experimental, como referencia abierta de que es posible entrenar una RNN apilada con señales de error locales y obtener un rendimiento razonable en una tarea acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN lineal paralela apilada, 4 capas `AmadeusBlock` (Pre-RMSNorm, gating dependiente de datos, escaneo asociativo, MLP SwiGLU/SiLU, escalado residual) |
| Parametros totales | 1.842.433 (inferencia); 2.301.185 (checkpoint de entrenamiento con puentes KP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`amadeus-rnn-inference.safetensors`, `amadeus-rnn-dfa-eprop.safetensors`) + tokenizer JSON BPE propio |

## Arquitectura y entrenamiento

El modelo apila cuatro bloques `AmadeusBlock`. Cada bloque aplica Pre-RMSNorm, un mecanismo de gating dependiente de datos sobre una recurrencia lineal resuelta mediante escaneo asociativo paralelo (parallel associative scan), y un MLP con activación SiLU de estilo SwiGLU, todo con escalado residual. La dimensión oculta es 256 y el vocabulario, un BPE personalizado de 1.024 tokens. La inferencia recurrente tiene coste O(H²) por paso.

La innovación está en el entrenamiento, que evita el BPTT global entre capas. Se combinan tres mecanismos: (1) Direct Feedback Alignment con puentes residuales aprendibles (`DFARouter`, `I_H + B_dfa`) que difunde el error de la capa superior directamente a bloques inferiores desconectados del grafo; (2) coadaptación de Kolen-Pollack inter e intra-bloque (`B_dfa`, `B_mlp`), que alinea las matrices de feedback con las transformaciones directas mediante actualizaciones de producto externo y decaimiento de pesos, sin transporte de pesos; y (3) propagación de elegibilidad asociativa (`AssociativeEpropFn`), que calcula actualizaciones locales de los parámetros recurrentes en memoria O(BTH) sin desenrollar los log₂(T) pasos del escaneo en el grafo de autograd global. El entrenamiento consistió en una época sobre TinyStories.

## Capacidades

- Generación de texto narrativo muy simple en inglés, limitado al registro de cuentos infantiles de TinyStories.
- Modelado de lenguaje autorregresivo con decodificación por temperatura, top-k y top-p.
- Razonamiento, matemáticas, código y visión: no soportados.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no disponibles; solo inglés.
- Capacidad especial: el checkpoint completo permite reanudar el entrenamiento con las matrices de feedback de Kolen-Pollack, útil para experimentación en aprendizaje local.

## Casos de uso

- Investigación en aprendizaje local: reproducir y extender el experimento de entrenar una RNN apilada sin BPTT global, comparando DFA, Kolen-Pollack y elegibilidad asociativa frente a la línea base con backpropagation.
- Estudio de alineación de gradientes: usar los diagnósticos de coseno por capa (por ejemplo, L3 MLP con +1.000 y L0 recurrente con +0.346) para analizar cómo se degrada la señal de error en profundidad.
- Docencia y divulgación: ejemplo mínimo (7,37 MB) y ejecutable en una sola GPU para ilustrar escaneo asociativo, feedback alignment y elegibilidad en un curso de deep learning.
- Pruebas de infraestructura de entrenamiento: validar pipelines de checkpoints, tokenizers BPE personalizados y carga estricta (`strict=True`) con un modelo de tamaño reducido.
- Generación de texto sintético controlado: producir cuentos cortos y simples para pruebas de pipelines de datos o de decodificación, sin expectativas de calidad literaria.
- Comparación de eficiencia: medir throughput y latencia de una RNN lineal paralela frente a transformers pequeños en hardware modesto, usando la referencia de ~421–426 tok/s en T4.

## Benchmarks y rendimiento

Evaluación sobre 10.000 historias no vistas (2.427.680 tokens válidos, `seq_len=512`), comparada con la línea base con backpropagation estándar del mismo autor:

| Métrica | Línea base backprop | Post-backprop (DFA + KP + E-Prop) | Diferencia |
|---|---|---|---|
| Parámetros de inferencia | 1.842.433 | 1.842.433 | Idénticos |
| Cross-entropy ponderada por token | 1.4304 | 1.7677 | +0.3373 |
| Perplejidad de corpus | 4.18 | 5.86 | +1.68 |
| Precisión top-1 | 62,95 % | 56,40 % | −6,55 % |
| Precisión top-5 | 86,32 % | 81,40 % | −4,92 % |
| Velocidad de generación (T4) | ~415–435 tok/s | ~421–426 tok/s | Idéntica |

Diagnósticos de alineación de gradientes en el paso 21.000: coseno global frente a BPTT real de +0.4821 (61,2°); por capa, L0 [Rec +0.346 | MLP +0.414], L1 [Rec +0.442 | MLP +0.592], L2 [Rec +0.520 | MLP +0.746], L3 [Rec +0.828 | MLP +1.000].

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (7,37 MB de pesos); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera; los datos del autor se obtuvieron en una NVIDIA T4. Funciona también en CPU para inferencia interactiva.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), con uso de memoria despreciable.
- Opciones de despliegue: PyTorch con `safetensors` y la clase `AmadeusRNN` (carga estricta); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es una RNN personalizada.
- Latencia y throughput: ~421–426 tok/s en T4 según el autor; no se han publicado mediciones en otro hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de entrenamiento | Licencia |
|---|---|---|---|---|
| Nano-AMADEUS-RNN4LDFA (este) | 1,84 M | 512 | DFA + Kolen-Pollack + elegibilidad, sin BPTT global | MIT |
| Nano-AMADEUS-RNN4L (línea base del autor) | 1,84 M | 512 | Backpropagation estándar | MIT |
| TinyStories baselines (p. ej., GPT-Neo pequeño) | ~1–10 M | 512–1024 | Backpropagation estándar | MIT / Apache-2.0 |

No se dispone de comparaciones con otros modelos de aprendizaje local publicados en la información proporcionada.

## Limitaciones y advertencias

- Calidad de lenguaje muy limitada: entrenado una época en TinyStories, genera cuentos simples y repetitivos; no es apto para producción.
- Solo inglés y vocabulario de 1.024 tokens, lo que restringe severamente la cobertura léxica y el vocabulario fuera de dominio.
- Contexto de 512 tokens; no maneja documentos largos ni conversaciones extensas.
- Riesgo alto de alucinación y de incoherencia narrativa fuera del registro de cuentos infantiles.
- Sesgos: el corpus TinyStories (generado con GPT-4) puede transmitir sesgos de género, culturales y de estilo; no se han documentado evaluaciones de sesgo.
- Rendimiento inferior a la línea base con backpropagation (perplejidad 5,86 frente a 4,18), por lo que no debe usarse como sustituto del modelo estándar cuando la calidad sea prioritaria.
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantías ni idoneidad para tareas reales.
- Sin soporte de tooling estándar (vLLM, llama.cpp, Ollama); requiere código PyTorch propio para desplegarse.

## Enlaces

- Hugging Face: https://huggingface.co/RinKana/Nano-AMADEUS-RNN4LDFA-T1024H256-AV-1001
- Línea base con backpropagation: https://huggingface.co/RinKana/Nano-AMADEUS-RNN4L-T1024H256-AV-1001
- Dataset TinyStories: https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean
- Paper de referencia (TinyStories): https://arxiv.org/abs/2305.07759
- Paper de referencia (Direct Feedback Alignment): https://arxiv.org/abs/1609.01596
- Paper de referencia (Kolen-Pollack): https://doi.org/10.1162/neco.1994.6.2.181
