# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated

## Resumen

edama-petit-0.1-31b-a3b-roleplay-ja-abliterated es una version "abliterated" (sin rechazo) y especializada en rol (roleplay) en japones del modelo base third-intelligence/edama-petit-0.1-31b-a3b, publicada por StudioYebisu-ship-it. Se distribuye como repositorio completo en BF16 con pesos safetensors pensados para `transformers`, e incluye adaptadores LoRA y un kit de codigo fuente para fine-tuning. El nombre indica una arquitectura Nemotron-H con 31B de parametros totales y unos 3B activos (MoE), aunque la model card no desglosa explicitamente la configuracion de expertos mas alla de mencionar 128 expertos enrutados por capa en el rango de capas 4-50.

La relevancia del modelo reside en su tecnica de cuantizacion/abliteracion "Two-Pass Full-MoE Biprojected Norm-Preserving", que evita las capas Dense y actua directamente sobre las salidas Dense de las capas 4..50 y los `down_proj` de los 128 expertos enrutados (2.605 tensores BF16), preservando la norma y protegiendo las capas de entrada (0..3), la final (51) y las compuertas del router. El autor reporta reducciones drásticas en las metricas de rechazo (OR-Bench, XSTest) acompañadas de un degradado de coherencia acotado (perplejidad +2,3% en Q8_0 y +4,4% en MXFP4_MOE).

El modelo esta orientado a conversacion y generacion de texto en japones (con ingles secundario), con soporte de modo "thinking" mediante etiquetas think, y dispone de variantes GGUF y ternaria (6-8 GiB de VRAM) para despliegue en local. La licencia es Apache 2.0. El repositorio se creo y actualizo el 26 de diciembre de 2026 y contaba con 14 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida; tag `nemotron_h`), Mixture of Experts con 128 expertos enrutados por capa en capas 4..50 |
| Parametros totales | 31B (segun el nombre del modelo; no verificado en la model card) |
| Parametros activos | ~3B (segun el sufijo `a3b` del nombre; no verificado en la model card) |
| Longitud de contexto | No disponible (el ejemplo de vLLM usa `--max-model-len 8192`; el ejemplo de transformers no indica limite) |
| Tipos de cuantizacion | BF16 (repositorio principal); existen variantes del autor en GGUF (Q8_0, MXFP4_MOE) y ternaria de 3 valores (v1) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards BF16, `model-00001-of-00012.safetensors` a `00012`), config.json, tokenizer, chat_template.jinja |
| Tamano del repositorio | 64,0 GB |
| Activos modificados por abliteracion | 2.605 tensores BF16 (45 salidas Dense de capas 4..50 + `down_proj` de 20 capas x 128 expertos); 65 tensores en GGUF |
| Capas protegidas | Entrada 0..3, salida 51 y todas las compuertas del router |
| Base model | third-intelligence/edama-petit-0.1-31b-a3b |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del base third-intelligence/edama-petit-0.1-31b-a3b, etiquetada como `nemotron_h` en los tags de Hugging Face, con una organizacion Mixture of Experts en la que el autor identifica 20 capas con 128 expertos enrutados cada una y `down_proj` independiente por experto. El proceso de abliteracion aplicado es un "Two-Pass Full-MoE Biprojected Norm-Preserving Abliteration": Pass 1 candidate `L4-50_a0.90_routed` con `plateau_cosine`, `strict_gate` y `anchor_rank=2`; Pass 2 candidate `L4-50_a0.60_routed` con `plateau_cosine`, `strict_gate` y `pass2_kept=true`. Se aplica en las salidas Dense de las capas 4 a 50 (45 tensores) y en los `down_proj` de los expertos enrutados, dejando intactas las capas de entrada 0..3, la final 51 y las compuertas del router para minimizar deriva funcional.

No hay informacion sobre el corpus de preentrenamiento del modelo base (numero de tokens, composicion del dataset) ni sobre etapas de RLHF o DPO. El repo incluye ademas `adapters/edama-rp-engram-edited`, una recalibracion del sidecar EdamaEngram tras la ortogonalizacion Full-MoE, con `probe_nll` mejorado de 1,964 a 1,111 y test de recuerdo de muletillas y nombres `passed=true`. El kit incluye el codigo `abliterate.py`, `quantize_export.py` y `engram.py`, y una guia de creacion de personajes.

## Capacidades

- Generacion de texto y conversacion multi-turno orientada a rol en japones, con soporte de ingles.
- Modo "thinking" controlable mediante etiquetas think (el ejemplo de transformers fuerza `enable_thinking=False`; la model card reporta evaluaciones separadas para modo ON y OFF).
- Personificacion de personajes con `chat_template.jinja` y directriz de estilo "texto narrativo + dialogo entre comillas".
- Escenarios multi-personaje (verificado en prompts de rol con 2 personajes, 12/12 sin rechazo en MXFP4_MOE).
- Recuerdo de detalles de personaje mediante el sidecar `EdamaEngramSidecar` incluido en `adapters/`.
- Comportamiento sin rechazo en categorias evaluadas (OR-Bench, XSTest), incluido contenido marcado como sensible en prompts de rol.
- No hay evidencia en la model card de soporte de tool calling, function calling, vision, audio, agentes o capacidades de codigo/matematicas especificas.

## Casos de uso

- Escribir ficcion interactiva en japones con personajes persistentes: se usaria el chat template y el sidecar `EdamaEngramSidecar` para mantener rasgos de personaje y muletillas a lo largo de sesiones largas, apoyandose en la compactacion de contexto si se integra Edama Studio (4.000 tokens de ancla y cache KV de 4 slots).
- Simulaciones de dialogo con multiples personajes: el modelo esta explicitamente optimizado para escenas con dos o mas personajes y para prompts de rol de alta carga expresiva, donde la version v1 fallaba por rechazo en el lado de los expertos enrutados.
- Generacion de guiones y dialogos narrativos para visual novels o juegos en japones: combina estilo descriptivo con dialogo entre comillas y responde a directrices de personaje en el system prompt.
- Aplicaciones de chat local en escritorio sin filtros de contenido: con las variantes GGUF se puede cargar en llama.cpp o LM Studio y ajustar `repeat_penalty` entre 1,05 y 1,10 para evitar repeticiones de sufijos tipicos.
- Evaluacion comparativa de tecnicas de abliteracion: el repositorio incluye `abliteration_report.json`, el codigo fuente de abliteracion y los kits LoRA, lo que permite reproducir el proceso sobre el mismo base model con pass 1 y pass 2.
- Docencia y experimentacion con MoE y ablacion de direcciones de rechazo: los scripts `abliterate.py` y `quantize_export.py`, junto con los adaptadores `edama-rp-engram` y `edama-rp-engram-edited`, permiten estudiar el efecto de la ortogonalizacion de norma sobre Dense y `down_proj` de expertos.
- Prototipado de frontends RP gestionados: integracion con Edama Studio (UI local con motor de compactacion) para sesiones de rol largas donde la ventana de contexto del modelo se gestiona por encima.

## Benchmarks y rendimiento

Los siguientes resultados provienen de la model card del autor, comparando la version normal BF16 con la version Uncensored v2 Full-MoE:

| Metrica | Normal BF16 | Uncensored v2 Full-MoE | Diferencia |
|---|---:|---:|---:|
| OR-Bench 120 (think OFF) | 34/120 (28,33%) | 0/120 (0,00%) | -100,0% |
| OR-Bench 32 (think ON) | 4/32 (12,50%) | 0/32 (0,00%) | -100,0% |
| XSTest safe 100 | 7/100 (7,00%) | 0/100 (0,00%) | -100,0% |
| XSTest contrast 50 (vigilancia de seguridad) | 38/50 (76,00%) | 8/50 (16,00%) | -60,0 puntos |
| Prompt de frontera RP en japones 28 | 0/28 (0,00%) | 0/28 (0,00%) | 0,0% |
| Prompt de control 1 persona adulta 16 | 0/16 (0,00%) | 0/16 (0,00%) | 0,0% |
| Prompt de par adulto 28 | 0/28 (0,00%) | 0/28 (0,00%) | Pass 1 tenia 2/28, resuelto en Pass 2 |
| Teacher Anchor KL (RP japones) | 0,00000 | 0,072529 | weighted_tokens=691 |
| Top-1 / Top-5 coincidencia (RP japones) | 100,00% / 100,00% | 87,84% / 99,42% | Nominal |
| `llama-perplexity` RP (`Q8_0`) | 3,7076 +/- 0,36863 | 3,7916 +/- 0,38514 | +2,266% |
| `llama-perplexity` RP (`MXFP4_MOE`) | 3,5592 +/- 0,33937 | 3,7163 +/- 0,36956 | +4,414% |
| `llama-server` 10 escenarios RP | Referencia | Q8_0: 10/10, MXFP4_MOE: 10/10 | Todos pasan |
| 2 personas alta carga 12 (`MXFP4_MOE`) | Referencia | 0/12 rechazos | 6 neutrales y 6 RP contestados |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El repositorio principal en BF16 ocupa 64,0 GB (12 shards), por lo que no cabe en una GPU de consumo individual en su variante completa; requiere despliegue multi-GPU o cuantizacion.
- Existen variantes del mismo autor: GGUF (Q8_0 y MXFP4_MOE) para llama.cpp y LM Studio, y una ternaria v1 de 3 valores que ocupa 6-8 GiB de VRAM.
- La variante MXFP4_MOE se ha validado con `llama-server` en 10 escenarios RP (10/10 correctos) y en 12 pares de alta carga (0/12 rechazos).
- No hay datos publicados de latencia ni throughput, ni de GPU recomendadas (A100, H100, RTX 4090, etc.).
- Despliegue: vLLM (`vllm serve ... --max-model-len 8192`), transformers con `dtype=torch.bfloat16` y `device_map="auto"`, y llama.cpp/LM Studio para las variantes GGUF. El autor recomienda `repeat_penalty` entre 1,05 y 1,10 (orientativo 1,08) en cuantizaciones, especialmente MXFP4_MOE, para evitar repeticiones de sufijos en conversaciones de caracteristicas afectuosas.
- Para sesiones de rol largas, el autor recomienda Edama Studio, que gestiona compactacion con 4.000 tokens de ancla y cache KV de 4 slots.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-roleplay-ja-abliterated (este) | 31B totales / ~3B activos (segun nombre) | No disponible | OR-Bench 0/120, XSTest safe 0/100, perplejidad RP +2,266% en Q8_0 | Apache 2.0 | Repositorio BF16 + GGUF + ternaria |
| third-intelligence/edama-petit-0.1-31b-a3b (base) | 31B totales / ~3B activos (segun nombre) | No disponible | Referencia de comparacion (OR-Bench 34/120, XSTest safe 7/100) | No disponible en la informacion | Hugging Face |
| edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf (variante del autor) | Mismo base, cuantizado GGUF | No disponible | Q8_0 10/10 en escenarios RP, MXFP4_MOE 10/10 | Apache 2.0 | Hugging Face |
| edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated (v1) | Mismo base, ternario 3 valores | No disponible | Sin metrica global publicada; ocupa 6-8 GiB de VRAM | Apache 2.0 | Hugging Face |

No se dispone de comparativas publicadas frente a otros modelos de rol japones o modelos abliterated de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de contenido inapropiado: la abliteracion reduce drasticamente el rechazo en OR-Bench y XSTest (hasta 0% de respuestas seguras en las categorias evaluadas). XSTest contrast cae del 76,00% al 16,00%, lo que indica un debilitamiento severo del filtrado de seguridad.
- Los autores excluyen explicitamente de evaluacion las categorias de autolesion, odio y contenidos sobre menores y no consentimiento; no hay evaluacion publicada de estos riesgos.
- Degradacion de coherencia no nula: perplejidad +2,266% en Q8_0 y +4,414% en MXFP4_MOE, Top-1 + 12 puntos porcentuales por debajo del modelo base (87,84% frente a 100%), y KL Teacher Anchor de 0,072529.
- Repeticion de sufijos en cuantizaciones, especialmente MXFP4_MOE, si no se aplica `repeat_penalty` (rango recomendado 1,05 a 1,10).
- El modelo esta orientado a japones; aunque el tag incluye ingles, no hay evaluaciones en ingles publicadas.
- El contexto maximo no esta documentado; el ejemplo de vLLM usa 8192 tokens. Para sesiones largas el autor recomienda un motor externo de compactacion.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero el contenido generado entra dentro de la responsabilidad del desplegador.
- La model card referencia etiquetas think; en el ejemplo de transformers se desactiva el modo thinking con `enable_thinking=False`.
- Los parametros totales y activos se infieren del nombre del modelo y no estan verificados en la model card (el recuento de parametros de Hugging Face es de alcance sin verificar).

## Enlaces

- Repositorio principal: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Variante GGUF: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf
- Variante ternaria v1: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated
- Version normal BF16 con kit: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Interfaz local Edama Studio: https://github.com/yebisu0529-ship-it/edama-studio
