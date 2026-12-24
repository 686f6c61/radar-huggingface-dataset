# Xylolabs/d1-3B-NVFP4

## Resumen

d1-3B-NVFP4 es la version cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo LiquidAI/d1-3B, un modelo de decision multimodal de 3,12B de parametros desarrollado por Liquid AI y cuantizado por Xylolabs. El modelo original d1-3B se construye sobre LFM2.5-VL-3B y esta post-entrenado para devolver respuestas tipadas y calibradas (si/no, eleccion entre opciones nombradas, puntuaciones) en un unico pase hacia delante y sin generar tokens de salida.

La relevancia de esta publicacion radica en que permite ejecutar el modelo con pesos de 4 bits en un espacio de 3,28 GB, manteniendo una divergencia KL media de 0,04786 frente a BF16 y un 88,78 % de acuerdo top-1, lo que habilita su despliegue en hardware con VRAM limitada (por ejemplo, una DGX Spark) usando vLLM con el backend `modelopt_fp4`.

El modelo conserva la ventana de contexto de 32.768 tokens, el encoder de vision SigLIP2 NaFlex de 400M y un vocabulario de 128.000 tokens del modelo base. No es un modelo conversacional: no escribe texto libre y su uso previsto son tareas de clasificacion, enrutamiento, moderacion, reranking e inspeccion visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language (LFM2.5-VL-3B) con encoder SigLIP2 NaFlex 400M; familia `lfm2_vl` |
| Parametros totales | 3,12B (modelo base); tamaño del repo cuantizado: 3,3 GB (pesos NVFP4: 3,28 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos de 4 bits con escalas compartidas por capa; cuantizacion realizada con Modelopt) |
| Idiomas soportados | no disponible en la model card |
| Licencia | LFM Open License v1.0 (`lfm1.0`, categorizada como `other`); coincide con LiquidAI/d1-3B |
| Formato de pesos | safetensors (cuantizado, `8-bit` en tags; requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

d1-3B deriva de LFM2.5-VL-3B (3,1B parametros), un modelo vision-language de proposito general, y ha sido post-entrenado como "decision model" con 3,12B parametros totales, vocabularlo de 128.000 tokens y contexto de 32.768 tokens. Su encoder visual es SigLIP2 NaFlex de 400M con optimizacion de forma. La particularidad funcional es que produce respuestas tipadas (si/no, eleccion, puntuacion) en un unico pase hacia delante sin generar tokens de salida, lo que reduce drasticamente la latencia frente a modelos generativos.

No se dispone de informacion detallada sobre el corpus de preentrenamiento, el numero de tokens, la composicion del dataset ni sobre el uso de RLHF o DPO en post-entrenamiento. La cuantizacion NVFP4 la realiza Xylolabs sobre los pesos BF16 del modelo base (commit `05b80faf55`), con una actualizacion el 2026-12-23 que sustituyo los pesos y corrigio la configuracion: las capas que vLLM fusiona comparten una unica escala. Las metricas de fidelidad frente a BF16 (KL media 0,04786; top-1 88,78 %) se evaluaron sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens con las escalas que aplica vLLM.

## Capacidades

- Decisiones tipadas (si/no, eleccion entre opciones nombradas, puntuaciones) en un solo pase y sin tokens de salida.
- Entrada multimodal: texto, JSON, imagenes o mezcla de ambos en un mismo estado.
- Respuestas calibradas, con salidas estructuradas definidas por preguntas o criterios.
- No es un modelo de chat y no genera texto libre.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la model card.
- Capacidades multilingues: no disponibles en la informacion.
- Enrutamiento y clasificacion: adecuado para routing, triage, moderacion, deteccion de intencion y tema.
- Inspeccion visual y evaluacion automatica (LLM-as-a-judge, guardrails de agentes, reranking).

## Casos de uso

- Enrutamiento de tickets de soporte: dado un estado con el texto del cliente y su historial, el modelo elige en un pase el equipo destino (billing, tecnico, etc.) mediante preguntas de tipo `choice`, con latencia de milisegundos.
- Moderacion de contenido: evaluar si un mensaje o imagen cumple las politicas mediante preguntas `noul` (si/no) calibradas, evitando generar texto y reduciendo el coste por decision.
- Clasificacion de intencion y tema: sustituir clasificadores supervisados clasicos por un modelo unico que admite preguntas definidas por criterios, facilitando el mantenimiento sin reentrenamiento.
- Inspeccion visual de calidad: pasar imagenes de producto o documentos escaneados y obtener respuestas tipadas sobre defectos o campos presentes, aprovechando el encoder SigLIP2.
- Reranking y extraccion verificada: comprobar si una respuesta de un LLM contiene los datos extraidos de un documento y devolver una puntuacion calibrada.
- Guardrails de agentes: como filtro previo/posterior en pipelines de agentes para decidir si una accion debe ejecutarse, con 8 ms por decision en RTX 4090.
- LLM-as-a-judge: scoring rapido de salidas generadas con escalas calibradas, util en evaluaciones automatizadas de CI.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion NVFP4 frente a BF16 (modelo base d1-3B):

| Metrica | Valor |
|---|---|
| Tamano | 3,28 GB |
| WikiText-2 KL | 0,05311 |
| Chat KL | 0,03333 |
| Held-out KL | 0,05714 |
| Mean KL | 0,04786 |
| Top-1 agreement | 88,78 % |
| Respuestas correctas | 7/7 (BF16: 7/7) |

Perplejidad en NVIDIA DGX Spark (vLLM):

| Configuracion | WikiText-2 perplexity | Held-out perplexity |
|---|---:|---:|
| NVFP4 (solo pesos redondeados) | 56,4 | 34,1 |
| NVFP4 con activaciones 4-bit | 57,9 | 35,6 |
| BF16 | 53,8 | 32,5 |

Datos declarados por el autor para el modelo base d1-3B (no especificos de la version cuantizada): Decision Index 0.2.1 de 48,57, descrito como el mejor modelo de decision por debajo de 10B; 74,1 en 11 benchmarks publicos de imagen (LFM2.5-VL-3B: 73,9); latencias de 8 ms por decision en RTX 4090, 9 ms en AMD MI325X y 30 ms en Apple M5 Pro.

## Requisitos de hardware

- VRAM estimada: los pesos NVFP4 ocupan aproximadamente 3,28 GB; con overhead de activaciones y del encoder de vision se puede estimar un uso de 4-6 GB segun la longitud de contexto.
- GPU recomendadas: NVIDIA DGX Spark (configuracion validada con vLLM 0.35.0rc1.dev499), RTX 4090 (8 ms por decision segun el autor), AMD MI325X (9 ms).
- Cabe en GPU de consumo: si, con margen amplio en tarjetas de 8 GB o superiores; el soporte NVFP4 requiere hardware NVIDIA Blackwell para aceleracion nativa, mientras que en otras arquitecturas puede degradar a rutas menos eficientes.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --max-model-len 32768`; carga en transformers (>=5.14) con `trust_remote_code=True`; Apple Silicon via MPS (30 ms en M5 Pro).
- Latencia y throughput: 8 ms por decision en RTX 4090; 9 ms en MI325X; 30 ms en M5 Pro. No se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/d1-3B-NVFP4 | 3,12B (NVFP4, 3,28 GB) | 32.768 | Mean KL 0,04786 vs BF16; top-1 88,78 % | LFM Open License v1.0 | Hugging Face |
| LiquidAI/d1-3B | 3,12B | 32.768 | Decision Index 48,57; 74,1 en imagen | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-VL-3B | 3,1B | 32.768 | 73,9 en 11 benchmarks de imagen | LFM Open License v1.0 | Hugging Face |

Comparativas externas del modelo base citadas por el autor: supera a todos los modelos de 4B y 9B y a Decider 35B-A3B (47,11) en el Decision Index 0.2.1. No se dispone de datos de otros cuantizadores NVFP4 del mismo modelo para comparar.

## Limitaciones y advertencias

- No es un modelo conversacional: no genera texto libre ni responde preguntas abiertas; sus salidas son decisiones tipadas.
- Riesgo de alucinacion acotado por el formato de salida, pero las puntuaciones calibradas pueden ser incorrectas en dominios fuera de distribucion.
- Idiomas soportados no documentados: no se garantiza cobertura multilingue.
- La cuantizacion introduce perdida de precision: perplejidad en WikiText-2 de 56,4 frente a 53,8 en BF16 (empeora a 57,9 con activaciones de 4 bits).
- Licencia LFM Open License v1.0: es necesario revisar el archivo LICENSE antes de uso comercial; no es una licencia permisiva estandar.
- Necesita `transformers>=5.14`, `trust_remote_code=True` y codigo personalizado, lo que implica dependencia del codigo del autor.
- El soporte NVFP4 en vLLM esta en versiones de desarrollo (0.35.0rc1.dev499), por lo que la compatibilidad puede cambiar.
- Se recomienda fijar la revision porque los pesos se actualizaron el 2026-12-23.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/d1-3B-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Modelo base de vision-language: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Blog de Liquid AI sobre Open d1: https://www.liquid.ai/blog/open-d1
- Demos en Hugging Face Spaces: https://huggingface.co/spaces/LiquidAI/system-one-arcade
- Playground de LFM: https://playground.liquid.ai/
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Discord: https://discord.com/invite/liquid-ai
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper asociado: arxiv:2511.23404
- Benchmarks detallados: https://huggingface.co/Xylolabs/d1-3B-NVFP4/blob/main/BENCHMARKS.md
- Datos por tamano de cuantizacion: https://huggingface.co/Xylolabs/d1-3B-NVFP4/blob/main/accuracy-by-size.csv
