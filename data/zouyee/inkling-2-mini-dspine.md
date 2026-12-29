# zouyee/Inkling-2-Mini-DSpine

## Resumen
Inkling-2-Mini-DSpine es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por el usuario zouyee y disenado para acelerar la inferencia de thinkingmachines/Inkling-2-Mini en Apple Silicon mediante MLX. El modelo no genera respuestas finales por si mismo: su funcion es proponer bloques de tokens candidatos que el modelo objetivo valida en paralelo, reduciendo el coste por token generado.

La arquitectura combina una espina dorsal (backbone) de 5 capas causales GQA con 490.402.304 parametros totales, un puente de codigos de 512 entradas con rango 256, top-k de cabeza de 16 y tamano de bloque 8. Se distribuye como pesos safetensors en formato MLX dentro de un repositorio de 3,9 GB, bajo licencia Apache 2.0.

Su relevancia actual radica en que implementa el contrato de checkpoints de Tencent DSpine (dspine_mlx / sglang_dspine) con soporte Metal nativo (is_dspine=1), lo que permite integrarlo en pipelines de decodificacion especulativa por bloques en equipos con memoria unificada. El modelo se publico el 26 de diciembre de 2026 y no cuenta con descargas ni valoraciones destacadas en el Hub (85 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo draft model con decodificacion especulativa por bloques paralelos adyacentes (DSpine); backbone de 5 capas GQA + puente de codigos |
| Parametros totales | 490.402.304 (~490 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

Detalles arquitectonicos adicionales presentes en la model card:
- Modelo objetivo: thinkingmachines/Inkling-2-Mini, con target_layer_ids = [5, 23, 41, 48].
- Backbone borrador: 5 capas causales GQA con H=2304, I=6912, nh=32, nkv=8, hd=128.
- Puente de codigos: code_size=512, rank=256, head_topk=16, block_size=8.

## Arquitectura y entrenamiento
El modelo es un borrador de decodificacion especulativa basado en la arquitectura DSpine (arXiv:2609.36173), que propone bloques paralelos con causalidad adyacente: en lugar de predecir un token cada vez, el borrador genera un bloque de tokens candidatos de tamano 8 que el modelo objetivo verifica en paralelo. La espina dorsal consta de 5 capas causales con atencion GQA (32 cabezas de consulta y 8 de clave/valor, dimension 128, oculta 2304, intermedia 6912) y se conecta al modelo objetivo mediante un puente de codigos de 512 entradas con rango 256 y top-k de cabeza 16, alineado con cuatro capas del objetivo (5, 23, 41 y 48).

El entrenamiento se realizo con un 100 % de autogeneraciones on-policy sobre la plantilla de chat y una destilacion en dos pasadas: la primera pasada aplica entropia cruzada causal paralela y la segunda realiza un refinado con teacher forcing exacto del emisor, con entropia cruzada de ultima escritura. No se indica el numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El runtime de destilacion e inferencia en Metal es dmlx (github.com/zouyee/dmlx), con soporte nativo is_dspine=1, y el checkpoint es compatible con el contrato de Tencent DSpine (dspine_mlx / sglang_dspine).

## Capacidades
- Decodificacion especulativa por bloques paralelos: genera candidatos de bloque (block_size=8) para que el modelo objetivo thinkingmachines/Inkling-2-Mini los verifique y acepte.
- Aceleracion de inferencia en Apple Silicon mediante MLX y Metal nativo (is_dspine=1).
- Integracion con el contrato de checkpoints DSpine (dspine_mlx y sglang_dspine).
- Uso de caracteristicas intermedias de cuatro capas del modelo objetivo (5, 23, 41, 48) mediante el puente de codigos.
- Compatibilidad con la plantilla de chat del modelo objetivo durante el entrenamiento on-policy.
- No es un modelo generativo autonomo: no se documentan capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingueismo propias.

## Casos de uso
- Aceleracion de inferencia local en Mac: el modelo actua como borrador en un pipeline de decodificacion especulativa junto a Inkling-2-Mini, reduciendo la latencia por token en equipos con memoria unificada de Apple Silicon gracias a su soporte Metal nativo.
- Servicios de chat con presupuesto de latencia estricto: el borrador de 490 M parametros propone bloques de 8 tokens que el objetivo verifica, permitiendo aumentar el throughput de una API de generacion de texto sin cambiar el modelo de calidad.
- Despliegue en servidores con sglang_dspine: al respetar el contrato de checkpoints DSpine, el modelo puede cargarse en entornos servidos con dspine_mlx o sglang_dspine para paralelizar la generacion de tokens.
- Entornos de investigacion sobre decodificacion especulativa: sirve como referencia reproducible para estudiar el impacto de diferentes configuraciones de bloques, top-k de cabeza y seleccion de capas objetivo (target_layer_ids).
- Desarrollo de aplicaciones de escritorio en Mac: integracion en runtimes basados en MLX (biblioteca mlx) para asistentes locales que requieren respuesta de baja latencia sin GPU dedicada.
- Evaluacion comparativa de tecnicas de draft modeling: permite medir emparejamientos entre el borrador DSpine y el objetivo Inkling-2-Mini, observando tasas de aceptacion de bloques y ganancias de velocidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. El repo ocupa 3,9 GB; con 490 M parametros, una carga en precision completa rondaria 1 GB en pesos (2 bytes/parametro) mas estado de KV y overhead, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no se especifican GPU NVIDIA. El modelo esta orientado a Apple Silicon con MLX y Metal nativo (is_dspine=1).
- Cabe en GPU de consumo: si, en principio por tamano (490 M parametros), aunque la ruta soportada es Apple Silicon via MLX; no hay informacion sobre compatibilidad con CUDA ni con GPU consumer NVIDIA.
- Opciones de despliegue: biblioteca mlx, runtime dmlx (github.com/zouyee/dmlx) y el contrato DSpine de Tencent (dspine_mlx / sglang_dspine). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables del mismo tipo (borradores de decodificacion especulativa para Apple Silicon o DSpine) ni sus metricas.

## Limitaciones y advertencias
- No es un modelo autonomo: no produce respuestas finales de calidad por si mismo; requiere thinkingmachines/Inkling-2-Mini como modelo objetivo y el framework dmlx o un servidor compatible con DSpine.
- Dependencia de hardware: la implementacion principal esta ligada a MLX y Metal, por lo que su uso en entornos CUDA/NVIDIA no esta documentado ni garantizado.
- Sin datos de rendimiento: no se publican tasas de aceptacion de tokens, speedups ni benchmarks; el impacto real en latencia debe medirse por el usuario.
- Contexto e idiomas: la longitud de contexto soportada y los idiomas no estan documentados, por lo que no se puede asumir una ventana concreta.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, pero es obligatorio conservar el aviso de derechos de autor y la obtencion de atribucion a la pipeline dmlx y al paper de DSpine (arXiv:2609.36173).
- Adopcion muy baja: 85 descargas y 0 likes; la validacion por parte de la comunidad es practicamente inexistente.
- Riesgo de incompatibilidad entre versiones: al depender del contrato de checkpoints DSpine y de la version de MLX/Metal, pueden aparecer roturas de compatibilidad con futuras actualizaciones del runtime.
- No se documenta soporte de tool calling, agentes, vision ni multilingueismo; estas capacidades recaerian en el modelo objetivo, no en el borrador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zouyee/Inkling-2-Mini-DSpine
- Repositorio dmlx (pipeline de destilacion y runtime Metal): https://github.com/zouyee/dmlx
- Paper DSpine: https://arxiv.org/abs/2609.36173
- Modelo base: thinkingmachines/Inkling-2-Mini
