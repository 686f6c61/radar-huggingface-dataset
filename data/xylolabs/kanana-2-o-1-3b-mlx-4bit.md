# Xylolabs/kanana-2-o-1.3b-MLX-4bit

## Resumen

`Xylolabs/kanana-2-o-1.3b-MLX-4bit` es una cuantizacion en 4 bits para MLX del modelo multimodal `kakaocorp/kanana-2-o-1.3b` de Kakao, publicado por Xylolabs el 11 de diciembre de 2026. El modelo base es un modelo omnimodal compacto (texto, imagen y audio como entrada, texto como salida) de aproximadamente 1,53 GB de parametros totales, pensado para coreano e ingles. Esta version cuantizada reduce el peso a 0,98 GB y esta orientada a ejecucion local en Macs con Apple Silicon mediante `mlx-lm >= 0.31.3`.

El modelo resuelve el problema de desplegar un sistema multimodal completo (chat de texto, comprension de imagenes y documentos, reconocimiento de voz con multiples hablantes y llamada a herramientas) en hardware de consumo. La cuantizacion 4-bit de Xylolabs aplica 4 bits `g64` a las proyecciones del decodificador de texto, mantiene `embed_tokens` y `lm_head` en 8 bits `g64` y deja las normas en BF16, lo que segun la model card conserva un 90,06 % de coincidencia top-1 con BF16 en WikiText-2.

Es relevante ahora porque las series Kanana-2-o se publicaron el 11 de diciembre de 2026 y esta cuantizacion, actualizada el 28 de diciembre de 2026, permite probar el modelo en portatiles Apple sin GPU dedicada, con una ventana de contexto de 32K o mas segun el autor de la cuantizacion. Cuenta con 278 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM kanana-2-1.3b-instruct + encoder de vision + encoder de audio, con proyectores MLP y 1-D C-Abstractor) |
| Parametros totales | ~1,53B en el modelo base (~1,29B LLM, 98,7M encoder de vision, 6,8M proyector de vision, 122M encoder de audio, 11M proyector de audio); el tamano de pesos de esta cuantizacion es 0,98 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K+ segun la model card de la cuantizacion; no se detalla el maximo exacto |
| Tipos de cuantizacion | 4-bit `g64` en proyecciones del decodificador de texto, 8-bit `g64` en `embed_tokens` y `lm_head`, BF16 en normas; existen variantes 8-bit, 6-bit y 3-bit del mismo autor |
| Idiomas soportados | Coreano (ko) e ingles (en); el modelo base soporta ademas traduccion entre ko y en en streaming |
| Licencia | Kanana Open License Agreement (`license: other`) |
| Formato de pesos | safetensors para MLX (`mlx`, `quantized`) |

## Arquitectura y entrenamiento

El modelo base `kanana-2-o-1.3b` combina un LLM de 1,29B parametros (`kanana-2-1.3b-instruct`) con dos encoders pequenos: uno de vision de 98,7M parametros (`kanana-2-vision-encoder-tiny`) conectado mediante un proyector MLP de 2x2 patch merger de 6,8M parametros, y uno de audio de 122M parametros (`kanana-2-audio-encoder-tiny`) conectado mediante un proyector 1-D C-Abstractor de 11M parametros. El resultado es un modelo omnimodal de ~1,53B parametros que acepta texto, imagen y audio en una misma peticion y responde en texto.

La cuantizacion de Xylolabs es una cuantizacion post-entrenamiento para MLX: las proyecciones del decodificador de texto se cuantizan a 4 bits con grupos de 64 (`g64`), mientras que `embed_tokens` y `lm_head` se mantienen en 8 bits `g64` y las capas de normalizacion permanecen en BF16. La model card reporta una ablation con RTN (round-to-nearest) como referencia y datos de divergencia KL y coincidencia top-1 frente a BF16 en WikiText-2, datos de chat y texto bilingue retenido. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagenes y documentos en la misma peticion que el texto.
- Reconocimiento automatico del habla (ASR), incluida transcripcion de multiples hablantes (hasta 7 hablantes y hasta 20 minutos) con etiquetas de hablante y marcas temporales.
- Responder a preguntas habladas (spoken question answering).
- Transcripcion y traduccion en streaming entre coreano e ingles mientras llega el audio, emitiendo bloques cortos de texto para subtitulos y traduccion simultanea de baja latencia.
- Llamada a herramientas (tool calling) tanto desde peticiones escritas como habladas, mediante la interfaz estandar `tools` de OpenAI.
- Entrada multimodal combinada: preguntas habladas sobre una fotografia o un documento, o instrucciones escritas sobre un clip de audio.
- Razonamiento multi-turno y conversacional en un modelo de ~1,5B parametros.

## Casos de uso

- Subtitulacion en vivo: el modelo emite texto en bloques cortos mientras llega el audio, lo que permite generar subtitulos de baja latencia en coreano o ingles sin esperar a que termine la locucion.
- Interpretacion simultanea ko-en: la capacidad de streaming del modelo base permite traducir audio entre coreano e ingles a medida que llega la senal, util en reuniones o videollamadas.
- Transcripcion de reuniones con multiples hablantes: con soporte de hasta 7 hablantes y 20 minutos, el modelo puede etiquetar quienes hablan y anadir marcas temporales en actas de reunion.
- Asistente de documentos con vision: el modelo puede responder preguntas sobre imagenes de documentos o fotografias que acompanan a una pregunta escrita o hablada, integrandose en apps de gestion de recibos o formularios.
- Atencion al cliente por voz con tool calling: al soportar llamadas a funciones desde peticiones habladas mediante la interfaz `tools` de OpenAI, puede consultar sistemas de pedidos o reservas en un menu telefónico automatizado.
- Asistente local en Mac: con 0,98 GB de pesos y menos de 8 GB de memoria unificada, se puede ejecutar en portatiles Apple Silicon para tareas privadas como transcripcion de notas de voz o analisis de imagenes sin salida a la nube.
- Prototipado de agentes multimodales: la combinacion de tool calling y entrada de audio, imagen y texto lo hace adecuado para probar flujos de agentes en entornos de desarrollo con `mlx-lm`.

## Benchmarks y rendimiento

La model card de la cuantizacion publica datos de fidelidad frente a BF16 medidos en `mlx-lm 0.31.3` en WikiText-2, chat y texto bilingue retenido. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Retenido KL | Retenido top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,58 GB | 0,001099 | 97,51 % | 0,000655 | 98,43 % | 0,000917 | 97,64 % |
| Xylolabs MLX 6-bit | 1,27 GB | 0,003622 | 96,49 % | 0,003245 | 97,61 % | 0,003524 | 96,69 % |
| **Xylolabs MLX 4-bit** | **0,98 GB** | **0,033129** | **90,06 %** | **0,038114** | **90,79 %** | **0,036385** | **90,10 %** |
| Xylolabs MLX 3-bit | 0,84 GB | 0,152931 | 79,49 % | 0,192692 | 80,83 % | 0,160870 | 79,85 % |

## Requisitos de hardware

- VRAM o memoria unificada estimada: la model card afirma que cabe en cualquier Mac con Apple Silicon de 8 GB o mas y con 32K+ de contexto; los pesos son 0,98 GB, a lo que hay que sumar la cache KV y las activaciones.
- GPU recomendadas: no se especifican GPU dedicadas; el modelo es MLX, orientado a Apple Silicon (M1, M2, M3, M4 y superiores). No se indica soporte para CUDA en esta cuantizacion.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm >= 0.31.3` para generacion desde linea de comandos (`mlx_lm.generate --model Xylolabs/kanana-2-o-1.3b-MLX-4bit --prompt ...`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card menciona la capacidad del modelo base de emitir texto en bloques cortos en modo streaming para baja latencia en subtitulos e interpretacion.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la misma categoria. Como referencia interna del mismo autor, las cuantizaciones alternativas del mismo modelo base son:

| Modelo | Tamano de pesos | WikiText-2 top-1 | Licencia | Formato |
|---|---:|---:|---|---|
| Xylolabs kanana-2-o-1.3b MLX 8-bit | 1,58 GB | 97,51 % | Kanana Open License | MLX safetensors |
| Xylolabs kanana-2-o-1.3b MLX 6-bit | 1,27 GB | 96,49 % | Kanana Open License | MLX safetensors |
| **Xylolabs kanana-2-o-1.3b MLX 4-bit** | **0,98 GB** | **90,06 %** | Kannana Open License | MLX safetensors |
| Xylolabs kanana-2-o-1.3b MLX 3-bit | 0,84 GB | 79,49 % | Kanana Open License | MLX safetensors |
| kakaocorp/kanana-2-o-1.3b (BF16) | no disponible | 100 % (referencia) | Kanana Open License | safetensors |

## Limitaciones y advertencias

- La cuantizacion 4-bit pierde aproximadamente 10 puntos de coincidencia top-1 frente a BF16 en WikiText-2 (90,06 % frente a 100 %), con un incremento de la divergencia KL a 0,033129; para tareas sensibles a la precision puede ser preferible la variante de 6 o 8 bits.
- El modelo base esta especializado en coreano e ingles; no se declara soporte para otros idiomas, y el castellano no figura entre los idiomas soportados.
- La licencia es la Kanana Open License Agreement, con condiciones de uso que remiten a las leyes aplicables y a las Guidelines for Responsible AI de Kakao; es necesario revisar el fichero `LICENSE` antes de un uso comercial. Los requisitos de la licencia se extienden a cualquiera que reciba los archivos.
- La model card de la cuantizacion no documenta sesgos conocidos ni tasas de alucinacion; al tratarse de un modelo de ~1,5B parametros, cabe esperar una fiabilidad menor en razonamiento complejo que en modelos de mayor tamano, aunque no se aportan medidas.
- La model card no detalla el numero exacto maximo de tokens de contexto, solo "32K+".
- Es una cuantizacion especifica para MLX; no se declara compatibilidad con pilas CUDA como vLLM, llama.cpp u Ollama, lo que limita su uso fuera del ecosistema Apple.
- La model card advierte de que el alcance del recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Variantes de cuantizacion: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit, https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit, https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Guidelines for Responsible AI de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Referencias arXiv citadas en los tags: arxiv:2605.27984 y arxiv:2604.19782
