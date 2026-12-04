# Tim123321/minimind-reproduce

## Resumen

MiniMind Reproduce es una reproducción independiente del pipeline de post-entrenamiento del proyecto MiniMind, publicada por el usuario Tim123321. Se trata de un modelo denso de 63,91 millones de parámetros (768 dimensiones ocultas, 8 capas, vocabulario de 6400 tokens) entrenado íntegramente en una única GPU RTX 4090 de 24 GB. El repositorio recoge los pesos de cuatro etapas encadenadas: preentrenamiento, ajuste supervisado (SFT), optimización directa de preferencias (DPO) y aprendizaje por refuerzo orientado a agentes (AgentRL).

Su relevancia es metodológica más que de rendimiento: demuestra que es posible reproducir de principio a fin un ciclo completo de post-entrenamiento, incluida una fase de RL para tareas de agente, con recursos de consumo. El modelo es deliberadamente pequeño y su vocabulario limitado, por lo que su utilidad práctica está acotada a experimentación, docencia e investigación de técnicas de alineamiento, no a despliegues de producción generalistas.

Los pesos se distribuyen en formato `.pth` (checkpoints de PyTorch), no en safetensors ni GGUF, y requieren cargar el código del modelo desde el repositorio para instanciar la arquitectura. La licencia es Apache 2.0 y los idiomas declarados son chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (MiniMind-3 dense), 768 hidden × 8 capas |
| Parámetros totales | 63,91 M |
| Parámetros activos | no aplica (modelo denso, `use_moe=False`) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en fp32/fp16 vía `.pth`) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (checkpoints PyTorch); no se publican safetensors ni GGUF |
| Vocabulario | 6400 tokens |
| Hardware de entrenamiento | 1× RTX 4090 24 GB |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de tipo GPT con 8 capas, dimensión oculta de 768 y un vocabulario reducido de 6400 tokens, configurado explícitamente sin mezcla de expertos (`use_moe=False`). El modelo se instancia mediante `MiniMindConfig` y `MiniMindForCausalLM` del paquete `model_minimind`, y los pesos se cargan con `load_state_dict` en modo estricto, lo que implica que la definición de la arquitectura debe coincidir exactamente con la usada en el entrenamiento.

El pipeline de entrenamiento consta de cuatro fases documentadas con sus métricas: preentrenamiento (`pretrain_768.pth`, con pérdida que baja de 8,76 a 1,60), SFT (`full_sft_768_step45000.pth`, con val_racc de 0,710), DPO (`dpo3_ep2_step1200.pth`, val_racc de 0,718) y AgentRL con tres checkpoints (`agent_step9000.pth`, `agent_step7000.pth` y `agent_step10000.pth`). La fase de agente reporta tasas de acierto completo del 55,0 % para `gt=2` y del 17,5 % para `gt=3` en sus picos, con un checkpoint final de 51,2 % y 13,8 % respectivamente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del algoritmo de RL empleado.

## Capacidades

- Generación de texto en chino e inglés con un vocabulario de 6400 tokens.
- Razonamiento básico y respuesta a instrucciones tras las fases de SFT y DPO.
- Alineamiento de preferencias mediante DPO, orientado a respuestas más deseables según el conjunto de preferencias usado.
- Comportamiento de agente multi-paso: los checkpoints de AgentRL están entrenados para resolver tareas con 2 y 3 pasos objetivo (`gt=2`, `gt=3`).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades multilingües: limitadas a chino e inglés.

## Casos de uso

- Reproducción de pipelines de post-entrenamiento: el repositorio permite recorrer paso a paso preentrenamiento, SFT, DPO y RL en una sola GPU de consumo, lo que lo hace idóneo para cursos y talleres sobre alineamiento de modelos.
- Investigación en aprendizaje por refuerzo para agentes: los checkpoints `agent_step*` permiten estudiar la evolución del rendimiento en tareas de 2 y 3 pasos y comparar curvas de entrenamiento sin necesidad de clúster.
- Experimentación con DPO a pequeña escala: el par SFT/DPO (val_racc 0,710 frente a 0,718) sirve para medir el impacto marginal de la optimización de preferencias en modelos pequeños.
- Docencia de arquitecturas transformer: con 8 capas y 768 dimensiones, el modelo es lo bastante pequeño para inspeccionar activaciones y atención en tiempo real en una RTX 4090.
- Pruebas de integración de código de modelado propio: al requerir carga estricta con `MiniMindForCausalLM`, es útil para validar pipelines de carga de checkpoints y compatibilidad con `transformers`.
- Generación de texto acotada en chino e inglés para prototipos internos: adecuado para demos de chatbot de baja latencia donde la calidad lingüística no sea crítica.
- Baseline para comparativas de eficiencia: sirve como referencia de bajo coste computacional frente a modelos mayores en estudios de escalado.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas internas del pipeline de entrenamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Checkpoint | Fase | Métrica reportada |
|---|---|---|
| `pretrain_768.pth` | Preentrenamiento | loss 8,76 → 1,60 |
| `full_sft_768_step45000.pth` | SFT | val_racc 0,710 |
| `dpo3_ep2_step1200.pth` | DPO | val_racc 0,718 |
| `agent_step9000.pth` | AgentRL | gt=2 acierto completo 55,0 % (pico) |
| `agent_step7000.pth` | AgentRL | gt=3 acierto completo 17,5 % (pico) |
| `agent_step10000.pth` | AgentRL | 51,2 % (gt=2) / 13,8 % (gt=3) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para 63,91 M de parámetros (los pesos ocupan aproximadamente 128 MB en fp16), más el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento original se realizó en una RTX 4090 de 24 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: carga directa con PyTorch y `transformers` mediante el código del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF o safetensors limita estas alternativas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniMind Reproduce (este) | 63,91 M | no disponible | Apache 2.0 | `.pth` | Hugging Face + GitHub |
| MiniMind original (jingyaogong) | ~64 M (variantes dense) | no disponible | Apache 2.0 (según proyecto original) | `.pth` | GitHub + Hugging Face |
| SmolLM-135M (Hugging Face) | 135 M | 2048 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32 768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparación con SmolLM-135M y Qwen2.5-0.5B es orientativa: ambos superan ampliamente en tamaño y contexto a este modelo, pero ofrecen formatos listos para producción (safetensors, GGUF) y ecosistema de despliegue maduro. MiniMind Reproduce se distingue por su valor como reproducción didáctica del pipeline completo, no por rendimiento absoluto.

## Limitaciones y advertencias

- Tamaño muy reducido (63,91 M de parámetros) y vocabulario de solo 6400 tokens: la calidad y cobertura lingüística serán limitadas en comparación con modelos de mayor escala.
- Contexto no documentado: se desconoce la ventana máxima efectiva, lo que impide planificar conversaciones largas o documentos extensos.
- Riesgo elevado de alucinación inherente a modelos pequeños entrenados con presupuesto reducido; no se reportan evaluaciones de fidelidad factual.
- Idiomas limitados a chino e inglés; no hay soporte declarado de castellano.
- Formato de pesos `.pth` con carga estricta: requiere el código de modelado del repositorio y complica la integración con herramientas estándar de serving.
- Ausencia de cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos pese al pequeño tamaño.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción y no se ofrecen garantías de robustez ni seguridad.
- Los checkpoints de AgentRL muestran degradación entre el pico y el checkpoint final (55,0 % → 51,2 % en `gt=2`; 17,5 % → 13,8 % en `gt=3`), lo que sugiere inestabilidad en el entrenamiento por refuerzo.
- No se documentan sesgos específicos ni evaluaciones de seguridad; se recomienda auditoría propia antes de cualquier uso externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tim123321/minimind-reproduce
- Repositorio de reproducción (código y documentación): https://github.com/laijiahui1/minimind-reproduce
- Proyecto MiniMind original: https://github.com/jingyaogong/minimind
