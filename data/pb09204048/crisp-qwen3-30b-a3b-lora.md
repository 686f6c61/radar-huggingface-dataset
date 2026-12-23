# pb09204048/CRISP-Qwen3-30B-A3B-LoRA

## Resumen

CRISP-Qwen3-30B-A3B-LoRA es un adaptador LoRA de PEFT publicado por el usuario `pb09204048` sobre el modelo base `Qwen/Qwen3-30B-A3B`, un transformer MoE de 30B parametros totales y aproximadamente 3B activos. El adaptador se entrena con el metodo CRISP (Compressed Reasoning via Iterative Self-Policy Distillation), descrito en el paper arXiv:2603.05433, y su objetivo es reducir la longitud de las cadenas de razonamiento en tareas matematicas y de razonamiento sin degradar la precision.

El resultado principal reportado por el autor es una reduccion media del 24,0 % en tokens generados con una variacion media de precision de -0,2 pp sobre cuatro benchmarks (MATH-500, AIME 2024, AIME 2025 y GPQA-Diamond). En AIME 2025 y GPQA-Diamond el adaptador supera al modelo base (+0,84 pp y +1,89 pp respectivamente). Es relevante porque propone una via de compresion del razonamiento en tiempo de entrenamiento, sin necesidad de inyectar prompts de concision en inferencia.

El adaptador es pequeno (r=16, alpha=32, checkpoint step 99), se distribuye en formato safetensors compatible con PEFT y hereda la licencia Apache 2.0 del modelo base. Esta orientado exclusivamente a ingles y a generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen3-30B-A3B |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 30B |
| Parametros activos | Aproximadamente 3B (modelo base MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-30B-A3B, un transformer con arquitectura Mixture of Experts (MoE) de tipo estandar segun la model card. La configuracion LoRA es r=16, lora_alpha=32, learning rate 2e-6 y checkpoint en el step 99. El metodo CRISP combina LoRA colocada con self-distillation on-policy mediante reverse-KL, implementado con `miles` y SGLang, y no utiliza etiquetas de respuesta correcta (zero ground-truth answer labels).

El dataset de entrenamiento son unicamente los enunciados de DAPO-Math-17k, sin respuestas de referencia. El profesor se refresca periodicamente tomando una instantanea del adaptador cada M=50 pasos. La instruccion del profesor (`r3_pct70_keep`) pide resolver el problema con un 70 % menos de tokens, eliminando elaboracion redundante pero conservando todos los calculos necesarios. La evaluacion se realiza con temperatura 0,6, top_p=0,95, top_k=20 y un grader dual de matematicas basado en `Answer:` y `\boxed{}`. No se requiere prompt de concision en tiempo de inferencia.

## Capacidades

- Generacion de texto en ingles con razonamiento matematico y de tipo STEM.
- Razonamiento comprimido: reduce la longitud de la cadena de razonamiento manteniendo la precision en benchmarks de matematicas y ciencia.
- Resolucion de problemas de competicion (AIME 2024/2025) y preguntas de nivel posgrado (GPQA-Diamond).
- Evaluacion con multiples muestras (k=4 y k=8) y grading dual de respuestas.
- No se reporta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Evaluacion de tecnicas de compresion de razonamiento: el adaptador sirve como referencia reproducible para comparar metodos de self-distillation frente a prompts de concision en tiempo de inferencia.
- Razonamiento matematico en produccion con presupuesto de tokens ajustado: al reducir alrededor del 24 % los tokens generados de media, permite servir consultas matematicas con menor coste por peticion en el modelo base Qwen3-30B-A3B.
- Sistemas de tutoring o resolucion de problemas STEM: el adaptador mantiene precision en MATH-500 (95,15 %) y GPQA-Diamond (62,12 %) con explicaciones mas breves, adecuado para interfaces donde la verbosidad penaliza la experiencia.
- Investigacion en destilacion on-policy: la receta (LoRA r=16, reverse-KL, refresco del profesor cada 50 pasos) es replicable sobre otros modelos MoE con el mismo pipeline (`miles` + SGLang).
- Benchmarking interno de modelos de razonamiento: util como punto de comparacion intermedio entre el modelo base y variantes con prompts concisos (`r3_pct70_keep`).
- Despliegue ligero sobre el modelo base: al ser un adaptador PEFT de bajo rango, puede cargarse sobre una instancia existente de Qwen3-30B-A3B sin duplicar los pesos completos.

## Benchmarks y rendimiento

| Benchmark | Base (Acc / Len) | Prompt conciso (`r3_pct70_keep`) | CRISP LoRA s99 | Delta Acc vs Base | Reduccion vs Base |
|---|---:|---:|---:|---:|---:|
| MATH-500 (k=4) | 96,45 % / 4.220 | 96,15 % / 2.284 (45,9 % red.) | 95,15 % / 3.079 | -1,30 pp | 27,0 % |
| AIME 2024 (k=8) | 79,58 % / 13.016 | 77,92 % / 9.363 (28,1 % red.) | 77,50 % / 10.219 | -2,08 pp | 21,5 % |
| AIME 2025 (k=8) | 70,83 % / 16.123 | 66,67 % / 12.352 (23,4 % red.) | 71,67 % / 13.248 | +0,84 pp | 17,8 % |
| GPQA-Diamond (k=4) | 60,23 % / 5.938 | 60,35 % / 3.731 (37,2 % red.) | 62,12 % / 4.171 | +1,89 pp | 29,8 % |
| Media de los 4 conjuntos | - | -1,5 pp / 33,6 % red. | -0,2 pp / 24,0 % red. | -0,2 pp | 24,0 % |

Ademas, el autor reporta que el adaptador supera en +5,00 pp al prompt profesor equivalente en AIME 2025. No se publican resultados de benchmarks adicionales (por ejemplo MMLU o HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: no disponible de forma aislada; el adaptador PEFT anade una sobrecarga minima sobre el modelo base.
- Modelo base Qwen3-30B-A3B: no se proporcionan cifras de VRAM en la informacion disponible. Como referencia general para un MoE de 30B en bf16 se requiere aproximadamente 60 GB de pesos, y en cuantizacion de 4 bits alrededor de 16-18 GB, aunque estos valores no estan confirmados en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende de la cuantizacion elegida para el modelo base.
- Opciones de despliegue: el adaptador se carga con la libreria PEFT sobre Qwen3-30B-A3B; el entrenamiento se realizo con `miles` y SGLang. No se especifican soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la reduccion de tokens del 24 % sugiere una mejora proporcional en coste de generacion, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-30B-A3B-LoRA (adaptador) | LoRA sobre 30B MoE (~3B activos) | No disponible | Media 4 sets: -0,2 pp / 24,0 % red. | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-30B-A3B (base) | 30B MoE (~3B activos) | No disponible | MATH-500 96,45 %; AIME 2025 70,83 %; GPQA-D 60,23 % | Apache 2.0 | Hugging Face |
| Prompt conciso `r3_pct70_keep` sobre el base | 30B MoE (~3B activos) | No disponible | Media 4 sets: -1,5 pp / 33,6 % red. | Apache 2.0 | No es un modelo, es un prompt |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no se garantiza rendimiento en otros idiomas.
- El adaptador degrada ligeramente la precision en MATH-500 (-1,30 pp) y AIME 2024 (-2,08 pp); la mejora en AIME 2025 y GPQA-Diamond no es uniforme.
- Depende completamente del modelo base Qwen/Qwen3-30B-A3B; no es un modelo autonomo y requiere cargar los pesos base.
- Entrenado solo con enunciados de DAPO-Math-17k, por lo que su dominio esta acotado a matematicas y razonamiento STEM; no se reporta generalizacion a otras tareas.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o que el adaptador es de muy bajo rango; conviene verificar la integridad de los ficheros antes de usarlo en produccion.
- No se proporcionan datos de contexto maximo, cuantizacion ni latencia, lo que limita la planificacion de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/pb09204048/CRISP-Qwen3-30B-A3B-LoRA
- Paper CRISP: https://arxiv.org/abs/2603.05433
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
