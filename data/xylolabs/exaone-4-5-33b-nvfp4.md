# Xylolabs/EXAONE-4.5-33B-NVFP4

## Resumen

EXAONE-4.5-33B-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal EXAONE-4.5-33B de LG AI Research, preparada por Xylolabs para su despliegue en vLLM. El modelo base es el primer vision language model de pesos abiertos de LG, con 33.000 millones de parametros totales (31,7B en el modelo de lenguaje y 1,29B en el encoder de vision) y capacidad para procesar texto e imagenes en una unica ventana de contexto.

La cuantizacion afecta a las 448 matrices de atencion y MLP de las capas de texto, que pasan a 4 bits (W4A16: pesos en 4 bits, activaciones en 16 bits), mientras que el encoder de vision, los embeddings, la capa de salida, las normalizaciones y la capa MTP se mantienen en BF16. El repositorio ocupa 24,2 GB, frente a los aproximadamente 66 GB que ocuparian los pesos en BF16, lo que permite ejecutar un modelo de 33B en GPUs de 48 GB.

Es relevante ahora porque combina razonamiento explicito (modo thinking configurable mediante etiquetas think), comprension de documentos e imagenes y un rendimiento en coreano y en tareas documentales que, segun LG, supera a modelos del mismo tamano. La licencia, sin embargo, restringe el uso a investigacion y educacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision; atencion hibrida (16 x [3 sliding window + 1 global]) y capa MTP |
| Parametros totales | 33B (31,7B lenguaje + 1,29B vision) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits) en 448 matrices de atencion y MLP; resto en BF16. Existe version GGUF |
| Idiomas soportados | Ingles, coreano, espanol, aleman, japones y vietnamita |
| Licencia | EXAONE AI Model License Agreement 1.2 - NC (solo investigacion y educacion, uso comercial prohibido) |
| Formato de pesos | safetensors (NVFP4), GGUF disponible en otro repo |

Datos adicionales de configuracion: dimension oculta 5.120, tamano intermedio 27.392, 64 capas principales mas 1 capa MTP, normalizacion reordenada (despues de atencion/MLP y antes del residual).

## Arquitectura y entrenamiento

EXAONE 4.5 integra un encoder de vision dedicado sobre el marco de EXAONE 4.0. El modelo de lenguaje emplea un patron de atencion hibrido que alterna tres capas de sliding window attention por cada capa de atencion global, repetido 16 veces a lo largo de las 64 capas principales, mas una capa MTP (multi-token prediction) que permite decodificacion especulativa. La normalizacion se aplica de forma reordenada, despues de las subcapas de atencion y MLP y antes de la conexion residual.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se indica que el modelo "piensa antes de responder", con modo thinking activable o desactivable mediante `chat_template_kwargs`, y que hereda las capacidades linguisticas de las generaciones previas de EXAONE. La cuantizacion NVFP4 se realizo con ModelOpt y se valido comparando la salida frente al modelo BF16 en 80 ventanas de WikiText-2, 32 de chat y 38 held-out de 512 tokens.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking configurable (etiquetas think desactivables por peticion).
- Comprension de imagenes y documentos: pipeline image-text-to-text, con encoder de vision de 1,29B de parametros.
- Tool calling y function calling, con soporte nativo en vLLM mediante `--enable-auto-tool-choice --tool-call-parser hermes`.
- Uso como agente: el parser de razonamiento `qwen3` en vLLM permite separar trazas de pensamiento de la respuesta final.
- Multilingue en seis idiomas: ingles, coreano, espanol, aleman, japones y vietnamita.
- Razonamiento contextual en coreano y comprension documental destacados por el autor como puntos fuertes frente a modelos de tamano similar.
- Decodificacion especulativa asistida por la capa MTP del modelo base.

## Casos de uso

- Analisis de documentos en coreano: extraccion y resumen de contratos, facturas o informes en coreano con imagenes escaneadas, aprovechando el rendimiento destacado del modelo en razonamiento contextual en coreano y su ventana de 32.768 tokens.
- Atencion al cliente multilingue: gestion de conversaciones multi-turno en espanol, aleman, japones o vietnamita con modo thinking desactivado para reducir latencia en respuestas simples.
- Agentes de automatizacion con herramientas: integracion en vLLM con tool calling habilitado para que el modelo decida cuando invocar APIs, consultar bases de datos o ejecutar funciones en flujos multi-paso.
- Procesamiento de imagenes tecnicas: interpretacion de diagramas, capturas de pantalla o graficos en entornos de investigacion, con el encoder de vision en BF16 para preservar fidelidad.
- Evaluacion academica de cuantizacion: el repositorio publica divergencia KL, perplejidad y acuerdo top-1 frente a BF16, lo que lo convierte en una referencia para estudiar el impacto de NVFP4 en modelos multimodales de 33B.
- Asistentes de investigacion documental con razonamiento visible: el parser de razonamiento permite auditar la traza de pensamiento en tareas de analisis, util en entornos educativos donde la licencia NC es aplicable.
- Prototipado en una sola GPU de 48 GB: con 24,2 GB de pesos y 3,8 GB de KV cache, el modelo cabe en hardware de gama profesional como una RTX 6000 Ada o A6000, permitiendo experimentacion multimodal sin infraestructura de cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Metrica | NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 24,20 GB | no disponible |
| WikiText-2 KL | 0,03148 | no disponible |
| Chat KL | 0,04478 | no disponible |
| Held-out KL | 0,02934 | no disponible |
| Media KL | 0,03520 | no disponible |
| Acuerdo top-1 | 92,10% | referencia |
| Perplejidad WikiText-2 | 10,60 | 10,52 |
| Perplejidad Chat | 19,37 | 20,21 |
| Perplejidad Held-out | 8,17 | 8,04 |

Las metricas KL y top-1 se midieron en PyTorch con las escalas de peso que aplica vLLM, sobre ventanas de 512 tokens. El autor publica ademas `BENCHMARKS.md` y `accuracy-by-size.csv` con los numeros brutos.

## Requisitos de hardware

- VRAM estimada: 24,2 GB de pesos en NVFP4 mas 3,8 GB de KV cache para 32.768 tokens; vLLM consume aproximadamente 39 GB en total con los buffers de texto e imagen, por lo que el autor recomienda una GPU de 48 GB.
- GPUs recomendadas: NVIDIA DGX Spark (con `--gpu-memory-utilization 0.35`), tarjetas profesionales de 48 GB como RTX 6000 Ada o A6000. No se indica compatibilidad con A100/H100 en la informacion disponible, aunque NVFP4 esta orientado a hardware Blackwell.
- Consumer GPU: no cabe en GPUs de 24 GB o menos con la configuracion indicada; para equipos con menos VRAM el autor remite a la version GGUF.
- Opciones de despliegue: vLLM 0.34.0 (probado por el autor), variante GGUF disponible para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| EXAONE-4.5-33B (BF16) | 33B | no disponible | EXAONE 1.2 NC | Hugging Face (LGAI-EXAONE) |
| EXAONE-4.5-33B-NVFP4 (este) | 33B | 32.768 | EXAONE 1.2 NC | Hugging Face (Xylolabs) |
| EXAONE-4.5-33B-GGUF | 33B | no disponible | EXAONE 1.2 NC | Hugging Face (Xylolabs) |

No se dispone en la informacion proporcionada de datos de modelos alternativos de otros fabricantes para comparar parametros, contexto o rendimiento. La comparativa se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- Licencia restrictiva: EXAONE AI Model License Agreement 1.2 - NC prohibe explicitamente el uso comercial del modelo y de sus salidas, asi como utilizarlo para construir modelos que compitan con los de LG. Cualquier despliegue en produccion comercial queda descartado.
- Ambito de la licencia: los derechos de uso se limitan a investigacion y educacion, incluso en la version cuantizada.
- Cuantizacion W4A16: aunque el acuerdo top-1 con BF16 es del 92,10%, existe una perdida medible (perplejidad en chat ligeramente distinta y divergencia KL media de 0,0352) que puede afectar a tareas sensibles.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad factual.
- Contexto efectivo: la configuracion recomendada limita el contexto a 32.768 tokens; no se indica si el modelo soporta ventanas mayores.
- Cobertura idiomatica: se listan seis idiomas; no hay datos de rendimiento por idioma fuera de las referencias al coreano.
- Componentes no cuantizados: el encoder de vision y las capas de embeddings y salida permanecen en BF16, por lo que el ahorro de memoria se concentra en las capas de texto.
- Dependencia de version: el comando de despliegue se verifico con vLLM 0.34.0; otras versiones pueden requerir ajustes en los parsers de razonamiento y tool calling.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/EXAONE-4.5-33B-NVFP4
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B
- Version GGUF: https://huggingface.co/Xylolabs/EXAONE-4.5-33B-GGUF
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/exaone-4.5-33b-nvfp4/
- Informe tecnico arXiv: http://arxiv.org/abs/2604.08644
- Blog de LG AI Research: https://www.lgresearch.ai/blog/view?seq=641
- Repositorio GitHub de EXAONE 4.5: https://github.com/LG-AI-EXAONE/EXAONE-4.5
- Coleccion EXAONE 4.5 en Hugging Face: https://huggingface.co/collections/LGAI-EXAONE/exaone-45
- Repositorio vLLM: https://github.com/vllm-project/vllm
