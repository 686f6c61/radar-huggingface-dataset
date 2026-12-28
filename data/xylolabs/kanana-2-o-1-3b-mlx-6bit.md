# Xylolabs/kanana-2-o-1.3b-MLX-6bit

## Resumen

kanana-2-o-1.3b-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo multimodal kanana-2-o-1.3b de Kakao, un modelo "omnimodal" de unos 1,53B parametros totales que entiende texto, imagen y audio, y responde en texto. Esta publicada por Xylolabs y esta pensada para ejecutarse en Apple Silicon mediante la libreria `mlx-lm` (se recomienda `>= 0.31.3`). La cuantizacion deja el repo en 1,3 GB, frente a los 1,58 GB de la variante de 8 bits y los 0,98 GB de la de 4 bits del mismo autor.

El modelo base integra un LLM de 1,29B (`kanana-2-1.3b-instruct`) con un encoder de vision de 98,7M parametros, un proyector de vision de 6,8M, un encoder de audio de 122M y un proyector de audio de 11M. Su interes practico esta en que ofrece reconocimiento de voz con multiples hablantes, traduccion en streaming y tool calling desde peticiones habladas o escritas en un paquete de menos de 2 GB, lo que lo hace viable en portatiles con memoria unificada de Apple.

Esta variante es texto unicamente: el autor indica explicitamente que se trata de "text-only 6-bit MLX weights", de modo que las capacidades de imagen y audio que documenta la model card original de Kakao no estan necesariamente disponibles en estos pesos. Para evaluacion rapida en entornos macOS, es una opcion util por tamano y licencia abierta (con condiciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal en el modelo base (LLM 1,29B + encoder de vision + encoder de audio); esta publicacion es una cuantizacion MLX de solo texto |
| Parametros totales | ~1,53B en el modelo base (1,29B LLM + 98,7M vision + 6,8M proyector + 122M audio + 11M proyector); el conteo de parametros del repo no esta verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en proyecciones del decoder (`g64`), 8 bits en `embed_tokens` y `lm_head` (`g64`), normas en BF16; el autor publica ademas variantes 8-bit, 4-bit y 3-bit |
| Idiomas soportados | coreano (ko) y ingles (en) |
| Licencia | Kanana Open License Agreement (`license: other`, `kanana-open-license`) |
| Formato de pesos | safetensors con cuantizacion MLX |
| Tamano del repo | 1,3 GB |
| Libreria / runtime | `mlx-lm` |
| Revision del modelo base | commit `5112669c1f03` de `kakaocorp/kanana-2-o-1.3b` |

## Arquitectura y entrenamiento

El modelo base es "omnimodal": combina un LLM de 1,29B con dos encoders ligeros, uno de vision (`kanana-2-vision-encoder-tiny`, 98,7M) acoplado mediante un proyector MLP con patch merger 2x2, y uno de audio (`kanana-2-audio-encoder-tiny`, 122M) acoplado mediante un proyector C-Abstractor 1-D. La salida es siempre texto. Esta variante concreta, sin embargo, se describe como pesos MLX de solo texto cuantizados en 6 bits, lo que sugiere que los encoders y proyectores no se incluyen o no se usan en la inferencia con `mlx-lm`.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco hay datos sobre innovaciones de decodificacion especulativa o atencion lineal. El tag `step3p5` aparece en el repositorio, pero sin explicacion en la documentacion proporcionada.

En cuanto a la cuantizacion, el autor documenta una ablation con RTN (round-to-nearest) y mediciones de divergencia KL frente a BF16 en WikiText-2, chat y texto bilingue retenido, lo que permite comparar variantes de 3, 4, 6 y 8 bits.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y generacion de codigo: no se detalla de forma especifica; el modelo base se describe como modelo de chat instruido (`instruct`), sin benchmarks funcionales publicados en la informacion disponible.
- Tool calling desde peticiones escritas, mediante la interfaz estandar `tools` de OpenAI segun la model card de Kakao.
- En el modelo base completo: capacidad omnimodal (texto + imagen + audio) en una sola peticion; esta variante MLX de solo texto no incluye esa funcionalidad de forma explicita.
- En el modelo base: reconocimiento de voz con hasta 7 hablantes y hasta 20 minutos, con etiquetas de hablante y marcas temporales, y traduccion en streaming ko-en.
- Capacidades multilingues limitadas a coreano e ingles.

## Casos de uso

- Prototipado local en macOS: ejecutar el modelo con `mlx-lm` y una sola llamada `mlx_lm.generate` para validar prompts de chat en coreano o ingles antes de llevarlos a produccion; el tamano de 1,3 GB permite iterar rapidamente en un MacBook.
- Chat conversacional en coreano: el repo esta orientado a un modelo bilingue ko-en; sirve para asistencia textual en productos dirigidos al mercado coreano sin depender de APIs externas.
- Evaluacion de cuantizacion en pipelines de investigacion: el autor publica curvas de KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite comparar el coste de precision de cada nivel en un entorno MLX reproducible.
- Generacion de codigo asistida: al ser un modelo `instruct` con tool calling, puede integrarse en editores locales para autocompletado y sugerencias de funciones con la interfaz `tools` de OpenAI, siempre que se acepte la limitacion de idioma.
- Agentes de un solo paso con function calling local: con la interfaz `tools` de OpenAI, se puede usar en entornos sin conexion para ejecutar llamadas a funciones tipadas desde una peticion de usuario en coreano o ingles.
- Prototipado de captions multi-hablante en el modelo base completo: aunque esta variante MLX es solo texto, el mismo modelo base es la referencia para pipelines de transcripcion con hasta 7 hablantes y 20 minutos antes de cuantizar.
- Evaluacion de licencia en uso comercial: permite comparar el coste de una cuantizacion de 6 bits frente a la de 8 bits (1,58 GB) cuando el espacio en disco o la memoria unificada es la restriccion principal.

## Benchmarks y rendimiento

Los unicos datos publicados son la comparativa de precision de cuantizacion del autor frente a BF16 en `mlx-lm 0.31.3`:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| Xylolabs MLX 6-bit (este) | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| Xylolabs MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| Xylolabs MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor tampoco publica comparativas frente a modelos de referencia distintos de la propia familia de cuantizaciones.

## Requisitos de hardware

- VRAM/memoria para inferencia: el repo ocupa 1,3 GB; la cuantizacion de 6 bits del modelo base puede ejecutarse en Apple Silicon con memoria unificada de 8 GB o superior, aunque no se han publicado cifras exactas de pico de memoria.
- GPU recomendadas: MLX esta optimizado para Apple Silicon (M1 en adelante); no se documenta soporte en CUDA.
- GPU consumer: cabe en MacBook con M1/M2/M3/M4 de 8 GB o mas; no se ha publicado una estimacion para NVIDIA RTX.
- Opciones de despliegue: `mlx-lm` (recomendado por el autor, `>= 0.31.3`), `mlx_lm.generate` para CLI. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs kanana-2-o-1.3b MLX 6-bit (esta) | ~1,53B base | no disponible | MLX 6-bit (g64) | Kanana Open License | Hugging Face |
| Xylolabs kanana-2-o-1.3b MLX 8-bit | ~1,53B base | no disponible | MLX 8-bit | Kanana Open License | Hugging Face |
| Xylolabs kanana-2-o-1.3b MLX 4-bit | ~1,53B base | no disponible | MLX 4-bit | Kanana Open License | Hugging Face |
| Xylolabs kanana-2-o-1.3b MLX 3-bit | ~1,53B base | no disponible | MLX 3-bit | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-o-1.3b (base, BF16) | ~1,53B | no disponible | sin cuantizar | Kanana Open License | Hugging Face |

No se dispone de datos de comparativas con modelos de otros desarrolladores del mismo tamano o categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la model card del autor indica que estos pesos son de solo texto; no espere las capacidades de imagen ni de audio descritas para kanana-2-o-1.3b en su model card original.
- Idiomas limitados a coreano e ingles; no hay garantia de calidad en otros idiomas, incluido el castellano.
- Riesgo de alucinacion no cuantificado: no hay datos de evaluacion de fidelidad ni de benchmarks abiertos.
- Sesgos conocidos no documentados en la informacion disponible.
- Restricciones de licencia: Kanana Open License Agreement, con obligacion de cumplir las leyes aplicables y las Kakao Guidelines for Responsible AI, que se aplican tambien a terceros que reciban los ficheros.
- Requiere `mlx-lm >= 0.31.3`; el modelo se define frente al commit `5112669c1f03` del modelo base, por lo que cambios de revision pueden alterar la compatibilidad.
- El conteo de parametros del repo no esta verificado; no debe usarse para estimar VRAM.
- Latencia y throughput no se han publicado.
- Rendimiento de cuantizacion: la 6-bit conserva ~96,5-97,6% de top-1 frente a BF16 segun los datos del autor, con las limitaciones propias de una evaluacion reducida (answer check 6/7).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revision base concreta: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Variante 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Guia del model zoo: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-mlx-6bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Guias de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Papers citados en los tags: arxiv:2605.27984 y arxiv:2604.19782
