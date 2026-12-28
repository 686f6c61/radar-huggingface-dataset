# Sub-Net-at/NemoChonk-Nano-95B-A7B-Heretic-DFlash2

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-DFlash2 es un modelo borrador (*drafter*) de decodificacion especulativa basado en DFlash2, una arquitectura de difusion por bloques con 5 capas y 921,7 millones de parametros en BF16. Lo publica el usuario Sub-Net-at como fine-tuning on-policy de TensorFold/NemoChonk-Nano-95B-A7B-DFlash2, adaptado especificamente para acelerar la verificacion del modelo objetivo synthetic0x/NemoChonk-Nano-95B-A7B-Heretic, una variante cuantizada a 2,50 bpw en formato MXCode.

El problema que resuelve es el coste de la generacion autoregresiva en modelos MoE grandes: al proponer varios tokens por paso que el modelo objetivo verifica de forma exacta, se reduce el numero de pasos de decodificacion sin perdida de calidad (verificacion 100% sin perdida). Segun la model card, el checkpoint mejora el borrador base con una aceptacion esperada de 3,673 tokens frente a 2,496, y un KL de validacion de 3,6585 frente a 4,7485.

Es relevante ahora porque los fine-tunings de borradores especulativos especificos para un objetivo concreto empiezan a aparecer como piezas desacopladas del modelo principal, y porque el autor reporta beneficios notables en entornos con poco ancho de banda (Apple Silicon, runtimes Tree-DFlash2 o motores sin MTP nativo), donde el borrador de difusion por bloques domina. El repositorio ocupa 1,8 GB y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2, difusion por bloques con 5 capas transformer y bloque DynamicConv4 (borrador de decodificacion especulativa) |
| Parametros totales | 921.720.064 (921,7 M) |
| Parametros activos | no disponible (no es un modelo MoE completo, es un borrador; el modelo objetivo asociado es MoE 95B-A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el borrador se publica en BF16; el modelo objetivo asociado se usa a 2,50 bpw (MXCode) |
| Idiomas soportados | no disponible (la model card menciona datos de entrenamiento en aleman tecnico, pero no lista idiomas oficiales) |
| Licencia | other (Mistral 5 Ecosystem Open-Weight License, con aviso de atribucion "2026 - Mistral") |
| Formato de pesos | safetensors (81 tensores BF16, 1,84 GB) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2 de 5 capas en BF16 con 81 tensores, pensado como reemplazo directo (*drop-in*) del contrato de tensores de DFlash2DraftModel. Conserva intacto el `CandidateSelector` preentrenado para soportar tanto cadena lineal como Tree-DFlash2. La arquitectura combina atencion transformer con un modulo `DynamicConv4` (con `kernel_projection` y `base_kernel`), orientado a la difusion de bloques de tokens que luego verifica el modelo objetivo de forma exacta y sin perdida.

El entrenamiento es on-policy: se generaron 25,06 millones de tokens equilibrados (50% con modo think `[THINK]` y 50% sin modo think) con NemoChonk-Nano-95B-A7B-Heretic sobre codigo Rust/CUDA, Python/sistemas, prosa tecnica en aleman, razonamiento matematico y tool calling. La supervision consistio en destilacion KL top-64 sobre el vocabulario completo (262.144 tokens), condicionada a taps ocultos exactos de 5 capas del profesor (`[0, 10, 19, 29, 39]`) y usando el `lm_head` INT8 congelado del modelo Heretic. Se uso optimizador Moonlight Muon (lr=3e-4) para los pesos lineales del transformer y AdamW con redondeo estocastico BF16 IEEE-754 (lr=1.5e-4) para `DynamicConv4`, normas y `base_kernel`; `candidate_selector.*` se mantuvo congelado.

## Capacidades

- Decodificacion especulativa: propone bloques de tokens para verificacion exacta por el modelo objetivo (verificacion 100% sin perdida).
- Soporte de drafts en cadena lineal y en arbol (Tree-DFlash2) gracias al `CandidateSelector` preservado.
- Manejo diferenciado de modos think y no-think, con aceptacion esperada de 3,437 en think y 3,943 en no-think.
- Destilacion sobre dominios especificos: tool calling (tau 6,68), Python/sistemas (3,34), razonamiento matematico (3,21), Rust/CUDA (3,20) y prosa tecnica en aleman (2,93).
- Integracion via el contrato exacto `DFlash2DraftModel` (81/81 tensores BF16 finitos).
- No es un modelo de generacion autonoma: no se publica como modelo de chat o agentes por si mismo; la model card marca `inference: false`.

## Casos de uso

- Servidores de inferencia con llama.cpp o vLLM sobre GPU parcialmente saturadas: usar el borrador para proponer bloques de tokens al modelo NemoChonk-Nano-95B-A7B-Heretic y aumentar los tokens aceptados por ronda (2,08–2,69 en prompts en frio, segun la model card).
- Despliegue en Apple Silicon o runtimes Tree-DFlash2 sin MTP nativo: el autor indica que es donde mas se nota el beneficio porque el borrador de difusion por bloques domina frente al head MTP nativo del objetivo.
- Aceleracion de tareas de tool calling: es el dominio con mayor tau (6,68), por lo que es adecuado para agentes que encadenan llamadas a funciones y necesitan baja latencia por paso.
- Generacion de codigo Rust y CUDA en pipelines de compilacion: el dominio `code_rust_cuda` mantiene un tau de 3,20, lo que permite acelerar la generacion de parches de codigo de sistemas.
- Razonamiento matematico en asistentes tecnicos: con tau 3,21 en `math_reasoning`, puede desplegarse como acelerador en cuadernos de evaluacion o tutores que resuelven problemas paso a paso.
- Documentacion tecnica en aleman: el borrador fue entrenado con prosa tecnica en aleman (tau 2,93), util para asistentes de ingenieria en ese idioma.
- Investigacion sobre decodificacion especulativa: sirve como punto de partida para medir efectos de destilacion top-64 y taps de 5 capas en nueva arquitectura DFlash2.

## Benchmarks y rendimiento

Evaluacion held-out del autor sobre 6.802 anclas mixtas (3.627 think + 3.175 no-think):

| Metrica | Stock TensorFold DF2 (sobre Heretic) | Este checkpoint (25,06M) | Delta |
|---|---:|---:|---:|
| Val KL Loss | 4,7485 | 3,6585 | -1,090 |
| Aceptacion esperada overall (tau) | 2,496 | 3,673 | +1,177 |
| tau No-Think (`[THINK][/THINK]`) | 2,591 | 3,943 | +1,352 |
| tau Think (`[THINK]`) | 2,415 | 3,437 | +1,022 |
| Slot-1 Top-1 / Top-5 Accuracy | 61,2% / 35,4% | 70,7% / 48,1% | +9,5 / +12,7 pp |

Tau por dominio (held-out): tool_calling = 6,68; code_python_systems = 3,34; math_reasoning = 3,21; code_rust_cuda = 3,20; german_tech = 2,93.

Rendimiento de runtime reportado por el autor en NVIDIA RTX PRO 6000 Blackwell (96 GiB) con objetivo a 2,50 bpw, batch B=8: 5L DFlash2 con 3/3 exactos en matematicas y 0 fallos; aceptacion de 2,08–2,69 tokens por ronda en prompts en frio; throughput en solitario de 268–346 tok/s; latencia por ronda de 7,35 ms para el borrador de 5 capas frente a 4,1–4,8 ms del head MTP nativo de 1 capa.

## Requisitos de hardware

- VRAM para el borrador: 1,84 GB en BF16 (81 tensores), mas memoria de KV y del runtime; no disponible el dato de cuantizacion del borrador.
- El modelo objetivo (NemoChonk-Nano-95B-A7B-Heretic) exige bastante mas: segun el autor, 96 GiB en RTX PRO 6000 Blackwell a 2,50 bpw.
- GPU recomendadas: el ejemplo reportado usa RTX PRO 6000 Blackwell (96 GiB); no se dan cifras para A100, H100 o RTX 4090.
- Cabe en GPU de consumo si el modelo objetivo elegido lo permite; no disponible la comprobacion concreta.
- Opciones de despliegue: runtimes DFlash2 (cadena lineal y Tree-DFlash2), vLLM/llama.cpp no confirmados en la model card; el autor menciona motores sin MTP nativo como escenario favorable.
- Latencia y throughput: 7,35 ms por ronda del borrador (B=8) frente a 4,1–4,8 ms del head MTP nativo; 268–346 tok/s en solitario; entre 2,08 y 2,69 tokens aceptados por ronda en prompts en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Aceptacion (tau) | Licencia | Notas |
|---|---|---|---|---:|---|
| Este checkpoint (NemoChonk DF2 Heretic) | 921,7 M | Borrador DFlash2 5 capas BF16 | 3,673 | Mistral 5 Ecosystem Open-Weight | Fine-tuning on-policy para Heretic |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | no disponible | Borrador DFlash2 base | 2,496 sobre Heretic | no disponible | Base de este checkpoint; peor KL (4,7485) |
| Head MTP nativo de NemoChonk | no disponible | Head MTP 1 capa | no disponible | no disponible | Mas rapido por ronda en Blackwell (4,1–4,8 ms vs 7,35 ms), pero comparte modelo objetivo |

## Limitaciones y advertencias

- Es un borrador, no un modelo de generacion autonoma; no se puede usar como chat o asistente por si solo.
- La model card marca `inference: false`, por lo que no se garantiza un uso directo sin runtime especifico de DFlash2.
- El rendimiento es mejor en entornos con cuello de botella de ancho de banda; en Blackwell de alta banda, el head MTP nativo de 1 capa puede ser mas rapido por ronda (4,1–4,8 ms frente a 7,35 ms).
- No se listan idiomas soportados oficialmente; aunque se entreno con prosa tecnica en aleman, el soporte multilingue no esta garantizado fuera de los dominios del dataset.
- Riesgo de aceptacion baja en dominios fuera de los entrenados (Rust/CUDA, Python/sistemas, matematicas, tool calling, aleman tecnico).
- Licencia Mistral 5 Ecosystem Open-Weight: incluye aviso de atribucion "2026 - Mistral"; revisar las restricciones antes de uso comercial.
- No se publican sesgos, datos de calibracion ni benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sub-Net-at/NemoChonk-Nano-95B-A7B-Heretic-DFlash2
- Modelo base DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo base Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo origen de la familia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (archivo LICENSE.md): https://huggingface.co/Sub-Net-at/NemoChonk-Nano-95B-A7B-Heretic-DFlash2/blob/main/LICENSE.md
- Paper, blog o demo adicionales: no disponibles
