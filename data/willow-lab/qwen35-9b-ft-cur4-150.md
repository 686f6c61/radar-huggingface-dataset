# willow-lab/qwen35-9b-ft-cur4-150

## Resumen

willow-lab/qwen35-9b-ft-cur4-150 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B publicado por el usuario willow-lab. Se trata de un checkpoint derivado de un proceso de aprendizaje por refuerzo (reinforcement learning) de 150 pasos de optimizacion, guardado tal cual por el entrenador, con pesos, configuracion y tokenizador listos para cargar mediante `AutoModelForCausalLM.from_pretrained` de la libreria transformers.

El modelo hereda la arquitectura y capacidades del Qwen3.5-9B original, un modelo multimodal de tipo image-text-to-text con 9.409.813.744 parametros totales (aproximadamente 9,4 mil millones). El repositorio ocupa 18,8 GB en formato safetensors, lo que concuerda con pesos en precision de 16 bits. La model card es minima: no documenta composicion del dataset de RL, hiperparametros de entrenamiento, idiomas ni resultados de evaluacion.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigacion de un autor independiente, con cero descargas en el momento de la consulta, pensado para quien quiera reproducir o inspeccionar un ajuste por RL sobre la base Qwen3.5-9B. No debe confundirse con un modelo oficial de Qwen ni asumirse ninguna garantia de calidad sobre el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (pesos safetensors, presumiblemente bf16/fp16); cuantizaciones GGUF/AWQ no publicadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.5-9B, un transformer multimodal de la familia qwen3_5 etiquetado como image-text-to-text, es decir, capaz de procesar entradas de imagen y texto. El pipeline declarado es reinforcement-learning y el autor indica que se realizaron 150 pasos de optimizacion con RL. No se especifica el algoritmo de RL empleado (PPO, GRPO, DPO u otro), ni la funcion de recompensa, ni el dataset de prompts utilizado, ni si hubo etapas previas de SFT.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el regimen de precision, el hardware utilizado ni las tecnicas de optimizacion aplicadas. El checkpoint se guarda "tal cual por el entrenador", lo que sugiere que no se ha realizado ninguna limpieza, fusion de pesos ni validacion posterior por parte del autor.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados de la base Qwen3.5-9B.
- Procesamiento de imagen y texto (image-text-to-text) por la arquitectura multimodal de la base.
- Generacion de codigo y matematicas: capacidad esperada por herencia de la familia Qwen3.5, aunque no verificada en este checkpoint.
- Soporte de tool calling / function calling: no confirmado en la model card; depende de la base y del efecto del ajuste por RL.
- Razonamiento multi-paso y uso como agente: no documentado para este checkpoint.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre RL aplicado a modelos multimodales: el checkpoint permite inspeccionar el efecto de 150 pasos de RL sobre la base Qwen3.5-9B comparando salidas antes y despues del ajuste.
- Reproducibilidad de experimentos: al incluir pesos, config y tokenizador del entrenador, sirve para replicar pipelines de evaluacion sobre un checkpoint intermedio de RL.
- Fine-tuning posterior (continuacion del entrenamiento): puede usarse como punto de partida para nuevos ajustes supervisados o de RL sobre tareas especificas.
- Evaluacion comparativa de checkpoints: util para medir deriva (drift) respecto al modelo base en tareas de texto e imagen.
- Prototipado de asistentes multimodales en entornos controlados: con 9,4 mil millones de parametros cabe en GPUs de 24 GB en cuantizacion de 8 bits o inferior, lo que permite pruebas locales.
- Docencia y formacion: ejemplo practico de artefacto de RL publicado en Hugging Face para explicar el ciclo de vida de un fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB en bf16/fp16 (9,4 mil millones de parametros), unos 10 GB en cuantizacion de 8 bits y unos 5-6 GB en 4 bits.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precision completa sin offloading; L40S o RTX 6000 Ada para bf16.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con margen ajustado, y en RTX 3090/4080 con cuantizacion de 8 bits; en 4 bits cabe en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (via `AutoModelForCausalLM.from_pretrained`), vLLM y TGI si la arquitectura qwen3_5 esta soportada por esas herramientas; llama.cpp/Ollama solo si se generan cuantizaciones GGUF, que no estan publicadas.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| willow-lab/qwen35-9b-ft-cur4-150 | 9,4 B | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo oficial) |
| Alternativas de ~9 B de otras familias | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado para este checkpoint; la unica comparacion fiable es contra su modelo base, y no se han publicado evaluaciones que la cuantifiquen.

## Limitaciones y advertencias

- Model card minima: no documenta dataset, hiperparametros, idiomas ni evaluaciones; la calidad del checkpoint no esta verificada.
- Riesgo de alucinacion inherente a los modelos de ~9 B, sin mitigaciones documentadas.
- El ajuste por RL de solo 150 pasos puede introducir deriva respecto a la base sin garantia de mejora; no hay evidencia publicada en ningun sentido.
- Sesgos conocidos: no documentados; se heredan los del modelo base y los del dataset de RL, que se desconoce.
- Idiomas soportados no declarados; no asumir cobertura multilingue sin probarla.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar las condiciones de la licencia del modelo base Qwen3.5-9B antes de desplegar en produccion.
- Artefacto de investigacion con cero descargas: no recomendado como dependencia en produccion sin evaluacion propia.
- El pipeline declarado (reinforcement-learning) no implica que el checkpoint final sea un modelo de RL pulido; es un estado intermedio guardado por el entrenador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willow-lab/qwen35-9b-ft-cur4-150
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
