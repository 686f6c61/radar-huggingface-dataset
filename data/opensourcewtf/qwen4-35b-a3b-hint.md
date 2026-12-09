# OpensourceWTF/Qwen4-35B-A3B-HINT

## Resumen

Qwen4-35B-A3B-HINT es un repositorio de cuantizacion publicado por el usuario OpensourceWTF que contiene dos packs cuantizados del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35B parametros totales y 3B parametros activos por token, segun se deduce de la nomenclatura A3B. Los packs estan disenados especificamente para las unidades matriciales int8 (NAX) de las GPUs de Apple de clase M5.

La innovacion principal es el formato HINT8 (Hadamard-rotated int8): el cuantizador rota cada bloque de 256 pesos mediante una transformada de Hadamard de 256 puntos y almacena codigos int8 con una escala f32 por bloque. Se ofrecen dos variantes: hint4 (tronco en HINT8 con expertos enrutados a 4 bits, 63,4 GB en disco) y hint8 (todos los tensores cuantizados en HINT8, 78,8 GB). Ambos packs conservan el resto de tensores como en la release original, incluida una tabla n-gram de embeddings por capa de 41 GiB en BF16, que es la mayor parte de cada pack.

El modelo es relevante para desarrolladores que trabajan en inferencia local sobre hardware Apple Silicon de ultima generacion, ya que permite servir un MoE de 35B con perdida de calidad medida y controlada (KLD medio de 0,0399 frente a BF16 en hint4 y 0,0246 en hint8) y velocidades de prefill de aproximadamente 19.000 tokens por segundo en un M5 Ultra. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) |
| Parametros totales | 35B |
| Parametros activos | 3B (por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT8 (int8 con rotacion de Hadamard), expertos enrutados a 4 bits en hint4; HINT8 uniforme en hint8; BF16 para la tabla n-gram de embeddings por capa (41 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Packs MLX (formato propio de mlx-serve con bloques `hint8_quant` / `hint4l_quant` en `config.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. La model card del pack no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO; esa informacion corresponderia a la model card del modelo base Qwen/Qwen4-35B-A3B, no incluida en la informacion proporcionada.

La innovacion tecnica de estos packs es el esquema de cuantizacion HINT8: cada bloque de 256 pesos se rota con una transformada de Hadamard de 256 puntos antes de cuantizar a int8, almacenando una unica escala f32 por bloque. En la variante hint4, el tronco usa HINT8 y solo los expertos enrutados se cuantizan a 4 bits, lo que reduce el tamano a 63,4 GB con una perdida de calidad moderada. Los packs se sirven mediante el plugin `qwen4_hint8` de CommunityServe sobre mlx-serve, que ademas cuantiza el drafter DFlash2 a 4 bits en carga para decodificacion especulativa; sin drafter, el plugin usa la cabeza MTP incluida en el pack. Los kernels int8 utilizados son TurboNAX.

## Capacidades

- Generacion de texto: el plugin que sirve estos packs acepta unicamente entrada de texto; no se documentan capacidades multimodales en la informacion disponible.
- Razonamiento y codigo: heredadas del modelo base Qwen4-35B-A3B, aunque la model card del pack no las detalla explicitamente.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no se especifican.
- Decodificacion especulativa: soportada mediante el drafter DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) o, en su defecto, mediante la cabeza MTP del propio pack.
- Inferencia local en Apple Silicon: optimizada para las unidades NAX int8 de GPUs de clase M5.

## Casos de uso

- Inferencia local en Macs de gama alta: servir un MoE de 35B en un M5 Ultra con 512 GB, aprovechando los kernels int8 NAX y el prefill de aproximadamente 19.000 tok/s para cargas interactivas sin depender de la nube.
- Despliegue en estaciones de trabajo Apple Silicon para desarrollo: usar hint4 (63,4 GB) como pack por defecto en equipos con memoria unificada suficiente, con una perdida de calidad medida de KLD 0,0399 frente a BF16.
- Escenarios que priorizan fidelidad sobre tamano: emplear hint8 (78,8 GB) cuando se requiera mayor acuerdo con el modelo BF16 (93,70 % de mismo token top-1) a cambio de mayor huella en disco y memoria.
- Evaluacion de tecnicas de cuantizacion: los packs incluyen metricas reproducibles (KLD medio, coincidencia top-1, velocidad de prefill) utiles para comparar esquemas de cuantizacion int8 con rotacion de Hadamard frente a alternativas.
- Prototipado de servidores de inferencia: integrar el plugin `qwen4_hint8` sobre mlx-serve para validar pipelines de decodificacion especulativa con drafter DFlash2 o cabeza MTP.
- Investigacion sobre decodificacion especulativa: medir el impacto del drafter DFlash2 cuantizado a 4 bits en carga sobre el throughput de un MoE grande en hardware Apple.

## Benchmarks y rendimiento

| Metrica | hint4 | hint8 |
|---|---:|---:|
| KLD medio frente a BF16 ± SE | 0,039902 ± 0,000900 | 0,024627 ± 0,000593 (build anterior del plugin) |
| Mismo token top-1 ± SE | 92,08 ± 0,13 % | 93,70 ± 0,11 % |
| Prefill, celda estandar de 17,7K tokens (tok/s) | 19.243 | 19.488 |
| Tamano en disco | 63,4 GB | 78,8 GB |

Mediciones realizadas en un M5 Ultra con 512 GB, con el plugin sobre mlx-serve estandar y el drafter DFlash2 activado. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los packs ocupan 63,4 GB (hint4) y 78,8 GB (hint8) en disco; se requiere memoria unificada suficiente para cargar el pack completo mas el drafter, por lo que un equipo de 512 GB como el M5 Ultra medido deja margen amplio.
- GPU recomendadas: GPUs de Apple de clase M5 con unidades matriciales int8 (NAX); las mediciones se hicieron en M5 Ultra. No se documenta soporte para GPUs NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Consumer GPU: no se documenta compatibilidad con GPUs de consumo tipo RTX; el formato esta orientado a Apple Silicon.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (en revision); kernels TurboNAX; drafter DFlash2 opcional.
- Latencia y throughput: prefill de 19.243 tok/s (hint4) y 19.488 tok/s (hint8) en celda de 17,7K tokens sobre M5 Ultra; no se documenta throughput de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT (hint4/hint8) | 35B totales, 3B activos | no disponible | HINT8 / int4 en expertos | Apache 2.0 | Hugging Face (subiendo) |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales, 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | 4 bits en carga | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para establecer comparaciones de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El plugin `qwen4_hint8` esta en revision en CommunityServe; la model card indica que el enlace se publicara mas adelante, por lo que el soporte de servido puede no estar disponible de forma estable.
- Ambos packs estan en estado "uploading" en el momento de la publicacion; las ramas hint4 y hint8 pueden no estar completas.
- Solo se soporta entrada de texto; no se documentan capacidades de vision, audio ni multimodalidad.
- La perdida de calidad frente a BF16 es medible: 92,08 % de coincidencia top-1 en hint4 y 93,70 % en hint8, con KLD medio de 0,0399 y 0,0246 respectivamente; hint8 se midio con un build anterior del plugin.
- La tabla n-gram de embeddings por capa de 41 GiB permanece en BF16 y domina el tamano del pack, lo que limita la reduccion efectiva de huella.
- Dependencia de hardware especifico: las unidades NAX int8 de GPUs Apple de clase M5; no se documenta funcionamiento en otras plataformas.
- No se especifican idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card; aplicable el comportamiento del modelo base, no documentado aqui.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue depende de componentes de terceros (mlx-serve, plugin en revision, TurboNAX, DFlash2) cuyas condiciones deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
- Kernels int8 TurboNAX: https://github.com/davidtai/turbonax
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Rama hint4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT/tree/hint4
- Rama hint8: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT/tree/hint8
