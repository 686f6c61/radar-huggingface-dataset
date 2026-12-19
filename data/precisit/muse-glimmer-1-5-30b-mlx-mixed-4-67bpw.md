# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw es una cuantizacion de precision mixta del modelo multimodal denso meta-models/Muse-Glimmer-1.5-30B (29,78B parametros en BF16, contexto de 1M tokens y codificador visual ViT-G/14 de 50 capas), realizada por el usuario precisit para Apple Silicon mediante la libreria MLX. El modelo original es un transformer denso de tipo image-text-to-text con soporte de razonamiento, tool calling y contexto largo; esta version lo comprime a 16,20 GiB en disco (4,67 bits por peso efectivos) para que quepa en Macs de 24 GB de memoria unificada.

La relevancia de esta ficha radica en el metodo de cuantizacion: SegKGB, una combinacion de cuantizacion afin hibrida y MXFP4/MXFP8 guiada por sensibilidad de Fisher, que asigna mxfp4@32 a 30 proyecciones MLP y de salida con valores atipicos, protege capas sensibles de atencion (v_proj) a 6-8 bits y mantiene el torre de vision ViT-G/14 a 8@64. Segun la model card, supera al control uniforme de 4 bits en todas las metricas medidas (KL de 0,04095 frente a 0,05054, GSM8K 99,0 % frente a 98,0 %, HumanEval 98,4 % frente a 95,3 %) con menor huella en disco y menor pico de RAM. Se distribuye bajo licencia Apache 2.0 y carga en mlx-vlm estandar sin parches privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) con codificador visual ViT-G/14 de 50 capas |
| Parametros totales | 29,78B (modelo base en BF16); el recuento del repo cuantizado no esta verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (segun tags y model card) |
| Tipos de cuantizacion | Precision mixta SegKGB: afin hibrida + MXFP4/MXFP8; 4,67 bpw efectivos; mxfp4@32 en 30 proyecciones, 6-8 bits en v_proj/atencion, 8@64 en el ViT |
| Idiomas soportados | Ingles y multilingue (segun metadatos); la evaluacion de perplejidad incluye sueco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 17,4 GB (16,20 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,78B parametros con un codificador visual ViT-G/14 de 50 capas, disenado para tareas image-text-to-text con razonamiento, tool calling y ventana de contexto de hasta 1M tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion de esta variante es el proceso de cuantizacion SegKGB: una sensibilidad de Fisher multi-eje determinista de coste O(1-layer) calculada sobre dominios en, code y math (con beta = 1,0), seguida de una asignacion minimax tasa-distorsion sobre una escalera de 12 niveles que combina cuantizacion afin y MXFP4/MXFP8. Ademas, la model card menciona decodificacion especulativa DFlash-2 mediante un modelo asistente companion de 4 bits (precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit), que acelera la decodificacion entre 1,92x y 2,24x con coincidencia exacta de prefijo.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text) con el codificador ViT-G/14; la model card reporta 4/4 sondas deterministas de vision superadas en M5 Max y M6.
- Generacion de codigo: HumanEval-64 con 63/64 aciertos (98,4 %) en modo greedy.
- Matematicas: GSM8K-100 con 99/100 aciertos (99,0 %) en modo greedy.
- Soporte de tool calling / function calling (segun tags).
- Contexto largo de hasta 1M tokens; recuperacion needle a 64K con KV en Q8 superada.
- Capacidades multilingues (tags en, multilingual; evaluacion de perplejidad en ingles y sueco).
- Modo de razonamiento configurable (la model card cita reasoning_effort="low" en sus pruebas) y etiquetas think.
- Decodificacion especulativa DFlash-2 con modelo asistente companion.

## Casos de uso

- Asistente local en Mac de 24 GB: el modelo ocupa 16,20 GiB en disco y 18,60 GiB de pico en RAM a 1K de contexto, por lo que puede ejecutarse de forma totalmente local en un Mac con memoria unificada de 24 GB, algo inviable con el BF16 de 55,46 GiB.
- Analisis de documentos e imagenes: al combinar entrada image-text-to-text con contexto de 1M tokens, permite procesar capturas, diagramas o paginas escaneadas junto a documentos extensos en una sola ventana.
- Atencion al cliente automatizada: las conversaciones multi-turno con historial largo se benefician de la ventana de 1M tokens y del soporte de tool calling para consultar sistemas externos.
- Generacion de codigo en pipelines de desarrollo: con 98,4 % en HumanEval-64 y soporte de function calling, es adecuado para autocompletado, generacion de tests y agentes de edicion de codigo en entornos locales.
- Razonamiento matematico asistido: el 99,0 % en GSM8K-100 lo hace util para tutoria o resolucion de problemas paso a paso con etiquetas think.
- Recuperacion sobre corpus largos: la prueba needle a 64K con KV Q8 superada permite usarlo como motor de preguntas y respuestas sobre bases documentales extensas en 32 GB de RAM.
- Prototipado de agentes multimodales en Apple Silicon: la carga directa en mlx-vlm estandar (PR #3022) y la decodificacion especulativa DFlash-2 (72,78 tok/s en M5 Max) facilitan iteracion rapida en local.

## Benchmarks y rendimiento

Perplejidad y KL a 32.768 tokens frente al profesor BF16 (55,46 GiB):

| Dominio | BF16 PPL | Uniforme 4@64 (16,50 GiB) | 4.67bpw (16,20 GiB) |
|---|---:|---:|---:|
| Ingles (en) | 9,562 | 10,023 | 9,873 |
| Sueco (sv) | 5,865 | 6,057 | 6,015 |
| Codigo (code) | 3,253 | 3,373 | 3,355 |
| Recent-2026 | 4,978 | 5,223 | 5,091 |
| KL global / Top-1 | 0,00000 / 100 % | 0,05054 / 91,57 % | 0,04095 / 92,19 % |

Capacidades (reasoning_effort="low", greedy, temp=0,0):

| Prueba | BF16 | Uniforme 4@64 | 4.67bpw |
|---|---:|---:|---:|
| GSM8K-100 | 98,0 % | 98,0 % | 99,0 % |
| HumanEval-64 | 95,3 % | 95,3 % | 98,4 % |
| Vision (4 sondas ViT-G/14) | — | — | 4/4 |
| Needle 64K Q8-KV | — | — | PASS |

Velocidad y memoria (mlx-vlm PR #3022, mlx 0.33.0):

| Hardware | Contexto y KV | Prompt (tok/s) | Decode (tok/s) | Pico RAM (GiB) |
|---|---|---:|---:|---:|
| Apple M5 Max (128 GB) | 1K, BF16 KV | 1.055,3 | 32,50 | 18,60 |
| Apple M5 Max (128 GB) | 1K, DFlash-2 (assistant-4bit) | — | 72,78 | 20,42 |
| Apple M5 Max (128 GB) | 16K, BF16 KV | 1.052,0 | 31,41 | 19,26 |
| Apple M5 Max (128 GB) | 16K, Q8 KV | 984,9 | 31,04 | 21,10 |
| Apple M5 Max (128 GB) | 64K, Q8 KV | 719,6 | 27,91 | 28,59 |
| Apple M6 (32 GB) | 1K, BF16 KV | 269,8 | 9,85 | 18,32 |
| Apple M6 (32 GB) | 1K, DFlash-2 (assistant-4bit) | — | 18,96 | 20,18 |

La model card tambien reporta que el BF16 rinde 10,29 tok/s en M5 Max a 1K (26,24 con DFlash-2, 2,55x), y que el control uniforme 4@64 rinde 32,14 tok/s (73,31 con DFlash-2, 2,28x).

## Requisitos de hardware

- VRAM/RAM estimada: 16,20 GiB en disco; pico de 18,60 GiB a 1K con KV BF16, 19,26 GiB a 16K, 21,10 GiB a 16K con KV Q8 y 28,59 GiB a 64K con KV Q8.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX); probado en Apple M5 Max de 128 GB y Apple M6 de 32 GB.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada a 1K-16K; para 64K se recomienda un Mac de 32 GB.
- Opciones de despliegue: mlx-vlm estandar (PR #3022) con mlx 0.33.0; no es compatible con vLLM, llama.cpp, Ollama ni TGI al ser pesos MLX.
- Latencia y throughput: 32,50 tok/s en M5 Max a 1K (72,78 tok/s con DFlash-2, 2,24x); 9,85 tok/s en M6 de 32 GB (18,96 tok/s con DFlash-2, 1,92x); prompt a 1.055,3 tok/s en M5 Max a 1K.

## Comparativa con modelos similares

| Modelo | Tamano en disco | bpw efectivo | KL 32k vs BF16 | Top-1 | GSM8K-100 | HumanEval-64 | Mac objetivo |
|---|---:|---:|---:|---:|---:|---:|---|
| BF16 (referencia upstream) | 55,46 GiB | 16,00 | 0,00000 | 100,00 % | 98,0 % | 95,3 % | 96-128 GB |
| Uniforme 4-bit (4@64) | 16,50 GiB | 4,76 | 0,05054 | 91,57 % | 98,0 % | 95,3 % | 24 GB |
| 6.35bpw (SegKGB) | 22,00 GiB | 6,35 | 0,00465 | 97,48 % | 97,0 % | 96,9 % | 32 GB+ |
| 4.67bpw (este modelo) | 16,20 GiB | 4,67 | 0,04095 | 92,19 % | 99,0 % | 98,4 % | 24 GB |
| 3.61bpw (SegKGB) | 12,50 GiB | 3,61 | 0,17730 | 84,35 % | 98,0 % | 92,2 % | 16 GB |

Todos comparten la misma licencia Apache 2.0 y el mismo modelo base. La model card senala que la version oficial NVFP4 de Meta no puede cargarse actualmente en mlx-vlm estandar porque aplica escalas globales NVFP4 a embed_tokens, algo que mlx_vlm/quantization/nvfp4.py rechaza; por eso el control uniforme 4@64 sirve de referencia equivalente en MLX.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo base de Meta, hereda los sesgos de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion especificas para esta variante; la cuantizacion degrada la perplejidad de 9,562 a 9,873 en ingles y el Top-1 baja al 92,19 %.
- Limitaciones de contexto o idioma: la evaluacion de idiomas se limita a ingles y sueco; el soporte multilingue no esta cuantificado. El contexto de 1M tokens no se ha probado mas alla de la recuperacion needle a 64K, y a 64K el pico de RAM sube a 28,59 GiB, superando Macs de 24 GB.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la model card indica que se incluyen el LICENSE y el USAGE_POLICY.md originales sin modificar, aunque el contenido de USAGE_POLICY.md no se reproduce.
- Caveats para produccion: los pesos son exclusivos de Apple Silicon (MLX) y no funcionan en GPU NVIDIA ni en frameworks de servidor habituales; la decodificacion especulativa DFlash-2 requiere el modelo asistente companion de 1,59 GiB; el repo es reciente (creado el 19-12-2026) con 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- El recuento de parametros del repo cuantizado no esta verificado; no deben inferirse tamanos de memoria a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 6.35bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Variante 3.61bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Modelo asistente DFlash-2: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Visualizacion de asignacion de bits (TensorLens): https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Paper referenciado (arxiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
