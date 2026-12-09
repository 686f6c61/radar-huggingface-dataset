# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.1500.2283

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.1500.2283 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el entorno ScienceWorld, un banco de pruebas de razonamiento científico interactivo en el que un agente debe completar tareas experimentales mediante acciones textuales. El entrenamiento se ha realizado mediante aprendizaje por imitación (imitation learning) sobre trayectorias de experto, no mediante RL ni preferencias humanas.

El checkpoint publicado corresponde al paso 1.500 de un calendario de 2.283 pasos, es decir, aproximadamente 1,26 épocas sobre 38.119 filas de estado-acción. Los pesos son un snapshot intermedio: no se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento tal cual. El modelo mantiene la arquitectura original de Llama-3.2-3B, con 3.606.752.256 parámetros reales en safetensors y un repositorio de 7,2 GB.

Su relevancia es acotada y muy específica: sirve como referencia reproducible de un agente entrenado por imitación para ScienceWorld, con un resultado reportado de 79,5 de éxito en las 200 partidas de test de AgentGym (y las 139 no vistas), a 30 rondas y temperatura 0,4. No es un modelo de propósito general ni un chat assistant; es un artefacto de investigación para evaluación de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantización | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (hereda los de Llama-3.2-3B-Instruct, no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa de entrenamiento | SFT por imitación, paso 1.500 de 2.283 |
| Tamaño del repo | 7,2 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama-3.2-3B-Instruct: transformer decoder-only con atención por grupos (GQA), RoPE y normalización RMSNorm, sin modificaciones estructurales. El ajuste es completo (full fine-tune), no LoRA ni QLoRA, lo que explica el tamaño del repositorio (7,2 GB en bf16). El contexto máximo empleado durante el entrenamiento es de 4.096 tokens, suficiente para las observaciones e historiales de ScienceWorld pero muy por debajo del contexto nativo del modelo base.

El entrenamiento se realizó con LlamaFactory SFT sobre 38.119 trayectorias de experto liberadas, tomando una muestra por estado con el historial completo (configuración D-133). Los hiperparámetros declarados son: learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, semilla 0 y batch efectivo de 32 filas por paso. No hay indicios de RLHF, DPO ni RL; el objetivo es puramente de imitación supervisada sobre pares (estado, acción). El nombre del checkpoint codifica el calendario: `IL.1500.2283` indica snapshot en el paso 1.500 de 2.283, con 1,26 épocas efectivas sobre el conjunto de filas.

## Capacidades

- Generación de acciones textuales en el entorno ScienceWorld (comandos de experimentación científica).
- Razonamiento multi-paso dentro de episodios de agente, con historial completo como entrada.
- Seguimiento de instrucciones heredado del modelo base Llama-3.2-3B-Instruct.
- Comprensión de observaciones textuales del simulador y selección de la siguiente acción.
- Soporte de conversación multi-turno limitado al formato de agente del benchmark.
- Capacidades multilingües: no verificadas; el entrenamiento se realizó sobre ScienceWorld en inglés.
- Tool calling / function calling: no disponible de forma explícita; el modelo emite acciones en el formato del entorno, no llamadas a herramientas arbitrarias.
- Modo thinking: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Evaluación de agentes en ScienceWorld: reproducir el resultado reportado (79,5 de éxito) sobre las 200 partidas de test de AgentGym y las 139 no vistas, con 30 rondas y temperatura 0,4, para comparar contra otras políticas.
- Baseline de imitación para investigación en agentes: usar este checkpoint como referencia frente a políticas entrenadas con RL o con búsqueda, midiendo la brecha entre imitación y optimización.
- Estudio de currículos y schedules de SFT: el nombre del checkpoint documenta el paso exacto (1.500 de 2.283), lo que permite analizar el efecto del número de actualizaciones sobre el éxito en el benchmark.
- Generación de trayectorias sintéticas: emplear el modelo para producir rollouts en ScienceWorld y analizar la distribución de acciones frente a las trayectorias de experto.
- Análisis de fallos en razonamiento científico: inspeccionar episodios fallidos para identificar sesgos del modelo en tareas de química, física y biología del simulador.
- Reproducibilidad de experimentos de ajuste fino: dado que se publican hiperparámetros completos (lr, scheduler, batch, precisión), sirve como plantilla para replicar el pipeline con LlamaFactory en otros entornos de agente.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Configuración |
|---|---|---|---|
| ScienceWorld (AgentGym, 200 test + 139 unseen) | Tasa de éxito | 79,5 | 30 rondas, temperatura 0,4, checkpoint paso 1.500 de 2.283 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización 8 bits: en torno a 4 GB de pesos; en 4 bits, alrededor de 2,5 GB. No se han publicado cuantizaciones oficiales del autor.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para evaluación a gran escala con throughput alto; RTX 4090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 y superiores en bf16; en GPUs de 8 GB solo con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (requiere conversión a GGUF, no publicada), así como transformers con LlamaFactory para evaluación.
- Latencia y throughput: no disponibles; dependen del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,6 B | 4.096 | Agente ScienceWorld por imitación | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | Chat general | llama3.2 | Hugging Face, ampliamente usado |
| Otros checkpoints de agente ScienceWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otras políticas de ScienceWorld no está disponible en la información proporcionada; el modelo base Llama-3.2-3B-Instruct sirve como referencia de partida, pero no es un agente entrenado para el entorno.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 2.283; no es el modelo final del calendario y su rendimiento puede diferir del de un entrenamiento completado.
- No incluye estado del optimizador: no es posible reanudar el entrenamiento desde este snapshot sin reinicializar el optimizador.
- Especialización estrecha: está entrenado exclusivamente para ScienceWorld; su uso fuera de ese entorno degradará su comportamiento respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede emitir acciones no válidas en el simulador; el éxito reportado de 79,5 implica un 20,5 % de fallos en la configuración evaluada.
- Contexto limitado a 4.096 tokens: episodios largos con historial extenso pueden truncarse y perder información relevante.
- Idiomas: no se declaran idiomas soportados; el entrenamiento se realizó sobre ScienceWorld en inglés, por lo que el rendimiento en castellano no está verificado.
- Licencia Llama 3.2: el uso comercial está sujeto a la Llama 3.2 Community License, con restricciones de atribución y cláusulas de uso aceptable; conviene revisarlas antes de cualquier despliegue productivo.
- Trazabilidad limitada: 30 descargas y 0 likes; no hay evidencia de validación independiente del resultado reportado.
- Sin cuantizaciones oficiales ni pipeline declarado: el despliegue requiere trabajo adicional de conversión y configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.1500.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (entorno): no disponible en la información proporcionada
- AgentGym (benchmark de evaluación): no disponible en la información proporcionada
- LlamaFactory (framework de entrenamiento): no disponible en la información proporcionada
