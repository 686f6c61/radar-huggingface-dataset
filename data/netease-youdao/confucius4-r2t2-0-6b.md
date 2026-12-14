# netease-youdao/Confucius4-R2T2-0.6B

## Resumen

Confucius4-R2T2-0.6B es un modelo de reconocimiento automatico del habla (ASR) en streaming desarrollado por NetEase Youdao, disenado para transcripcion en tiempo real con baja latencia y salida estable. Se construye sobre Qwen3-ASR-0.6B y aplica un esquema de aprendizaje denominado Longest Stable Prefix (LSP) que permite al modelo comprometer texto de forma monotona, sin revisar palabras ya emitidas, algo critico para subtitulado en vivo, traduccion simultanea y pipelines de agentes que consumen la transcripcion al instante.

El modelo, con 782 millones de parametros, admite chunks de decodificacion configurables entre 80 ms y 2 s y dos modos de operacion: prioridad de calidad (U=1) y prioridad de latencia (U=0). En ambos modos solo se libera el texto confirmado, manteniendo el sufijo provisional interno para evitar parpadeo y reescrituras en la interfaz.

Su relevancia actual radica en que combina precision competitiva en streaming (6,95% de tasa de error macro en 13 conjuntos de prueba en ingles y chino a 160 ms) con un tamano reducido que facilita el despliegue en produccion, y en que el mismo checkpoint sirve tanto para transcripcion offline de contexto completo como para inferencia en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer adaptado de Qwen3-ASR-0.6B (encoder de audio congelado + proyector + decoder de lenguaje entrenado) |
| Parametros totales | 782.426.112 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (soporte de decodificacion opcional con llama.cpp) |
| Idiomas soportados | Entrenamiento en chino e ingles; transferencia evaluada en 10 idiomas adicionales (18 conjuntos de prueba) |
| Licencia | NetEase Model Use License Agreement (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-0.6B y mantiene intacta su arquitectura: el encoder de audio preentrenado y el proyector permanecen congelados, y solo se actualiza el decoder de lenguaje. El entrenamiento es en dos etapas, primero SFT y despues GRPO, sobre audio en chino e ingles. La innovacion central es el aprendizaje de objetivos Longest Stable Prefix (LSP) junto con una accion explicita `Wait`, que ensena al modelo que porcion del texto puede comprometer de forma segura y cuando necesita mas audio antes de emitir.

La salida es monotona y permanente: el texto confirmado no se revisa, y el sufijo provisional queda interno. La duracion del chunk y el presupuesto de tokens provisionales permiten ajustar el compromiso entre precision y latencia de emision sin reentrenar. El mismo checkpoint soporta inferencia offline de contexto completo y streaming, con backend vLLM, ruta offline de Hugging Face `transformers` y decodificacion opcional con llama.cpp.

## Capacidades

- Reconocimiento de voz en streaming con chunks configurables de 80 ms a 2 s.
- Salida monotona con prefijo estable: el texto comprometido no se revisa.
- Dos modos de operacion: prioridad de calidad (U=1) y prioridad de latencia (U=0).
- Transcripcion offline de contexto completo con el mismo checkpoint.
- Soporte nativo de contexto y hotwords (pistas de tema y vocabulario).
- Transferencia multilingue: mejoras de streaming evaluadas en 18 conjuntos de prueba en 10 idiomas adicionales al chino y al ingles.
- Compatibilidad con vLLM, `transformers` (offline) y llama.cpp (opcional).
- Integracion en pipelines de NLP y agentes LLM que consumen transcripcion en tiempo real.

## Casos de uso

- Subtitulado en vivo: el modelo emite texto comprometido sin reescrituras, lo que reduce el parpadeo en pantallas de subtitulos y mejora la legibilidad en retransmisiones y eventos.
- Traduccion simultanea: al disponer de prefijos estables, el texto puede enviarse a un motor de traduccion o a un LLM sin invalidar traducciones ya producidas.
- Transcripcion de reuniones y videoconferencias: con chunks de 160 ms y modo U=1 se obtiene un equilibrio entre precision y latencia adecuado para actas en tiempo real.
- Agentes de voz y asistentes conversacionales: la salida monotona permite que el agente actue sobre fragmentos confirmados sin esperar al final de la frase.
- Pipelines de NLP downstream: el texto estable se puede alimentar a clasificadores, extractores de entidades o sistemas de busqueda sin reprocesar correcciones.
- Atencion al cliente telefónica: transcripcion en tiempo real de llamadas con soporte de hotwords para nombres de producto y terminologia interna.
- Accesibilidad: generacion de subtitulos automaticos de baja latencia para personas con discapacidad auditiva en entornos presenciales o remotos.

## Benchmarks y rendimiento

Resultados de tasa de error macro en 13 conjuntos de prueba en ingles y chino, a 160 ms con un token provisional:

| Modelo | Tasa de error macro |
|---|---|
| Confucius4-R2T2-0.6B | 6,95% |
| Confucius4-R2T2 (1.7B) | 5,76% |
| Qwen3-ASR-1.7B (mismo ajuste streaming) | 21,01% |

No se han publicado en la informacion disponible resultados desglosados por conjunto de prueba ni de otros benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 782 millones de parametros en safetensors (repo de 1,6 GB), la inferencia en precision nativa requiere del orden de 1,6-2 GB de VRAM, y menos con cuantizacion.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter (A100, H100) para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, por el reducido numero de parametros.
- Opciones de despliegue: vLLM, `transformers` (ruta offline), llama.cpp (opcional), servidor WebSocket incluido en el repositorio, Docker recomendado.
- Latencia y throughput estimados: no disponibles; el modelo esta disenado para chunks desde 80 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Error macro (streaming 160 ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Confucius4-R2T2-0.6B | 782 M | no disponible | 6,95% | NetEase Model Use License | Hugging Face, ModelScope |
| Confucius4-R2T2 (1.7B) | no disponible | no disponible | 5,76% | NetEase Model Use License | Hugging Face, ModelScope |
| Qwen3-ASR-1.7B (streaming) | 1,7 B | no disponible | 21,01% | no disponible | Hugging Face |

No se dispone de datos comparativos adicionales con otros modelos ASR en streaming en la informacion proporcionada.

## Limitaciones y advertencias

- El post-entrenamiento se realizo solo con audio en chino e ingles; el rendimiento en otros idiomas depende de la transferencia y no esta garantizado al mismo nivel.
- La licencia NetEase Model Use License Agreement no es una licencia open source estandar; es necesario revisar sus terminos antes de un uso comercial.
- Al ser un modelo ASR, puede producir errores de transcripcion en audio con ruido, acentos marcados o solapamiento de hablantes; no se han publicado tasas de alucinacion especificas.
- La salida monotona implica que un error comprometido no se corrige en streaming; en escenarios que requieran correccion retroactiva conviene usar la ruta offline.
- No se dispone de informacion sobre sesgos demograficos o linguisticos del modelo.
- La longitud de contexto y los tipos de cuantizacion no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/netease-youdao/Confucius4-R2T2-0.6B
- Repositorio GitHub: https://github.com/netease-youdao/Confucius4-R2T2
- README en chino: https://github.com/netease-youdao/Confucius4-R2T2/blob/master/README.zh.md
- Licencia del modelo: https://raw.githubusercontent.com/netease-youdao/Confucius4-R2T2/refs/heads/master/MODEL_LICENSE
- Licencia del codigo (Apache 2.0): https://github.com/netease-youdao/Confucius4-R2T2/blob/master/LICENSE
- Demo online: https://r2t2.youdao.com/demo
- ModelScope: https://modelscope.cn/models/netease-youdao/Confucius4-R2T2
- Paper arXiv: https://arxiv.org/abs/2611.06043
- Sitio web: https://r2t2.ai/
