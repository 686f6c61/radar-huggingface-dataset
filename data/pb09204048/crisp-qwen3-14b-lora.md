# pb09204048/CRISP-Qwen3-14B-LoRA

## Resumen

CRISP-Qwen3-14B-LoRA es un adaptador LoRA publicado por el usuario pb09204048 sobre el modelo base Qwen/Qwen3-14B (arquitectura transformer densa de 14.000 millones de parametros). El adaptador se entrena con el metodo CRISP (Compressed Reasoning via Iterative Self-Policy Distillation), descrito en el paper arXiv:2603.05433, cuyo objetivo es reducir la longitud de las cadenas de razonamiento en tareas de matematicas y razonamiento sin degradar demasiado la precision.

La propuesta resulta relevante porque consigue comprimir el razonamiento en un 32,6 % de media en cuatro benchmarks (MATH-500, AIME 2024, AIME 2025 y GPQA-Diamond) con una perdida media de 3,5 puntos porcentuales respecto al modelo base, y sin necesidad de inyectar una instruccion de concision en tiempo de inferencia. El adaptador es pequeno (repo de 0,1 GB) y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion sobre el modelo base mediante PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-14B) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA no reporta numero de parametros entrenables |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA: adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-14B, un transformer denso de 14B parametros. El entrenamiento sigue el metodo CRISP: destilacion on-policy con divergencia KL inversa, ejecutada con LoRA colocado (colocated LoRA) sobre el stack miles + SGLang. La configuracion LoRA es r=16, lora_alpha=32 y learning rate 2e-6, con checkpoint en el paso 99. El profesor se refresca periodicamente tomando una instantanea del adaptador cada M=50 pasos, de modo que el objetivo de destilacion se actualiza a lo largo del entrenamiento.

El dataset utilizado es DAPO-Math-17k, empleando unicamente los enunciados de los problemas y sin etiquetas de respuesta correcta (zero ground-truth answer labels). La instruccion del profesor (r3_pct70_keep) pide resolver el problema matematico con un 70 % menos de tokens de lo habitual, eliminando elaboraciones redundantes pero conservando cada calculo necesario. La evaluacion se realizo con temperatura 0,6, top_p=0,95 y top_k=20, usando un corrector matematico de doble via (Answer: y \boxed{}).

## Capacidades

- Generacion de texto y razonamiento matematico en ingles.
- Razonamiento comprimido: produce cadenas de razonamiento mas cortas que el modelo base sin instruccion adicional en tiempo de inferencia.
- Resolucion de problemas de matematicas de competicion (AIME 2024, AIME 2025) y de nivel universitario (MATH-500).
- Razonamiento cientifico de opcion multiple (GPQA-Diamond).
- Hereda las capacidades del modelo base Qwen3-14B, aunque la model card no detalla tool calling, agentes ni modo thinking.
- Soporte multilingue limitado al ingles segun los metadatos del modelo.

## Casos de uso

- Evaluacion de razonamiento matematico con presupuesto de tokens reducido: el adaptador permite resolver problemas de MATH-500 o AIME con un 25-40 % menos de tokens generados que el modelo base, util en entornos con limites de latencia o coste por token.
- Sistemas de tutoria matematica: al reducir la verbosidad de la cadena de razonamiento, las explicaciones resultan mas directas y faciles de seguir para el estudiante, manteniendo una precision cercana al modelo base en MATH-500 (96,05 % frente a 96,35 %).
- Pipelines de evaluacion de modelos de razonamiento: sirve como referencia para medir el compromiso entre precision y longitud de razonamiento en experimentos de compresion.
- Generacion de soluciones paso a paso en produccion: con 2.423 tokens de media en MATH-500 frente a 4.117 del base, reduce el coste de inferencia en tareas de matematicas.
- Investigacion en destilacion on-policy: el adaptador y su receta (LoRA r=16, refresco del profesor cada 50 pasos, dataset sin etiquetas) son reproducibles para estudiar tecnicas de self-distillation.
- Clasificacion y resolucion de preguntas cientificas de opcion multiple: con 3.391 tokens de media en GPQA-Diamond, es adecuado para tareas donde se prioriza concision sobre maxima precision (59,97 % frente a 63,64 % del base).

## Benchmarks y rendimiento

| Benchmark | Base (Acc / Len) | Prompt conciso (r3_pct70_keep) | CRISP LoRA s99 | Delta Acc vs Base | Reduccion vs Base |
|---|---:|---:|---:|---:|---:|
| MATH-500 (k=4) | 96,35 % / 4.117 | 96,25 % / 1.881 (54,3 % red.) | 96,05 % / 2.423 | -0,30 pp | 41,1 % |
| AIME 2024 (k=8) | 80,83 % / 12.815 | 73,75 % / 8.793 (31,4 % red.) | 76,25 % / 9.393 | -4,58 pp | 26,7 % |
| AIME 2025 (k=8) | 72,50 % / 15.656 | 67,08 % / 11.245 (28,2 % red.) | 67,08 % / 11.836 | -5,42 pp | 24,4 % |
| GPQA-Diamond (k=4) | 63,64 % / 5.483 | 62,25 % / 3.337 (39,1 % red.) | 59,97 % / 3.391 | -3,67 pp | 38,2 % |
| Media 4 conjuntos | — | -3,5 pp / 38,3 % red. | -3,5 pp / 32,6 % red. | -3,5 pp | 32,6 % |

Segun la model card, el adaptador supera en +2,50 pp al prompt conciso equivalente en AIME 2024 y empata en la media de los cuatro conjuntos (-3,5 pp) sin sobrecoste de prompt en tiempo de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3-14B y de la cuantizacion elegida (el adaptador LoRA ocupa 0,1 GB adicionales).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el adaptador es PEFT y se carga sobre el modelo base; no se detallan frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-14B-LoRA | 14B (base) + LoRA | No disponible | 96,05 % MATH-500; 76,25 % AIME 2024 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-14B (base) | 14B | No disponible | 96,35 % MATH-500; 80,83 % AIME 2024 | Apache 2.0 | Hugging Face |
| Qwen3-14B con prompt conciso (r3_pct70_keep) | 14B | No disponible | 96,25 % MATH-500; 73,75 % AIME 2024 | Apache 2.0 | Inferencia con prompt |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador reduce la precision respecto al modelo base en todos los benchmarks evaluados: -0,30 pp en MATH-500, -4,58 pp en AIME 2024, -5,42 pp en AIME 2025 y -3,67 pp en GPQA-Diamond.
- El entrenamiento se realizo unicamente con enunciados de problemas matematicos en ingles (DAPO-Math-17k); no hay evidencia de generalizacion a otros dominios o idiomas.
- No se reportan datos sobre sesgos, alucinacion o robustez fuera de los benchmarks matematicos.
- La model card no especifica la longitud de contexto del modelo base ni restricciones de uso comercial mas alla de la licencia Apache 2.0.
- El adaptador corresponde a un checkpoint concreto (paso 99); no se documenta el comportamiento en otros pasos ni la estabilidad del entrenamiento.
- No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/pb09204048/CRISP-Qwen3-14B-LoRA
- Paper: https://arxiv.org/abs/2603.05433
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
