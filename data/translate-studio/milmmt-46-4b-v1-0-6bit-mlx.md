# translate-studio/MiLMMT-46-4B-v1.0-6bit-MLX

## Resumen

MiLMMT-46-4B-v1.0-6bit-MLX es una cuantizacion de 6 bits en formato MLX del modelo de traduccion automatica MiLMMT-46-4B-v1.0, desarrollado por Xiaomi Research (xiaomi-research). Esta version concreta la publica el usuario translate-studio para ejecutar traduccion neuronal en dispositivo (on-device) sobre Apple Silicon, incluidos iPhone y iPad, dentro de la aplicacion Translate Studio. El modelo base parte de la arquitectura Gemma3ForConditionalGeneration con una torre de vision SigLIP; esta conversion es exclusivamente de texto, ya que elimina `vision_tower` y `multi_modal_projector` y conserva unicamente el modelo de lenguaje, reduciendo el peso de 8,6 GB en bf16 (con vision) a unos 3,0 GB.

El modelo cubre 46 idiomas y esta disenado especificamente para traduccion automatica, no como modelo generalista. Su interes practico reside en que demuestra que una cuantizacion de 6 bits con group-size 64 (6,501 bits por peso) permite llevar un traductor multilingue de calidad cercana a bf16 a un telefono movil sin servidor ni cuenta de usuario. El checkpoint cuenta con 3.880.263.168 parametros y el repositorio ocupa 3,2 GB.

Es relevante ahora porque ilustra la madurez de las tecnicas de cuantizacion post-entrenamiento aplicadas a traduccion multilingue: el autor del modelo base publico un articulo (arXiv:2608.10812) sobre post-entrenamiento sin referencias para traduccion automatica multilingue en modelos abiertos, y esta ficha de cuantizacion demuestra que la perdida de calidad en 5 bits es estadisticamente indistinguible de bf16 en FLORES+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 3 (Gemma3ForConditionalGeneration, torre de vision eliminada) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64, affine (6,501 bits/peso); existen builds de 5 bits y 4 bits del mismo autor |
| Idiomas soportados | 46 idiomas (ver lista en la seccion de capacidades) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | MLX safetensors |
| Tamano del repositorio | 3,2 GB (pesos ~3,0 GB) |
| Modalidad | solo texto (torre de vision eliminada) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base es un Gemma3ForConditionalGeneration, es decir, un transformer decoder-only de la familia Gemma 3 con una torre de vision SigLIP acoplada mediante un proyector multimodal. Esta version cuantizada descarta ambos componentes visuales y conserva exclusivamente el modelo de lenguaje, de ahi que pase de 8,6 GB en bf16 con vision a unos 3,0 GB tras la cuantizacion a 6 bits. La cuantizacion es affine con group size 64, lo que resulta en 6,501 bits efectivos por peso.

El entrenamiento del modelo base se describe en el articulo "Reference-Free Post-Training of Open Large Language Models for Multilingual Machine Translation" (Han et al., 2026, arXiv:2608.10812), que propone un esquema de post-entrenamiento sin referencias para traduccion multilingue. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF o DPO empleados. La innovacion tecnica destacable de esta ficha concreta no esta en el entrenamiento sino en el proceso de cuantizacion: el autor midio la degradacion de cada nivel de bits contra el modelo bf16 sobre FLORES+ devtest (en→X, 45 idiomas × 100 frases, chrF++ con bootstrap pareado de sacrebleu sobre 2.000 remuestreos), estableciendo que 5 bits ya es indistinguible de bf16 (Δ −0,04, p = 0,20) y que 4 bits degrada de forma medible (Δ −0,88, p = 0,0005).

## Capacidades

- Traduccion automatica de texto entre 46 idiomas, con direccion controlada mediante prompt explicito de idioma origen y destino.
- Traduccion multilingue bidireccional: la lista incluye arabe, azeri, bulgaro, bengali, catalan, checo, danes, aleman, griego, ingles, espanol, persa, finlandes, frances, hebreo, hindi, croata, hungaro, indonesio, italiano, japones, kazajo, jemer, coreano, laosiano, malayo, birmano, noruego, neerlandes, polaco, portugues, rumano, ruso, eslovaco, esloveno, sueco, tamil, tailandes, tagalo, turco, urdu, uzbeko, vietnamita, cantonés, chino simplificado y chino tradicional.
- Generacion de texto condicionada por prompt de traduccion, sin plantilla de chat: el `chat_template.jinja` del checkpoint simplemente concatena contenidos, sin marcadores de turno.
- No soporta vision en esta version (la torre SigLIP y el proyector multimodal fueron eliminados).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni capacidades de audio.
- Inferencia en dispositivo sobre Apple Silicon mediante MLX, incluidos iPhone y iPad.

## Casos de uso

- Traduccion en dispositivo en aplicaciones moviles: el modelo cabe en ~3,0 GB y se ejecuta con MLX en iPhone y iPad dentro de Translate Studio, lo que permite traducir texto sin conexion, sin servidor y sin cuenta de usuario, preservando la privacidad del contenido.
- Traduccion de texto y fotos en la app de referencia: aunque esta version es solo texto, el ecosistema de la app combina traduccion de texto y de fotos; esta build cubre la ruta de texto con 46 idiomas.
- Traduccion de documentacion tecnica multilingue: con prompts del tipo "Translate this from English to Spanish", el modelo puede procesar parrafos de manuales y fichas de producto en lotes, y su calidad en 5 bits medida sobre FLORES+ (chrF++ medio 53,83) sugiere un rendimiento adecuado para contenido informativo.
- Localizacion de interfaces y cadenas de aplicacion: la ventana de contexto no esta documentada, pero el modelo acepta frases y parrafos independientes, por lo que encaja en pipelines de localizacion que traducen cadenas una a una con control explicito del par de idiomas.
- Traduccion de correspondencia y mensajeria personal: al ejecutarse localmente en el dispositivo, es adecuado para traducir correos o mensajes con contenido sensible que no deberia salir del terminal.
- Procesamiento por lotes en estaciones de trabajo Apple Silicon: mediante `mlx_lm` se pueden lanzar traducciones masivas en un Mac con chip de la serie M, aprovechando la memoria unificada para mantener el modelo residente y traducir grandes volumenes de segmentos.
- Evaluacion y validacion de cuantizacion: este build de 6 bits esta pensado para quien quiera margen adicional frente a 5 bits en cargas distintas al texto periodistico de FLORES+, o para validar el comportamiento de la escalera de cuantizacion (bf16, 5 bits, 4 bits, 6 bits) en sus propios datos.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a la escalera de cuantizacion medida sobre FLORES+ devtest, direccion en→X, 45 idiomas × 100 frases (4.500 segmentos por nivel), con chrF++ contra referencias humanas y bootstrap pareado de sacrebleu (2.000 remuestreos):

| Nivel | Tamano | chrF++ medio | Δ vs bf16 (agrupado) | p | Idiomas por debajo de bf16 |
|---|---|--:|--:|--:|--:|
| bf16 (referencia) | 7,3 GB | 53,86 | — | — | — |
| 5 bits | 2,70 GB | 53,83 | −0,04 | 0,20 | 23 / 45 |
| 4 bits | 2,22 GB | 53,06 | −0,88 | 0,0005 | 40 / 45 |

El nivel de 6 bits, que corresponde a esta ficha, no fue evaluado directamente: su posicion por encima del umbral se infiere de la medicion en 5 bits y de la monotonicidad del error de cuantizacion respecto al numero de bits. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: ~3,0 GB para los pesos en 6 bits, mas overhead de activaciones y cache KV (no cuantificado en la informacion disponible).
- GPU y aceleradores recomendados: Apple Silicon (serie M1, M2, M3, M4) mediante MLX; el modelo esta pensado para iPhone y iPad, asi que cabe en dispositivos moviles modernos de Apple.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de memoria si se convierte a otro formato, aunque el formato publicado es MLX y esta orientado a Apple Silicon.
- Opciones de despliegue: `mlx_lm` (load y generate), aplicacion Translate Studio en iOS/iPadOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiLMMT-46-4B-v1.0-6bit-MLX (este) | 3,88 B | no disponible | MLX safetensors 6 bits | Gemma Terms | Solo texto, 46 idiomas, on-device Apple |
| MiLMMT-46-4B-v1.0-5bit-MLX | 3,88 B | no disponible | MLX safetensors 5 bits | Gemma Terms | 2,70 GB; indistinguible de bf16 en FLORES+ (Δ −0,04) |
| MiLMMT-46-4B-v1.0-4bit-MLX | 3,88 B | no disponible | MLX safetensors 4 bits | Gemma Terms | 2,22 GB; degradacion medible (Δ −0,88) |
| xiaomi-research/MiLMMT-46-4B-v1.0 (base) | 3,88 B | no disponible | safetensors bf16 | Gemma Terms | 7,3 GB en texto, 8,6 GB con vision; multimodal |

No se dispone de datos de benchmarks comparativos frente a otros modelos de traduccion (NLLB, SeamlessM4T, MADLAD-400) en la informacion proporcionada.

## Limitaciones y advertencias

- Esta version es solo texto: no traduce imagenes, aunque el modelo base si incorpora torre de vision.
- El nivel de 6 bits no fue evaluado directamente; su calidad se infiere por monotonicidad respecto a 5 bits, no por medicion.
- El autor recomienda usar el build de 5 bits en la mayoria de casos: 6 bits cuesta 480 MB mas sin ganancia medible en FLORES+.
- Idiomas no soportados: peticiones dirigidas a telugu, marathi o gujarati devuelven hindi o devanagari fluido en lugar de un error; hay que filtrar a la lista de 46 idiomas y no confiar en que el modelo rechace.
- Los nombres de idioma deben escribirse exactamente como los lista la model card base (por ejemplo, "Chinese (Simplified)", "Chinese (Traditional)", "English").
- Problema de tokens de parada: `config.json` solo declara `eos_token_id: 1`, mientras que `generation_config.json` lista `[1, 106]` (106 es `<end_of_turn>`); los cargadores que lean solo `config.json` pueden no detenerse y llegar a `max_tokens`. Hay que respetar ambos.
- No hay plantilla de chat con marcadores de turno: el `chat_template.jinja` solo concatena contenidos, y el prompt debe seguir el formato plano documentado, sin token BOS.
- Licencia Gemma Terms of Use: se aplican las restricciones de uso, incluida la politica de usos prohibidos; el uso comercial esta sujeto a dichos terminos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Longitud de contexto no documentada: no se debe asumir una ventana concreta para documentos largos.
- El modelo esta especializado en traduccion; no es adecuado como modelo generalista de razonamiento o codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/translate-studio/MiLMMT-46-4B-v1.0-6bit-MLX
- Modelo base: https://huggingface.co/xiaomi-research/MiLMMT-46-4B-v1.0
- Build de 5 bits: https://huggingface.co/translate-studio/MiLMMT-46-4B-v1.0-5bit-MLX
- Articulo: https://arxiv.org/abs/2608.10812
- Aplicacion Translate Studio: https://apps.apple.com/app/id6790445523
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
