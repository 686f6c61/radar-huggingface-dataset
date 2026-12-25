# superbolt-labs/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la familia de cuantizaciones GGUF publicada por superbolt-labs sobre el checkpoint BF16 multimodal Muse-Glimmer-1.5-30B de meta-models. El modelo es un transformer multimodal denso de aproximadamente 29,6B de parametros (27.854.794.240 segun los metadatos del Hub) que procesa texto e imagen, con un proyector de vision ViT-G/14 de 50 capas y un borrador especulativo DFlash-2 de 5 capas. La ventana de contexto configurada alcanza 1.048.576 tokens, aunque 39 de sus 52 bloques de texto usan atencion de ventana deslizante de 2.048 tokens.

La relevancia de esta publicacion radica en su metodologia de cuantizacion verificada: el autor evaluo doce cuantizaciones de texto y once superaron el umbral de liberacion de 0,20 nats de divergencia KL media, con mediciones publicadas de KLD en cinco dominios, coincidencia top-1, perplejidad y velocidad de prefill y decode. Las cuantizaciones van de 28,75 GiB en Q8_0 a 11,76 GiB en IQ2_XS, lo que permite desplegar un modelo multimodal de 30B en GPUs de consumo con perdidas controladas y documentadas.

El repositorio ocupa 208,5 GB y contiene checkpoints en formato GGUF compatibles con llama.cpp, con licencia Apache 2.0. A fecha de creacion de esta ficha acumula 31.695 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (52 bloques de texto: 13 de atencion completa y 39 de atencion de ventana deslizante), con proyector de vision ViT-G/14 de 50 capas y borrador especulativo DFlash-2 |
| Parametros totales | Aproximadamente 29,6B (27.854.794.240 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens configurados; ventana deslizante de 2.048 tokens en 39 de los 52 bloques |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M, IQ2_S e IQ2_XS (la variante IQ2_XXS se retiro por superar el umbral KLD de 0,20 nats) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

Otras especificaciones de arquitectura: anchura oculta de 6.656, 32 cabezas de consulta, 2 cabezas KV y dimension de cabeza 128. El borrador DFlash-2 tiene 5 capas y genera 15 propuestas para decodificacion especulativa. El proyector de vision emplea cuantizacion mixta INT4/Q8 y, junto con el borrador, suma 3,30 GiB de pesos adicionales al checkpoint de texto.

## Arquitectura y entrenamiento

Muse-Glimmer-1.5-30B es un transformer multimodal de arquitectura densa orientado a la tarea image-text-to-text. El componente de texto combina bloques de atencion completa con bloques de atencion de ventana deslizante (2.048 tokens), un patron hibrido que reduce el coste de atencion en contextos largos manteniendo la ventana configurada de 1.048.576 tokens. La parte de percepcion es un ViT-G/14 de 50 capas que acepta imagenes y video, y la generacion se acelera mediante un borrador especulativo DFlash-2 de 5 capas con 15 propuestas por paso.

Esta ficha describe la version GGUF producida por superbolt-labs, no el entrenamiento del modelo base: la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO sobre el checkpoint original de meta-models. La innovacion diferencial de la publicacion es el proceso de cuantizacion: se evaluaron doce cuantizaciones de texto con la tecnica denominada superbolt-dynamic, un analisis de sensibilidad por capas (model-xray) que protege las capas mas sensibles en BF16, y una verificacion KLD en cinco dominios. Once cuantizaciones pasaron el umbral de liberacion de 0,20 nats; la duodecima (IQ2_XXS, 0,23003 nats) quedo excluida. La variante Q8_0 registra una KLD media de 0,00056 nats y un 99,42% de coincidencia top-1, y la IQ2_XS se situa en 0,16403 nats con un 87,48% de top-1, lo que documenta de forma cuantitativa la degradacion en cada nivel de compresion.

## Capacidades

- Generacion de texto conversacional multi-turno, con modalidad especifica de chat indicada en la model card.
- Comprension de imagen y video en tareas de image-text-to-text; el proyector ViT-G/14 de 50 capas da soporte a la entrada visual.
- Contexto muy largo: hasta 1.048.576 tokens configurados, con atencion de ventana deslizante de 2.048 tokens en la mayoria de bloques.
- Decodificacion especulativa integrada mediante el borrador DFlash-2, con 15 propuestas por paso.
- Cuantizacion post-entrenamiento verificada: cada tier publica su propia KLD media, coincidencia top-1 y perplejidad.
- Compatibilidad con el ecosistema llama.cpp y con entornos de endpoints (etiqueta endpoints_compatible).
- Multiproposito en un rango amplio de memoria: desde 15,07 GiB con companions (IQ2_XS) hasta 32,06 GiB (Q8_0).

No se detallan en la informacion disponible capacidades especificas de tool calling, function calling, agentes, razonamiento multi-paso, matemeticas o generacion de codigo, ni un desglose de idiomas soportados.

## Casos de uso

- Atencion al cliente multimodal con historial largo: un asistente que recibe texto e imagenes (capturas de facturas, fotos de producto) y mantiene conversaciones extensas aprovechando la ventana configurada de 1.048.576 tokens, si bien la atencion de ventana deslizante de 2.048 tokens en 39 bloques acota la precision efectiva sobre contenido muy lejano.
- Analisis documental con imagenes: extraccion de informacion de capturas, formularios o paginas escaneadas combinando el ViT-G/14 con generacion de texto, clasificando la salida con la cuantizacion Q5_K_XL o Q4_K_XL segun el presupuesto de VRAM.
- Procesamiento de video en pipelines de moderacion o indexacion: el modelo acepta video como entrada; la cuantizacion Q6_K_XL (28,10 GiB con companions) ofrece un equilibrio razonable de fidelidad (0,00114 nats de KLD) en GPUs de 40-48 GB.
- Despliegue en un solo servidor con llama.cpp: la familia GGUF permite servir el modelo con pesos de 15,07 GiB a 32,06 GiB, eligiendo el tier IQ2_S o IQ2_XS para equipos de 24 GB y Q4_K_XL o Q5_K_XL para 32 GB.
- Evaluacion comparativa de cuantizaciones: los datos de KLD en cinco dominios, coincidencia top-1 y perplejidad permiten a equipos de investigacion escoger el trade-off precision/memoria con metricas publicadas en lugar de heuristica.
- Generacion acelerada en produccion: el borrador DFlash-2 incluido en los companions (3,30 GiB adicionales) habilita decodificacion especulativa en llama.cpp, util en servicios de baja latencia por token.
- Prototipado de asistentes con entrada visual en estaciones de trabajo: la cuantizacion Q3_K_XL (19,25 GiB con companions, 0,03566 nats de KLD) permite probar el modelo completo, incluyendo vision y borrador, en una GPU de 24 GB.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.). Se reproducen a continuacion los datos de fidelidad disponibles:

| Cuantizacion texto | Texto (GiB) | Con companions (GiB) | KLD media (nats) | Top-1 | PPL media |
|---|---:|---:|---:|---:|---:|
| SB-Q8_0 | 28,75 | 32,06 | 0,00056 | 99,42% | 3,619 |
| SB-Q6_K_XL | 24,80 | 28,10 | 0,00114 | 99,15% | 3,621 |
| SB-Q5_K_XL | 21,06 | 24,37 | 0,00234 | 98,40% | 3,624 |
| SB-Q4_K_XL | 18,90 | 22,21 | 0,00791 | 97,20% | 3,639 |
| SB-IQ4_XS | 17,45 | 20,75 | 0,01000 | 96,75% | 3,648 |
| SB-Q3_K_XL | 15,95 | 19,25 | 0,03566 | 94,54% | 3,817 |
| SB-IQ3_XXS | 14,41 | 17,72 | 0,04480 | 93,25% | 3,762 |
| SB-Q2_K_XL | 13,25 | 16,55 | 0,08820 | 90,92% | 3,853 |
| SB-IQ2_M | 12,65 | 15,95 | 0,10630 | 89,96% | 3,969 |
| SB-IQ2_S | 11,84 | 15,14 | 0,16380 | 87,42% | 4,168 |
| SB-IQ2_XS | 11,76 | 15,07 | 0,16403 | 87,48% | 4,172 |
| SB-IQ2_XXS (retirada) | 11,27 | 14,58 | 0,23003 | 85,82% | 4,397 |

La model card indica que existen tambien mediciones de velocidad de prefill y decode, y mapas de calor de KLD y top-1 en cinco dominios, presentados en las imagenes del repositorio, pero sus valores numericos no estan incluidos en el texto disponible. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: los pesos del checkpoint con companions abarcan desde 15,07 GiB (IQ2_XS) hasta 32,06 GiB (Q8_0); la cuantizacion Q4_K_XL ocupa 22,21 GiB con companions y la Q5_K_XL 24,37 GiB. A esas cifras hay que anadir el espacio de la cache KV, que no puede estimarse a partir de los datos disponibles.
- GPUs recomendadas: por tamano de checkpoint, Q8_0 y Q6_K_XL requieren GPUs de 40-48 GB o superiores (A100 80GB, H100, L40S); Q4_K_XL y Q5_K_XL encajan en GPUs de 32 GB como la RTX 5090 o una A100 de 40 GB con margen ajustado; Q3_K_XL (19,25 GiB con companions) puede caber en GPUs de 24 GB (RTX 4090, RTX 3090).
- Cabe en GPU de consumo: si, en los tiers de 24 GB para abajo (Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M, IQ2_S e IQ2_XS). Los tiers de 24 GB o menos pierden entre 2,8 y 12,6 puntos porcentuales de coincidencia top-1 respecto a Q8_0.
- Opciones de despliegue: llama.cpp (biblioteca indicada en el Hub), con soporte de GGUF y de la decodificacion especulativa DFlash-2; la etiqueta endpoints_compatible indica compatibilidad con entornos de endpoints. No consta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: la model card menciona una tabla de benchmark de prefill y decode medidos, pero los valores no aparecen en el texto disponible; no es posible dar cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (30B multimodales cuantizados a GGUF) en el material proporcionado. La unica referencia interna es la propia familia: el checkpoint base BF16 de meta-models/Muse-Glimmer-1.5-30B, frente al cual los tiers GGUF permiten operar con entre 11,76 y 28,75 GiB de texto a cambio de una KLD verificada entre 0,00056 y 0,16403 nats.

## Limitaciones y advertencias

- Riesgo de degradacion controlado pero real: incluso la mejor cuantizacion (Q8_0) no es identica al modelo base, y en IQ2_S e IQ2_XS la coincidencia top-1 cae al 87,4-87,5% y la KLD sube a 0,164 nats. En esos tiers se recomienda validar tareas delicadas.
- La variante IQ2_XXS supero el umbral de 0,20 nats y fue retirada; no debe esperarse que exista como descarga oficial.
- Contexto efectivo: aunque la ventana configurada es de 1.048.576 tokens, 39 de los 52 bloques usan atencion de ventana deslizante de 2.048 tokens; la informacion muy lejana puede no atenderse con la misma fidelidad que la reciente.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fiabilidad en la informacion disponible; en generacion multimodal conviene anadir verificacion externa.
- Sesgos conocidos: no disponibles en la model card.
- Idiomas: la lista de idiomas soportados figura como no disponible, por lo que no hay garantia documentada de cobertura multilingue.
- Licencia: Apache 2.0, permisiva para uso comercial con atribucion; se recomienda revisar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B en su propia ficha.
- Despliegue: el ecosistema documentado es llama.cpp y entornos de endpoints; no hay evidencia en la informacion disponible de soporte optimizado en vLLM o TGI, lo que puede limitar el rendimiento en servidores de alto throughput.
- El tamano del repositorio (208,5 GB) incluye todos los tiers; descargar solo el archivo GGUF del tier elegido, no el repositorio completo.

## Enlaces

- [Hugging Face: superbolt-labs/Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF)
- Modelo base: [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- Imagenes de la model card e informes publicados en el propio repositorio:
  - [overview](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF/resolve/main/assets/overview_light.png)
  - [fidelity (KLD y top-1 por tier)](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF/resolve/main/assets/fidelity_light.png)
  - [pareto (KLD frente a tamano)](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF/resolve/main/assets/pareto_light.png)
  - [speed (tabla de prefill y decode)](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF/resolve/main/assets/speed_light.png)
  - [memory (pesos incluyendo vision y drafter)](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF/resolve/main/assets/memory_light.png)
  - [hardware pairing y capacidad de contexto en Q8](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF/resolve/main/assets/hardware_pairing_light.png)
  - [xray (sensibilidad por capas en BF16)](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF/resolve/main/assets/xray_light.png)
  - [domain_kld (mapa de calor en cinco dominios)](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF/resolve/main/assets/domain_kld_light.png)
  - [domain_top1 (mapa de calor en cinco dominios)](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF/resolve/main/assets/domain_top1_light.png)
  - [companions (borrador y proyector de vision)](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF/resolve/main/assets/companions_light.png)
