# sanlux/Muse-Glimmer-1.5-30B-STQ-3.00bpw-Basalt

## Resumen

Muse-Glimmer-1.5-30B-STQ-3.00bpw-Basalt es un paquete de cuantizacion en formato `.basalt` del modelo multimodal denso Muse Glimmer 1.5 de 30.000 millones de parametros, publicado por el usuario sanlux como espejo verificado del trabajo de cuantizacion de florian862-art. El paquete empaqueta el modelo base de Meta Superintelligence Labs en un unico fichero de 13,86 GiB con codificacion trellis estructurada (STQ `PAIR1`) sobre teselas rotadas por Hadamard, pensado para ejecutarse en una sola GPU de 16 GB mediante el motor Basalt sobre NVIDIA Blackwell (sm_120).

El modelo original es denso (sin expertos MoE), acepta entradas de texto, imagen y video, declara una ventana de contexto de 1M tokens y soporta esfuerzo de razonamiento configurable por peticion. La relevancia de este paquete concreto radica en que reduce el peso de las proyecciones del transformer a una media ponderada de 3,09 bits por peso sin estadisticas de calibracion, mientras mantiene intactas (bit a bit) las emisiones NVFP4 de Meta para embeddings, cabeza de salida, normas, torre de vision ViT-G/14 y el drafter DFlash-2 de decodificacion especulativa.

El repositorio anade al espejo una comprobacion SHA-256 byte a byte del fichero original, una verificacion independiente de desubicacion (NMSE medio 0,021054 sobre 260 tensores STQ) y mediciones de servicio en una RTX 5070 Ti de 16 GB. La licencia es Apache 2.0. Se trata de un espejo no oficial, sin afiliacion ni respaldo de Meta, Basalt o sushi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas, 260 tensores de proyecciones) con torre de vision ViT-G/14; sin MoE |
| Parametros totales | 30.000 millones (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens declarados en la model card; la medicion de servicio se hizo con `--max-context 131072` |
| Tipos de cuantizacion | STQ `PAIR1` (trellis estructurado sobre teselas rotadas por Hadamard, 3,09 bpw de media ponderada en proyecciones densas); NVFP4 (`NVFP4_PLANES`) para embeddings, cabeza de salida, torre de vision y drafter; normas en BF16; este tier es el 3,00 bpw-Attn3,50 (niveles alternativos 3,50 / 2,50 / 2,00 bpw publicados por florian862-art) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete `.basalt` unico (13,86 GiB; 14.878.690.804 bytes); libreria `basalt`, requiere v0.11.0 o posterior (verificado con v0.12.0) |

## Arquitectura y entrenamiento

La model card describe Muse Glimmer 1.5 como un transformer denso de 30.000 millones de parametros y 52 capas que procesa entradas de texto, imagen y video. Al ser denso, todos los parametros participan en cada token, lo que obliga a cuantizar agresivamente para caber en 16 GB. Esta release combina dos esquemas de precision: las 260 proyecciones densas (atencion y MLP gate/up/down) se cuantizan a STQ `PAIR1`, una codificacion trellis estructurada con asignacion adaptativa de tasa de bits mixta sobre teselas rotadas por Hadamard, con 3,09 bpw de media ponderada y 9,06 GiB de peso; el resto de componentes (embeddings, cabeza de salida, normas, torre de vision y drafter) se toman de la release NVFP4 de Meta sin modificaciones y bit a bit, sumando 1,41 GiB, 1,61 GiB y 1,74 GiB respectivamente. La cuantizacion STQ se hace directamente desde los pesos BF16 originales, sin estadisticas de calibracion.

El paquete incluye el drafter DFlash-2 de Meta en NVFP4 (1,74 GiB), que solo se carga con `--spec > 0` y habilita decodificacion especulativa; las ediciones `-STQDrafter` de florian862-art sustituyen este por un drafter STQ de 0,87 GiB (aproximadamente 1,1 GiB menos de VRAM) a cambio de requerir Basalt compilado desde el codigo fuente (PR #5181). No se proporcionan en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre procesos de RLHF, DPO o alineamiento. Tampoco se detalla si la arquitectura emplea atencion lineal o alguna variante concreta de atencion; los unicos datos de atencion visibles son la tasa de bits especifica `Attn3.50` en el nombre del tier. Lo que si se menciona explicitamente como caracteristica del modelo base es el "esfuerzo de razonamiento configurable por peticion".

## Capacidades

- Generacion de texto con ventana de contexto declarada de 1M tokens, lo que permite conversaciones y documentos muy largos sin truncado en el modelo base (el motor exige que prompt + `max_tokens` no superen la ventana).
- Entrada multimodal: texto, imagen y video, gracias a la torre de vision ViT-G/14 incluida en NVFP4. El pipeline es `image-text-to-text`.
- Razonamiento configurable por peticion (per-request reasoning effort), que permite ajustar entre respuestas rapidas y cadenas de razonamiento mas extensas.
- Decodificacion especulativa mediante el drafter DFlash-2 (NVFP4) activable con `--spec > 0`, con tasas de aceptacion observadas del 19-23 % en conversacion real y del 21,8 % en mediciones de origen.
- Cuantizacion de cache KV en int8, recomendada incluso sobre Blackwell (`--kv int8`).
- Carga dinamica de la torre de vision (`--vision dynamic`), que fija la torre de vision en RAM de host y la mueve a GPU solo cuando se necesita.
- Almacenamiento optimizado para memoria: el paquete en 3,00 bpw permite caber en GPU de 16 GB; no hay informacion sobre tool calling, function calling, soporte de agentes, soporte multilingue o modo thinking mas alla de la referencia generica al razonamiento configurable.

## Casos de uso

- Asistente de chat largo en una sola GPU de 16 GB: con `--max-context 131072` y `--kv int8`, el paquete permite mantener conversaciones de mas de 100.000 tokens en tarjetas consumer Blackwell, un escenario inviable con el modelo BF16 completo, que necesita mucha mas memoria.
- Analisis de documentos muy extensos: el contexto declarado de 1M tokens del modelo base permite resumir o consultar libros, codigos y expedientes completos en una sola pasada, sin trocear y recomponer, siempre que se ajuste `--max-context` y `--fit-max-tokens` al presupuesto real de VRAM de la tarjeta.
- Procesamiento de capturas y video de baja densidad: la torre de vision ViT-G/14 permite tareas de descripcion de imagenes, extraccion de informacion de capturas y analisis de fotogramas en servidor de un solo usuario con `--vision dynamic`, cargando la torre solo cuando llega una peticion visual.
- Generacion de salida estructurada: la medicion de origen reporta 572,6 tok/s en salida estructurada con `--spec 16`, lo que hace atractivo el paquete para pipelines que generan JSON o esquemas validados en aplicaciones internas.
- Servidor de inferencia personal o de pequeno equipo: el arranque completo es de 7,1 segundos hasta pesos cargados en una RTX 5070 Ti, con un round trip de chat corto (56 tokens) de 0,73 s, adecuado para prototipos y asistentes locales de baja concurrencia.
- Investigacion sobre cuantizacion trellis y decodificacion especulativa: el repositorio aporta un script de verificacion (`verify_museglimmer_stq.py --require-full`) y metricas de NMSE y similitud coseno por capa, utiles para comparar esquemas de cuantizacion frente al checkpoint BF16.
- Evaluacion de trade-offs de calidad y memoria: los tiers alternativos (3,50, 2,50 y 2,00 bpw) del repositorio de florian862-art permiten desplegar segun el presupuesto de VRAM (16 GB, 12 GB) o priorizar calidad (KLD 0,0353 del tier 3,50 frente a 0,0638 del 3,00).

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| KLD frente a referencia BF16 | 0,0638 | Suite de calidad upstream, 417 conversaciones |
| Top-1 agreement | 92,43 % | Suite de calidad upstream |
| Ratio de perplejidad (PPL ratio) | 1,0689 | Suite de calidad upstream |
| NMSE medio de desubicacion STQ | 0,021054 | Verificacion independiente sobre 260 tensores STQ |
| NMSE maximo de desubicacion | 0,071408 | Tensor `blk.1.ffn_gate.weight` |
| Similitud coseno media | 0,989623 (min 0,965958) | Verificacion independiente |
| NMSE por proyeccion | Atencion 0,0122-0,0123; MLP gate 0,0346, up 0,0251, down 0,0211 | Verificacion independiente |

El tier comparable de 3,50 bpw reporta KLD 0,0353, aproximadamente la mitad que el tier 3,00 bpw, a cambio de mayor huella de memoria. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM en carga: 11,5 GiB en GPU mas 0,7 GiB en RAM (12,2 GiB totales) para el fichero de 13,86 GiB; el fichero tambien esta disponible en 7,1 s de carga.
- Rama `-STQDrafter` del repositorio de origen: reduce el drafter de 1,74 GiB a 0,87 GiB (aproximadamente 1,1 GiB menos de VRAM), pero requiere compilar Basalt desde el codigo fuente por la PR #5181.
- GPU medida: RTX 5070 Ti de 16 GB (Blackwell, sm_120) con Basalt 0.12.0; tras carga y un turno de chat quedan 1.837 MiB libres de 16.384 MiB con `--max-context 131072`, `--spec 16` y vision activada.
- GPU recomendadas: cualquier Blackwell de 16 GB como minimo; con 24 GB o un reparto en dos tarjetas se puede ir al tier 3,50 bpw, de mejor calidad (KLD 0,0353).
- Opcion de tarjetas de 12 GB: los tiers 2,50 y 2,00 bpw del repositorio de florian862-art estan pensados para esa clase.
- Motor de despliegue: Basalt v0.11.0 o superior (verificado con v0.12.0); no se menciona soporte para vLLM, llama.cpp ni Ollama en la informacion disponible.
- Decodificacion: 163-190 tok/s en conversacion real con `--spec 16` (aceptacion de borradores del 19-23 %); alrededor de 60 tok/s con `--spec 0`; 572,6 tok/s en salida estructurada; prefill de 2.419 tok/s con contexto de 16K (estos ultimos, mediciones de origen).
- Latencia de round trip: 0,73 s para un turno corto de 56 tokens.
- Carga de la torre de vision: fijada en RAM de host con `--vision dynamic` y movida a GPU solo quando es necesaria.
- Reserva de VRAM: se sugiere `--vram-reserve-mib 300`.
- No se han medido rendimientos con contextos largos ni con lotes paralelos en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-STQ-3.00bpw-Basalt (este) | 30B densos | 1M declarados; servicio a 131.072 | `.basalt` (STQ 3,00 bpw + NVFP4) | Apache 2.0 | KLD 0,0638; cabe en 16 GB; requiere Basalt |
| Muse-Glimmer-1.5-30B-STQ-3.50bpw (florian862-art) | 30B densos | 1M | `.basalt` (STQ 3,50 bpw) | Apache 2.0 | KLD 0,0353; orientado a 24 GB o dos tarjetas |
| Muse-Glimmer-1.5-30B-STQ-2.00/2.50bpw (florian862-art) | 30B densos | 1M | `.basalt` (STQ) | Apache 2.0 | Tiers para tarjetas de 12 GB; calidad inferior |
| Muse-Glimmer-1.5-30B BF16 (meta-models) | 30B densos | 1M | Safetensors BF16 | Apache 2.0 | Referencia de calidad; no cabe en 16 GB |
| Muse-Glimmer-1.5-30B-STQ-Basalt con `-STQDrafter` | 30B densos | 1M | `.basalt` (STQ + drafter STQ) | Apache 2.0 | Drafter de 0,87 GiB en lugar de 1,74 GiB; requiere Basalt compilado de fuente |

Los demas modelos de la categoria (30B densos multimodales cuantizados para 16 GB) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es un espejo no oficial: la cuantizacion, la suite de calidad y las cifras de velocidad de origen son de florian862-art; sanlux solo anade la verificacion SHA-256, la verificacion de desubicacion y las mediciones en RTX 5070 Ti. No esta afiliado ni respaldado por Meta, Basalt ni sushi.
- Al ser un modelo denso, no hay expertos MoE que puedan descargarse a RAM; la cuantizacion es la unica via para caber en 16 GB. En 16 GB no hay margen para priorizar calidad: el tier 3,00 bpw es un equilibrio, no el referente de calidad.
- Con `--max-context 131072`, `--spec 16` y vision activada, solo quedan unos 1,8 GiB libres tras la carga, que es todo el presupuesto para crecimiento de KV y borradores; contextos largos o lotes paralelos pueden agotar ese margen.
- El motor nunca trunca: si prompt mas `max_tokens` supera la ventana de contexto devuelve error; hay que usar `--fit-max-tokens` o reducir `max_tokens` en conversaciones largas.
- Las mediciones de velocidad se hicieron en una sola maquina, con peticiones de una en una y conversacion ordinaria; no se midieron contextos largos ni lotes paralelos.
- La cuantizacion introduce degradacion de calidad medible (KLD 0,0638, PPL ratio 1,0689); no es una replica exacta del BF16, y los efectos concretos sobre alucinacion, sesgos o calidad por tarea no se analizan en la informacion disponible.
- La model card no detalla idiomas soportados ni eval de sesgos.
- Requiere hardware Blackwell (sm_120) y Basalt v0.11.0 o posterior; no hay soporte documentado para otros motores ni para GPU no Blackwell.
- No se indican restricciones adicionales de licencia aparte de Apache 2.0, pero al ser un espejo no oficial la cadena de responsabilidad y el soporte recaen en los autores, no en Meta.
- La edicion con drafter STQ necesita Basalt compilado desde `main` (PR #5181), lo que complica el despliegue frente a la version estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sanlux/Muse-Glimmer-1.5-30B-STQ-3.00bpw-Basalt
- Repositorio de cuantizacion original de florian862-art: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor Basalt (jesdga95): https://github.com/jesdga95/basalt
- Pull request del drafter STQ (PR #5181): https://github.com/jesdga95/basalt/pull/5181
- Formato de cuantizacion sushi (beamivalice, MIT): https://github.com/beamivalice/sushi
- Licencia: https://huggingface.co/sanlux/Muse-Glimmer-1.5-30B-STQ-3.00bpw-Basalt/blob/main/LICENSE
