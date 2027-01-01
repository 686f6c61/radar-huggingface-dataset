# SLM-Records/56m__DumberScience1.0

## Resumen

DumberScience1.0 es un modelo de lenguaje de 535.584 parámetros (aproximadamente 0,54 M) desarrollado por SLM-Records como continuación del preentrenamiento del modelo base 56m/dumber-535k. Se trata de un modelo causal de arquitectura Llama (LlamaForCausalLM) entrenado sobre una mezcla curada de corpus científicos, matemáticos y educativos en inglés, con una ventana de contexto de 512 tokens.

El objetivo del modelo es mejorar la comprensión lectora científica en contextos cortos dentro de un presupuesto de parámetros extremadamente reducido (sub-1M). Según la model card, el entrenamiento con 299.999.744 tokens produce una mejora de 13,50 puntos en exactitud en la tarea SciQ con contexto de apoyo, sin degradar el rendimiento en otros benchmarques estándar de modelos sub-1M.

Su relevancia radica en que sirve como referencia experimental de eficiencia: muestra qué capacidades adquiere un modelo de medio millón de parámetros tras preentrenamiento continuado sobre datos educativos y separa de forma controlada la mejora en lectura en contexto (in-context reading) de la memorización de conocimiento cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal denso) |
| Parametros totales | 535.584 (~0,54 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (la model card no especifica cuantizaciones oficiales; pesos en safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales de arquitectura: hidden size 96, 5 capas, 4 cabezas de atención, vocabulario de 768 tokens. Repo de Hugging Face: `SLM-Records/56m__DumberScience1.0`, con modelo base `56m/dumber-535k`.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de tipo Llama con 5 capas, hidden size de 96 y 4 cabezas de atención, lo que en conjunto suma 535.584 parámetros. El entrenamiento consistió en un preentrenamiento continuado (continued pretraining) sobre todos los parámetros, en precisión bf16/fp16 con pesos maestros en fp32, partiendo del checkpoint `56m/dumber-535k`.

El corpus de entrenamiento totalizó 299.999.744 tokens, empaquetados con delimitador EOS en formato binario int16 y secuencia de 512 tokens, reservando el último 0,5% para validación. La mezcla combinó seis fuentes: finemath-4plus (35,5 M de tokens, 20%), infiwebmath-4plus (24,0 M, 20%), finepdfs-edu en inglés (154,2 M, 20%), fineweb-edu (50,0 M, 23%), cosmopedia-v2 (8,3 M, 10%) y Wikipedia en inglés de 20231101 (27,9 M, 7%).

La optimización empleó AdamW (betas 0,9 y 0,95, epsilon 1e-8, weight decay 0,01 sin decaimiento en sesgos ni normalizaciones), una tasa de aprendizaje máxima de 2e-4 con decaimiento coseno hasta 0,1× y calentamiento lineal del 3%, clipping de gradiente de 1,0 y tamaño de lote efectivo de 65.536 tokens por paso (micro_batch 32, grad_accum 4, seq_len 512). Se ejecutó 1 época por conjunto de datos y se seleccionó el checkpoint por menor pérdida de validación: mejor val_loss de 2.2045 (perplejidad 9,07) en el paso 250, frente a 2.2107 (perplejidad 9,12) en el paso 8498.

## Capacidades

- Generación de texto autoregresiva en inglés sobre secuencias de hasta 512 tokens.
- Comprensión lectora de pasajes científicos breves (1-3 frases de apoyo): principal capacidad mejorada respecto al modelo base.
- Coincidencia léxica y lectura en contexto (in-context reading/matching) sobre textos científicos cortos.
- Razonamiento elemental a nivel de clasificación de opciones múltiples (SciQ, PIQA, HellaSwag, ARC, OpenBookQA, BoolQA, RACE) con rendimiento cercano a azar en la mayoría.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No soporta tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- No soporta visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés (`en`).

## Casos de uso

- Investigación sobre eficiencia de modelos sub-1M: sirve como línea base reproducible para medir qué capacidades emergen con 0,54 M de parámetros y 300 M de tokens de preentrenamiento continuado, en experimentos controlados de ablación como `sciq_no_support`.
- Validación de pipelines de evaluación con lm-evaluation-harness: su tamaño permite ejecutar las 9 tareas y 16 métricas de la model card en una GPU consumer en minutos, útil para probar configuraciones de harness antes de escalar a modelos mayores.
- Experimentos de destilación y preentrenamiento continuado: al partir de un vocabulario reducido (768 tokens) y contexto corto (512), permite iterar rápidamente sobre mezclas de datos educativos y medir el efecto en SciQ y HellaSwag.
- Demostración educativa de contaminación y memorización: el contraste entre SciQ con apoyo (+13,10 puntos en acc_norm) y sin apoyo (0,30 puntos de caída, nivel de azar) es un ejemplo práctico de cómo separar lectura en contexto de memorización en modelos pequeños.
- Aplicaciones embebidas de clasificación y respuesta a preguntas sobre fragmentos muy cortos en inglés: con contexto de 512 tokens y pesos de 0,54 M, puede ejecutarse en CPU para tareas de emparejamiento léxico sobre pasajes científicos breves.
- Prototipado de despliegue con text-generation-inference: el modelo está etiquetado como compatible con endpoints y TGI, por lo que puede usarse para validar configuraciones de infraestructura antes de desplegar modelos de mayor tamaño.

## Benchmarks y rendimiento

Evaluaciones con `lm-evaluation-harness` (0-shot, dtype auto, cuda:0), condiciones idénticas para base y best:

| Tarea | Azar | Metrica | Base (56m/dumber-535k) | DumberScience1.0 | Diferencia |
|---|---:|---|---:|---:|---:|
| sciq (con support) | 25% | acc | 45,00% (±1,57) | 58,50% (±1,56) | +13,50 pt |
| sciq (con support) | 25% | acc_norm | 42,90% (±1,57) | 56,00% (±1,57) | +13,10 pt |
| sciq_no_support | 25% | acc | 23,30% (±1,34) | 25,10% (±1,37) | +1,80 pt |
| sciq_no_support | 25% | acc_norm | 25,50% (±1,38) | 25,20% (±1,37) | -0,30 pt |
| arc_easy | 25% | acc | 28,41% (±0,93) | 28,41% (±0,93) | +0,00 pt |
| arc_easy | 25% | acc_norm | 29,00% (±0,93) | 28,87% (±0,93) | -0,13 pt |
| arc_challenge | 25% | acc | 17,66% (±1,11) | 17,92% (±1,12) | +0,26 pt |
| arc_challenge | 25% | acc_norm | 22,10% (±1,21) | 21,76% (±1,21) | -0,34 pt |
| piqa | 50% | acc | 52,61% (±1,16) | 53,86% (±1,16) | +1,25 pt |
| piqa | 50% | acc_norm | 51,52% (±1,17) | 53,10% (±1,16) | +1,58 pt |
| hellaswag | 25% | acc | 26,65% (±0,44) | 27,38% (±0,44) | +0,73 pt |
| hellaswag | 25% | acc_norm | 27,05% (±0,44) | 27,59% (±0,45) | +0,55 pt |
| openbookqa | 25% | acc | 12,00% (±1,45) | 13,00% (±1,51) | +1,00 pt |
| openbookqa | 25% | acc_norm | 24,40% (±1,92) | 25,80% (±1,96) | +1,40 pt |
| boolq | 50% | acc | 37,83% (±0,85) | 37,89% (±0,85) | +0,06 pt |
| race | 25% | acc | 20,96% (±1,26) | 21,24% (±1,27) | +0,29 pt |

La model card resume el resultado en 9 tareas y 16 métricas: 12 métricas mejoran, 1 sin cambios y 3 dentro del ruido de ±0,35 puntos. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 5 MB en fp32 (535.584 parámetros × 4 bytes ≈ 2,1 MB, más overhead de activaciones y KV cache para 512 tokens); cabe holgadamente en cualquier dispositivo, incluida CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB libres; no requiere A100 ni H100. En la model card las evaluaciones se ejecutaron en `cuda:0` con `dtype=auto`.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente; también en CPU y en dispositivos embebidos.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles según las etiquetas del repo. La model card no menciona llama.cpp, Ollama ni GGUF oficiales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SciQ acc_norm (con support) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| DumberScience1.0 | 535.584 | 512 | 56,00% | apache-2.0 | Hugging Face (SLM-Records/56m__DumberScience1.0) |
| 56m/dumber-535k (base) | 535.584 | no disponible | 42,90% | apache-2.0 | Hugging Face |
| Modelos sub-4M de referencia | 2M-3,8M | no disponible | no disponible | no disponible | no disponible |

La model card indica que DumberScience1.0 compite de cerca con modelos sub-4M de entre 2M y 3,8M de parámetros en SciQ acc_norm (56,00%) y HellaSwag acc_norm (27,59%), aunque no se proporcionan los valores concretos ni los nombres de esos modelos de referencia.

## Limitaciones y advertencias

- Capacidad muy limitada por tamaño: con 535.584 parámetros, el conocimiento cerrado y el razonamiento complejo permanecen cerca del nivel de azar (sciq_no_support 25,20%, openbookqa acc 13,00%).
- Riesgo alto de alucinación y de generación incoherente fuera de tareas de lectura en contexto; el vocabulario es de solo 768 tokens.
- Ventana de contexto muy corta (512 tokens): no admite documentos largos ni conversaciones multi-turno extensas.
- Solo inglés (`en`); no hay capacidades multilingües.
- No dispone de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para flujos automatizados que requieran llamadas a herramientas.
- Licencia Apache 2.0 heredada del modelo base, permisiva para uso comercial; aun así, no debe usarse en producción como asistente científico, dadas sus métricas cercanas al azar en conocimiento cerrado.
- El checkpoint se seleccionó por menor pérdida de validación en un conjunto mixto; las métricas fuera del inglés o con contextos superiores a 512 tokens no están documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/56m__DumberScience1.0
- Modelo base: https://huggingface.co/56m/dumber-535k
- Repositorio del autor en la model card: https://huggingface.co/56m/DumberScience1.0
- Datasets empleados: https://huggingface.co/datasets/HuggingFaceTB/finemath , https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu , https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu , https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus , https://huggingface.co/datasets/wikimedia/wikipedia
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
