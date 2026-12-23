# pb09204048/CRISP-Qwen3-8B-LoRA

## Resumen

CRISP-Qwen3-8B-LoRA es un adaptador LoRA sobre el modelo denso Qwen/Qwen3-8B, publicado por el usuario pb09204048. Implementa el metodo CRISP (Compressed Reasoning via Iterative Self-Policy Distillation), descrito en el paper arXiv:2603.05433, cuyo objetivo es reducir la longitud de las cadenas de razonamiento en tareas matematicas sin degradar la precision. El adaptador se entrena con destilacion on-policy de autopolitica con divergencia KL inversa, sin etiquetas de respuesta correcta.

La relevancia del modelo radica en que logra comprimir el razonamiento en torno a un 27,4 % de media en cuatro benchmarks de matematicas y ciencia (MATH-500, AIME 2024, AIME 2025 y GPQA-Diamond) con una perdida media de precision de solo 1,0 punto porcentual, y sin necesidad de inyectar una instruccion de concision en tiempo de inferencia. Con r=16 y alfa=32, el adaptador ocupa unos 0,1 GB, lo que lo hace muy ligero de distribuir y de aplicar sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (r=16, alfa=32) |
| Parametros totales | No disponible (adaptador LoRA sobre Qwen3-8B; el modelo base tiene 8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); incluye adapter_config.json, adapter_parametrization.json y training_state.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros. El entrenamiento emplea CRISP, un esquema de destilacion on-policy de autopolitica con divergencia KL inversa, implementado con `miles` y SGLang en configuracion LoRA colocada. No se utilizan etiquetas de respuesta correcta: el dataset es DAPO-Math-17k, empleando unicamente los enunciados de los problemas.

La configuracion LoRA es r=16, lora_alpha=32 y tasa de aprendizaje 5e-6, con checkpoint en el paso 49. El profesor se refresca periodicamente tomando una instantanea del adaptador cada M=50 pasos. La instruccion del profesor (`r3_pct70_keep`) pide resolver el problema matematico con un 70 % menos de tokens de lo habitual, eliminando elaboraciones innecesarias y pasos redundantes pero conservando todos los calculos de los que depende la respuesta. La evaluacion se realiza con temperatura 0,6, top_p=0,95, top_k=20 y un evaluador dual de matematicas basado en `Answer:` y `\boxed{}`.

## Capacidades

- Generacion de texto con razonamiento matematico comprimido: reduce la longitud de la cadena de razonamiento manteniendo la precision.
- Razonamiento de varios pasos en problemas de matematicas de competicion (AIME) y de nivel escolar avanzado (MATH-500).
- Razonamiento cientifico de opcion multiple (evaluado en GPQA-Diamond).
- Compresion de razonamiento sin prompt adicional en tiempo de inferencia.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de matematicas en produccion con coste de tokens reducido: el adaptador recorta entre un 21 % y un 34 % la longitud de las respuestas en los benchmarks evaluados, lo que abarata la inferencia en pipelines de resolucion de problemas matematicos.
- Sistemas de tutoria automatica: al generar soluciones mas concisas, el modelo produce explicaciones mas directas para estudiantes, utiles en plataformas de correccion o apoyo educativo.
- Generacion de soluciones en lotes para benchmarking interno: sirve como referencia para medir el impacto de tecnicas de compresion de razonamiento frente al modelo base Qwen3-8B.
- Investigacion en destilacion de politicas: el adaptador y su receta de entrenamiento (sin etiquetas, con refresco periodico del profesor) son un punto de partida reproducible para experimentos de self-distillation.
- Despliegue ligero sobre el modelo base: al ser un adaptador de 0,1 GB, puede cargarse dinamicamente sobre Qwen3-8B en entornos con varios adaptadores especializados.
- Filtrado de razonamiento en agentes: en tareas donde el presupuesto de tokens es critico, el adaptador permite obtener respuestas correctas con menos tokens que el modelo base.

## Benchmarks y rendimiento

| Benchmark | Base (Acc / Len) | Prompt conciso (`r3_pct70_keep`) | CRISP LoRA s49 | Delta acc vs base | Reduccion vs base |
|---|---:|---:|---:|---:|---:|
| MATH-500 (k=4) | 96,85 % / 4.852 | 95,85 % / 2.693 (44,5 % red.) | 96,90 % / 3.421 | +0,05 pp | 29,5 % |
| AIME 2024 (k=8) | 74,17 % / 14.428 | 74,17 % / 11.114 (23,0 % red.) | 75,42 % / 10.903 | +1,25 pp | 24,4 % |
| AIME 2025 (k=8) | 68,75 % / 17.092 | 63,33 % / 14.218 (16,8 % red.) | 65,42 % / 13.454 | -3,33 pp | 21,3 % |
| GPQA-Diamond (k=4) | 58,71 % / 7.378 | 57,70 % / 4.734 (35,8 % red.) | 56,57 % / 4.844 | -2,14 pp | 34,4 % |
| Media 4 conjuntos | - | -1,9 pp / 30,0 % red. | -1,0 pp / 27,4 % red. | -1,0 pp | 27,4 % |

Segun la model card, el adaptador supera al prompt de profesor equivalente (`r3_pct70_keep`) en +2,09 pp con 764 tokens menos en AIME 2025, +1,25 pp en AIME 2024, +1,05 pp en MATH-500 y +0,8 pp en la media de los cuatro conjuntos, todo con presupuesto de 30K y sin prompt en tiempo de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3-8B y de la cuantizacion empleada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Capacidad en GPU de consumo: no disponible; el adaptador en si ocupa 0,1 GB, pero requiere cargar el modelo base Qwen3-8B.
- Opciones de despliegue: no se documentan en la informacion disponible; al ser un adaptador PEFT, es compatible con el ecosistema de PEFT y con los frameworks que soportan Qwen3-8B.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-8B-LoRA | LoRA sobre 8B | No disponible | Media 4 conjuntos: -1,0 pp / 27,4 % red. | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B denso | No disponible | Referencia de la tabla | Apache 2.0 | Hugging Face |
| Prompt conciso `r3_pct70_keep` sobre Qwen3-8B | 8B denso | No disponible | Media 4 conjuntos: -1,9 pp / 30,0 % red. | Apache 2.0 | No aplica (es un prompt) |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- En AIME 2025 y GPQA-Diamond el adaptador pierde precision frente al modelo base (-3,33 pp y -2,14 pp respectivamente), por lo que la compresion no es gratuita en todas las tareas.
- El adaptador esta orientado a razonamiento matematico y cientifico; su comportamiento en tareas generales de generacion de texto no esta documentado.
- Solo se declara soporte de ingles.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- El entrenamiento no usa etiquetas de respuesta correcta, lo que puede introducir sesgos derivados de la politica del profesor.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pb09204048/CRISP-Qwen3-8B-LoRA
- Paper: https://arxiv.org/abs/2603.05433
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
