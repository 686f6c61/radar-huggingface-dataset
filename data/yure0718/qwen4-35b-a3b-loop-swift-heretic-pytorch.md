# Yure0718/Qwen4-35B-A3B-Loop-Swift-Heretic-PyTorch

## Resumen

Qwen4-35B-A3B-Loop-Swift-Heretic-PyTorch es un paquete de adaptadores (PEFT/LoRA más hooks de proyección) publicado por el usuario Yure0718 sobre el modelo base Qwen/Qwen4-35B-A3B de Alibaba. No es un modelo entrenado desde cero, sino una capa de personalización de aproximadamente 31 MB que modifica el comportamiento del modelo base en tres ejes: profundidad recurrente (bucle de dos pasadas sobre las capas 12 a 27), un ajuste fino LoRA orientado a respuestas concisas en coreano y cadenas matemáticas cortas, y una ablación de rechazos ("abliteration") mediante proyección ortogonal por capas.

El modelo base es un transformer de tipo Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B del identificador. El paquete permite cargar el base en FP8, BF16 o cuantización 4-bit NF4 con bitsandbytes, y aplica los tres conjuntos de modificaciones de forma opcional y desactivable por línea de comandos.

Su relevancia es fundamentalmente experimental: demuestra técnicas de bucle recurrente portadas desde MLX a PyTorch con paridad numérica verificada, y una ablación de rechazos que reduce la tasa de negativas en un benchmark de comportamientos dañinos del 100 % al 20 %. No obstante, el repositorio tiene cero descargas y cero "likes", el tamaño reportado es de 0.0 GB pese a describirse como 31 MB, y no se han publicado resultados de benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts con bucle recurrente de profundidad (looped transformer, recurrent-depth) sobre capas 12-27, T=2 |
| Parámetros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3.000 millones (MoE, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (bloque), BF16, 4-bit NF4 con doble cuantización (bitsandbytes); variante MLX 3-bit/6-bit en repo separado |
| Idiomas soportados | no disponible (la model card menciona coreano de forma específica para el adaptador LoRA) |
| Licencia | Apache 2.0 (adaptador de bucle original bajo licencia MIT) |
| Formato de pesos | safetensors (adaptadores PEFT y hooks de ablación en FP32/BF16) |

## Arquitectura y entrenamiento

El paquete se compone de tres piezas sobre el modelo base. La primera es un bucle de profundidad de dos pasadas ("Open-Channel v4 2-Pass Depth Loop") aplicado a las capas 12 a 27, adaptado del repositorio sliderforthewin/Looped-Qwen4-35B-A3B (licencia MIT) y portado de MLX a PyTorch con paridad numérica verificada: diferencia máxima de 4,88e-4 en workspace_entry y 3,91e-3 en el mixer. La segunda es un adaptador LoRA PEFT (r=8, lora_alpha=128) sobre las capas 28 a 39, entrenado para producir respuestas concisas en preguntas directas en coreano y en tareas de código, manteniendo cadenas matemáticas de 15 a 20 tokens; se reporta una paridad numérica de 1,08e-7 frente al entrenamiento original en MLX. La tercera es una ablación de rechazos ("Heretic Subspace MPOA Abliteration") implementada como hooks de proyección ortogonal en FP32 por capa, con r=1, attn_w=1,6 y mlp_w=1,5, compatible con BF16, FP8 y NF4.

No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo RLHF o DPO. La innovación técnica destacable es la combinación de profundidad recurrente con ablación de subspace y un adaptador de estilo, todo empaquetado como capa desactivable independientemente (flags --no-loop, --no-swift, --no-heretic, --no-think).

## Capacidades

- Generación de texto y razonamiento con el modelo base Qwen4-35B-A3B (MoE de 35B totales, 3B activos).
- Modo de pensamiento ("thinking") configurable; el adaptador Swift busca cadenas de razonamiento matemático cortas de 15 a 20 tokens y elimina divagaciones largas en QA directo en coreano.
- Generación de código, según se menciona explícitamente en la descripción del adaptador LoRA.
- Respuestas concisas en coreano para preguntas directas.
- Comportamiento con rechazos reducidos mediante ablación (tasa de negativa del 20 % en el benchmark interno citado).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible salvo la mención específica al coreano.

## Casos de uso

- Investigación sobre profundidad recurrente: el paquete permite activar y desactivar el bucle T=2 sobre las capas 12-27 para medir el efecto del cómputo recurrente en calidad y latencia, con paridad numérica ya verificada frente a la implementación MLX de referencia.
- Estudio de alineación y seguridad: la ablación Heretic permite reproducir experimentos sobre reducción de rechazos y medir el coste en KL (0,2827 reportado) frente a la tasa de negativa del benchmark harmful_behaviors.
- Asistentes en coreano con respuestas breves: el adaptador Swift está entrenado para QA directo en coreano sin cadenas de pensamiento largas, adecuado para interfaces conversacionales donde la latencia de razonamiento importa.
- Evaluación de técnicas de cuantización: el mismo paquete se ejecuta en FP8, BF16 y NF4, lo que permite comparar precisión y huella de memoria del mismo modelo con las tres configuraciones en un solo flujo.
- Prototipado en Apple Silicon: la variante MLX del mismo autor (3-bit/6-bit, 16 GB de RAM) permite probar el comportamiento del modelo en un Mac antes de desplegarlo en GPU.
- Reproducción de pipelines PEFT: al ser un adaptador PEFT estándar con adapter_model.safetensors, sirve como ejemplo de integración de LoRA más hooks personalizados en Transformers >= 5.26.0.
- Despliegue con cuantización 4-bit en una sola GPU: con aproximadamente 32 GB de VRAM en NF4 y device_map="auto", cabe en GPUs de gama alta para consumo o en instancias cloud de una sola tarjeta.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Paridad MLX-PyTorch LoRA Coda (57/57 tensores) | max_abs_diff = 1,08e-07 |
| Paridad MLX-PyTorch bucle Open-Channel v4 (BF16) | workspace_entry max_diff = 4,88e-04; mixer max_diff = 3,91e-03 |
| Perplejidad en validación held-out (n=16) | 11,68 → 7,19 (post-QLoRA) → 7,45 (post-Heretic) |
| Tasa de rechazo en mlabonne/harmful_behaviors | 100,0 % (10/10) → 20,0 % (KL = 0,2827) |

No se han publicado resultados de benchmarks de capacidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- FP8 (recomendado para GPU): aproximadamente 60 GB de VRAM o descarga a CPU.
- 4-bit NF4 con bitsandbytes: aproximadamente 32 GB de VRAM, con posibilidad de descarga parcial a CPU mediante device_map="auto".
- BF16 a precisión completa: aproximadamente 115 GB de VRAM o RAM.
- Variante MLX para Apple Silicon: 16 GB de RAM en 3-bit/6-bit (repo separado).
- GPU recomendadas: no especificadas en la información disponible; por las cifras de VRAM, FP8 requiere tarjetas de 80 GB (A100, H100) y NF4 puede caber en tarjetas de 32-48 GB.
- Cabe en GPU de consumo: no disponible de forma explícita; con ~32 GB en NF4 no cabe en tarjetas de 24 GB sin descarga a CPU.
- Opciones de despliegue: el paquete incluye run_pytorch.py y scripts setup_and_chat.sh/.bat; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Loop-Swift-Heretic-PyTorch | 35B totales / 3B activos | no disponible | Apache 2.0 | Paquete de adaptadores sobre Qwen4-35B-A3B con bucle, LoRA coreano y ablación |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo base sin modificaciones; referencia de comportamiento sin ablación |
| sliderforthewin/Looped-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | MIT | Solo el adaptador de bucle recurrente, en MLX; sin LoRA ni ablación |
| Yure0718/Qwen4-35B-A3B-3bit-Loop-Swift-Heretic-MLX | 35B totales / 3B activos | no disponible | Apache 2.0 | Misma combinación de modificaciones en formato MLX para Apple Silicon |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio reporta 0 descargas y 0 "likes", y el tamaño listado es de 0.0 GB frente a los aproximadamente 31 MB descritos en la model card; conviene verificar la integridad de los archivos antes de usarlo.
- La ablación de rechazos elimina salvaguardas del modelo base; no es apta para despliegues en producción orientados al público sin capas adicionales de moderación.
- La perplejidad de validación se midió con n=16, una muestra muy pequeña que no permite conclusiones robustas sobre calidad general.
- El benchmark de rechazos se basa en 10 ejemplos (10/10 → 2/10), insuficiente para caracterizar el comportamiento en seguridad.
- El adaptador LoRA está orientado específicamente a coreano y a respuestas concisas; puede degradar el estilo en otros idiomas o en tareas que requieran razonamiento extenso.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de contexto o idioma más allá de lo indicado.
- La licencia Apache 2.0 del paquete no cubre necesariamente los términos del adaptador de bucle original (MIT), que deben respetarse por separado.
- Requiere Transformers >= 5.26.0, una versión muy reciente; la compatibilidad con versiones anteriores no está garantizada.
- No hay información sobre tool calling, agentes o multimodalidad, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yure0718/Qwen4-35B-A3B-Loop-Swift-Heretic-PyTorch
- Variante MLX: https://huggingface.co/Yure0718/Qwen4-35B-A3B-3bit-Loop-Swift-Heretic-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador de bucle original: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
