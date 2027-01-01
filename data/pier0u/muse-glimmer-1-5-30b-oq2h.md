# pier0u/Muse-Glimmer-1.5-30B-oQ2h

## Resumen

Muse-Glimmer-1.5-30B-oQ2h es una cuantizacion comunitaria en formato trellis (denominado oQh) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, orientada a vision e imagen-texto. La publica el usuario pier0u y se construye con el cuantizador `oQh` de oMLX a partir de los pesos BF16 originales, con precision mixta y un objetivo de unos 2,8 bits por peso (bpw). El resultado ocupa 13,30 GiB en disco, repartidos en 4 shards y 416 modulos trellis.

El modelo base es un VLM conversacional de 30B de parametros con torre de vision en bfloat16 y backbone de atencion densa con compuertas. Esta variante corresponde al escalon de menor calidad y mayor velocidad de la familia: decodifica a unos 26,2 tok/s a 16k de contexto, por delante de sus hermanos oQ2.5h, QAD-INT4 y oQ4h, a cambio de un KL retenido de 0,0379 y un top-1 del 92,6 %.

Su relevancia practica reside en que permite ejecutar un VLM de 30B en Apple Silicon consumer con un peso de 13,30 GiB, aunque con la restriccion fuerte de que los kernels trellis oQh son exclusivos de Metal y requieren oMLX `v0.8.10.dev2` o posterior; no esta verificado en ningun otro runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VLM denso con atencion con compuertas (gated-attention), torre de vision y adaptador/proyeccion multimodal |
| Parametros totales | 30B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona evaluacion de decodificacion a 16k) |
| Tipos de cuantizacion | Trellis oQh nivel 2 (oQ2h), precision mixta, 2,838 bpw medidos; codigos t3 (x359), t2 (x36), t3.5 (x13), t4 (x6), t2.5 (x2); grupo de 64; rotaciones Hadamard; calibracion imatrix |
| Idiomas soportados | No disponible (el set de calibracion se denomina `oqe_code_multilingual`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (4 shards, 2 688 tensores), libreria mlx |

## Arquitectura y entrenamiento

El backbone es un transformer denso con atencion con compuertas y 52 capas decodificadoras, cada una con ocho proyecciones lineales cuantizadas: `self_attn.{q,k,v}_proj`, `self_attn.gate_proj`, `self_attn.o_proj`, `mlp.{gate,up}_proj` y `mlp.down_proj`. El cuantizador asigna roles de productor a cada lineal: las proyecciones q, k, v y la compuerta de atencion leen la entrada previa a la atencion (rol "in", vector de signo compartido); o_proj y down_proj son "own"; gate_up_proj del MLP leen el residual posterior a la atencion (rol "post"). La torre de vision, el adaptador y la proyeccion quedan excluidos de la cuantizacion y se almacenan en bfloat16, igual que las normas. No hay tensores MTP.

La construccion se realizo con oMLX 0.8.10.dev2 sobre un Apple M2 Max de 96 GiB, en 12,4 horas, con calibracion en streaming sobre el conjunto imatrix `oqe_code_multilingual` (128 muestras x 512 tokens, semilla fija). Los 416 lineales del decodificador son trellis puros, sin fallback a affine, porque en el nivel 2 los codigos trellis son la opcion eficiente. Reparto de almacenamiento: 8,31 GiB (62,5 %) en modulos trellis, 3,45 GiB (25,9 %) en torre de vision y adaptador en bfloat16, 0,86 GiB en `lm_head` y 0,55 GiB en `embed_tokens` (ambos con carga affine en uint32 y escalas/biases en bfloat16) y 0,13 GiB en normas y varios. El proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno sobre un modelo base de 30B.
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`), con torre de vision completa en bfloat16.
- Razonamiento en segmentos densos de tipo sistemas; en estos segmentos el top-1 cae al 83-88 %.
- Capacidad multilingue no confirmada: solo se sabe que el set de calibracion se llama `oqe_code_multilingual`.
- Soporte de tool calling, function calling o agentes: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Analisis de documentos e imagenes en local: el modelo acepta imagen y texto con el pipeline `image-text-to-text` y la torre de vision en bfloat16 conserva su calidad al no estar cuantizada, por lo que es adecuado para extraccion de informacion de capturas, facturas o graficos en un Mac.
- Asistentes conversacionales privados en Apple Silicon: con 13,30 GiB de pesos cabe en un Mac de 32 GB o mas y se ejecuta integramente en local mediante Metal, sin depender de API externa.
- Prototipado rapido de aplicaciones VLM: al ser el miembro mas rapido de la familia (26,2 tok/s a 16k), sirve para iterar sobre prompts y pipelines antes de pasar a una cuantizacion de mayor calidad como oQ4h u oQ6h.
- Transcripcion y descripcion de imagen en lotes: la decodificacion es la mas rapida de la familia, lo que reduce el tiempo total en tareas de generacion corta y muchos items.
- Evaluacion comparativa de cuantizaciones: util como referencia de suelo de calidad (KL 0,0379, top-1 92,6 %) frente a oQ2.5h, oQ4h y oQ6h en estudios internos de impacto de la cuantizacion en tareas de vision.
- Entornos con memoria limitada: cuando el presupuesto de disco o memoria del motor no permite 17-20 GiB de una cuantizacion superior, esta variante de 13,30 GiB es la unica forma de cargar el 30B VLM con vision operativa.

## Benchmarks y rendimiento

Datos publicados en la model card para esta cuantizacion (no son benchmarks estandar como MMLU o HumanEval, sino metricas de fidelidad respecto al modelo original y de velocidad):

| Metrica | oQ2h (este pack) | oQ2.5h | QAD-INT4 | oQ4h |
|---|---|---|---|---|
| KL retenido | 0,0379 | 0,0271 | no disponible | no disponible |
| Top-1 | 92,6 % | 93,4 % | no disponible | no disponible |
| Decodificacion @16k (tok/s) | 26,2 (3 reps, 26,0-26,4) | 25,1 | 20,9 (vision rota) | 17,5 |
| Bits por peso | 2,838 bpw | 3,17 bpw | no disponible | 4,67 bpw |
| Tamano en disco | 13,30 GiB | no disponible | no disponible | no disponible |

La diferencia de top-1 entre oQ2h y oQ2.5h es de 0,83 puntos porcentuales. El punto debil de este pack son los segmentos densos de razonamiento de sistemas, con un top-1 del 83-88 %.

## Requisitos de hardware

- VRAM/memoria unificada: 13,30 GiB de pesos en disco; el modelo carga en oMLX 0.8.10.dev2 con `engine=vlm` en 10,2 s, incluida la admision. Se necesita margen adicional para el contexto (la decodificacion se midio a 16k) y el cache KV.
- GPU recomendadas: exclusivamente Apple Silicon con Metal; la build de referencia se hizo en un Apple M2 Max de 96 GiB. No hay soporte ni verificacion en NVIDIA (A100, H100, RTX 4090) ni en ROCm.
- En GPU consumer: solo cabe en Apple Silicon con memoria unificada suficiente; no es ejecutable en RTX 4090 mediante los runtimes habituales porque los kernels trellis oQh son Metal-only.
- Opciones de despliegue: unicamente oMLX `v0.8.10.dev2` o posterior (primera release etiquetada con el registro trellis-v2 de `muse_glimmer`). No soportado ni verificado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,2 tok/s en decodificacion a 16k en el M2 Max de referencia; el tiempo de carga fue de 10,2 s.

## Comparativa con modelos similares

| Modelo | Tamano en disco | bpw | Decodificacion @16k | KL / top-1 | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ2h (este) | 13,30 GiB | 2,838 | 26,2 tok/s | 0,0379 / 92,6 % | Apache-2.0 | oMLX Metal |
| Muse-Glimmer-1.5-30B-oQ2.5h | no disponible | 3,17 | 25,1 tok/s | 0,0271 / 93,4 % | Apache-2.0 | oMLX Metal |
| Muse-Glimmer-1.5-30B-oQ4h | no disponible | 4,67 | 17,5 tok/s | no disponible | Apache-2.0 | oMLX Metal |
| Muse-Glimmer-1.5-30B-oQ6h | no disponible | 6,0 (hibrido trellis + affine 8 bits) | no disponible | no disponible | Apache-2.0 | oMLX Metal |
| QAD-INT4 (mismo base) | no disponible | no disponible | 20,9 tok/s | no disponible (vision rota) | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- Exclusividad de plataforma: los kernels trellis oQh son Metal-only; solo funciona en oMLX sobre Apple Silicon y con la version `v0.8.10.dev2` o superior. Cualquier otro runtime no esta soportado ni verificado.
- Cuantizacion agresiva: con 2,838 bpw es el miembro de menor calidad de la familia; el top-1 baja a 83-88 % en los segmentos densos de razonamiento de sistemas.
- No es una release oficial de Meta: es una cuantizacion comunitaria e independiente. Los codigos trellis no son identicos bit a bit entre builds, porque la busqueda trellis en GPU no es reproducible bit a bit.
- Reputacion y adopcion: el repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria.
- Idiomas: no se publica la lista de idiomas soportados, por lo que no se puede garantizar calidad multilingue.
- Licencia: Apache-2.0 heredada del modelo base, verificada contra el repositorio de origen; se mantienen las condiciones de atribucion de Apache-2.0.
- Riesgo de alucinacion no cuantificado en la documentacion disponible; conviene aplicar verificacion en produccion, especialmente en tareas de vision.
- Contexto: no se declara la longitud maxima de contexto del modelo base en la informacion proporcionada.
