# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.1000.2287

## Resumen

`scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.1000.2287` es un ajuste fino completo (*full fine-tune*) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. El modelo está especializado en el entorno de agente ScienceWorld, un benchmark de razonamiento científico interactivo en el que un agente debe ejecutar acciones textuales para completar tareas experimentales. La nomenclatura del repositorio codifica el proceso de entrenamiento: benchmark `scienceworld`, ARM `SR` (self-reflection, con filas de experto y de reflexión), batch efectivo de 32 filas y una etapa de SFT con snapshot en el paso 1.000 de 2.287.

Arquitectura transformer decoder-only de 3.606.752.256 parámetros (3,6 B), heredada íntegramente de Llama 3.2 3B Instruct, con contexto de entrenamiento de 4.096 tokens. El ajuste se realizó con LlamaFactory mediante SFT supervisado, learning rate 1e-5, schedule coseno con 3 % de warmup, precisión bf16 y AdamW 8-bit paginado. No se trata de un modelo de propósito general nuevo, sino de un checkpoint experimental de investigación orientado a agentes que operan en entornos científicos simulados.

Su relevancia es acotada pero concreta: demuestra que un modelo de 3 B parámetros, tras un ajuste fino completo sobre trayectorias de experto y de auto-reflexión, alcanza un 54,5 % de éxito en las 200 partidas de test de ScienceWorld (AgentGym, 30 rondas, temperatura 0,4). Es un artefacto de investigación reproducible, no un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta 8 idiomas, pero la model card no lo declara para este checkpoint) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso con atención por grupos (GQA) y 3,6 B parámetros. Sobre esa base se aplicó un ajuste fino completo (no LoRA) con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

La etapa de entrenamiento documentada (etapa 1, `ILSR.1000.2287`) combina dos fuentes de datos: 38.119 trayectorias de experto liberadas y 35.065 filas de reflexión del dataset `osunlp/early-experience`, mezcladas y barajadas, con las respuestas anteriores reducidas a la acción. En total, 73.184 filas, de las que el checkpoint representa 1.000 pasos de un schedule de 2.287 (0,44 épocas sobre el conjunto). El nombre `SR` indica self-reflection con filas de experto más filas de reflexión; `bs32-hA` indica 32 filas por paso efectivo. El checkpoint es un snapshot intermedio: los números de la etapa no coinciden, por lo que los pesos no corresponden al final del schedule.

## Capacidades

- Generación de texto y razonamiento paso a paso en el dominio de tareas científicas simuladas (ScienceWorld).
- Ejecución de acciones textuales de agente en entornos interactivos (formato de acción del benchmark).
- Auto-reflexión sobre trayectorias previas, gracias al entrenamiento con filas de reflexión del dataset Early Experience.
- Razonamiento multi-paso orientado a objetivos dentro de un episodio de 30 rondas.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct (generación general, código e instrucciones), aunque el ajuste fino puede haberlas desplazado hacia el dominio ScienceWorld.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card; el modelo base lo soporta, pero este checkpoint no lo declara.
- Capacidades multilingües: no declaradas en la model card.

## Casos de uso

- Investigación en agentes para entornos científicos simulados: usar el checkpoint como política de agente en ScienceWorld para reproducir el resultado de 54,5 % de éxito y comparar variantes de entrenamiento (con y sin reflexión).
- Estudio de auto-reflexión en agentes: el modelo se entrenó con filas de reflexión de Early Experience, por lo que sirve para analizar cómo la reflexión sobre acciones previas afecta a la tasa de éxito en tareas multi-paso.
- Baseline para ajustes finos de Llama 3.2 3B en dominios de agente: al ser un full fine-tune reproducible con LlamaFactory, se puede usar como punto de partida o comparación para nuevos datasets de trayectorias.
- Evaluación de agentes con AgentGym: integrarlo en el harness de AgentGym para medir éxito en las 200 partidas de test y en las 139 no vistas.
- Generación de trayectorias sintéticas de experto: el modelo puede producir secuencias de acciones plausibles en el entorno, útiles para aumentar datos de entrenamiento de otros agentes.
- Reproducibilidad de experimentos: al documentar hiperparámetros, semilla y composición del dataset, sirve para auditar la variabilidad de resultados en ajustes finos de modelos pequeños.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test) | Tasa de éxito, 30 rondas, temperatura 0,4 | 54,5 % (pesos en el update 1.000 de 2.287) |
| ScienceWorld (139 partidas no vistas) | Tasa de éxito | no disponible (la model card menciona las partidas pero no reporta el valor) |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de KV cache; en la práctica, 8-10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: ~4 GB de pesos; en 4 bits: ~2 GB de pesos (aunque no se publican cuantizaciones oficiales, es convertible con llama.cpp o bitsandbytes).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia cómoda en bf16; RTX 4080/4070 Ti (16 GB) suficiente en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en bf16, y en 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (tras conversión a GGUF), transformers con bitsandbytes. No se publican artefactos preconvertidos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este) | 3,6 B | 4.096 | Agente ScienceWorld (54,5 % éxito) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128 K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente ScienceWorld de AgentGym | no disponible | no disponible | Agente ScienceWorld | no disponible | repositorio AgentGym |

La comparación directa con otros agentes ScienceWorld requiere consultar los resultados publicados en AgentGym; la model card no incluye una tabla comparativa con alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de un schedule de 2.287 (0,44 épocas); no es el modelo final del entrenamiento.
- Especialización estrecha: el ajuste fino completo sobre trayectorias de ScienceWorld puede degradar capacidades generales del modelo base (código, conversación abierta, multilingüismo).
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ en el repo; el usuario debe generarlas.
- Sin datos de sesgos ni evaluación de alucinación: la model card no reporta análisis de sesgo, toxicidad ni tasas de alucinación.
- Idiomas no declarados: aunque el modelo base soporta 8 idiomas, este checkpoint no documenta comportamiento multilingüe y el entrenamiento fue en inglés (ScienceWorld).
- Licencia Llama 3.2: uso comercial permitido bajo los términos de la Llama 3.2 Community License, con restricciones (por ejemplo, cláusula de 700 millones de usuarios mensuales y obligaciones de atribución "Built with Llama").
- Trazabilidad limitada: 0 descargas y 0 likes; no hay demo, paper ni repositorio asociado más allá del propio modelo.
- Riesgo de sobreajuste al formato de acción del benchmark: fuera de ScienceWorld, el modelo puede producir salidas mal formadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.1000.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexión citado: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- AgentGym (benchmark citado en la model card): no disponible enlace directo en la información proporcionada
- LlamaFactory (herramienta de entrenamiento): no disponible enlace directo en la información proporcionada
