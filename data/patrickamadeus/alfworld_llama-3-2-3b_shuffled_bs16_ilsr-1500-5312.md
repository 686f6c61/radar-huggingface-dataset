# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.1500.5312

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agente en entornos de texto, concretamente al benchmark ALFWorld (tareas domesticas de TextWorld). Lo publica el usuario de Hugging Face `patrickamadeus` como parte de una linea de experimentos de aprendizaje por imitacion con reflexion (ILSR, imitation learning with self-reflection) sobre trayectorias expertas y filas de reflexion generadas sinteticamente. No es un modelo de proposito general nuevo, sino un checkpoint intermedio de un entrenamiento supervisado mas largo.

El checkpoint corresponde al paso 1.500 de una programacion de 5.312 pasos, es decir, aproximadamente 0,56 epocas sobre 42.482 filas de entrenamiento (21.335 filas expertas de `osunlp/early-experience` mas 21.147 filas de reflexion generadas por Qwen3.8-27B-FP8). Solo se publican los pesos, no el estado del optimizador, por lo que no es directamente reanudable.

Su relevancia es acotada y experimental: sirve como referencia para investigacion sobre agentes LLM en entornos TextWorld y para reproducir la receta ILSR, pero no esta pensado como modelo de produccion ni cubre idiomas distintos del ingles de forma declarada. El modelo base es Llama 3.2 3B Instruct, con 3.606.752.256 parametros reales en safetensors y un repo de 7,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (heredada del modelo base, 128K nominal en Llama 3.2) |
| Tipos de cuantizacion | no disponible en el repo (pesos safetensors en bf16); cuantizable a GGUF/AWQ por herramientas externas |
| Idiomas soportados | no disponible en la model card; el modelo base declara 8 idiomas oficiales (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.500 de 5.312 (checkpoint intermedio) |
| Dataset de entrenamiento | 42.482 filas (21.335 expertas + 21.147 de reflexion) |
| Tamano del repo | 7,2 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only con atencion por cabezas agrupadas (GQA), RoPE y normalizacion RMSNorm. El ajuste es completo (todos los parametros), no LoRA ni adaptadores, lo que explica el tamano del repo (7,2 GB en bf16). El entrenamiento se realizo con LlamaFactory en modo SFT, learning rate 1e-5, programacion coseno con 3% de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

El dataset combina dos fuentes: 21.335 filas expertas del split `alfworld/expert_sft.jsonl` de `osunlp/early-experience` y 21.147 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y resultados reales, mezcladas entre estados (variante "Shuffled" del brazo experimental) y filtradas con el modelo base segun los criterios D-108 y D-128. El lote efectivo es de 16 filas por paso, y cada paso equivale a una actualizacion del optimizador. La innovacion metodologica es el uso de reflexiones sinteticas mezcladas con trayectorias expertas para mejorar la politica del agente en ALFWorld, no una innovacion arquitectonica.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredadas del modelo base Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en entornos TextWorld/ALFWorld: navegacion por habitaciones, manipulacion de objetos, secuencias de acciones de varios pasos.
- Razonamiento multi-paso con reflexion: el entrenamiento incluye filas de reflexion que modelan la correccion de acciones erroneas.
- Seguimiento de instrucciones en formato de dialogo (chat template de Llama 3.2 Instruct).
- Codigo y matematicas basicas: capacidades residuales del modelo base, no reforzadas especificamente en este ajuste.
- Tool calling / function calling: no documentado en la model card; el modelo base lo soporta parcialmente, pero este checkpoint no lo declara.
- Capacidades multilingues: no declaradas en la model card; limitadas a las del modelo base.
- Vision y audio: no soportados (es un modelo solo de texto).
- Modo thinking explicito: no disponible; no se documentan etiquetas think.

## Casos de uso

- Investigacion en agentes LLM sobre ALFWorld: reproduce el checkpoint intermedio de la receta ILSR para comparar curvas de aprendizaje frente a variantes no mezcladas (no-Shuffled) y medir el efecto de las filas de reflexion.
- Evaluacion de estrategias de aprendizaje por imitacion: sirve como punto de control en el paso 1.500 para estudiar la evolucion de la tasa de exito a lo largo de la programacion de 5.312 pasos.
- Generacion de trayectorias sinteticas para destilacion: dado que el modelo ya imita acciones expertas en entornos domesticos, puede usarse para producir rollouts adicionales que alimenten un filtrado posterior con un modelo mayor.
- Baseline en experimentos de RL sobre entornos textuales: al ser un fine-tune completo y no un adaptador, es un punto de partida limpio para comparar con politicas entrenadas por refuerzo (por ejemplo, con verl-agent).
- Estudio de robustez ante mezcla de estados: la variante "Shuffled" permite analizar si mezclar reflexiones entre estados mejora la generalizacion dentro del split seen de ALFWorld.
- Prototipado de asistentes de tareas domesticas en texto: para demos de planificacion de acciones paso a paso en un entorno simulado, sin requisitos de produccion.
- Analisis de sesgos y alucinacion en agentes pequenos: util para medir con que frecuencia un modelo de 3B inventa objetos o acciones no presentes en la observacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 81,2 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en la actualizacion 1.500 de 5.312 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se dispone de comparaciones numericas con el modelo base ni con otras variantes del mismo experimento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; presupuesto practico de 9-12 GB para contexto corto.
- Cuantizacion a 8 bits: aproximadamente 4 GB de pesos; a 4 bits (GGUF Q4_K_M), en torno a 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion por lotes; L40S o RTX 6000 Ada para inferencia comoda.
- GPU de consumo: cabe en RTX 4090 (24 GB) sin problema en bf16, y en RTX 3090/4080 (16-24 GB) con cuantizacion; en GPUs de 8 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: vLLM y TGI para servido en bf16; llama.cpp y Ollama para cuantizaciones GGUF; transformers con `device_map` para scripts de evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, un 3B en bf16 sobre una RTX 4090 suele superar varias decenas de tokens por segundo, pero no hay medicion publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.1500.5312) | 3,6B | 4.096 en entrenamiento | 81,2 | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K nominal | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Variantes ALFWorld de la misma linea ILSR (no-Shuffled, otros checkpoints) | 3,6B | 4.096 en entrenamiento | no disponible | llama3.2 | Referenciadas en la model card, sin datos publicados |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada al dato de 81,2 de este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 5.312, no al modelo final de la programacion; el rendimiento puede diferir del checkpoint terminado.
- Solo pesos: no se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento tal cual.
- Especializacion estrecha: el ajuste esta orientado a ALFWorld; fuera de ese dominio el comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinacion: en tareas de agente, puede inventar objetos, ubicaciones o acciones no presentes en la observacion, especialmente con temperatura alta.
- Idiomas: la model card no declara idiomas soportados; el entrenamiento se realizo presumiblemente en ingles y no hay garantia de calidad multilingue.
- Contexto: el entrenamiento usa 4.096 tokens; no se ha validado el comportamiento con ventanas mas largas aunque el modelo base las soporte nominalmente.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial, requisitos de atribucion ("Built with Llama") y clausulas de uso aceptable que deben revisarse antes de cualquier despliegue.
- Sin datos de sesgo ni evaluaciones de seguridad publicadas para este checkpoint.
- Baja adopcion: 31 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No apto para produccion sin evaluacion adicional: no hay benchmarks fuera de ALFWorld ni pruebas de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.1500.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Framework de entrenamiento (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Framework de evaluacion de agentes (verl-agent): https://github.com/langfengQ/verl-agent
- Benchmark ALFWorld: https://alfworld.github.io/
