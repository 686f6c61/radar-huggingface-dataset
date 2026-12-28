# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw es una cuantizacion de precision mixta del modelo multimodal denso `meta-models/Muse-Glimmer-1.5-30B` (29,78 mil millones de parametros, contexto de 1M tokens, codificador visual ViT-G/14 de 50 capas), realizada por el usuario independiente `precisit` para Apple Silicon sobre la libreria MLX. El modelo base resuelve tareas de imagen-a-texto, razonamiento, generacion de codigo, matematicas y tool calling en un unico modelo denso de gran ventana de contexto.

Su relevancia practica es que comprime los pesos BF16 de 55,46 GiB a 16,20 GiB en disco con un coste de fidelidad bajo: el autor reporta un KLD medio a 16K de 0,03132 (P99 0,404) y un 93,63 % de coincidencia Top-1 frente a BF16 en `precisit_eval_v3`, con cero sobrecoste en disco, RAM o tiempo de ejecucion respecto a su version anterior. Esto lo convierte en una opcion viable para Macs de 24-32 GB de memoria unificada que no pueden cargar el modelo original.

La cuantizacion usa el metodo propietario SegKGB v2.5 (escalado de canal AWQ absorbido sin coste de ejecucion mas asignacion minimax de sensibilidad en cuatro ejes Winsorized-VJP) y carga directamente en `mlx-vlm` estandar sin parches privados. La licencia es Apache 2.0, heredada sin modificaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (modelo de texto + codificador visual ViT-G/14 de 50 capas) |
| Parametros totales | 29,78 mil millones (modelo base) |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | 1M tokens (contexto de 64K verificado con vision y KV en BF16) |
| Tipos de cuantizacion | Precision mixta 4,67 bpw efectivos: MXFP4 a 32 en ~30 proyecciones MLP/salida, `v_proj` y atencion a 6-8 bits, torre de vision a 8 bits con grupo 64; tambien calificada como 4-bit |
| Idiomas soportados | Ingles y multilingue (sin listado cerrado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), repo de 34,8 GB en total; 16,20 GiB en disco para los pesos cargados |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,78 mil millones de parametros con codificador de vision ViT-G/14 de 50 capas y ventana de contexto de 1 millon de tokens. No es Mixture of Experts, por lo que todos los parametros participan en cada paso de inferencia. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion destacable que aporta esta publicacion es el pipeline de cuantizacion para MLX, no el entrenamiento: SegKGB v2.5 combina escalado de canal AWQ absorbido (con busqueda `search_ABC`) y asignacion minimax de sensibilidad en cuatro ejes. El asignador reserva `mxfp4@32` para unas 30 proyecciones de MLP y salida con valores atipicos, mantiene `v_proj` y capas de atencion a 6-8 bits y conserva la torre de vision a 8 bits con grupo de 64, ademas de dejar `embed_tokens` en afin. La version v2.5 cambio la afinidad de `joint-awq-w5-4axis` y redujo el KLD medio a 16K de 0,0385 a 0,03132 sin coste adicional; la v2.0 original queda fijada en la etiqueta git `v2.0` (commit `9958d92f66`). El autor incluye un companero de decodificacion especulativa, DFlash-2 (`assistant-MLX-4bit`, 1,59 GiB), que acelera la decodificacion entre 1,59x y 2,55x en M5 Max y entre 1,60x y 2,30x en M6.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre entradas de texto e imagen (pipeline `image-text-to-text`).
- Codigo: HumanEval+ reportado en 89,6 % (164 tareas) por el autor.
- Matematicas: MATH-500 niveles 4-5 reportado en 91,7 % (110/120) en modo `strict-v2` a 4096 tokens.
- Tool calling / function calling: 11/12 en la evaluacion de llamadas a herramientas del autor.
- Soporte de agentes y razonamiento encadenado, con etiquetas think segun las etiquetas del modelo.
- Capacidades multilingues: evaluaciones suecas ScaLA-sv 81,5 % y Belebele-sv 95,0 % reportadas; el resto de idiomas no esta cuantificado.
- Capacidad visual: codificador ViT-G/14 de 50 capas, evaluado en 4/4 pruebas Vision-4 en Apple M6.
- Contexto largo: paso de aguja a 64K verificado con vision y KV en BF16, pico de 18,7 GiB.
- Decodificacion especulativa mediante el companero DFlash-2.
- Ejecucion en Apple Silicon con `mlx-vlm` estandar (PR #3022), sin parches privados.

## Casos de uso

- Analisis de documentos escaneados y facturas en local: el modelo acepta imagen y texto y mantiene 1M tokens de contexto, lo que permite cargar un contrato o un lote de paginas en una sola sesion sin trocear en exceso.
- Asistente de codigo en un Mac de desarrollo: con HumanEval+ del 89,6 % y tool calling 11/12, puede integrarse en flujos de edicion asistida y ejecucion de herramientas locales sin enviar codigo a la nube.
- Razonamiento matematico y tutorizacion paso a paso: el 91,7 % en MATH-500 niveles 4-5 y el modo de razonamiento permiten resolver problemas con traza explicita para uso educativo o de validacion.
- Revision de capturas de pantalla y diagramas tecnicos: el pipeline multimodal admite entrada de imagen; un agente puede describir un diagrama y responder preguntas sobre el en el mismo hilo.
- Atencion al cliente multilingue con contexto largo: la ventana de 1M tokens permite arrastrar el historial completo de un cliente y documentacion de producto; el rendimiento sueco (ScaLA-sv 81,5 %, Belebele-sv 95,0 %) respalda escenarios nordicos, aunque conviene validar el resto de idiomas.
- Procesamiento de corpus extensos en local con privacidad: al ejecutarse en MLX sobre hardware Apple sin salida de datos, encaja en entornos con restricciones de residencia de datos, por ejemplo analisis de expedientes.
- Pipelines de agentes con codigo y herramientas: el modelo puede emitir llamadas a funciones y encadenar varios pasos; en un M5 Max con DFlash-2 se alcanzan 72,8 tok/s de decodificacion para interactividad.
- Prototipado rapido en portatiles de 24-32 GB: con 16,20 GiB en disco, cabe en Macs de gama alta de consumo sin GPU dedicada, util para evaluar el modelo antes de desplegar la version mayor de 6,35 bpw.

## Benchmarks y rendimiento

Datos reportados por el autor en `precisit_eval_v3` (16K de contexto salvo que se indique lo contrario):

| Metrica | Este modelo (4,67bpw) | QAT INT4 de Meta en LM Studio | BF16 de referencia | 6,35bpw v2.5 | 3,61bpw v2.5 |
|---|---|---|---|---|---|
| KLD medio a 16K | 0,03132 | 0,05931 | 0,00000 | 0,00336 | 0,10731 |
| KLD P99 a 16K | 0,404 | 0,847 | — | — | — |
| Coincidencia Top-1 vs BF16 | 93,63 % | — | 100,0 % | 97,3 % | 87,6 % |
| GPQA-Diamond (198) | 84,3 % (167/198) | — | 82,3 % | 83,3 % | 82,3 % |
| MATH-500 L4-5 (120, 4K strict-v2) | 91,7 % (110/120) | — | 89,2 % | 89,2 % | 88,3 % |
| HumanEval+ (164) | 89,6 % | — | 90,2 % | 89,0 % | 90,2 % |
| Tool-Call (12) | 11/12 | — | — | — | — |
| ScaLA-sv | 81,5 % | — | — | — | — |
| Belebele-sv | 95,0 % | — | — | — | — |

Rendimiento medido:

| Plataforma | Prefill / decodificacion (1K) | Pico de memoria | Notas |
|---|---|---|---|
| Apple M5 Max (128 GB) | 1.054 / 32,4 tok/s | 17,3 GiB | 72,8 tok/s con DFlash-2; 18,7 GiB a 64K |
| Apple M6 (32 GB) | 316 / 9,6 tok/s | 17,0 GiB | Limite de GPU elevado por encima de 29 GiB |

El autor afirma que el modelo consigue un KLD 1,89x menor que el INT4 con QAT de Meta a la misma memoria cargada (16,2 GiB) y un P99 2,10x menor. La propia model card matiza que el GGUF `UD-IQ4_XS` de 14,6 GiB solo texto de Unsloth obtiene un KLD 1,81x menor, mientras que este modelo prellena 1,48x mas rapido en M5 Max y decodifica a la misma velocidad; los intervalos de confianza se solapan en este tramo de tamano.

## Requisitos de hardware

- Memoria: 16,20 GiB en disco y 17,0-17,3 GiB de pico a 1K con vision cargada; 18,7 GiB de pico a 64K con vision y KV en BF16.
- Mac objetivo declarado: 24-32 GB de memoria unificada. El autor indica que el modelo no se ha probado aun en un Mac de 24 GB y que, a ese tamano, 64K o el drafter DFlash-2 pueden requerir elevar el limite de memoria de GPU por encima del valor por defecto de macOS.
- Medido en Apple M5 Max de 128 GB (17,3 GiB de pico a 1K) y Apple M6 de 32 GB (17,0 GiB de pico a 1K, con limite de GPU por encima de 29 GiB).
- No se ha validado con vision en un Mac de 16 GB; el modelo hermano de 3,17 bpw es el destinado a 16 GB con `--no-vision`.
- Despliegue: exclusivamente MLX / `mlx-vlm` estandar (PR #3022). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta publicacion.
- Decodificacion especulativa opcional con el companero `assistant-MLX-4bit` (1,59 GiB en disco), con aceleraciones de 1,59x-2,55x en M5 Max y 1,60x-2,30x en M6.
- El formato NVFP4 oficial de Meta (`Muse-Glimmer-1.5-30B-NVFP4`) no carga actualmente en `mlx-vlm` estandar porque aplica escalas globales NVFP4 a `embed_tokens`.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (4,67bpw MLX) | 16,20 GiB en disco, 29,78B base | 1M | Apache 2.0 | KLD 0,03132; GPQA-D 84,3 %; MATH L4-5 91,7 %; HE+ 89,6 % | MLX, `mlx-vlm` |
| Familia propia 6,35bpw v2.5 | 22,00 GiB | 1M | Apache 2.0 | KLD 0,00336; Top-1 97,3 %; GPQA-D 83,3 % | MLX, `mlx-vlm` |
| QAT INT4 de Meta en LM Studio | 16,2 GiB cargados | 1M | Apache 2.0 | KLD 0,05931; P99 0,847 | MLX (LM Studio) |
| GGUF `UD-IQ4_XS` de Unsloth (solo texto) | 14,6 GiB | 1M | Apache 2.0 | KLD 1,81x menor que este modelo; prefill 1,48x mas lento en M5 Max | GGUF |
| BF16 de referencia | 55,46 GiB | 1M | Apache 2.0 | Base de comparacion (KLD 0; GPQA-D 82,3 %; HE+ 90,2 %) | MLX / BF16 |

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgos en la informacion disponible.
- El riesgo de alucinacion existe como en cualquier LLM denso; el caso de uso con imagenes y contexto largo aumenta la superficie de error si no se valida la salida.
- Los datos de rendimiento multilingue se limitan a sueco (ScaLA-sv y Belebele-sv); el soporte real del resto de idiomas no esta cuantificado y la model card solo etiqueta `en` y `multilingual`.
- Aunque la licencia Apache 2.0 permite uso comercial, la cuantizacion hereda el `USAGE_POLICY.md` del modelo base; conviene revisarlo antes de desplegar en produccion.
- La cuantizacion degrada la fidelidad frente a BF16 (Top-1 del 93,63 % y P99 KLD de 0,404), por lo que no es adecuada para tareas que dependan de precision exacta en contextos muy largos.
- La ejecucion esta restringida a Apple Silicon y a `mlx-vlm`; no hay soporte documentado para GPUs NVIDIA ni para otros servidores de inferencia.
- El pico de memoria a 64K (18,7 GiB) y el uso del drafter DFlash-2 pueden exigir elevar el limite de GPU de macOS, algo no verificado en Macs de 24 GB.
- El companion NVFP4 oficial de Meta no carga en `mlx-vlm` estandar, por lo que las comparaciones frente a esa version no son directas.
- El numero de descargas (857) y de likes (4) indica adopcion temprana; la comunida de validacion es pequena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Etiqueta v2.0 fijada: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw/tree/v2.0
- Coleccion de la familia SegKGB: https://huggingface.co/collections/precisit/muse-glimmer-15-30b-mlx-segkgb
- Mapa de bits interactivo (TensorLens): https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Coleccion en TensorLens: https://tensorlens.dev/collections/precisit/muse-glimmer-15-30b-mlx-segkgb
- Fact sheet PDF (relativo al repo): ./assets/muse-glimmer-1.5-fact-sheet.pdf
- Articulo arXiv 2504.13181: https://arxiv.org/abs/2504.13181
- Articulo arXiv 2609.19969: https://arxiv.org/abs/2609.19969
- Variantes de la familia: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw , https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw , https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Drafter especulativo: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
