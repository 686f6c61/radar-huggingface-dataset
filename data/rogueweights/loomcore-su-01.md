# RogueWeights/LoomCore-SU-01

## Resumen

LoomCore-SU-01 es un derivado experimental del modelo Simplified-Reasoning/SU-01, publicado por RogueWeights bajo licencia Apache-2.0. No es un modelo generativo standard, sino un "core" extraido quirurgicamente del modelo base: se han eliminado los 6.144 expertos de las 48 capas (`48L x 128E`) del modelo `qwen3_moe` original, conservando unicamente el sustrato de atencion y los tensores necesarios para el analisis de modularidad, lo que deja un repo de 1,64 GB en cuantizacion Q8 (919 tensores) frente a los 32,5 GB del modelo completo (una reduccion de 19,8 veces).

Su proposito principal es la investigacion en interpretabilidad mecanica y modularidad de arquitecturas MoE sin datos de entrenamiento adicionales ("zero-data scry modularity"), donde el autor reporta un indice Q = 0,7704 y un 90,73% de ortogonalidad media entre expertos. Se distribuye en formato MLX (Apple Silicon) y se carga en 0,30 segundos en mode `strict=True`, con una velocidad de 104 tok/s en el runtime `loom serve` con 1,64 GB de RAM MLX.

Es relevante ahora como ejemplo emergente de una tendencia de modelos "core" o "extracted" que separan el conocimiento experto del esqueleto del modelo, y por su enfoque en comunity detection a profundidad completa (24 comunidades ciegas, una de ellas Bio/Pharma que cruza 47 de las 48 capas). Su uso practico esta restringido a investigacion y experimentacion, no a generacion de texto fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (transformer MoE), con los 6.144 expertos (48L x 128E) eliminados; solo queda el sustrato de atencion y tensores residuales |
| Parametros totales | no disponible (peso en disco 1,64 GB en Q8; 919 tensores) |
| Parametros activos | no disponible (expertos eliminados; la generacion fluida requiere `k>=1.536` glue o docking) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (libreria mlx; 919 tensores) |

## Arquitectura y entrenamiento

LoomCore-SU-01 hereda la arquitectura MoE del modelo base `Simplified-Reasoning/SU-01` (`qwen3_moe`), que contaba con 48 capas y 128 expertos por capa (6.144 expertos totales). RogueWeights ha eliminado esos 6.144 expertos, dejando un "core" que conserva el backbone de atencion y los tensores de anclaje, pero sin capacidad generativa autonoma: el autor documenta que la generacion con 0 expertos es no fluida (PPL > 10^7), que se reduce 55 veces al anadir una "static base-glue" de k=768, y que para una generacion fluida son necesarias las capas densas L00..L03 mas glue de k>=1.536, o bien acoplar un modelo Host mas una "Plato's Key" en L04.

El metodo de extraccion es lo que el autor llama "scry" (analisis estructural del modelo), con el que calcula comunidades de expertos a profundidad completa: 24 comunidades ciegas, con un indice de modularidad Q = 0,7704 y ortogonalidad media de 0,9073. Una de esas comunidades (Bio/Pharma, C06) abarca 47 de las 48 capas y supera al control aleatorio disjunto en -1,51 de NLL. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO; tampoco se documenta el proceso de cuantizacion Q8 mas alla de indicar que el derivado proviene de `mlx-community/SU-01-8bit`.

## Capacidades

- Extraccion y analisis de modularidad de expertos MoE (comunidades ciegas a profundidad completa).
- Experimentacion con "cartuchos" `qwen3_moe` sobre el formato `loom serve`.
- Docking cross-family en L04 (acoplar Host + Plato's Key para recuperar generacion fluida).
- Evaluacion de modularidad zero-data (Q = 0,7704; orthogonality mean = 0,9073) sobre arquitecturas MoE.
- Generacion de texto NO es una capacidad nativa: requiere capas densas L00..L03 + glue k>=1.536 o docking con Host.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingues.
- Carga rapida (0,30 s en strict=True) y ejecucion ligera (104 tok/s, 1,64 GB de RAM MLX bare).

## Casos de uso

- Investigacion en interpretabilidad mecanica: analizar las 24 comunidades ciegas detectadas (Q = 0,7704) para estudiar como se organizan los expertos de un MoE por especialidad tematica (p. ej. Bio/Pharma C06). Es el uso principal declarado en la model card.
- Estudio de modularidad zero-data en arquitecturas MoE: comparar el core extraido contra otros modelos MoE (qwen3_moe, etc.) usando la metrica Q y la ortogonalidad media para clasificar la "modularidad" intrinseca de cada backbone.
- Reproduccion del paper "The Hidden Operating System Inside Large Language Models" (DOI: 10.5281/zenodo.25676413): los tensores permiten reconstruir el protocolo experimental descrito, incluido el control aleatorio disjunto de -1,51 NLL.
- Experimentos rapidos con cartuchos qwen3_moe: gracias a los 1,64 GB y 0,30 s de carga, sirve como banco de pruebas barato para prototipar mecanismos de glue y docking en Apple Silicon con MLX.
- Docking cross-family en L04: acoplar un modelo Host externo con su Plato's Key para habilitar generacion controlada y estudiar la transferencia de conocimiento entre familias de modelos.
- Desarrollo de herramientas en torno a los repos `rogueweights/scry` y `rogueweights/loom`: validacion de pipelines de extraccion, cuantizacion Q8 y servido (`loom serve`).
- Formacion/divulgacion tecnica: demostrar de forma tangible que es un core de expertos MoE eliminado (6.144 expertos suprimidos) y como afecta al funcionamiento del modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Zero-data scry modularity (Q) | 0,7704 |
| Mean orthogonality | 0,9073 |
| Comunidades ciegas detectadas | 24 |
| Bio/Pharma C06 cobertura | 47/48 capas |
| Bio/Pharma C06 vs control aleatorio disjunto | -1,51 NLL |
| PPL con 0 expertos | > 10^7 |
| PPL con k=768 static base-glue | 55x mejor que 0 expertos |
| Tiempo de carga (strict=True) | 0,30 s |
| Velocidad (loom serve, bare) | 104 tok/s (1,64 GB MLX RAM) |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se ofrecen comparaciones cuantitativas frente a modelos similares mas alla de la referencia al 19,8x de reduccion respecto a los 32,5 GB del modelo base.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,64 GB en Q8 sobre MLX (RAM unificada en Apple Silicon); en GPU CUDA la conversion a otro runtime no esta documentada.
- Backend de inferencia: MLX (Apple Silicon, libreria `mlx`); el runtime asociado es `loom serve` sobre el directorio del core.
- GPU recomendadas: no disponible; el ecosistema es MLX, por lo que el objetivo natural son Apple Silicon (M-series). No se detallan modelos concretos (M1/M2/M3/M4) ni configuraciones de CUDA.
- Cabe en GPU consumer: si, en Apple Silicon consumer con 8 GB o mas de RAM unificada (1,64 GB de peso), siempre que se acepte el ecosistema MLX.
- Opciones de despliegue: `loom serve --core ./LoomCore-SU-01` y `hf download RogueWeights/LoomCore-SU-01`; no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros.
- Latencia y throughput: 104 tok/s en `loom serve` bare; carga de 0,30 s en strict=True. No hay datos de latencia con glue k>=1.536 ni con docking L04.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomCore-SU-01 | 1,64 GB en Q8 (expertos eliminados) | no disponible | Q = 0,7704, orth = 0,9073, 104 tok/s | Apache-2.0 | Hugging Face (RogueWeights/LoomCore-SU-01), MLX |
| Simplified-Reasoning/SU-01 (modelo base) | 32,5 GB (48L x 128E = 6.144 expertos) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| mlx-community/SU-01-8bit | no disponible | no disponible | no disponible | Apache-2.0 (derivada) | Hugging Face |
| Otros "core" extraidos de MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos de la misma categoria (cores MoE extraidos para interpretabilidad) no esta disponible en la informacion proporcionada. Frente a su modelo base, LoomCore-SU-01 es 19,8x mas pequeno y carece de capacidad generativa autonoma.

## Limitaciones y advertencias

- Generacion no fluida con 0 expertos (PPL > 10^7): el modelo no es un LM usable de forma directa; requiere capas densas L00..L03 + glue k>=1.536 o docking Host + Plato's Key en L04.
- Sin path denso ni shared FFN en ninguna de las 48 capas (`mlp_only_layers=[]`): esto agrava la limitacion anterior frente a otros MoE que conservan un FFN denso en la primera capa.
- Alcance acotado por el propio autor a investigacion de modularidad zero-data, experimentos de cartuchos qwen3_moe y docking cross-family en L04.
- No hay datos de sesgos, alucinacion, idiomas soportados ni contexto maximo.
- Licencia Apache-2.0 declarada, pero el derivado es independiente y no esta afiliado ni respaldado por Simplified-Reasoning; conviene revisar atribuciones al modelo base y a `mlx-community/SU-01-8bit`.
- Dependencia fuerte de MLX y del runtime propietario de RogueWeights (`loom serve`); no hay portabilidad documentada a vLLM, llama.cpp, TGI u Ollama.
- Repositorio recien creado (0 descargas, 0 likes), con poca validacion externa y sin pipeline declarado: riesgo de ser un artefacto experimental poco reproducible fuera de su ecosistema.
- Las cifras de Q y ortogonalidad son autoinformadas por el autor; no hay validacion independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RogueWeights/LoomCore-SU-01
- Repositorio `scry`: https://github.com/rogueweights/scry
- Repositorio `loom`: https://github.com/rogueweights/loom
- Sitio del autor: https://rogueweights.com/
- Paper #2: The Hidden Operating System Inside Large Language Models (DOI): https://doi.org/10.5281/zenodo.25676413
- Modelo base: Simplified-Reasoning/SU-01 (Apache-2.0) via mlx-community/SU-01-8bit (no se proporciona URL directa en la informacion disponible)
