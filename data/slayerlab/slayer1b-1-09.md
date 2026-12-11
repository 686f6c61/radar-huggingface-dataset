# SlayerLab/Slayer1B-1.09

## Resumen

Slayer1B-1.09 es un modelo de lenguaje base (no instruido) de tipo decoder-only Transformer con 1.073.912.851 parámetros, desarrollado por SlayerLab. Se obtiene mediante preentrenamiento continuado a partir del checkpoint Slayer1B-1.08, con una asignación documentada de nuevas fuentes de entrada del 80% inglés / 20% polaco hasta la actualización 75.000 y del 70% inglés / 30% polaco a partir de la actualización 75.001. El modelo está pensado para continuación de texto, experimentación académica y como punto de partida para preentrenamiento continuado y ajuste fino en dominios específicos.

La relevancia de este checkpoint radica en su carácter abierto: pesos intermedios publicados, un cargador nativo en PyTorch reproducible y un conjunto de cuadernos de entrenamiento (CPT, SFT y RL) que permiten reproducir el flujo completo sin dependencias adicionales. Con 4.096 tokens de contexto y un vocabulario de 32.768 tokens, es un modelo compacto orientado a entornos con recursos limitados y a la investigación sobre modelos bilingües pequeños.

No es un asistente conversacional: no ha recibido ajuste por instrucciones, carece de plantilla de chat y no se ha demostrado comportamiento de uso de herramientas. Cualquier uso en producción como asistente requeriría un ajuste fino posterior (SFT) sobre esta base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 20 capas; SwiGLU, RMSNorm, RoPE, QK normalization, value residuals |
| Parametros totales | 1.073.912.851 (1,07B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch nativo (no se especifican safetensors ni GGUF) |
| Vocabulario | 32.768 tokens |
| Checkpoint | Base; preentrenamiento continuado desde Slayer1B-1.08 |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 20 capas con activación SwiGLU, normalización RMSNorm, embeddings posicionales rotatorios (RoPE), normalización QK y conexiones residuales sobre la proyección de valor. El vocabulario es de 32.768 tokens y la ventana de contexto de 4.096 tokens.

El entrenamiento consiste en un preentrenamiento continuado sobre el checkpoint Slayer1B-1.08. Las fuentes de datos declaradas son HuggingFaceFW/fineweb-edu, HuggingFaceFW/finepdfs-edu y SlayerLab/gollem-corpus-16b-pl. La mezcla de nuevas entradas se documenta como 80% inglés / 20% polaco hasta la actualización 75.000 y 70% inglés / 30% polaco a partir de la actualización 75.001. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. El repositorio incluye cuadernos de ajuste fino con LoRA (CPT, SFT y RL con REINFORCE y penalización KL contra el padre congelado) y promediado de checkpoints, pero estos materiales son tutoriales y no indican que el checkpoint publicado haya pasado por instrucción o RL.

## Capacidades

- Generación de texto por continuación: el modelo predice el siguiente token sobre texto en polaco o inglés, sin plantilla de chat.
- Modelado de lenguaje bilingüe polaco-inglés, con mayor peso del inglés en la mezcla de datos.
- Base para preentrenamiento continuado en dominios específicos (CPT) mediante adaptadores LoRA.
- Base para ajuste fino supervisado (SFT) sobre pares prompt/respuesta, con enmascaramiento de etiquetas del prompt.
- Soporte de flujos de RL sencillos (REINFORCE con recompensa y KL congelada) según los cuadernos incluidos.
- Capacidad de promediado de checkpoints N para construir un checkpoint promediado completo.
- No dispone de tool calling ni function calling demostrado.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- No se ha demostrado comportamiento de agente multi-paso.

## Casos de uso

- Continuación de texto en polaco e inglés: el modelo puede completar documentos, artículos o fragmentos literarios dado un contexto previo, aprovechando su ventana de 4.096 tokens para mantener coherencia local en párrafos y secciones.
- Punto de partida para preentrenamiento continuado de dominio: partiendo de este checkpoint, un equipo puede aplicar CPT con LoRA sobre corpus especializados (legal, médico, técnico) y comparar continuaciones antes y después con el cuaderno 01 del repositorio.
- Ajuste fino supervisado para un asistente de dominio: con el cuaderno 02 se puede entrenar un adaptador SFT sobre pares prompt/respuesta enmascarando las etiquetas del prompt, obteniendo un modelo instruido ligero a partir de esta base.
- Investigación sobre modelos bilingües pequeños: al ser un modelo de 1,07B con pesos intermedios publicados y cargador nativo reproducible, es adecuado para estudiar dinámicas de mezcla de idiomas y efectos del preentrenamiento continuado.
- Experimentación con RL y alineación a pequeña escala: el cuaderno 03 permite ejecutar un bucle REINFORCE en política con recompensa y KL contra el padre congelado, útil para docencia y para inspeccionar el fenómeno de reward hacking en modelos pequeños.
- Evaluación comparativa de checkpoints: el cuaderno 04 permite construir un checkpoint promediado y compararlo con cada fuente, un caso práctico para estudiar técnicas de model averaging en modelos de 1B.
- Generación de texto en entornos con recursos limitados: con 1,07B de parámetros y contexto de 4.096 tokens, el modelo puede desplegarse en una sola GPU de consumo para prototipado y pruebas de continuación de texto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (evaluación zero-shot de opción múltiple, no verificados):

| Benchmark | Métrica | Valor (%) |
|---|---|---|
| ARC-Challenge (test) | acc_norm | 35,84 |
| HellaSwag (validation) | acc_norm | 56,13 |
| PIQA (validation) | acc_norm | 72,96 |
| WinoGrande (validation) | acc | 57,46 |
| BoolQ (validation) | acc | 62,51 |
| OpenBookQA (test) | acc_norm | 37,60 |
| Belebele polaco (pol_Latn) | acc | 28,56 |
| HellaSwag-PL (validation) | acc_norm | 49,42 |
| MMLU-PL (test, micro-average) | acc | 25,00 |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni MMLU en inglés.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 1,07B en FP16 requiere aproximadamente 2,1 GB solo para pesos, a lo que hay que sumar caché KV y overhead del runtime; las cifras exactas no están publicadas.
- GPU recomendadas: no disponible. Por tamaño, el modelo es compatible con GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí por su tamaño de 1,07B, aunque no se confirma en la información disponible.
- Opciones de despliegue: el repositorio incluye un cargador nativo en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado en la información disponible modelos comparables de la misma categoría (modelos base bilingües de ~1B parámetros) con datos verificables de parámetros, contexto, rendimiento y licencia. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no ha recibido ajuste por instrucciones, no tiene plantilla de chat y no se ha demostrado uso de herramientas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida a polaco e inglés; el rendimiento en polaco es notablemente inferior al de inglés en los benchmarks publicados (por ejemplo, MMLU-PL 25,00% frente a HellaSwag en inglés 56,13%).
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin alineación, el desarrollador asume la responsabilidad de evaluar y mitigar riesgos en producción.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; deben interpretarse con cautela.
- Los cuadernos de SFT y RL son materiales didácticos con ejemplos de juguete y no constituyen una garantía de calidad tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.09
- Modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.08
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset: https://huggingface.co/datasets/SlayerLab/gollem-corpus-16b-pl
- Cuadernos de entrenamiento: tutorials/00_generation_comparison.ipynb, tutorials/01_cpt.ipynb, tutorials/02_sft.ipynb, tutorials/03_rl.ipynb, tutorials/04_checkpoint_averaging.ipynb (dentro del repositorio del modelo)
- Guía de configuración: tutorials/README.md
- Código del bucle de entrenamiento: tutorials/slayer_training.py
- Validaciones ejecutadas: tutorials/VALIDATION.md
