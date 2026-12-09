# RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE

## Resumen

Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE es un adaptador LoRA (PEFT) desarrollado por Rhein Industries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. El adaptador está especializado en dos tareas concretas para doce lenguas europeas (checo, alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués, sueco y ucraniano): corrección gramatical (GEC) y traducción automática entre 66 pares de idiomas (132 direcciones).

La relevancia de esta ficha reside en su enfoque de colocación arquitectónica: el adaptador no entrena el modelo completo, sino que inserta módulos LoRA en atención QSA (10 capas), un experto compartido siempre activo (40 capas), el router MoE con learning rate reducido y una compuerta PLE (Product Key Memory / n-gram) en la capa 1. Mantiene congelados los 20.500 millones de parámetros de la tabla n-gram y las 30 capas Linear Gated DeltaNet, con un total de 50,87 millones de parámetros entrenables (97,02 MB).

El adaptador se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y librería PEFT, y está pensado para fusionarse (`merge_and_unload()`) y servirse con SGLang manteniendo compatibilidad con el serving PLE anclado al host. Los benchmarks declarados por el autor sitúan la corrección GEC en 0,7201 de F0.5 y la traducción en 62,50 chrF++ de media en los 66 pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B) con atención QSA, capas Linear Gated DeltaNet y memoria n-gram PLE; adaptador LoRA/PEFT sobre el base |
| Parametros totales | 35.000 millones (modelo base); 50.868.224 parámetros entrenables en el adaptador |
| Parametros activos | 3.000 millones por token (MoE del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo en entrenamiento; variante NVFP4 publicada por el autor; otras cuantizaciones no disponibles |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 lenguas europeas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0,1 GB |
| Tamano del adaptador | 97,02 MB (50,87 M parámetros entrenables) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | peft (>= 0.15) |
| Tareas | Corrección gramatical (GEC) y traducción automática multilingüe |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos. La colocación de componentes sigue el estudio empírico del autor sobre reactividad de colocación de componentes y PLE n-gram: LoRA completo en atención QSA (10 capas, learning rate 1,5e-4), LoRA en experto compartido siempre activo (40 capas, 1,5e-4), router MoE con learning rate bajo (2e-5) y una compuerta PLE más convolución dilatada en la capa 1 con learning rate suave (5e-5). Los 20.500 millones de parámetros de la tabla n-gram y las 30 capas Linear Gated DeltaNet permanecen congelados, lo que según el autor preserva el flujo léxico nativo (Stream 1 sube de 0,0448 a 0,0505) sin secuestrar los flujos Stream 0 (0,0006) y Stream 2 (0,0150).

El entrenamiento se realizó en BF16 puro (70,08 GB de backbone en GPU más 20,5B de tabla n-gram en CPU) sobre 38.400 ejemplos balanceados (1.200 pasos con batch de 32), usando la misma mezcla y semilla (42) que el adaptador EuroPolyglot-LoRA. Los datos provienen exclusivamente de los splits `train` públicos de EuroGEC-Real-12L v4.5 y EuroMT-Clean-12L v3.0, con licencias permisivas. El adaptador usa `modules_to_save` de PEFT para la compuerta PLE, la convolución y las compuertas del router MoE, y es compatible con `merge_and_unload()` para exportar un checkpoint autónomo servible en SGLang con PLE anclado al host.

## Capacidades

- Corrección gramatical y ortográfica en 12 lenguas europeas, con salida de texto corregido y modo JSON explicado (ediciones justificadas).
- Traducción automática directa entre 66 pares de idiomas (132 direcciones), incluyendo pares no ingleses X↔Y.
- Generación de texto general heredada del modelo base Qwen4-35B-A3B (el adaptador no elimina las capacidades del base, aunque el autor reporta una retención del 95,0 % en tareas generales).
- Razonamiento verificable, matemáticas, lógica y código Python/SQL medidos en el conjunto de retención del autor.
- Capacidad multilingüe restringida a las 12 lenguas declaradas; no se documentan otras.
- Modo de decodificación greedy con `enable_thinking=False` en las evaluaciones; no se documenta un modo thinking específico del adaptador.
- Compatibilidad con serving PLE anclado al host tras la fusión del adaptador.

## Casos de uso

- Corrección gramatical en producción editorial: el adaptador corrige textos en 12 lenguas con una tasa de sobreedición del 7,2 % en el conjunto de test, lo que lo hace adecuado para pipelines de revisión automática donde los falsos positivos son costosos.
- Localización de documentación técnica: traducción directa entre pares no ingleses (por ejemplo, de→fr o pl→cs) con 61,22 chrF++ en pares X↔Y, útil para equipos que trabajan sin pasar por el inglés.
- Atención al cliente multilingüe: normalización de mensajes de usuario en checo, griego, neerlandés o sueco antes de pasarlos a un sistema de clasificación o respuesta.
- Traducción de soporte en comercio electrónico: generación de descripciones de producto en las 12 lenguas con un único adaptador de 97 MB, reduciendo el coste de mantener modelos separados por idioma.
- Corrección con justificación (modo JSON explicado): el adaptador produce ediciones con explicación estructurada (F0.5 de 0,6977 en JSON explicado), útil en herramientas de aprendizaje de idiomas o revisión asistida donde el usuario necesita entender el cambio.
- Postprocesado de traducción automática: uso como corrector GEC sobre la salida de un motor de traducción previo, aprovechando la baja sobreedición en texto limpio (5,6 % en JSON).
- Investigación en colocación de adaptadores: el adaptador y su estudio asociado sirven como referencia reproducible para experimentos de colocación de LoRA en arquitecturas MoE con memoria n-gram.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre splits `test` públicos, decodificación greedy con `enable_thinking=False`:

| Modelo | Tamano adaptador | EuroGEC 12L F0.5 (OE) | JSON valido · F0.5 (OE) | EuroMT 66 pares chrF++ (X↔Y / EN↔X) | Retencion |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base congelado) | — | 0,4276 (37,2 %) | 73,3 % · 0,4910 (22,2 %) | 60,76 (59,85 / 65,49) | 72,5 % |
| EuroGEC-QSA (P0) | 7,38 MB | 0,6975 (8,9 %) | 91,7 % · 0,7382 (2,8 %) | 61,14 (60,04 / 66,88) | 97,5 % |
| **EuroPolyglot-QSA-Shared-PLE (P1)** | **97,02 MB** | **0,7201 (7,2 %)** | 93,3 % · 0,6977 (5,6 %) | **62,50 (61,22 / 69,21)** | 95,0 % |
| EuroPolyglot-LoRA (P2) | 41,19 MB | 0,7224 (6,7 %) | 95,0 % · 0,7106 (5,6 %) | 62,27 (61,21 / 67,85) | 95,0 % |

Métricas declaradas en el model-index del autor: Edit F0.5 de 0,7319, Clean Over-Edit Rate de 0,0611 y Explained JSON Corrected F0.5 de 0,708 sobre EuroGEC-Real-12L; chrF++ de 62,08 en 66 pares y 60,96 en pares directos no ingleses X↔Y sobre EuroMT-Clean-12L.

## Requisitos de hardware

- El adaptador en sí ocupa 97,02 MB, pero requiere cargar el modelo base Qwen4-35B-A3B completo: aproximadamente 70,08 GB en BF16 para el backbone de texto, más 20,5B de tabla n-gram residente en CPU.
- GPU recomendadas: el autor documenta entrenamiento en BF16 con 70,08 GB de backbone, lo que implica GPU de 80 GB (A100, H100) o configuraciones multi-GPU. Para serving, el autor publica una variante NVFP4 lista para RTX 5090 con 303–309 tok/s (MTP3) y sin error de cuantización.
- En GPU de consumo: la variante NVFP4 está pensada para RTX 5090; el adaptador BF16 completo no cabe en GPU de consumo de 24 GB sin cuantización adicional.
- Opciones de despliegue: PEFT (`PeftModel.from_pretrained`) para carga del adaptador, `merge_and_unload()` para exportar checkpoint autónomo, SGLang con PLE anclado al host, y la variante NVFP4 para serving en RTX 5090. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: 303–309 tok/s documentados para la variante NVFP4 en RTX 5090; no hay cifras publicadas para el adaptador BF16 en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GEC F0.5 | MT chrF++ 66 pares | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EuroPolyglot-QSA-Shared-PLE (este) | 35B totales / 3B activos + 50,87 M adaptador | no disponible | 0,7201 | 62,50 | Apache 2.0 | Hugging Face, 46 descargas |
| EuroPolyglot-LoRA (P2, mismo autor) | 35B / 3B + 41,19 M adaptador | no disponible | 0,7224 | 62,27 | Apache 2.0 | Hugging Face |
| EuroGEC-QSA (P0, mismo autor) | 35B / 3B + 7,38 M adaptador | no disponible | 0,6975 | 61,14 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | 0,4276 | 60,76 | Apache 2.0 | Hugging Face |

No se dispone de comparación con adaptadores GEC/MT de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El adaptador cubre solo 12 lenguas europeas; no se documenta rendimiento en otras lenguas ni en variantes dialectales.
- El modo de evaluación usa decodificación greedy con `enable_thinking=False`; el comportamiento con sampling o modo thinking no está documentado.
- La retención de capacidades generales baja al 95,0 % frente al 97,5 % del adaptador P0, lo que indica una pérdida leve de rendimiento general a cambio de mejor traducción.
- El adaptador requiere cargar el modelo base completo (35B) y una tabla n-gram de 20,5B en CPU, lo que implica requisitos de memoria considerables en producción.
- La variante BF16 no cabe en GPU de consumo; solo la variante NVFP4 en RTX 5090 está documentada para hardware de consumo.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento (EuroGEC-Real-12L, EuroMT-Clean-12L) deben verificarse por separado para cumplir sus propias condiciones.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un adaptador sobre un modelo generativo, hereda los riesgos del base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE
- Variante NVFP4 para RTX 5090: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Space del estudio: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Perfil del autor: https://huggingface.co/RheinIndustries
