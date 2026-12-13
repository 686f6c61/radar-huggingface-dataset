# rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged

## Resumen

Qwen4-35B-A3B-FP8 Hermes Agent Pure-RL v2 es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B-FP8 realizado por el autor independiente rdsm. Se trata de un modelo de mezcla de expertos (MoE) de 35B parametros totales con 3.8B activos, orientado a tareas de agente autonomo, uso de terminal y razonamiento multi-paso. El ajuste se ha realizado exclusivamente mediante aprendizaje por refuerzo online multi-turno (GSPO/GRPO), sin demostraciones SFT escritas por humanos ni jueces LLM externos.

La relevancia de esta ficha radica en que el autor publica un pipeline reproducible de RL autonomo sobre un modelo Qwen4, con tecnicas como Terminal-RSI (recompensa por longitud en zona libre, remuestreo autoguiado por fallos) y un merge exacto de LoRA mediante SVD de Eckart-Young en float64 sobre las proyecciones de atencion y Gated DeltaNet. El resultado es un checkpoint merged en FP8 nativo listo para servir con transformers.

El modelo conserva la arquitectura hibrida del base: 40 capas con 30 Gated DeltaNet y 10 capas de Qwen Sparse Attention, ademas de una tabla PLE de n-gramas de 20.5B parametros y cabezas MTP de 0.86B, con una ventana de contexto declarada de 1M tokens. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, con tabla PLE de n-gramas y cabezas MTP |
| Parametros totales | 56.823.261.843 (56.8B, segun safetensors); el autor declara 35B MoE + 20.5B PLE + 0.86B MTP |
| Parametros activos | 3.8B (declarado por el autor) |
| Longitud de contexto | 1.000.000 tokens (declarado) |
| Tipos de cuantizacion | FP8 nativo (pesos publicados); variantes GGUF Q4_K_M, Q6_K, Q8_0 y MLX oQ4e/oQ4h en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 nativo, repo de 60.2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B-FP8 (revision 1207 con actualizacion MTP del 7-8 de diciembre de 2026). La arquitectura es un transformer hibrido de 40 capas: 30 capas Gated DeltaNet (estado lineal recurrente) y 10 capas de Qwen Sparse Attention, complementadas con una tabla PLE de n-gramas de 20.5B parametros y cabezas de prediccion multi-token (MTP) de 0.86B. El ajuste se aplica sobre 130 proyecciones BF16 no cuantizadas del nucleo qwen4_core mediante LoRA con r=32 y alpha=64 (28.51M parametros entrenables, un 0.050% de los pesos almacenados).

El entrenamiento se divide en dos etapas. La etapa 1 (r1_clean, 30 pasos) usa GSPO con eps_low=0.004, eps_high=0.006, beta=0.002 y lr=8e-6, con 64 rollouts por paso sobre una RTX PRO 6000 de 96 GB. La etapa 2 v2 (v2_terminal_rsi, 25 pasos) se calienta desde el checkpoint-30 de la etapa 1 e incorpora las tecnicas de Terminal-RSI: descuento multiplicativo de longitud en zona libre (hasta 3.600 tokens de accion sin penalizacion, con decaimiento 1.0 a 0.55 hasta el limite de 10.000), remuestreo autoguiado por fallos (peso hasta 4.0x cerca de p_hat=0.50, enfriamiento a 0.20x en tareas dominadas) y horizontes mas largos (max_turns=14, 3.072 tokens por turno, 18.432 de longitud de secuencia). El autor reporta 80/80 (100%) en su barrido dual val_high + val_off. El merge final combina el campeon v1 y el soup v2 mediante SVD 50/50 en float64 (retencion de energia media 0.999979) y se integra en las 130 proyecciones de atencion y GDN, preservando bit a bit los 64.231 tensores restantes (verificado por SHA-256).

## Capacidades

- Generacion de texto y razonamiento multi-turno con modo de esfuerzo configurable (high, low, off) y etiquetas think.
- Razonamiento agentico de horizonte largo: hasta 14 turnos de interaccion y 3.072 tokens por turno en el entrenamiento.
- Uso de terminal y ejecucion de comandos como entorno de agente (terminal-rsi).
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text, vision encoder preservado del base).
- Soporte de tool calling y function calling heredado del modelo base Qwen4.
- Modo de razonamiento con presupuesto de tokens controlable (high/low/off) y compresion de cadena de pensamiento.
- Prediccion multi-token (MTP) para decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de terminal autonomo: el modelo puede encadenar comandos de shell, interpretar salidas y corregir errores en hasta 14 turnos, gracias al entrenamiento especifico en entornos de terminal y al remuestreo por fallos.
- Automatizacion de tareas de ingenieria de software: resolucion de issues multi-paso con razonamiento de horizonte largo, aprovechando el modo de esfuerzo high y la ventana de contexto extendida.
- Atencion al cliente con contexto largo: conversaciones multi-turno sobre documentos extensos gracias a la ventana declarada de 1M tokens y al modo de esfuerzo low para respuestas rapidas.
- Analisis de imagenes y documentos: al conservar el encoder de vision del base, puede procesar capturas de pantalla o diagramas dentro de flujos de agente.
- Pipelines de CI/CD con tool calling: integracion como agente que invoca funciones y herramientas externas para diagnostico de fallos y generacion de parches.
- Servicio multi-LoRA: el adaptador BF16 de 54.41 MiB permite servir el ajuste sobre el base con vLLM u otros servidores compatibles multi-LoRA, sin duplicar los 60 GB de pesos.
- Despliegue en Apple Silicon: las variantes MLX oQ4e/oQ4h (32.8 GiB) permiten ejecutar el modelo en equipos con memoria unificada de 64 GB o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta una evaluacion interna: 80/80 (100.0%) en su barrido dual val_high + val_off sobre tareas propias de agente Hermes.

| Evaluacion | Resultado |
|---|---|
| val_high + val_off (interna del autor) | 80/80 (100.0%) |
| Retencion de energia en el merge SVD | 0.999979 (media) |
| Tensores preservados bit a bit | 64.231/64.231 (SHA-256) |

## Requisitos de hardware

- VRAM para inferencia en FP8 nativo: aproximadamente 60 GB de pesos, por lo que se recomienda GPU con 80 GB (A100-SXM4-80GB, H100-80GB) o RTX PRO 6000 de 96 GB.
- Cuantizaciones GGUF Q4_K_M, Q6_K y Q8_0 disponibles en el repo hermano para reducir requisitos; Q4_K_M permite ejecucion en GPUs consumer de 24 GB con offloading parcial.
- Variantes MLX oQ4e/oQ4h de 32.8 GiB para Apple Silicon con memoria unificada de 64 GB o mas.
- No cabe en GPUs consumer de 8-16 GB sin cuantizacion agresiva y offloading.
- Despliegue: transformers (libreria declarada), llama.cpp para GGUF, MLX para Apple Silicon, y servidores compatibles con endpoints (tag endpoints_compatible). vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento se realizo sobre 1x A100-SXM4-80GB y 1x RTX PRO 6000 (96 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged | 56.8B (35B MoE + PLE + MTP) | 3.8B | 1M | Apache 2.0 | Ajuste RL agentico, FP8 nativo |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56.8B | 3.8B | 1M | Apache 2.0 | Modelo base sin ajuste RL |
| rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-merged (v1) | 56.8B | 3.8B | 1M | Apache 2.0 | Generacion anterior, sin Terminal-RSI |
| rdsm/qwen4-35b-gguf-terminal-hermes | 56.8B | 3.8B | 1M | Apache 2.0 | Misma receta en GGUF Q4_K_M/Q6_K/Q8_0 |

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo fue disenado, entrenado y evaluado de forma autonoma sin SFT humano ni jueces LLM externos; debe evaluarse en tareas propias antes de produccion.
- Riesgo de alucinacion y de sobreajuste a las tareas del entorno de entrenamiento (Hermes/terminal); el 100% en validacion interna no es extrapolable a dominios externos.
- La ventana de 1M tokens es una declaracion del autor; el rendimiento real en contextos muy largos no esta verificado en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- El checkpoint merged es FP8 nativo de 60.2 GB; requiere hardware de gama alta o cuantizacion adicional.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda revisar la seccion de tradeoffs y consejos de serving de la model card original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador LoRA BF16: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Variante GGUF: https://huggingface.co/rdsm/qwen4-35b-gguf-terminal-hermes
- Variante MLX oQ4e: https://huggingface.co/rdsm/qwen4-35b-mlx-oq4e-terminal-hermes
- Variante MLX oQ4h: https://huggingface.co/rdsm/qwen4-35b-mlx-oq4h-terminal-hermes
- Generacion v1 (LoRA): https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-lora
- Generacion v1 (merged): https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-merged
- Generacion v1 (MLX): https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx
- Paper Terminal-RSI: arXiv:2610.22192
- Paper GRPO: arXiv:2402.03300
- Paper GSPO: arXiv:2503.14476
- Paper relacionado: arXiv:2503.20783
- Paper relacionado: arXiv:2507.18071
- Paper relacionado: arXiv:2203.05482
