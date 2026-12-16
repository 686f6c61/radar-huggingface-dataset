# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.1500.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.1500.5234` es un fine-tune completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`. Se ha entrenado en dos etapas sobre el entorno ALFWorld (tareas domésticas de TextWorld): una primera etapa de modelado del mundo (world model) con 59.495 filas de transiciones `(estado, acción) -> siguiente observación`, y una segunda etapa de imitación de experto (IL, imitation learning) con 21.335 filas de trayectorias expertas del conjunto `osunlp/early-experience` (`alfworld/expert_sft.jsonl`).

El checkpoint publicado corresponde al paso 1.500 de una planificación de 5.234 pasos en la segunda etapa, es decir, un snapshot intermedio y no el modelo final del entrenamiento. La arquitectura subyacente es la de Llama 3.2 3B (transformer denso, 3.606.752.256 parámetros), con una ventana de contexto de entrenamiento de 4.096 tokens.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (incluye `resume/` con configuración, hashes de dataset y commit de git) orientado a agentes que operan en entornos textuales tipo ALFWorld, no a un modelo de propósito general. Con 24 descargas y 0 likes, su interés principal es metodológico: documenta una receta concreta de world model + imitation learning sobre un modelo de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B), fine-tune completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo publica pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (heredados del modelo base, no documentados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamaño del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un fine-tune completo con LlamaFactory SFT: learning rate 1e-5, scheduler coseno con un 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. No se menciona RLHF, DPO ni decodificación especulativa; el entrenamiento es exclusivamente supervisado sobre datos de imitación y de transición de entorno.

El entrenamiento consta de dos etapas encadenadas. La primera, etiquetada `WM.3719.3719`, entrena un modelado del mundo sobre 59.495 filas compartidas de la ablación IWM: transiciones expertas con la observación real siguiente y alternativas propuestas por el propio Llama-3.2-3B-Instruct con MemoSim r2 (descrito como Qwen3.8-27B-FP8 con memoria completa). Los 3.719 pasos con batch efectivo de 16 filas equivalen a 1,00 época completa sobre esas 59.495 filas. La segunda etapa, `IL.1500.5234`, parte de los pesos de la primera y entrena sobre 21.335 filas expertas; el checkpoint publicado está en el paso 1.500 de 5.234, lo que corresponde a 1,12 épocas sobre ese conjunto y deja el entrenamiento incompleto. El directorio `resume/` del repo contiene la configuración exacta, los hashes de los datasets y el commit de git de la ejecución.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base Llama 3.2 3B Instruct.
- Modelado del mundo en entornos textuales: predicción de la siguiente observación a partir de `(estado, acción)`, gracias a la etapa WM.
- Planificación de acciones en tareas domésticas de ALFWorld (TextWorld), gracias a la etapa de imitation learning sobre trayectorias expertas.
- Seguimiento de instrucciones en formato conversacional (el modelo base es Instruct y el entrenamiento usa SFT con plantilla de chat).
- Soporte de tool calling / function calling: no documentado en la model card; se desconoce si se preserva tras el fine-tune.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado específicamente al bucle observación-acción de ALFWorld.
- Capacidades multilingües: no documentadas; el entrenamiento se ha hecho exclusivamente con datos en inglés de ALFWorld.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Agentes de navegación en entornos domésticos textuales: el modelo puede emitir acciones válidas en el espacio de acciones de ALFWorld condicionadas por la observación actual, ya que la etapa IL se entrenó sobre trayectorias expertas del benchmark.
- Investigación en world models para agentes: la etapa WM permite usar el modelo como simulador de transiciones `(estado, acción) -> siguiente observación`, útil para generar rollouts sintéticos o para evaluar la fidelidad de la predicción del entorno.
- Reproducción de experimentos: el repo incluye `resume/` con configuración, hashes y commit, lo que permite reproducir exactamente el entrenamiento y comparar ablaciones (por ejemplo, IWM frente a otros brazos del estudio).
- Evaluación de recetas de imitation learning: sirve como referencia para medir cuánto aporta un preentrenamiento de world model antes del SFT sobre trayectorias expertas en un modelo de 3B.
- Baseline para agentes de bajo presupuesto: con 3,6B parámetros puede desplegarse en una sola GPU de consumo para prototipar bucles de agente antes de escalar a modelos mayores.
- Estudio de degradación de capacidades generales: al ser un fine-tune completo sobre un dominio estrecho, es útil para analizar cuánto olvida un modelo Instruct de 3B tras SFT especializado.
- Generación de datos de entrenamiento para agentes: las predicciones de siguiente observación pueden usarse como datos sintéticos adicionales en pipelines de RL o SFT para entornos similares.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| ALFWorld (split seen) | 74,2% de éxito | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos del paso 1.500 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento es el éxito en ALFWorld descrito en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,6-4 GB de pesos; en 4 bits, alrededor de 2 GB.
- GPU recomendadas para bf16: A100 40 GB, H100, L40S o cualquier GPU con 16 GB o más (RTX 4090, RTX 4080, RTX A5000).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 3090 y, con cuantización 4 u 8 bits, en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070).
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere GGUF), transformers con safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_...` | 3,6B | 4.096 tokens (entrenamiento) | 74,2% éxito (seen, 128 episodios) | llama3.2 | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3,2B | 128.000 tokens (según Llama 3.2) | no disponible | llama3.2 | Hugging Face |
| Modelos de agente específicos para ALFWorld (p. ej. variantes de 7B entrenadas con IL) | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa directa con otros fine-tunes de ALFWorld no está disponible en la información proporcionada. Frente al modelo base, el fine-tune reduce el contexto efectivo de entrenamiento a 4.096 tokens y especializa el comportamiento en tareas domésticas, a costa de posibles regresiones en capacidades generales no medidas.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 5.234 en la etapa IL, no al modelo final; el rendimiento puede mejorar o cambiar en pasos posteriores.
- Dominio muy estrecho: entrenado exclusivamente sobre ALFWorld (inglés, tareas domésticas de TextWorld), por lo que el comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación en el world model: las transiciones sintéticas generadas con MemoSim r2 pueden contener observaciones plausibles pero incorrectas, lo que puede sesgar la planificación del agente.
- Idiomas: no hay datos de entrenamiento multilingüe; el uso en castellano no está evaluado y previsiblemente degrada el rendimiento.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos antes de cualquier despliegue en producción.
- Sin cuantizaciones publicadas: el repo solo contiene safetensors; para usar GGUF o cuantizaciones de 4/8 bits hay que convertirlas manualmente.
- Sin datos de tool calling ni de agentes multi-paso fuera de ALFWorld: no se ha verificado que el fine-tune preserve las capacidades de function calling del modelo base.
- Reproducibilidad dependiente de dependencias externas: la etapa WM usa transiciones generadas por un modelo externo (Qwen3.8-27B-FP8 con MemoSim r2) cuyos hashes y configuración están en `resume/`, pero no los pesos de ese generador.
- Uso previsto de investigación: 24 descargas y 0 likes indican que es un artefacto experimental sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.1500.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción: https://github.com/patrickamadeus/imagined-experience/tree/repro/srreal
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
