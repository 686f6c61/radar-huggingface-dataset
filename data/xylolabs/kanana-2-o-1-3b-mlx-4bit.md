# Xylolabs/kanana-2-o-1.3b-MLX-4bit

## Resumen

kanana-2-o-1.3b-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo kanana-2-o-1.3b de Kakao, una variante omnimodal compacta (texto, imagen y audio) de la familia Kanana-2 orientada a coreano e ingles. El paquete lo publica Xylolabs y pesa 0,98 GB, lo que permite ejecutarlo en cualquier Mac con Apple Silicon de 8 GB o mas de memoria unificada y ventanas de contexto de 32K o superiores. La cuantizacion es solo de texto: el decodificador de texto usa proyecciones de 4 bits con grupo de 64, mientras que `embed_tokens` y `lm_head` se mantienen en 8 bits y las capas de normalizacion en BF16.

El modelo base resuelve un problema concreto: ofrecer comprension multimodal (voz, imagen y documento) con un presupuesto de parametros de unos 1,53B, incluyendo codificadores de vision y audio muy pequenos, y responder siempre en texto. En el ecosistema open source es relevante porque cubre reconocimiento de voz con multiples hablantes, traduccion en streaming y tool calling desde peticiones habladas o escritas con un unico modelo pequeno, algo poco habitual a esa escala.

La ficha corresponde a la cuantizacion MLX para `mlx-lm >= 0.31.3`, no al modelo original: las capacidades multimodales descritas derivan del modelo base y la cuantizacion esta optimizada para inferencia de texto en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con codificadores de vision (2x2 patch merger MLP) y audio (1-D C-Abstractor); la cuantizacion solo cubre la parte de texto |
| Parametros totales | ~1,53B en el modelo base (1,29B LLM + 98,7M vision encoder + 6,8M vision projector + 122M audio encoder + 11M audio projector). Parametros de la cuantizacion MLX: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K+ (soportado en 8 GB+ de Apple Silicon segun la model card) |
| Tipos de cuantizacion | 4 bits en decodificador de texto (proyecciones e `g64`); 8 bits en `embed_tokens` y `lm_head` (`g64`); normalizacion en BF16. Existen variantes de 8, 6 y 3 bits del mismo autor |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License (`kanana-open-license`, `other`), heredada del modelo base |
| Formato de pesos | `safetensors` en formato MLX; requiere `mlx-lm >= 0.31.3` |

## Arquitectura y entrenamiento

El modelo base es un transformer decodificador (`kanana-2-1.3b-instruct`, 1,29B parametros) al que se anaden un codificador de vision tiny de 98,7M con un proyector de 6,8M y un codificador de audio tiny de 122M con un proyector C-Abstractor 1-D de 11M. La variante publicada por Xylolabs cuantiza solo el decodificador de texto a 4 bits (`g64`), dejando `embed_tokens` y `lm_head` en 8 bits y las normas en BF16 para limitar la perdida de precision. El autor incluye ablaciones de cuantizacion (RTN) y una comparativa de fidelidad frente al modelo en BF16.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. Si se documenta que el modelo base admite decodificacion especulativa mediante el borrador `kanana-2-o-1.3b-dflash2` (~259M parametros), disponible en la revision `dflash2` del repositorio original.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagen y documento (segun el modelo base; la cuantizacion MLX es solo de texto segun la model card).
- Reconocimiento de voz (ASR) con transcripcion de multiples hablantes: hasta 7 hablantes y hasta 20 minutos con etiquetas de hablante y timestamps (modelo base).
- Traduccion en streaming coreano-ingles y transcripcion en bloques cortos para subtitulos e interpretacion en vivo (modelo base).
- Respuesta a preguntas habladas (spoken QA) sobre imagenes, documentos o audios, siempre con salida de texto (modelo base).
- Tool calling desde peticiones escritas o habladas, mediante la interfaz `tools` compatible con OpenAI (modelo base; en la cuantizacion MLX, tool calling de texto).
- Razonamiento y conversacion multi-turno con ventanas de 32K+ tokens en Apple Silicon.
- No se documentan modos de vision o audio funcionales en esta cuantizacion MLX concreta.

## Casos de uso

- Atencion al cliente en coreano e ingles: el modelo mantiene conversaciones multi-turno con contexto de 32K+ tokens en un Mac de 8 GB, lo que permite desplegar asistencia en local sin GPU dedicada.
- Generacion de codigo asistida en portatiles Apple Silicon: se integra en herramientas de linea de comandos o editores via `mlx-lm`, con arranque rapido y sin servidor GPU.
- Prototipado de agentes con tool calling: la interfaz compatible con OpenAI `tools` permite conectar llamadas a funciones en un flujo local, apto para pruebas de integracion antes de pasar a un modelo mayor.
- Subtitulacion y transcripcion de reuniones (modelo base): hasta 7 hablantes y 20 minutos por tramo, con etiquetas y timestamps, util para actas automaticas en entornos con privacidad de datos.
- Interpretacion en vivo coreano-ingles (modelo base): la traduccion por bloques mientras llega el audio reduce la latencia, apta para subtitulos en directo.
- Asistentes de accesibilidad hablados (modelo base): el modo spoken QA permite responder preguntas por voz sobre fotografias o documentos; en la cuantizacion MLX se puede combinar con un ASR externo y usar el modelo unicamente para la generacion de texto.
- Evaluacion de cuantizaciones para investigacion: el autor publica metricas de KL y top-1 frente a BF16, lo que permite medir el impacto de bajar a 4 bits en tareas de WikiText-2 y texto bilingual antes de decidir el despliegue.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente al modelo en BF16, medidas en `mlx-lm 0.31.3`:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| Xylolabs MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| Xylolabs MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| Xylolabs MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores miden divergencia KL y acuerdo top-1 respecto a BF16, no calidad absoluta.

## Requisitos de hardware

- Memoria: la model card indica que cabe en cualquier Mac con Apple Silicon de 8 GB o mas con contexto de 32K+. El peso cuantizado es de 0,98 GB (safetensors) y el repositorio ocupa 1,0 GB.
- GPU: solo Apple Silicon (M1, M2, M3, M4 y sus variantes Pro/Max/Ultra) mediante MLX. No hay soporte CUDA ni de GPU discretas en esta cuantizacion.
- Cabe en GPU consumer de Apple; no esta pensada para A100, H100 ni RTX 4090, al ser un formato MLX.
- Despliegue: `mlx-lm >= 0.31.3`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-4bit (este) | Base ~1,53B (solo texto cuantizado) | 32K+ | 4-bit MLX, 0,98 GB | Kanana Open License | HF (Xylolabs), 200 descargas |
| kanana-2-o-1.3b-MLX-8bit | Base ~1,53B | 32K+ | 8-bit MLX, 1,58 GB | Kanana Open License | HF (Xylolabs) |
| kanana-2-o-1.3b (base Kakao) | ~1,53B | No disponible | BF16 / w4a16 (revision `w4a16`) | Kanana Open License | HF (kakaocorp) |

No se dispone de datos de rendimiento en tareas comparables de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion MLX es solo de texto; las capacidades de vision y audio descritas pertenecen al modelo base y no deben asumirse operativas en este paquete.
- La fidelidad en 4 bits cae a 90,06% de top-1 (KL 0,033129 en WikiText-2) frente al 97,51% de la variante de 8 bits; para tareas sensibles a precision conviene usar 6 u 8 bits.
- El modelo solo soporta coreano e ingles; no hay soporte documentado de castellano.
- El modelo tiene ~1,5B parametros: el riesgo de alucinacion en tareas de conocimiento factual y matematicas es significativo, agravado por la cuantizacion.
- La licencia Kanana Open License (`other`) puede imponer restricciones al uso comercial; es obligatorio revisar `LICENSE` y `NOTICE`.
- El numero de descargas (200) y likes (0) indica una adopcion muy baja; no hay evidencia de produccion.
- El recuento de parametros del repositorio no esta verificado; se recomienda no inferir tamano de pesos ni VRAM a partir de ese dato.
- Dependencia estricta de `mlx-lm >= 0.31.3`; versiones anteriores pueden no cargar los pesos.
- No se proporcionan datos de entrenamiento ni de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revisiones del base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16 y https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/dflash2
- LLM subyacente: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulos referenciados por tags: arXiv:2605.27984 y arXiv:2604.19782 (sin enlaces directos proporcionados)
