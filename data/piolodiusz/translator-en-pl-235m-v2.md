# Piolodiusz/translator-en-pl-235m-v2

## Resumen

translator-en-pl-235m-v2 es un modelo de traduccion automatica neuronal ingles-polaco (EN -> PL) desarrollado por el usuario Piolodiusz y entrenado desde cero en PyTorch puro sobre una unica GPU de consumo (RTX 4070 con 12 GB de VRAM). Con 235.097.088 parametros, emplea una arquitectura transformer encoder-decoder de 12 capas en cada lado, con d_model=768, 12 cabezas de atencion y una dimension de feed-forward de 2048 con activacion SwiGLU. La version 2.0 duplica la longitud de contexto hasta 512 tokens respecto a la v1.0 y estrena un tokenizador SentencePiece con vocabulario de 48.000 tokens.

El modelo resuelve el problema de traduccion especializada EN-PL de alta calidad en un tamano muy reducido (0,45 GB en BF16), lo que lo hace desplegable en entornos con recursos limitados. Su relevancia actual radica en que iguala o supera en algunas metricas a modelos mucho mayores como facebook/nllb-200-3.3B (3.300 millones de parametros) en el conjunto FLORES+ devtest, con un throughput muy superior en GPU de consumo.

La licencia es GPL-2.0, lo que condiciona el uso comercial. El modelo se entreno con un pipeline de tres etapas que incluye SFT, gold annealing y CPO v2 con model soup, y se distribuye en safetensors BF16 con embeddings atados entre entrada y salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (12 capas encoder + 12 capas decoder) |
| Parametros totales | 235.097.088 (embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | BF16 (principal); variante FP8 disponible en repo separado |
| Idiomas soportados | Ingles (en) y polaco (pl) |
| Licencia | GPL-2.0 |
| Formato de pesos | safetensors (bfloat16, 448,45 MB; 351 tensores) |
| Dimension del modelo | d_model=768, n_heads=12, d_ff=2048 (SwiGLU) |
| Normalizacion / posicion | RMSNorm, QK-Norm, RoPE (theta=10000) |
| Tokenizador | SentencePiece BPE (vocab=48.000, spm_en_pl_48k_v2.model) |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder clasico de 12 capas por bloque, con d_model=768, 12 cabezas de atencion y feed-forward de 2048 con SwiGLU. Incorpora RMSNorm, QK-Norm y codificacion posicional rotatoria (RoPE) con theta=10000. Los embeddings de entrada y la cabeza de salida estan atados (embed.weight / lm_head.weight), lo que reduce el numero de parametros efectivos y acelera la decodificacion. El tokenizador es un SentencePiece BPE de 48.000 tokens entrenado especificamente para el par EN-PL.

El entrenamiento se estructuro en tres etapas: (1) SFT durante 40.000 pasos con 1.370 millones de tokens sobre un corpus multi-dominio reconstruido de aproximadamente 23,75 millones de pares filtrados, con concatenacion multi-frase durante el preentrenamiento para aprovechar el contexto de 512 tokens; (2) gold annealing sobre datos de mayor calidad; y (3) CPO v2 con model soup, que promedia al 50/50 los pesos de dos ejecuciones CPO: una guiada por MetricX-24 y Bielik-One, y otra por consenso MetricX-24. Esta ultima etapa busca alinear la salida con metricas de calidad de traduccion mas alla del BLEU.

## Capacidades

- Traduccion automatica directa de ingles a polaco, unica tarea para la que fue entrenado.
- Manejo de contexto de hasta 512 tokens, lo que permite traducir parrafos multi-frase en una sola pasada.
- Decodificacion por beam search con control de length_penalty (configurado a 0,6 en la evaluacion oficial).
- Tokenizacion SentencePiece BPE con vocabulario de 48.000 tokens optimizado para el par EN-PL.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- No es un modelo de proposito general: no genera texto libre ni responde instrucciones fuera de la traduccion.
- Capacidad multilingue limitada estrictamente a ingles y polaco.

## Casos de uso

- Traduccion de documentacion tecnica EN-PL en pipelines de CI/CD: el modelo cabe en 0,45 GB y puede ejecutarse en CPU o GPU modesta para traducir READMEs, guias y changelogs de forma automatizada, con contexto de 512 tokens suficiente para secciones completas.
- Localizacion de interfaz de usuario y textos de aplicacion: su bajo coste computacional permite traducir cadenas de recursos en lote (batch) con latencia baja, integrandose en flujos de build que generan ficheros de idioma.
- Traduccion de articulos enciclopedicos y contenidos wiki: el desglose por dominio muestra rendimiento solido en wikibooks, wikinews y wikivoyage, por lo que encaja en proyectos de contenido enciclopedico abierto.
- Procesamiento por lotes de corpus para investigacion linguistica: con ~105,6 sentencias por segundo en RTX 4070 (beam=4, bs=32), es adecuado para traducir grandes volumenes de texto en estudios comparativos o creacion de datasets paralelos.
- Servicio de traduccion en edge o entornos sin GPU dedicada: la variante FP8 (260,34 MB) y el tamano reducido permiten desplegarlo en dispositivos con poca memoria o en contenedores ligeros.
- Traduccion de correspondencia y correos corporativos EN-PL: el contexto de 512 tokens permite procesar parrafos completos manteniendo coherencia entre frases, adecuado para comunicaciones internas.
- Pre-traduccion asistida para revisores humanos: al ser un modelo pequeno y rapido, sirve como primera pasada en flujos de traduccion profesional donde un humano post-edita la salida.

## Benchmarks y rendimiento

Resultados declarados por el autor en FLORES+ devtest (1.012 frases EN->PL), con beam=4, length_penalty=0,6 y MetricX-24 hybrid XL v2p6 (escala 0-25, menor es mejor). Los valores no estan verificados de forma independiente.

| Modelo | Parametros / Tamano | BLEU | chrF++ | MetricX-Ref | MetricX-QE | Velocidad (RTX 4070) |
|---|---|---|---|---|---|---|
| facebook/nllb-200-distilled-600M | 600M (~2,5 GB) | 18,47 | 45,34 | 5,391 | 4,908 | 42,3 sent/s |
| translator-en-pl-235m v1.0 | 235M (~0,45 GB) | 21,49 | 48,65 | 4,729 | 4,137 | 93,5 sent/s |
| translator-en-pl-235m-v2 (BF16) | 235M (0,45 GB) | 21,49 | 48,30 | 4,649 | 3,983 | 105,6 sent/s |
| facebook/nllb-200-3.3B | 3,3B (~6,6 GB bf16) | 21,44 | 48,38 | 4,024 | 3,863 | 5,7 sent/s (bs=4) |
| tencent/Hy-MT3-7B-FP8 | ~7,5B (~7,5 GB FP8) | 23,38 | 50,85 | 3,345 | 3,056 | ~11,9 sent/s (vLLM) |

Desglose por dominio de la v2.0 en FLORES+ devtest:

| Dominio (frases) | BLEU | chrF++ | MetricX-Ref | MetricX-QE |
|---|---|---|---|---|
| wikibooks (351) | 21,38 | 48,15 | 4,489 | 3,886 |
| wikinews (341) | 23,83 | 49,99 | 4,900 | 4,239 |
| wikivoyage (320) | 19,00 | 46,62 | 4,556 | 3,818 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en BF16 (pesos de 448,45 MB mas activaciones y buffers de beam search); la variante FP8 reduce el peso a 260,34 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor lo entreno y evaluo en una RTX 4070 de 12 GB. Funciona tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, 4060, 4070, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: inferencia directa con PyTorch + safetensors y SentencePiece (el autor no documenta integracion con vLLM, llama.cpp, Ollama o TGI; el codigo de ejemplo usa beam_search propio en modeling_translator).
- Latencia y throughput: ~105,6 sentencias/s en RTX 4070 con beam=4 y batch=32; la v1.0 alcanzaba 93,5 sent/s en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (FLORES+ EN-PL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translator-en-pl-235m-v2 | 235M | 512 | 21,49 | GPL-2.0 | Hugging Face (repo propio) |
| facebook/nllb-200-distilled-600M | 600M | 512 (tipico NLLB) | 18,47 | CC-BY-NC-4.0 | Hugging Face (Meta) |
| facebook/nllb-200-3.3B | 3,3B | 512 (tipico NLLB) | 21,44 | CC-BY-NC-4.0 | Hugging Face (Meta) |
| tencent/Hy-MT3-7B-FP8 | ~7,5B | no disponible | 23,38 | no disponible | Hugging Face (Tencent) |

El modelo ofrece una relacion calidad/tamano muy competitiva: supera en BLEU y chrF++ al NLLB distilled 600M y empata en BLEU con el NLLB 3.3B usando 14 veces menos parametros, aunque queda por detras del Hy-MT3-7B en calidad absoluta. Su ventaja principal es el throughput y el reducido footprint de memoria.

## Limitaciones y advertencias

- Entrenado exclusivamente para traduccion EN -> PL; no es un LLM de proposito general y no debe usarse para generacion libre, razonamiento ni instrucciones.
- Riesgo de traduccion literal en terminologia enciclopedica rara o modismos deportivos poco frecuentes, atribuido por el autor a la capacidad limitada de 235M parametros.
- Contexto maximo de 512 tokens; textos mas largos deben segmentarse, con el riesgo de perder coherencia entre segmentos.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre corpus web (wikibooks, wikinews, wikivoyage y otros) puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: aunque menor que en modelos generativos, puede producir traducciones fluidas pero inexactas en dominios especializados (medico, legal, tecnico).
- Licencia GPL-2.0: el uso comercial exige cumplir las obligaciones copyleft de la GPL, lo que puede ser incompatible con productos propietarios que no quieran liberar su codigo.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- El codigo de inferencia requiere el modulo modeling_translator y el tokenizador SentencePiece; no hay integracion documentada con frameworks de serving estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Piolodiusz/translator-en-pl-235m-v2
- Variante FP8 (weight-only): https://huggingface.co/Piolodiusz/translator-en-pl-235m-v2-FP8
- Dataset de evaluacion FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Metrica MetricX-24: https://huggingface.co/google/metricx-24-hybrid-xl-v2p6-bfloat16
- Modelo de referencia NLLB-200: https://huggingface.co/facebook/nllb-200-3.3B
